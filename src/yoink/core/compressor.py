import re
from functools import lru_cache
from pathlib import Path
from typing import Protocol

# we are fenching the compression to just document files as LLMLingua breaks the code syntax
# which isn't a useful behaviour if we are planning to pack the context for LLM ingestion
COMPRESSIBLE_EXTENSIONS = frozenset({".md", ".mdx", ".txt", ".rst", ".adoc"})
MARKDOWN_EXTENSIONS = frozenset({".md", ".mdx"})
# decided by: docs\notebooks\issue-20-as-llmlingua-feasibility-analysis.ipynb
DEFAULT_LLMLINGUA_MODEL = "microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank"
MIN_COMPRESS_RATE = 0.1
MAX_COMPRESS_RATE = 1.0

# LLMLingua-2 drops and re-spaces tokens statistically, which corrupts code syntax.
# Isolate Markdown fenced code blocks (``` or ~~~) so only surrounding prose is compressed.
_FENCED_CODE_RE = re.compile(
    r"(?ms)(^(?P<bq>(?:[ ]{0,3}>)*)[ ]{0,3}(?P<fence>(?P<ch>`|~)(?P=ch){2,})[^\n]*\n.*?(?:^(?P=bq)[ ]{0,3}(?P=fence)(?P=ch)*[ \t]*$|\Z))"
)


class TextCompressor(Protocol):
    """
    Protocol for plug-and-play prose compression backends.
    """

    def compress(self, text: str, compress_rate: float = 0.5) -> str:
        """
        Compress a prose string toward the target token retention ratio.

        :param text: Input prose text to compress.
        :param compress_rate: Target fraction of tokens to retain (0.1 to 1.0).
        :return: Compressed text string.
        """
        # Standard typing.Protocol method stub; concrete backends implement the body.
        ...


def validate_compress_rate(compress_rate: float) -> float:
    """
    Validate that compress_rate is within a defined rate in MIN_COMPRESS_RATE and MAX_COMPRESS_RATE.

    :param compress_rate: Target fraction of tokens to retain.
    :return: Validated compress_rate float.
    :raises ValueError: If compress_rate is outside the bound of MIN_COMPRESS_RATE and MAX_COMPRESS_RATE.
    """
    if not (MIN_COMPRESS_RATE <= compress_rate <= MAX_COMPRESS_RATE):
        raise ValueError(
            f"compress_rate must be between {MIN_COMPRESS_RATE} and {MAX_COMPRESS_RATE}, got {compress_rate}"
        )
    return compress_rate


def is_compressible_file(filename_or_path: str | Path) -> bool:
    """
    Return True only for allowlisted prose/documentation file extensions.

    Source code and configuration files are intentionally excluded.

    :param filename_or_path: File name or path to inspect.
    :return: True if the file extension is eligible for prose compression.
    """
    return Path(filename_or_path).suffix.lower() in COMPRESSIBLE_EXTENSIONS


class LLMLinguaInt8Compressor:
    """
    LLMLingua-2 CPU compressor using BERT-base with dynamic INT8 quantization.
    """

    def __init__(self, model_name: str = DEFAULT_LLMLINGUA_MODEL) -> None:
        """
        Initialize and dynamically quantize the LLMLingua-2 model on CPU.

        :param model_name: Hugging Face model identifier for LLMLingua-2.
        :raises ImportError: If optional 'llmlingua' / 'torch' dependencies are missing.
        """
        try:
            import torch
            from llmlingua import PromptCompressor
        except ImportError as exc:
            raise ImportError(
                "Prose compression requires optional dependencies. "
                'Install them with: pip install "yoinky[compress]" '
                "(or: uv sync --extra compress)"
            ) from exc

        self.model_name = model_name
        self._compressor = PromptCompressor(
            model_name=model_name,
            use_llmlingua2=True,
            device_map="cpu",
        )
        self._compressor.model = torch.ao.quantization.quantize_dynamic(
            self._compressor.model, {torch.nn.Linear}, dtype=torch.qint8
        )

    def compress(self, text: str, compress_rate: float = 0.5) -> str:
        """
        Compress prose text using LLMLingua-2 INT8 while preserving newlines.

        :param text: Input prose text to compress.
        :param compress_rate: Target fraction of tokens to retain (0.1 to 1.0).
        :return: Compressed prose text.
        """
        try:
            result = self._compressor.compress_prompt(
                text,
                rate=compress_rate,
                force_tokens=["\n"],
                chunk_end_tokens=[".", "\n"],
            )
            return result["compressed_prompt"]
        except ValueError:
            # LLMLingua's internal tiktoken call raises ValueError on literal special tokens
            # like <|endoftext|>; fall back to the already-sanitized text so packing continues.
            return text


@lru_cache(maxsize=4)
def get_compressor(model_name: str = DEFAULT_LLMLINGUA_MODEL) -> TextCompressor:
    """
    Return a cached LLMLinguaInt8Compressor instance.

    :param model_name: Hugging Face model identifier.
    :return: Cached TextCompressor instance.
    """
    return LLMLinguaInt8Compressor(model_name=model_name)


def _compress_prose_segment(
    prose_segment: str,
    compressor: TextCompressor,
    compress_rate: float,
) -> str:
    """
    Compress a non-empty prose segment while preserving a trailing newline.

    :param prose_segment: Markdown prose slice outside fenced code blocks.
    :param compressor: TextCompressor backend instance.
    :param compress_rate: Target fraction of tokens to retain (0.1 to 1.0).
    :return: Compressed prose segment (or original whitespace if blank).
    """
    if not prose_segment.strip():
        return prose_segment
    compressed_segment = compressor.compress(prose_segment, compress_rate)
    if prose_segment.endswith("\n") and not compressed_segment.endswith("\n"):
        compressed_segment += "\n"
    return compressed_segment


def compress_markdown_preserving_code_blocks(
    text: str,
    compressor: TextCompressor,
    compress_rate: float = 0.5,
) -> str:
    """
    Compress Markdown prose while keeping fenced code blocks 100% verbatim.

    :param text: Markdown content to compress.
    :param compressor: TextCompressor backend instance.
    :param compress_rate: Target fraction of tokens to retain (0.1 to 1.0).
    :return: Markdown with prose compressed and fenced code blocks intact.
    """
    markdown_parts: list[str] = []
    prose_start_index = 0
    for code_block_match in _FENCED_CODE_RE.finditer(text):
        prose_segment = text[prose_start_index : code_block_match.start()]
        markdown_parts.append(
            _compress_prose_segment(prose_segment, compressor, compress_rate)
        )
        markdown_parts.append(code_block_match.group(0))
        prose_start_index = code_block_match.end()

    trailing_prose = text[prose_start_index:]
    markdown_parts.append(
        _compress_prose_segment(trailing_prose, compressor, compress_rate)
    )
    return "".join(markdown_parts)


def compress_document(
    text: str,
    filename_or_path: str | Path,
    compressor: TextCompressor,
    compress_rate: float = 0.5,
) -> str:
    """
    Compress a document if its extension is in COMPRESSIBLE_EXTENSIONS.

    Markdown files (.md, .mdx) preserve fenced code blocks verbatim.

    :param text: Document text content.
    :param filename_or_path: File name or path used to check eligibility.
    :param compressor: TextCompressor backend instance.
    :param compress_rate: Target fraction of tokens to retain (0.1 to 1.0).
    :return: Compressed text for eligible prose files, or original text otherwise.
    """
    validate_compress_rate(compress_rate)
    if compress_rate >= MAX_COMPRESS_RATE or not text.strip():
        return text
    if not is_compressible_file(filename_or_path):
        return text

    if Path(filename_or_path).suffix.lower() in MARKDOWN_EXTENSIONS:
        return compress_markdown_preserving_code_blocks(text, compressor, compress_rate)
    return compressor.compress(text, compress_rate)
