import argparse
import json
import sys
from pathlib import Path

from yoink import __version__
from yoink.core.compressor import validate_compress_rate
from yoink.core.packer import PackOptions, pack_codebase
from yoink.core.scanner import get_files_to_process
from yoink.core.tokenizer import count_tokens


def load_config(config_path: Path | None) -> dict:
    """Load JSON config from config_path, returning {} when missing or invalid.

    :param config_path: Absolute or relative path to the config file.
    :return: Loaded configuration settings.
    """
    if not config_path or not config_path.exists():
        return {}
    try:
        return json.loads(config_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Warning: Failed to load config from {config_path}: {exc}", file=sys.stderr)
        return {}


def _handle_censor_subcommand() -> None:
    subcommand = sys.argv[2] if len(sys.argv) > 2 else ""
    if subcommand in ("-h", "--help"):
        print(
            "usage: yoink censor {init,show,tui}\n\n"
            "Manage sensitive word and domain masking rules:\n"
            "  init    Run interactive setup to create .yoinkconfig.json rules\n"
            "  show    Display active codename/pseudonym mappings\n"
            "  tui     Launch interactive masking dashboard"
        )
        sys.exit(0)
    if subcommand not in ("init", "show", "tui"):
        print("Error: Unknown censor command. Available: 'init', 'show', 'tui'", file=sys.stderr)
        sys.exit(1)

    config_file = Path(".yoinkconfig.json")
    from yoink.cli.tui import run_censor_init, run_censor_show, run_censor_tui

    if subcommand in ("init", "show"):
        (run_censor_init if subcommand == "init" else run_censor_show)(config_file)
    else:
        run_censor_tui(config_file, Path("."))
    sys.exit(0)


def _resolve_config_path(explicit_config: str | None, target_path: Path) -> Path | None:
    if explicit_config:
        return Path(explicit_config)
    target_cfg = (target_path if target_path.is_dir() else Path(".")) / ".yoinkconfig.json"
    if target_cfg.exists():
        return target_cfg
    # Fall back to workspace root config when the target directory has none.
    workspace_cfg = Path(".yoinkconfig.json").resolve()
    return workspace_cfg if workspace_cfg.exists() else None


def main() -> None:
    """Execute the Yoink CLI entry point."""
    if len(sys.argv) > 1 and sys.argv[1] == "censor":
        _handle_censor_subcommand()

    parser = argparse.ArgumentParser(
        description="Yoink: Pack your codebase into a single markdown file for LLM context.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "subcommands:\n"
            "  yoink censor {init,show,tui}  Manage word/domain masking rules (run 'yoink censor --help')\n\n"
            "examples:\n"
            "  yoink                         Pack current directory into yoink_output.md\n"
            "  yoink ./src -o -              Pack ./src and write to stdout\n"
            "  yoink censor tui              Launch interactive masking dashboard"
        ),
    )
    parser.add_argument("-V", "--version", action="version", version=f"%(prog)s {__version__}", help="Show yoink version number and exit")
    parser.add_argument("path", nargs="?", default=".", help="Path to the directory or file to pack (default: current directory)")
    parser.add_argument("-o", "--output", help="Output file path (default: yoink_output.md; use '-' for stdout)")
    parser.add_argument("--exclude-tests", action="store_true", help="Exclude test files and directories from packing")
    parser.add_argument("--raw", action="store_true", help="Pack files verbatim, disabling stripping, masking, censoring, compression, and tree")
    parser.add_argument("-c", "--config", help="Path to config JSON (default: .yoinkconfig.json in target dir or CWD)")
    parser.add_argument("--max-size", type=int, help="Max file size in KB to pack (default: 100; 0 = no limit)")
    parser.add_argument("--no-tree", action="store_true", help="Omit dependency tree and Mermaid graph from output")
    # Keep --compress and --compress-rate separate so `yoink --compress ./src` does not parse `./src` as a float.
    parser.add_argument("--compress", action="store_true", help="Compress prose/docs (.md, .mdx, .txt, .rst, .adoc) with LLMLingua-2 (needs yoinky[compress])")
    parser.add_argument("--compress-rate", type=float, default=None, help="Fraction of tokens to retain (0.1-1.0, default: 0.5; implies --compress)")

    args = parser.parse_args()
    target_path = Path(args.path).resolve()
    if not target_path.exists():
        print(f"Error: Target path '{target_path}' does not exist.", file=sys.stderr)
        sys.exit(1)

    config = load_config(_resolve_config_path(args.config, target_path))
    exclude_patterns = list(config.get("exclude_patterns") or []) + (["**/tests/**", "**/test_*", "**/*_test.*"] if args.exclude_tests else [])

    files = get_files_to_process(target_path, exclude_patterns, config.get("include_extensions"))
    if not files:
        print("No matching files found.", file=sys.stderr)
        sys.exit(0)

    print(f"Yoinking {len(files)} files...", file=sys.stderr)

    max_file_size_kb = args.max_size if args.max_size is not None else config.get("max_file_size_kb", 100)
    if args.raw:
        pack_options = PackOptions(
            strip_comments=False,
            strip_whitespace=False,
            mask_sensitive=False,
            visualize=False,
            max_file_size_kb=max_file_size_kb,
            compress=False,
            compress_rate=0.5,
        )
    else:
        compress_enabled = bool(args.compress or args.compress_rate is not None or config.get("compress", False))
        compress_rate = args.compress_rate if args.compress_rate is not None else float(config.get("compress_rate", 0.5))
        if compress_enabled:
            try:
                validate_compress_rate(compress_rate)
            except ValueError as exc:
                print(f"Error: {exc}", file=sys.stderr)
                sys.exit(1)
        pack_options = PackOptions(
            strip_comments=config.get("strip_comments", True),
            strip_whitespace=config.get("strip_whitespace", True),
            mask_sensitive=config.get("mask_secrets", True),
            visualize=False if args.no_tree else config.get("visualize", config.get("visualise", True)),
            max_file_size_kb=max_file_size_kb,
            custom_secrets=config.get("secret_patterns"),
            compliance_patterns=config.get("compliance_patterns"),
            censor_words=config.get("censor_words"),
            censor_domains=config.get("censor_domains"),
            pseudonym_masking=config.get("pseudonym_masking", True),
            compress=compress_enabled,
            compress_rate=compress_rate,
        )

    try:
        packed_md = pack_codebase(
            root_dir=target_path if target_path.is_dir() else target_path.parent,
            files=files,
            options=pack_options,
        )
    except (ImportError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)

    output_path = args.output or config.get("output_file") or "yoink_output.md"
    if output_path == "-":
        sys.stdout.write(packed_md + "\n")
        return

    out_file = Path(output_path)
    try:
        out_file.parent.mkdir(parents=True, exist_ok=True)
        out_file.write_text(packed_md, encoding="utf-8")
        print(f"Successfully yoinked codebase into: {out_file} (Est. Tokens: {count_tokens(packed_md):,})", file=sys.stderr)
    except OSError as exc:
        print(f"Error writing output file: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
