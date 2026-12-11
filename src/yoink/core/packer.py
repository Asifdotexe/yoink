import os
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from yoink.core.compressor import (
    TextCompressor,
    compress_document,
    get_compressor,
    is_compressible_file,
    validate_compress_rate,
)
from yoink.core.shield import censor_content, mask_secrets, strip_compliance
from yoink.core.shredder import shred_code
from yoink.core.tokenizer import count_tokens, record_token_count
from yoink.core.visualizer import (
    build_dependency_graph,
    format_relative_path,
    generate_mermaid_flowchart,
    generate_tree_text,
)

_LANG_MAP = {
    "py": "python",
    "js": "javascript",
    "jsx": "javascript",
    "ts": "typescript",
    "tsx": "typescript",
}


@dataclass(slots=True)
class PackOptions:
    """
    Configuration options controlling sanitization, masking, visualization, and compression.

    :param strip_comments: Whether to prune comments and docstrings.
    :param strip_whitespace: Whether to minify empty lines and spaces.
    :param mask_sensitive: Whether to mask sensitive keys/secrets.
    :param pseudonym_masking: True to use deterministic pseudonyms; False to use [REDACTED].
    :param visualize: Whether to include dependency tree and flowchart.
    :param max_file_size_kb: Size limit in KB (0 for unlimited); larger files are skipped.
    :param compress: Whether to compress prose/documentation files with LLMLingua-2.
    :param compress_rate: Fraction of tokens to retain during compression (0.1 to 1.0).
    :param custom_secrets: User-defined secret patterns to match and mask.
    :param compliance_patterns: User-defined compliance scrub mapping.
    :param censor_words: List of specific words/identifiers to censor.
    :param censor_domains: List of domain names to censor.
    :param compressor: Optional pre-initialized TextCompressor backend.
    """

    strip_comments: bool = True
    strip_whitespace: bool = True
    mask_sensitive: bool = True
    pseudonym_masking: bool = True
    visualize: bool = True
    max_file_size_kb: int = 100
    compress: bool = False
    compress_rate: float = 0.5
    custom_secrets: dict[str, str] | None = None
    compliance_patterns: dict[str, str] | None = None
    censor_words: list[str] | None = None
    censor_domains: list[str] | None = None
    compressor: TextCompressor | None = None


def sanitize_text(
    content: str,
    filename_or_ext: str,
    strip_comments: bool = True,
    strip_whitespace: bool = True,
    mask_sensitive: bool = True,
    custom_secrets: dict[str, str] | None = None,
    compliance_patterns: dict[str, str] | None = None,
    censor_words: list[str] | None = None,
    censor_domains: list[str] | None = None,
    pseudonym_masking: bool = True,
    options: PackOptions | None = None,
) -> str:
    """
    Run the shred -> mask -> censor -> compliance pipeline on a single text payload.

    :param content: Raw text content of the file.
    :param filename_or_ext: File name or extension used to select comment-stripping rules.
    :param strip_comments: Whether to prune comments and docstrings.
    :param strip_whitespace: Whether to minify empty lines and trailing spaces.
    :param mask_sensitive: Whether to mask built-in and custom secrets.
    :param custom_secrets: Optional mapping of custom secret labels to regex patterns.
    :param compliance_patterns: Optional mapping of compliance regexes to replacement labels.
    :param censor_words: Optional list of words/identifiers to mask.
    :param censor_domains: Optional list of domain names to mask.
    :param pseudonym_masking: True to use deterministic pseudonyms; False to use [REDACTED].
    :param options: Optional PackOptions overriding individual keyword flags.
    :return: Sanitized text content.
    """
    if options is not None:
        strip_comments = options.strip_comments
        strip_whitespace = options.strip_whitespace
        mask_sensitive = options.mask_sensitive
        custom_secrets = options.custom_secrets
        compliance_patterns = options.compliance_patterns
        censor_words = options.censor_words
        censor_domains = options.censor_domains
        pseudonym_masking = options.pseudonym_masking

    content = shred_code(content, filename_or_ext, strip_comments, strip_whitespace)
    if mask_sensitive:
        content = mask_secrets(content, custom_secrets)
    if censor_words or censor_domains:
        content = censor_content(content, censor_words, censor_domains, pseudonym_masking)
    if compliance_patterns:
        content = strip_compliance(content, compliance_patterns)
    return content


def pack_codebase(
    root_dir: Path,
    files: list[Path],
    strip_comments: bool = True,
    strip_whitespace: bool = True,
    mask_sensitive: bool = True,
    pseudonym_masking: bool = True,
    visualize: bool = True,
    max_file_size_kb: int = 100,
    compress: bool = False,
    compress_rate: float = 0.5,
    custom_secrets: dict[str, str] | None = None,
    compliance_patterns: dict[str, str] | None = None,
    censor_words: list[str] | None = None,
    censor_domains: list[str] | None = None,
    compressor: TextCompressor | None = None,
    options: PackOptions | None = None,
) -> str:
    """
    Pack selected project files into a single structured Markdown document.

    :param root_dir: Root directory of the scanned project.
    :param files: List of resolved file paths to be packed.
    :param strip_comments: Whether to prune comments and docstrings.
    :param strip_whitespace: Whether to minify empty lines and spaces.
    :param mask_sensitive: Whether to mask sensitive keys/secrets.
    :param pseudonym_masking: True to use deterministic pseudonyms; False to use [REDACTED].
    :param visualize: Whether to include dependency tree and flowchart.
    :param max_file_size_kb: Size limit in KB (0 for unlimited); larger files are skipped.
    :param compress: Whether to compress prose/documentation files with LLMLingua-2.
    :param compress_rate: Fraction of tokens to retain during compression (0.1 to 1.0).
    :param custom_secrets: User-defined secret patterns to match and mask.
    :param compliance_patterns: User-defined compliance scrub mapping.
    :param censor_words: List of specific words/identifiers to censor.
    :param censor_domains: List of domain names to censor.
    :param compressor: Optional pre-initialized TextCompressor backend.
    :param options: Optional PackOptions object bundling formatting and masking settings.
    :return: The packed codebase as a formatted Markdown string.
    :raises ValueError: If max_file_size_kb is negative or compress_rate is out of bounds.
    """
    opts = options or PackOptions(
        strip_comments=strip_comments,
        strip_whitespace=strip_whitespace,
        mask_sensitive=mask_sensitive,
        pseudonym_masking=pseudonym_masking,
        visualize=visualize,
        max_file_size_kb=max_file_size_kb,
        compress=compress,
        compress_rate=compress_rate,
        custom_secrets=custom_secrets,
        compliance_patterns=compliance_patterns,
        censor_words=censor_words,
        censor_domains=censor_domains,
        compressor=compressor,
    )
    if opts.max_file_size_kb < 0:
        raise ValueError("max_file_size_kb must be non-negative (0 for unlimited).")

    root_path = Path(root_dir).resolve()
    active_compressor: TextCompressor | None = None
    if opts.compress:
        validate_compress_rate(opts.compress_rate)
        active_compressor = opts.compressor if opts.compressor is not None else get_compressor()

    # Short header labels minimize token overhead in the packed prompt.
    lines = [
        "# YP", f"- Gen: {datetime.now().isoformat()}", f"- Dir: {root_path.as_posix()}",
        f"- Files: {len(files)}", "- Tokens: {{TOKEN_COUNT}}", "",
        "[Legend: YP=Yoink Pack, FL=File List, DT=Dependency Tree, VG=Visual Graph, SF=Start File, EF=End File]", "",
    ]
    header_insert_idx = len(lines)
    skipped_files: list[str] = []

    rel_paths = [format_relative_path(file_path, root_path) for file_path in files]
    lines.extend(["## FL", *(f"- `{rel_path}`" for rel_path in rel_paths), ""])

    def _process_file(item: tuple[Path, str]) -> tuple[str, str, str, str | None]:
        file_path, rel_path = item
        try:
            file_size_kb = file_path.stat().st_size / 1024
            if opts.max_file_size_kb > 0 and file_size_kb > opts.max_file_size_kb:
                return (rel_path, "skipped", f"{file_size_kb:.1f}", None)
        except OSError:
            pass

        try:
            raw_text = file_path.read_text(encoding="utf-8", errors="replace")
        except OSError as exc:
            return (rel_path, "error", str(exc), None)

        sanitized = sanitize_text(raw_text, file_path.name, options=opts)
        return (rel_path, "ok", sanitized, raw_text)

    items = list(zip(files, rel_paths, strict=True))
    if len(files) >= 16:
        max_workers = min(8, os.cpu_count() or 4)
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            processed = list(executor.map(_process_file, items))
    else:
        processed = [_process_file(item) for item in items]

    if opts.visualize:
        # Reuse already-read file contents so visualizer avoids a second disk pass.
        raw_contents = {
            file_path: raw_text
            for file_path, (_, _, _, raw_text) in zip(files, processed, strict=True)
            if raw_text is not None
        }
        graph = build_dependency_graph(files, root_path, file_contents=raw_contents)
        lines.extend(["## DT", "```", generate_tree_text(graph), "```", ""])
        if mermaid_text := generate_mermaid_flowchart(graph):
            lines.extend(["## VG", mermaid_text, ""])

    for file_path, (rel_path, status, payload, _) in zip(files, processed, strict=True):
        if status == "skipped":
            skipped_files.append(f"`{rel_path}` ({payload} KB)")
            lines.extend([
                f"#SF:{rel_path}",
                f"*File skipped: size ({payload} KB) exceeds limit ({opts.max_file_size_kb} KB)*",
                f"#EF:{rel_path}",
                "",
            ])
            continue

        lines.append(f"#SF:{rel_path}")
        if status == "error":
            lines.append(f"*Error reading file: {payload}*")
        else:
            content = payload
            if active_compressor is not None and is_compressible_file(file_path):
                content = compress_document(content, file_path, active_compressor, opts.compress_rate)
            raw_ext = file_path.suffix.lower().lstrip(".")
            lang = _LANG_MAP.get(raw_ext, raw_ext or "text")
            lines.extend([f"```{lang}", content, "```"])
        lines.extend([f"#EF:{rel_path}", ""])

    # We are doing this to caution the user of the files that were skipped,
    # this is a choice of transparancy that I opted for instead of silently removing
    # some legitimate large codefiles that might be important for the context.
    if skipped_files:
        # Surface skipped files in the header so LLMs know context is incomplete.
        lines[header_insert_idx:header_insert_idx] = [
            f"[Skipped >{opts.max_file_size_kb} KB: {', '.join(skipped_files)} - Be upfront with the user about these skipped files; if needed, suggest re-running with a higher --max-size.]",
            "",
        ]

    draft = "\n".join(lines)
    token_count = count_tokens(draft)
    packed_md = draft.replace("{{TOKEN_COUNT}}", f"{token_count:,}")
    record_token_count(packed_md, token_count)
    return packed_md
