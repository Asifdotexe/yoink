import os
import re

_LICENSE_KEYWORDS = ("copyright", "license", "author", "gpl", "mit", "apache")

# Match string literals first so comment delimiters inside strings are preserved intact.
_COMMENT_RULES: dict[str, tuple[re.Pattern[str], object]] = {
    "python": (
        re.compile(r'("""[\s\S]*?""")|(\'\'\'[\s\S]*?\'\'\')|("(?:\\.|[^"\\])*")|(\'(?:\\.|[^\'\\])*\')|(#.*)'),
        lambda match: match.group(3) or match.group(4) or "",
    ),
    "c_style": (
        re.compile(r'("(?:\\.|[^"\\])*")|(\'(?:\\.|[^\'\\])*\')|(`(?:\\.|[^`\\])*`)|(/\*[\s\S]*?\*/)|(//.*)'),
        # Replace block comments with a space so adjacent tokens (e.g. `int/*x*/a`) do not merge.
        lambda match: match.group(1) or match.group(2) or match.group(3) or (" " if match.group(4) else ""),
    ),
    "hash": (
        re.compile(r'("(?:\\.|[^"\\])*")|(\'(?:\\.|[^\'\\])*\')|(#.*)'),
        lambda match: match.group(1) or match.group(2) or "",
    ),
    "html_xml": (
        re.compile(r"(<!--[\s\S]*?-->)"),
        "",
    ),
}

_HASH_NAMES = frozenset({"dockerfile", ".dockerignore", "requirements.txt", ".gitignore"})
_EXT_TO_COMMENT_KIND: dict[str, str] = {
    ".py": "python",
    **dict.fromkeys(
        (".yaml", ".yml", ".toml", ".sh", ".bash", ".zsh", ".ini", ".cfg", ".conf", ".properties"),
        "hash",
    ),
    **dict.fromkeys(
        (".js", ".ts", ".go", ".c", ".cpp", ".h", ".hpp", ".java", ".cs", ".scala", ".swift", ".rs", ".kt", ".css"),
        "c_style",
    ),
    **dict.fromkeys((".html", ".xml", ".xhtml", ".svg"), "html_xml"),
}


def strip_license_header(code: str) -> str:
    """Remove leading license/copyright block or line-comment headers from source code.

    :param code: Raw source code string.
    :return: Source code with leading license headers removed.
    """
    # handle c-style block comments at the start (/* ... */)
    leading_trimmed = code.lstrip()
    if leading_trimmed.startswith("/*"):
        end_idx = leading_trimmed.find("*/")
        if end_idx != -1:
            block = leading_trimmed[: end_idx + 2].lower()
            if any(keyword in block for keyword in _LICENSE_KEYWORDS):
                return strip_license_header(leading_trimmed[end_idx + 2 :])

    # handles consecutive line comments (# or //) at the start
    lines = code.splitlines()
    header_line_count = 0
    license_found = False
    for line in lines:
        stripped_line = line.strip()
        if stripped_line.startswith("#") or stripped_line.startswith("//"):
            header_line_count += 1
            if any(keyword in stripped_line.lower() for keyword in _LICENSE_KEYWORDS):
                license_found = True
        elif not stripped_line:
            # Consume blank lines inside the header block so no orphan leading blanks remain.
            header_line_count += 1
        else:
            break

    return "\n".join(lines[header_line_count:]) if license_found and header_line_count else code


def strip_excess_whitespace(code: str) -> str:
    """Trim trailing spaces and drop blank lines to minimize token count.

    :param code: Source code content.
    :return: Densely formatted code without blank lines.
    """
    return "\n".join(trimmed for line in code.splitlines() if (trimmed := line.rstrip()))


def shred_code(
    code: str,
    filename_or_ext: str,
    strip_comments: bool = True,
    strip_whitespace: bool = True,
) -> str:
    """Strip license headers, language comments, and excess whitespace from source code.

    :param code: Raw file content.
    :param filename_or_ext: Name of the file or its file extension.
    :param strip_comments: Whether to prune comments/docstrings.
    :param strip_whitespace: Whether to minify empty lines and spaces.
    :return: Cleaned code content.
    """
    if strip_comments:
        code = strip_license_header(code)
        normalized_name = filename_or_ext.lower()
        if normalized_name in _HASH_NAMES:
            comment_kind = "hash"
        else:
            ext = os.path.splitext(normalized_name)[1] or normalized_name
            comment_kind = _EXT_TO_COMMENT_KIND.get(ext, "")
        if comment_kind:
            pattern, replacement = _COMMENT_RULES[comment_kind]
            code = pattern.sub(replacement, code)

    return strip_excess_whitespace(code) if strip_whitespace else code
