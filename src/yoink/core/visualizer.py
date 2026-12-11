import ast
import posixpath
import re
from pathlib import Path

_RELATIVE_EXTENSIONS = (".js", ".ts", ".jsx", ".tsx", ".h", ".hpp", ".cpp", ".c", ".go")
_JS_EXTENSIONS = frozenset({".js", ".ts", ".jsx", ".tsx"})
_C_EXTENSIONS = frozenset({".c", ".cpp", ".h", ".hpp"})


def format_relative_path(file_path: Path, root_dir: Path) -> str:
    """Return a POSIX path relative to root_dir, falling back to full POSIX path."""
    try:
        return file_path.relative_to(root_dir).as_posix()
    except ValueError:
        return file_path.as_posix()


def get_python_imports(
    file_path: Path,
    root_dir: Path,
    content: str | None = None,
) -> list[str]:
    """
    Extract imported module names from a Python file using its AST.

    :param file_path: Path to the target Python file.
    :param root_dir: Root directory of the scanned project.
    :param content: Optional pre-loaded file text to avoid re-reading from disk.
    :return: List of imported module names.
    """
    try:
        source_text = (
            content
            if content is not None
            else file_path.read_text(encoding="utf-8", errors="replace")
        )
        tree = ast.parse(source_text, filename=str(file_path))
    except (OSError, SyntaxError, ValueError):
        return []

    imports: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.extend(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imports.append(node.module)
    return imports


def get_non_python_imports(file_path: Path, content: str | None = None) -> list[str]:
    """
    Extract local import/include paths from JS, TS, Go, and C/C++ files.

    :param file_path: Path to the target source file.
    :param content: Optional pre-loaded file text to avoid re-reading from disk.
    :return: List of raw imported path strings.
    """
    if content is None:
        try:
            content = file_path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            return []

    suffix = file_path.suffix.lower()
    if suffix in _JS_EXTENSIONS:
        return (
            re.findall(r"""import\s+(?:.*?\s+from\s+)?['"]([^'"]+)['"]""", content)
            + re.findall(r"""require\s*\(\s*['"]([^'"]+)['"]\s*\)""", content)
        )
    if suffix == ".go":
        imports = re.findall(r"""import\s+['"]([^'"]+)['"]""", content)
        for block in re.findall(r"""import\s*\((.*?)\)""", content, re.DOTALL):
            imports.extend(re.findall(r"""['"]([^'"]+)['"]""", block))
        return imports
    if suffix in _C_EXTENSIONS:
        # Match quoted local includes only; angle-bracket headers are external/stdlib.
        return re.findall(r"""#include\s+['"]([^'"]+)['"]""", content)
    return []


def resolve_relative_import(import_path: str, current_file: Path, files_set: set[Path]) -> Path | None:
    """
    Resolve a relative import string to a concrete file in files_set.

    :param import_path: Raw import target path string.
    :param current_file: Path of the importing file.
    :param files_set: Set of all files included in the active scan.
    :return: Resolved absolute file Path, or None if unresolved.
    """
    try:
        resolved = (current_file.parent / import_path).resolve()
    except OSError:
        return None

    for ext in _RELATIVE_EXTENSIONS:
        for candidate in (resolved.with_suffix(ext), resolved / f"index{ext}"):
            if candidate in files_set:
                return candidate
    return resolved if resolved in files_set else None


def _resolve_relative_posix(
    import_path: str,
    source_rel: str,
    rel_posix_set: set[str],
) -> str | None:
    """
    Resolve a relative import using pure POSIX string normalization without filesystem syscalls.

    :param import_path: Raw import target path string.
    :param source_rel: POSIX relative path of the importing file.
    :param rel_posix_set: Set of all scanned relative POSIX file paths.
    :return: Resolved relative POSIX path, or None if unresolved.
    """
    source_dir = posixpath.dirname(source_rel)
    joined = posixpath.join(source_dir, import_path) if source_dir else import_path
    normalized = posixpath.normpath(joined)
    for ext in _RELATIVE_EXTENSIONS:
        with_ext = f"{normalized}{ext}"
        if with_ext in rel_posix_set:
            return with_ext
        index_file = f"{normalized}/index{ext}"
        if index_file in rel_posix_set:
            return index_file
    if normalized in rel_posix_set:
        return normalized
    return None


def build_dependency_graph(
    files: list[Path],
    root_dir: Path,
    file_contents: dict[Path, str] | None = None,
) -> dict[str, list[str]]:
    """
    Build a mapping from each relative file path to its resolved local dependencies.

    :param files: List of processed source file paths.
    :param root_dir: Root directory of the scanned project.
    :param file_contents: Optional mapping of file Paths to pre-read text content.
    :return: Dictionary mapping relative file path keys to target lists.
    """
    rel_by_file = {file_path: format_relative_path(file_path, root_dir) for file_path in files}
    rel_posix_set = set(rel_by_file.values())

    module_to_file: dict[str, Path] = {}
    prefix_to_files: dict[str, list[Path]] = {}
    for file_path in files:
        if file_path.suffix.lower() == ".py":
            try:
                parts = list(file_path.with_suffix("").relative_to(root_dir).parts)
                # Strip src/lib container directory so package imports (e.g. `yoink.core`) resolve.
                if len(parts) > 1 and parts[0] in ("src", "lib"):
                    parts = parts[1:]
                module_name = ".".join(parts)
                module_to_file[module_name] = file_path
                for idx in range(1, len(parts)):
                    prefix = ".".join(parts[:idx])
                    prefix_to_files.setdefault(prefix, []).append(file_path)
            except ValueError:
                pass

    graph: dict[str, list[str]] = {}
    for file_path in files:
        source_rel = rel_by_file[file_path]
        targets: list[str] = []
        seen_targets: set[str] = set()
        preloaded = file_contents.get(file_path) if file_contents is not None else None

        def _add_target_rel(target_rel: str, src_rel: str = source_rel, dst_targets: list[str] = targets, seen: set[str] = seen_targets) -> None:
            if target_rel != src_rel and target_rel not in seen:
                seen.add(target_rel)
                dst_targets.append(target_rel)

        if file_path.suffix.lower() == ".py":
            for imp in get_python_imports(file_path, root_dir, content=preloaded):
                if not imp:
                    continue
                if imp in module_to_file:
                    _add_target_rel(rel_by_file[module_to_file[imp]])
                    continue
                for target_file in prefix_to_files.get(imp, ()):
                    _add_target_rel(rel_by_file[target_file])
                # Also match when `imp` is a submodule/symbol inside a known module.
                parts = imp.split(".")
                for idx in range(1, len(parts)):
                    parent_mod = ".".join(parts[:idx])
                    if parent_mod in module_to_file:
                        _add_target_rel(rel_by_file[module_to_file[parent_mod]])
        else:
            for imp in get_non_python_imports(file_path, content=preloaded):
                if imp:
                    resolved_rel = _resolve_relative_posix(imp, source_rel, rel_posix_set)
                    if resolved_rel is not None:
                        _add_target_rel(resolved_rel)

        graph[source_rel] = targets
    return graph


def generate_tree_text(graph: dict[str, list[str]]) -> str:
    """
    Render an ASCII dependency tree with cycle detection.

    :param graph: Scanned dependency graph.
    :return: A formatted ASCII representation of the dependency tree.
    """
    if not graph:
        return "No dependencies found."

    all_nodes = set(graph.keys())
    imported_nodes = {target for targets in graph.values() for target in targets}
    roots = sorted(all_nodes - imported_nodes) or sorted(all_nodes)
    lines = ["Dependency Tree:"]
    visited: set[str] = set()

    def _append_node(node: str, prefix: str, is_last: bool) -> None:
        """
        Recursively append a node and its sorted dependencies to the ASCII tree.

        :param node: Relative file path of the current node.
        :param prefix: Accumulated indentation prefix for the current depth.
        :param is_last: True if node is the last sibling at this depth.
        """
        branch = "└── " if is_last else "├── "
        if node in visited:
            lines.append(f"{prefix}{branch}{node} (cycle)")
            return
        visited.add(node)
        lines.append(f"{prefix}{branch}{node}")
        children = sorted(graph.get(node, []))
        child_prefix = prefix + ("    " if is_last else "│   ")
        for idx, child in enumerate(children):
            _append_node(child, child_prefix, idx == len(children) - 1)
        visited.remove(node)

    for idx, root in enumerate(roots):
        _append_node(root, "", idx == len(roots) - 1)
    return "\n".join(lines)


def generate_mermaid_flowchart(graph: dict[str, list[str]]) -> str:
    """
    Render a Mermaid graph TD flowchart when the dependency graph has edges.

    :param graph: Scanned dependency graph.
    :return: Mermaid diagram code block.
    """
    if not graph or not any(graph.values()):
        return ""

    lines = ["```mermaid", "graph TD"]
    node_ids: dict[str, str] = {}
    for source, targets in graph.items():
        if not targets:
            continue
        source_id = node_ids.setdefault(source, f"N{len(node_ids)}")
        lines.append(f'    {source_id}["{source}"]')
        for target in targets:
            target_id = node_ids.setdefault(target, f"N{len(node_ids)}")
            lines.extend([f'    {target_id}["{target}"]', f"    {source_id} --> {target_id}"])
    lines.append("```")
    return "\n".join(lines)
