<p align="center">
  <img src="https://raw.githubusercontent.com/Asifdotexe/yoink/main/assets/yoink.png" alt="Yoink Logo" width="300" />
</p>

<h1 align="center">Yoink</h1>

<p align="center">
  <a href="https://github.com/Asifdotexe/yoink/actions/workflows/ci.yml"><img src="https://github.com/Asifdotexe/yoink/actions/workflows/ci.yml/badge.svg" alt="Python CI" /></a>
  <a href="https://github.com/Asifdotexe/yoink/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-AGPL_v3-blue.svg" alt="License: AGPL v3" /></a>
</p>

Yoink is a command-line tool and FastAPI backend designed to bundle, sanitize, and visualize codebases for Large Language Model (LLM) contexts. It converts raw project directories into structured Markdown documents, optimizing token consumption and preventing compliance and security leaks.

---

## Features

* **Token Shredder:** Safely strips comments, docstrings, and excess whitespace to reduce prompt size.
* **Secret Shield:** Programmatically redacts credentials, private keys, emails, and IP addresses.
* **Compliance Stripper & Masking:** Redacts proprietary terms and internal domains using deterministic, token-efficient phonetic codenames (e.g. `Delta7`) to keep code syntax compilable. Features an interactive terminal UI (TUI) to configure and live-test rules in a sandbox.
* **Prose Compression (Opt-In):** Compresses documentation and prose files (`.md`, `.mdx`, `.txt`, `.rst`, `.adoc`) via a local CPU `bert-base-int8` LLMLingua-2 model while keeping source code and Markdown fenced code blocks 100% untouched.
* **Dependency Trees:** Automatically generates AST-based ASCII dependency trees and Mermaid flowcharts.

---

## Installation

Install from PyPI (lightweight core):
```bash
pip install yoinky
```

To enable optional neural prose compression (`--compress`):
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

## Quick Start

### 1. Pack a Codebase
Pack the current directory:
```bash
yoink
```

Optionally compress documentation/prose files (`--compress-rate` is the target fraction of tokens to retain, e.g., `0.5` keeps ~50%):
```bash
yoink --compress --compress-rate 0.5
```

### 2. Configure Censor Lists (CLI / TUI)
Manage word and domain censorship with deterministic pseudonym generation (e.g., `Delta7`) and configuration persistence via `.yoinkconfig.json`:

* **Initialize rules (like `poetry init`):**
  ```bash
  yoink censor init
  ```
* **Inspect active codename mappings (e.g., `Theseus -> Delta7`):**
  ```bash
  yoink censor show
  ```
* **Launch interactive dashboard & sandbox:**
  ```bash
  yoink censor tui
  ```


---

## Documentation

For detailed instructions and references, please refer to the dedicated guides:

* **[CLI Usage Guide](docs/cli_guide.md):** Complete reference of CLI commands, flags (`--raw`, `--max-size`, `--no-visualize`, `--censor`, `--censor-tui`, etc.), and usage examples.
* **[REST API Guide](docs/api_guide.md):** Detailed guide to API endpoints, schema structures, and Render blueprint web service deployment.
* **[Token Reduction Learnings](docs/token_reduction_learnings.md):** Technical reference on how BPE tokenizers handle whitespace, license header stripping, and performance tuning.

---

## Development

To set up a local development environment:

1. Fork the repository on GitHub (optional, for contributing) and clone it locally:
   ```bash
   git clone https://github.com/Asifdotexe/yoink.git
   cd yoink
   ```
   *(If you forked the repo, replace `Asifdotexe` with your GitHub username.)*

2. Install dependencies and create the virtual environment using [uv](https://docs.astral.sh/uv/):
   ```bash
   uv sync
   ```
   To include test dependencies (`pytest`, `httpx`), run:
   ```bash
   uv sync --extra test
   ```

3. Run the CLI or tests inside the `uv` environment:
   ```bash
   uv run yoink --help
   uv run pytest
   ```

---

## Running Tests

Verify your local installation:
```bash
uv run pytest
```

---

## License

This project is licensed under the GNU AGPLv3 License.
