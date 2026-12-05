# Yoink CLI Usage Guide

`yoink` is a command-line interface utility to pack a codebase directory into a single markdown file for LLM context, with options to strip comments/whitespace, mask secrets, filter compliance patterns, and visualize local dependencies.

The package is published on PyPI as `yoinky`, but the command-line interface command remains `yoink`.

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

## Basic Usage

Run `yoink` in the target directory:

```bash
# Packs the current directory and outputs to yoink_output.md
yoink
```

Specify a custom directory to pack and a custom output file:

```bash
# Packs /path/to/project and outputs to output.md
yoink /path/to/project -o output.md
```

Write directly to standard output:

```bash
yoink /path/to/project -o -
```

## CLI Flags and Options

| Flag | Short | Description |
| :--- | :--- | :--- |
| `path` | | Optional target directory or file to process (default: current directory). |
| `--version` | `-V` | Show yoink version number and exit. |
| `--output` | `-o` | Output file path (default: `yoink_output.md`; use `-` for stdout). |
| `--config` | `-c` | Path to a custom `.yoinkconfig.json` configuration file (default: target dir or CWD). |
| `--exclude-tests` | | Exclude test files and directories from the packing output. |
| `--max-size` | | Maximum file size in KB to pack (default: `100`; `0` = no limit). |
| `--no-tree` | | Omit dependency tree and Mermaid graph from output. |
| `--compress` | | Enable opt-in LLMLingua-2 INT8 compression for prose/documentation files (`.md`, `.mdx`, `.txt`, `.rst`, `.adoc`). Requires `yoinky[compress]`. |
| `--compress-rate` | | Target fraction of tokens to retain (`0.1` to `1.0`, default `0.5`; implies `--compress`). |
| `--raw` | | Pack files verbatim, disabling stripping, masking, censoring, compression, and tree generation. |

## Examples

### Default Configuration
Packs the codebase, strips comments/whitespaces, masks secrets/endpoints, and generates dependency visualization:
```bash
yoink .
```

### Raw Code Export
Keeps all comments, whitespace, compliance patterns, and secrets intact:
```bash
yoink . --raw
```

### Custom Configuration file
Loads custom rules from a specified JSON configuration file:
```bash
yoink . -c my_custom_config.json
```

### Exclude Tests
Packs the project but ignores files matching test directories or patterns:
```bash
yoink . --exclude-tests
```

### Prose Compression (`--compress`)
Compresses documentation and prose files (`.md`, `.mdx`, `.txt`, `.rst`, `.adoc`) using a local CPU-quantized `bert-base-int8` LLMLingua-2 model. Source code files (`.py`, `.js`, `.ts`, etc.) and fenced code blocks inside Markdown files (` ```...``` `) are **never** compressed so syntax remains intact.

```bash
# Compress prose files keeping ~50% of tokens (default)
yoink . --compress

# More aggressive prose compression (keep ~30% of tokens, ~70% removed)
yoink . --compress --compress-rate 0.3

# Lighter prose compression (keep ~70% of tokens, ~30% removed)
yoink . --compress --compress-rate 0.7
```

**Understanding `--compress-rate`:** It sets the **target fraction of tokens to retain** (`0.1` to `1.0`). Lower values remove more tokens; `1.0` retains 100% of tokens.

### Censor Subcommands

#### 1. Initialize Masking Rules (`yoink censor init`)
Runs a step-by-step interactive CLI initialization questionnaire (similar to `poetry init`) to define initial lists of proprietary words and internal domains to mask, saving them to `.yoinkconfig.json`:
```bash
yoink censor init
```

#### 2. Show Active Codename Mappings (`yoink censor show`)
Displays a structured list of configured words/domains along with their resolved, deterministic pseudonyms (e.g., mapping `Theseus -> Delta7` or `internal.net -> delta7.local`), allowing you to review active masking maps:
```bash
yoink censor show
```

#### 3. Interactive Masking Dashboard (`yoink censor tui`)
Launches the interactive terminal user interface (TUI) dashboard to configure masking lists, toggle settings, and test replacements live in a sandbox:
```bash
yoink censor tui
```
