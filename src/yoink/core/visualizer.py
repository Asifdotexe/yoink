import ast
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


def get_python_imports(file_path: Path, root_dir: Path) -> list[str]:
    """
    Extract imported module names from a Python file using its AST.

    :param file_path: Path to the target Python file.
    :param root_dir: Root directory of the scanned project.
    :return: List of imported module names.
    """
    try:
        tree = ast.parse(file_path.read_text(encoding="utf-8", errors="replace"), filename=str(file_path))
    except (OSError, SyntaxError, ValueError):
        return []

    imports: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.extend(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imports.append(node.module)
    return imports


def get_non_python_imports(file_path: Path) -> list[str]:
    """
    Extract local import/include paths from JS, TS, Go, and C/C++ files.

    :param file_path: Path to the target source file.
    :return: List of raw imported path strings.
    """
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


def build_dependency_graph(files: list[Path], root_dir: Path) -> dict[str, list[str]]:
    """
    Build a mapping from each relative file path to its resolved local dependencies.

    :param files: List of processed source file paths.
    :param root_dir: Root directory of the scanned project.
    :return: Dictionary mapping relative file path keys to target lists.
    """
    files_set = set(files)
    module_to_file: dict[str, Path] = {}
    for file_path in files:
        if file_path.suffix.lower() == ".py":
            try:
                parts = list(file_path.with_suffix("").relative_to(root_dir).parts)
                # Strip src/lib container directory so package imports (e.g. `yoink.core`) resolve.
                if len(parts) > 1 and parts[0] in ("src", "lib"):
                    parts = parts[1:]
                module_to_file[".".join(parts)] = file_path
            except ValueError:
                pass

    graph: dict[str, list[str]] = {}
    for file_path in files:
        source_rel = format_relative_path(file_path, root_dir)
        targets: list[str] = []

        def _add_target(target_path: Path, src_rel: str = source_rel, dst_targets: list[str] = targets) -> None:
            target_rel = format_relative_path(target_path, root_dir)
            if target_rel != src_rel and target_rel not in dst_targets:
                dst_targets.append(target_rel)

        if file_path.suffix.lower() == ".py":
            for imp in get_python_imports(file_path, root_dir):
                if not imp:
                    continue
                if imp in module_to_file:
                    _add_target(module_to_file[imp])
                    continue
                for mod_name, target_file in module_to_file.items():
                    if mod_name.startswith(imp + ".") or imp.startswith(mod_name):
                        _add_target(target_file)
        else:
            for imp in get_non_python_imports(file_path):
                if imp and (resolved := resolve_relative_import(imp, file_path, files_set)):
                    _add_target(resolved)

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
