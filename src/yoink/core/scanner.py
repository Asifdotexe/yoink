import os
from pathlib import Path

import pathspec

# Default extensions of target files we wish to scan. Excludes binary assets,
# images, audio, video, pdfs, and other formats that cannot be read as text.
DEFAULT_TEXT_EXTENSIONS = {
    ".py", ".js", ".ts", ".jsx", ".tsx", ".go", ".c", ".cpp", ".h", ".hpp",
    ".java", ".cs", ".html", ".css", ".json", ".md", ".txt", ".yml", ".yaml",
    ".toml", ".ini", ".sh", ".bat", ".ps1", ".sql", ".rs", ".kt",
}

_DEFAULT_IGNORES = [
    ".git/", ".venv/", "venv/", "__pycache__/", "node_modules/",
    ".yoinkconfig.json", "yoink_output.md", "LICENSE", "*.pyc", "*.pyo", "*.pyd",
]
_FAST_SKIP_DIRS = frozenset({".git", ".venv", "venv", "__pycache__", "node_modules"})


def load_gitignore_spec(root_dir: Path) -> pathspec.PathSpec:
    """
    Load .gitignore rules from target directory.

    Combines standard ignores (.git, virtual environments, node_modules)
    with any user-defined patterns inside the repository's .gitignore.

    :param root_dir: Target directory root.
    :return: A pathspec instance containing active ignore patterns.
    """
    patterns = list(_DEFAULT_IGNORES)
    gitignore_path = root_dir / ".gitignore"
    if gitignore_path.exists():
        try:
            patterns.extend(gitignore_path.read_text(encoding="utf-8").splitlines())
        except OSError:
            pass

    return pathspec.PathSpec.from_lines("gitignore", patterns)


def _is_ignored(relative_posix: str, specs: list[pathspec.PathSpec]) -> bool:
    """
    Return True if relative_posix matches any active ignore PathSpec.

    :param relative_posix: POSIX path relative to the scanned root directory.
    :param specs: Active PathSpec matchers (built-in/.gitignore and custom excludes).
    :return: True when the path should be skipped.
    """
    return any(spec.match_file(relative_posix) for spec in specs)


def scan_directory(
    root_dir: Path,
    config_exclude: list[str] | None = None,
    include_exts: list[str] | None = None,
) -> list[Path]:
    """
    Recursively scan a directory for valid files.

    Respects gitignore rules, custom config exclude lists, and maps files to
    approved text extensions.

    :param root_dir: Target directory path.
    :param config_exclude: Optional list of glob patterns to exclude.
    :param include_exts: Optional whitelist of extensions to scan.
    :return: Sorted list of resolved file Paths.
    """
    root_path = Path(root_dir).resolve()
    specs = [load_gitignore_spec(root_path)]
    if config_exclude:
        specs.append(pathspec.PathSpec.from_lines("gitignore", config_exclude))

    allowed_extensions = set(include_exts) if include_exts else DEFAULT_TEXT_EXTENSIONS
    matched_files: list[Path] = []
    use_fast_dir_skip = not config_exclude

    def _walk_scandir(current_dir: str, rel_prefix: str) -> None:
        try:
            with os.scandir(current_dir) as entries:
                for entry in entries:
                    name = entry.name
                    if entry.is_dir(follow_symlinks=False):
                        if use_fast_dir_skip and name in _FAST_SKIP_DIRS:
                            continue
                        rel_dir = f"{rel_prefix}{name}/"
                        if not _is_ignored(rel_dir, specs):
                            _walk_scandir(entry.path, rel_dir)
                    elif entry.is_file(follow_symlinks=False):
                        # Filter by extension before running pathspec regexes on non-text files.
                        if os.path.splitext(name)[1] not in allowed_extensions:
                            continue
                        if not _is_ignored(f"{rel_prefix}{name}", specs):
                            matched_files.append(Path(entry.path))
        except OSError:
            pass

    _walk_scandir(str(root_path), "")
    return sorted(matched_files)


def get_files_to_process(
    target_path: Path,
    config_exclude: list[str] | None = None,
    include_exts: list[str] | None = None,
) -> list[Path]:
    """
    Resolve a single file or directory into a sorted list of processable files.

    :param target_path: Target directory or file path.
    :param config_exclude: Optional list of glob patterns to exclude.
    :param include_exts: Optional list of whitelisted extensions.
    :return: A list of resolved file paths.
    """
    resolved_target = Path(target_path).resolve()
    allowed_extensions = set(include_exts) if include_exts else DEFAULT_TEXT_EXTENSIONS
    if resolved_target.is_file():
        if resolved_target.suffix not in allowed_extensions:
            return []
        return [resolved_target]
    elif resolved_target.is_dir():
        return scan_directory(resolved_target, config_exclude, include_exts)
    else:
        return []
