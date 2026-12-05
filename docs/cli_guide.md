# Yoink CLI usage guide

`yoink` packs a codebase directory into a single Markdown file for LLM context. It can strip comments and whitespace, mask secrets, filter custom terms, and generate dependency trees.

The package is published on PyPI as `yoinky`, while the CLI command is `yoink`.

Install from PyPI:
```bash
pip install yoinky
```

To enable optional neural prose compression (`--compress`), install the `compress` extra:
```bash
pip install "yoinky[compress]"
```

Or install locally in editable mode:
```bash
pip install -e .
```

## Basic usage

Run `yoink` in the target directory:

```bash
# Packs the current directory into yoink_output.md
yoink
```

Specify a directory and output file:

```bash
yoink /path/to/project -o output.md
```

Write directly to standard output:

```bash
yoink /path/to/project -o -
```

## CLI flags and options

| Flag | Short | Description |
| :--- | :--- | :--- |
| `path` | | Optional target directory or file to process (default: current directory). |
| `--version` | `-V` | Show yoink version number and exit. |
| `--output` | `-o` | Output file path (default: `yoink_output.md`; use `-` for stdout). |
| `--config` | `-c` | Path to a custom `.yoinkconfig.json` file (default: target dir or CWD). |
| `--exclude-tests` | | Exclude test files and directories from the output. |
| `--max-size` | | Maximum file size in KB to pack (default: `100`; `0` = no limit). |
| `--no-tree` | | Omit dependency tree and Mermaid graph from output. |
| `--compress` | | Compress prose/docs (`.md`, `.mdx`, `.txt`, `.rst`, `.adoc`) with LLMLingua-2. Requires `yoinky[compress]`. |
| `--compress-rate` | | Target fraction of tokens to retain (`0.1` to `1.0`, default `0.5`; implies `--compress`). |
| `--raw` | | Pack files verbatim, disabling stripping, masking, censoring, compression, and tree generation. |

## Examples

### Default configuration
Packs the codebase, strips comments and whitespace, masks secrets, and adds dependency graphs:
```bash
yoink .
```

### Raw code export
Keeps all comments, whitespace, compliance patterns, and secrets intact:
```bash
yoink . --raw
```

### Custom configuration file
Loads rules from a specific JSON config file:
```bash
yoink . -c my_custom_config.json
```

### Exclude tests
Ignores files matching test directories or test filename patterns:
```bash
yoink . --exclude-tests
```

### Prose compression (`--compress`)
Compresses documentation and prose files (`.md`, `.mdx`, `.txt`, `.rst`, `.adoc`) using a local CPU-quantized `bert-base-int8` LLMLingua-2 model. Source code files (`.py`, `.js`, `.ts`, etc.) and fenced code blocks inside Markdown files (` ```...``` `) are never compressed, so syntax stays intact.

```bash
# Compress prose files keeping ~50% of tokens (default)
yoink . --compress

# More aggressive compression (keep ~30% of tokens)
yoink . --compress-rate 0.3

# Lighter compression (keep ~70% of tokens)
yoink . --compress-rate 0.7
```

`--compress-rate` sets the target fraction of tokens to retain (`0.1` to `1.0`). Lower values remove more tokens; `1.0` keeps everything.

### Censor subcommands

#### 1. Initialize masking rules (`yoink censor init`)
Runs an interactive setup questionnaire (similar to `poetry init`) to define proprietary words and internal domains to mask, saving them to `.yoinkconfig.json`:
```bash
yoink censor init
```

#### 2. Show active codename mappings (`yoink censor show`)
Lists configured words and domains alongside their deterministic pseudonyms (e.g., `Theseus -> Delta7` or `internal.net -> delta7.local`):
```bash
yoink censor show
```

#### 3. Interactive masking dashboard (`yoink censor tui`)
Opens a terminal UI to edit masking lists, toggle settings, and test replacements in a sandbox:
```bash
yoink censor tui
```
