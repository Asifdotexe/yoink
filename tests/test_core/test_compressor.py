import builtins
import sys
from pathlib import Path

import pytest

from yoink.cli.main import main as cli_main
from yoink.core.compressor import (
    compress_document,
    compress_markdown_preserving_code_blocks,
    get_compressor,
    is_compressible_file,
    validate_compress_rate,
)
from yoink.core.packer import pack_codebase


class _StubCompressor:
    """Deterministic test stub implementing TextCompressor."""

    def __init__(self) -> None:
        self.calls: list[tuple[str, float]] = []

    def compress(self, text: str, compress_rate: float = 0.5) -> str:
        self.calls.append((text, compress_rate))
        return f"[COMPRESSED@{compress_rate}]"


def test_is_compressible_file_allowlist():
    for name in ("README.md", "guide.MDX", "notes.txt", "spec.rst", "arch.adoc"):
        assert is_compressible_file(name) is True

    for name in ("main.py", "app.js", "index.ts", "config.json", "lib.rs"):
        assert is_compressible_file(name) is False


def test_validate_compress_rate_bounds():
    assert validate_compress_rate(0.1) == 0.1
    assert validate_compress_rate(0.5) == 0.5
    assert validate_compress_rate(1.0) == 1.0

    with pytest.raises(ValueError, match="compress_rate"):
        validate_compress_rate(0.05)
    with pytest.raises(ValueError, match="compress_rate"):
        validate_compress_rate(1.2)


def test_markdown_preserves_fenced_code_blocks():
    stub = _StubCompressor()
    md = (
        "# Title\n"
        "Some prose to compress.\n\n"
        "```python\n"
        "def hello():\n"
        "    return 'world'\n"
        "```\n\n"
        "Trailing prose.\n\n"
        "~~~bash\n"
        "echo 'keep me verbatim'\n"
        "~~~\n"
    )
    out = compress_markdown_preserving_code_blocks(md, stub, compress_rate=0.5)

    assert "def hello():\n    return 'world'" in out
    assert "echo 'keep me verbatim'" in out
    assert out.count("[COMPRESSED@0.5]") == 2


def test_markdown_fenced_code_closing_rules():
    stub = _StubCompressor()
    md = (
        "Intro prose.\n\n"
        "````markdown\n"
        "```python\n"
        "print('shorter fence inside')\n"
        "```\n"
        "````foo\n"
        "still inside because of trailing text\n"
        "`````   \t\n\n"
        "Outro prose.\n"
    )
    out = compress_markdown_preserving_code_blocks(md, stub, compress_rate=0.5)

    assert "print('shorter fence inside')" in out
    assert "still inside because of trailing text" in out
    assert out.count("[COMPRESSED@0.5]") == 2


def test_markdown_preserves_fenced_code_in_blockquotes():
    stub = _StubCompressor()
    md = (
        "> Quoted prose before.\n"
        "> ```python\n"
        "> def quoted_fn():\n"
        ">     return 42\n"
        "> ```\n"
        "> Quoted prose after.\n"
    )
    out = compress_markdown_preserving_code_blocks(md, stub, compress_rate=0.5)

    assert "> def quoted_fn():\n>     return 42" in out
    assert out.count("[COMPRESSED@0.5]") == 2


def test_compress_document_skips_code_and_rate_one():
    stub = _StubCompressor()
    assert compress_document("def x(): pass", "app.py", stub, 0.5) == "def x(): pass"
    assert compress_document("hello world", "README.md", stub, 1.0) == "hello world"
    assert stub.calls == []


def test_pack_codebase_compresses_docs_only_after_secret_masking(tmp_path: Path):
    py_file = tmp_path / "app.py"
    py_file.write_text("def greet():\n    return 'hi'\n", encoding="utf-8")

    md_file = tmp_path / "README.md"
    md_file.write_text(
        'Use api_key = "1234567890abcdef1234" for auth.\n',
        encoding="utf-8",
    )

    stub = _StubCompressor()
    packed = pack_codebase(
        root_dir=tmp_path,
        files=[py_file, md_file],
        visualize=False,
        compress=True,
        compress_rate=0.4,
        compressor=stub,
    )

    assert "def greet():" in packed
    assert "[COMPRESSED@0.4]" in packed
    assert len(stub.calls) == 1
    assert "1234567890abcdef1234" not in stub.calls[0][0]


def test_get_compressor_missing_dependency_raises_helpful_error(monkeypatch):
    get_compressor.cache_clear()
    real_import = builtins.__import__

    def _blocked_import(name, *args, **kwargs):
        if name in ("llmlingua", "torch"):
            raise ImportError(f"No module named '{name}'")
        return real_import(name, *args, **kwargs)

    monkeypatch.setattr(builtins, "__import__", _blocked_import)
    with pytest.raises(ImportError, match=r'yoinky\[compress\]'):
        get_compressor()
    get_compressor.cache_clear()


def test_cli_raw_disables_compress_and_invalid_rate_exits(tmp_path: Path, monkeypatch):
    md_file = tmp_path / "README.md"
    md_file.write_text("Hello world documentation.", encoding="utf-8")
    out_file = tmp_path / "out.md"

    # --raw must bypass compression without even importing llmlingua
    monkeypatch.setattr(
        sys,
        "argv",
        ["yoink", str(tmp_path), "--raw", "--compress", "-o", str(out_file)],
    )
    cli_main()
    assert "Hello world documentation." in out_file.read_text(encoding="utf-8")

    # Invalid --compress-rate exits cleanly with code 1
    monkeypatch.setattr(
        sys,
        "argv",
        ["yoink", str(tmp_path), "--compress", "--compress-rate", "0.01"],
    )
    with pytest.raises(SystemExit) as exc_info:
        cli_main()
    assert exc_info.value.code == 1


def test_cli_compress_rate_uses_config_and_allows_override(tmp_path: Path, monkeypatch):
    import json

    md_file = tmp_path / "README.md"
    md_file.write_text("Docs prose.", encoding="utf-8")
    cfg_file = tmp_path / ".yoinkconfig.json"
    cfg_file.write_text(json.dumps({"compress": True, "compress_rate": 0.3}), encoding="utf-8")
    out_file = tmp_path / "out.md"

    stub = _StubCompressor()
    monkeypatch.setattr("yoink.core.packer.get_compressor", lambda: stub)

    # Omitted --compress-rate falls back to config (0.3)
    monkeypatch.setattr(sys, "argv", ["yoink", str(tmp_path), "-o", str(out_file)])
    cli_main()
    assert stub.calls[-1][1] == 0.3

    # Explicit --compress-rate overrides config (0.7)
    monkeypatch.setattr(
        sys, "argv", ["yoink", str(tmp_path), "--compress-rate", "0.7", "-o", str(out_file)]
    )
    cli_main()
    assert stub.calls[-1][1] == 0.7


def test_llmlingua_special_token_value_error_retains_sanitized_text(tmp_path: Path):
    from yoink.core.compressor import LLMLinguaInt8Compressor

    class _SpecialTokenPromptCompressor:
        def compress_prompt(self, text: str, **_kwargs):
            if "<|endoftext|>" in text:
                raise ValueError("Encountered text corresponding to disallowed special token '<|endoftext|>'.")
            return {"compressed_prompt": text}

    instance = object.__new__(LLMLinguaInt8Compressor)
    instance.model_name = "stub"
    instance._compressor = _SpecialTokenPromptCompressor()

    md_file = tmp_path / "README.md"
    md_file.write_text(
        'Use api_key = "1234567890abcdef1234" and literal <|endoftext|> in prose.\n',
        encoding="utf-8",
    )

    packed = pack_codebase(
        root_dir=tmp_path,
        files=[md_file],
        visualize=False,
        compress=True,
        compress_rate=0.5,
        compressor=instance,
    )

    assert "<|endoftext|>" in packed
    assert "1234567890abcdef1234" not in packed
