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

    for dirpath, dirnames, filenames in os.walk(root_path):
        current_dir = Path(dirpath)
        # Prune ignored directories in-place so os.walk never descends into them.
        dirnames[:] = [
            dirname for dirname in dirnames
            if not _is_ignored((current_dir / dirname).relative_to(root_path).as_posix() + "/", specs)
        ]
        for filename in filenames:
            file_path = current_dir / filename
            relative_posix = file_path.relative_to(root_path).as_posix()
            if file_path.suffix in allowed_extensions and not _is_ignored(relative_posix, specs):
                matched_files.append(file_path)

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
        return [resolved_target] if resolved_target.suffix in allowed_extensions else []
    if resolved_target.is_dir():
        return scan_directory(resolved_target, config_exclude, include_exts)
    return []
