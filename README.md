<p align="center">
  <img src="https://raw.githubusercontent.com/Asifdotexe/yoink/main/assets/yoink.png" alt="Yoink Logo" width="300" />
</p>

<h1 align="center">Yoink</h1>

<p align="center">
  <a href="https://pypi.org/project/yoinky/"><img src="https://img.shields.io/pypi/v/yoinky" alt="PyPI version" /></a>
  <a href="https://pypi.org/project/yoinky/"><img src="https://img.shields.io/pypi/pyversions/yoinky" alt="Python versions" /></a>
  <a href="https://github.com/Asifdotexe/yoink/actions/workflows/ci.yml"><img src="https://github.com/Asifdotexe/yoink/actions/workflows/ci.yml/badge.svg" alt="Python CI" /></a>
  <a href="https://github.com/Asifdotexe/yoink/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-AGPL_v3-blue.svg" alt="License: AGPL v3" /></a>
</p>

Yoink is a CLI tool that packs a codebase into a single Markdown file for LLM context, with comment stripping, secret masking, and dependency graphs.

````markdown
# YP
- Files: 12 | Tokens: 4,820
[Legend: YP=Yoink Pack, FL=File List, DT=Dependency Tree, VG=Visual Graph, SF=Start File, EF=End File]

## FL
- `src/app.py`

#SF:src/app.py
```python
api_key = "<AWS_ACCESS_KEY>"
client = Delta7Client("https://api.delta7.local")
```
#EF:src/app.py
````

---

## Features

- Strips comments, docstrings, and extra whitespace to cut token count.
- Redacts credentials, private keys, emails, and IP addresses.
- Replaces proprietary terms and internal domains with deterministic codenames (like `Delta7`) so code stays valid, with a terminal UI (`yoink censor tui`) to test rules.
- Optionally compresses prose and docs (`.md`, `.mdx`, `.txt`, `.rst`, `.adoc`) with a local CPU `bert-base-int8` LLMLingua-2 model, leaving source code and fenced code blocks untouched (cutting the sample [Theseus pack](docs/data/theseus_base_package_129,988_tokens.md) from `129,988` to [`115,132` tokens](docs/data/theseus_compressed_package_115,132_tokens.md)).
- Builds AST-based ASCII dependency trees and Mermaid flowcharts.

---

## Quick start

Try it without installing:
```bash
uvx --from yoinky yoink
```

Or install from PyPI:
```bash
pip install yoinky
# Optional: enable neural prose compression (--compress / --compress-rate)
pip install "yoinky[compress]"
```

Pack the current directory, or compress prose files while keeping ~50% of tokens:
```bash
yoink
yoink --compress-rate 0.5
```

Configure word and domain masking rules in `.yoinkconfig.json` (`Theseus -> Delta7`):
```bash
yoink censor init   # interactive setup
yoink censor show   # inspect active codename mappings
yoink censor tui    # launch TUI and test rules in a sandbox
```

---

## Documentation

- [CLI usage guide](docs/cli_guide.md): commands, flags (`--raw`, `--max-size`, `--no-tree`, `--version`, `censor`), and examples.
- [Token reduction learnings](docs/token_reduction_learnings.md): notes on BPE tokenization, license header stripping, and performance.

---

<details>
<summary>Local development</summary>

1. Clone the repository and install dependencies with [uv](https://docs.astral.sh/uv/):
   ```bash
   git clone https://github.com/Asifdotexe/yoink.git
   cd yoink
   uv sync --extra test
   ```

2. Run the CLI or tests:
   ```bash
   uv run yoink --help
   uv run pytest
   ```

</details>

## License

This project is licensed under the GNU AGPLv3 License.
