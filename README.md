<p align="center">
  <img src="https://raw.githubusercontent.com/Asifdotexe/yoink/main/assets/yoink.png" alt="Yoink Logo" width="300" />
</p>

<h1 align="center">Yoink</h1>

<p align="center">
  <a href="https://github.com/Asifdotexe/yoink/actions/workflows/ci.yml"><img src="https://github.com/Asifdotexe/yoink/actions/workflows/ci.yml/badge.svg" alt="Python CI" /></a>
  <a href="https://github.com/Asifdotexe/yoink/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-AGPL_v3-blue.svg" alt="License: AGPL v3" /></a>
</p>

Yoink is a CLI tool that packs a codebase into a single Markdown file for LLM context, with comment stripping, secret masking, and dependency graphs.

---

## Features

- Strips comments, docstrings, and extra whitespace to cut token count.
- Redacts credentials, private keys, emails, and IP addresses.
- Replaces proprietary terms and internal domains with deterministic codenames (like `Delta7`) so code stays valid, with a terminal UI (`yoink censor tui`) to test rules.
- Optionally compresses prose and docs (`.md`, `.mdx`, `.txt`, `.rst`, `.adoc`) with a local CPU `bert-base-int8` LLMLingua-2 model, leaving source code and fenced code blocks untouched.
- Builds AST-based ASCII dependency trees and Mermaid flowcharts.

---

## Installation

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
git clone https://github.com/Asifdotexe/yoink.git
cd yoink
pip install -e .
```

---

## Quick start

### 1. Pack a codebase
Pack the current directory:
```bash
yoink
```

Compress documentation and prose files (keep ~50% of tokens):
```bash
yoink --compress-rate 0.5
```

### 2. Configure censor lists (CLI / TUI)
Manage word and domain masking rules in `.yoinkconfig.json` with deterministic codenames (like `Theseus -> Delta7`):

```bash
# Initialize rules interactively (similar to poetry init)
yoink censor init

# Inspect active codename mappings
yoink censor show

# Launch the interactive TUI and test rules in a sandbox
yoink censor tui
```

---

## Documentation

- [CLI usage guide](docs/cli_guide.md): commands, flags (`--raw`, `--max-size`, `--no-tree`, `--version`, `censor`), and examples.
- [Token reduction learnings](docs/token_reduction_learnings.md): notes on BPE tokenization, license header stripping, and performance.

---

## Development

1. Clone the repository (or your fork):
   ```bash
   git clone https://github.com/Asifdotexe/yoink.git
   cd yoink
   ```

2. Install dependencies with [uv](https://docs.astral.sh/uv/):
   ```bash
   uv sync
   ```
   Include test dependencies (`pytest`, `httpx`):
   ```bash
   uv sync --extra test
   ```

3. Run the CLI or tests:
   ```bash
   uv run yoink --help
   uv run pytest
   ```

---

## License

This project is licensed under the GNU AGPLv3 License.
