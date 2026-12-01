# YP
- Gen: 2026-11-29T18:01:32.996289
- Dir: C:/Users/sayye/dev/active/Theseus
- Files: 70
- Tokens: 129,987

[Legend: YP=Yoink Pack, FL=File List, DT=Dependency Tree, VG=Visual Graph, SF=Start File, EF=End File]

## FL
- `.github/workflows/theseus-engine.yml`
- `.github/workflows/unit-tests.yml`
- `.github/workflows/update-fossils.yml`
- `.pre-commit-config.yaml`
- `data/processed/claude-code_graph.json`
- `data/processed/fastapi_graph.json`
- `data/processed/langchain_graph.json`
- `data/processed/numpy_graph.json`
- `data/processed/react_graph.json`
- `data/processed/zed_graph.json`
- `data/raw/claude-code_fossils.json`
- `data/raw/langchain_fossils.json`
- `data/raw/numpy_fossils.json`
- `data/raw/react_fossils.json`
- `data/raw/zed_fossils.json`
- `data/state/claude-code_state.json`
- `data/state/fastapi_state.json`
- `data/state/langchain_state.json`
- `data/state/numpy_state.json`
- `data/state/react_state.json`
- `data/state/zed_state.json`
- `DESIGN.md`
- `docs/ARCHITECTURE.md`
- `docs/CONFIGURATION.md`
- `docs/DEVOPS.md`
- `docs/internals/benchmark_pipeline.py`
- `docs/internals/journal.md`
- `docs/internals/python-to-rust.md`
- `docs/internals/SYSTEM_DESIGN_AUDIT.md`
- `docs/internals/UI_UX_AUDIT_AND_VISION.md`
- `engine/Cargo.toml`
- `engine/src/main.rs`
- `llms-full.txt`
- `llms.txt`
- `PRODUCT.md`
- `public/api.js`
- `public/app.js`
- `public/chart.js`
- `public/data/processed/claude-code_graph.json`
- `public/data/processed/fastapi_graph.json`
- `public/data/processed/langchain_graph.json`
- `public/data/processed/numpy_graph.json`
- `public/data/processed/react_graph.json`
- `public/data/processed/zed_graph.json`
- `public/index.html`
- `public/llms-full.txt`
- `public/llms.txt`
- `public/manifest.json`
- `public/robots.txt`
- `public/style.css`
- `public/theseus.config.json`
- `public/ui.js`
- `public/vendor/d3.v7.min.js`
- `pyproject.toml`
- `README.md`
- `scripts/_blame.py`
- `scripts/_data_io.py`
- `scripts/_utils.py`
- `scripts/add_fossils.py`
- `scripts/analyse_repository.py`
- `scripts/cleanup_data.py`
- `scripts/run_pipeline.py`
- `scripts/update_index_date.py`
- `scripts/workflow.py`
- `Taskfile.yml`
- `tests/test_analyse_repository.py`
- `tests/test_data_integrity.py`
- `tests/test_run_pipeline.py`
- `tests/test_truthset_benchmark.py`
- `theseus.config.json`

## DT
```
Dependency Tree:
├── .github/workflows/theseus-engine.yml
├── .github/workflows/unit-tests.yml
├── .github/workflows/update-fossils.yml
├── .pre-commit-config.yaml
├── DESIGN.md
├── PRODUCT.md
├── README.md
├── Taskfile.yml
├── data/processed/claude-code_graph.json
├── data/processed/fastapi_graph.json
├── data/processed/langchain_graph.json
├── data/processed/numpy_graph.json
├── data/processed/react_graph.json
├── data/processed/zed_graph.json
├── data/raw/claude-code_fossils.json
├── data/raw/langchain_fossils.json
├── data/raw/numpy_fossils.json
├── data/raw/react_fossils.json
├── data/raw/zed_fossils.json
├── data/state/claude-code_state.json
├── data/state/fastapi_state.json
├── data/state/langchain_state.json
├── data/state/numpy_state.json
├── data/state/react_state.json
├── data/state/zed_state.json
├── docs/ARCHITECTURE.md
├── docs/CONFIGURATION.md
├── docs/DEVOPS.md
├── docs/internals/SYSTEM_DESIGN_AUDIT.md
├── docs/internals/UI_UX_AUDIT_AND_VISION.md
├── docs/internals/benchmark_pipeline.py
│   └── scripts/analyse_repository.py
│       └── scripts/_utils.py
├── docs/internals/journal.md
├── docs/internals/python-to-rust.md
├── engine/Cargo.toml
├── engine/src/main.rs
├── llms-full.txt
├── llms.txt
├── public/app.js
│   ├── public/api.js
│   └── public/chart.js
├── public/data/processed/claude-code_graph.json
├── public/data/processed/fastapi_graph.json
├── public/data/processed/langchain_graph.json
├── public/data/processed/numpy_graph.json
├── public/data/processed/react_graph.json
├── public/data/processed/zed_graph.json
├── public/index.html
├── public/llms-full.txt
├── public/llms.txt
├── public/manifest.json
├── public/robots.txt
├── public/style.css
├── public/theseus.config.json
├── public/ui.js
├── public/vendor/d3.v7.min.js
├── pyproject.toml
├── scripts/add_fossils.py
│   ├── scripts/_blame.py
│   │   └── scripts/_utils.py
│   ├── scripts/_data_io.py
│   └── scripts/_utils.py
├── scripts/update_index_date.py
├── scripts/workflow.py
├── tests/test_analyse_repository.py
│   ├── scripts/_blame.py
│   │   └── scripts/_utils.py
│   ├── scripts/_data_io.py
│   └── scripts/analyse_repository.py
│       └── scripts/_utils.py
├── tests/test_data_integrity.py
├── tests/test_run_pipeline.py
│   └── scripts/run_pipeline.py
│       ├── scripts/_data_io.py
│       ├── scripts/_utils.py
│       ├── scripts/analyse_repository.py
│       │   └── scripts/_utils.py
│       └── scripts/cleanup_data.py
│           ├── scripts/_data_io.py
│           └── scripts/_utils.py
├── tests/test_truthset_benchmark.py
│   ├── scripts/_data_io.py
│   ├── scripts/_utils.py
│   └── scripts/analyse_repository.py
│       └── scripts/_utils.py
└── theseus.config.json
```

## VG
```mermaid
graph TD
    N0["docs/internals/benchmark_pipeline.py"]
    N1["scripts/analyse_repository.py"]
    N0 --> N1
    N2["public/app.js"]
    N3["public/api.js"]
    N2 --> N3
    N4["public/chart.js"]
    N2 --> N4
    N5["scripts/_blame.py"]
    N6["scripts/_utils.py"]
    N5 --> N6
    N7["scripts/add_fossils.py"]
    N5["scripts/_blame.py"]
    N7 --> N5
    N8["scripts/_data_io.py"]
    N7 --> N8
    N6["scripts/_utils.py"]
    N7 --> N6
    N1["scripts/analyse_repository.py"]
    N6["scripts/_utils.py"]
    N1 --> N6
    N9["scripts/cleanup_data.py"]
    N8["scripts/_data_io.py"]
    N9 --> N8
    N6["scripts/_utils.py"]
    N9 --> N6
    N10["scripts/run_pipeline.py"]
    N8["scripts/_data_io.py"]
    N10 --> N8
    N6["scripts/_utils.py"]
    N10 --> N6
    N1["scripts/analyse_repository.py"]
    N10 --> N1
    N9["scripts/cleanup_data.py"]
    N10 --> N9
    N11["tests/test_analyse_repository.py"]
    N5["scripts/_blame.py"]
    N11 --> N5
    N8["scripts/_data_io.py"]
    N11 --> N8
    N1["scripts/analyse_repository.py"]
    N11 --> N1
    N12["tests/test_run_pipeline.py"]
    N10["scripts/run_pipeline.py"]
    N12 --> N10
    N13["tests/test_truthset_benchmark.py"]
    N8["scripts/_data_io.py"]
    N13 --> N8
    N6["scripts/_utils.py"]
    N13 --> N6
    N1["scripts/analyse_repository.py"]
    N13 --> N1
```

#SF:.github/workflows/theseus-engine.yml
```yml
name: Theseus Data Engine
on:
  schedule:
    - cron: "0 0 1 * *"
  workflow_dispatch:
    inputs:
      run_mode:
        description: 'Run Mode (Default is Resume Run)'
        required: true
        type: choice
        options:
          - "Resume Run (Pick up where left off)"
          - "Complete Extraction (Wipe and rebuild all)"
        default: "Resume Run (Pick up where left off)"
      full_fossil_scan:
        description: 'Run a full deep-scan for fossils (uncheck to only do a fast survivor update)'
        required: false
        type: boolean
        default: false
concurrency:
  group: theseus-data-engine
  cancel-in-progress: false
jobs:
  discover-repos:
    runs-on: ubuntu-latest
    outputs:
      repos: ${{ steps.extract.outputs.repos }}
    steps:
      - uses: actions/checkout@v4
      - id: extract
        run: |
          REPOS=$(jq -c '[.repositories[].name]' theseus.config.json)
          echo "repos=$REPOS" >> "$GITHUB_OUTPUT"
  analyze:
    needs: discover-repos
    runs-on: ubuntu-latest
    strategy:
      fail-fast: false
      matrix:
        repo: ${{ fromJSON(needs.discover-repos.outputs.repos) }}
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - name: Rust Cache
        uses: Swatinem/rust-cache@e18b497796c12c097a38f9edb9d0641fb99eee32
        with:
          workspaces: "engine -> target"
      - name: Build engine
        working-directory: engine
        run: cargo build --release
      - name: Run pipeline for ${{ matrix.repo }}
        id: pipeline
        continue-on-error: true
        env:
          REPO_NAME: ${{ matrix.repo }}
          RUN_MODE: ${{ inputs.run_mode }}
        run: |
          ARGS=()
          if [[ "$RUN_MODE" == "Complete Extraction (Wipe and rebuild all)" ]]; then
            ARGS+=(--reprocess "all")
          fi
          if [ "${{ inputs.full_fossil_scan }}" != "true" ]; then
            ARGS+=(--update-survivor)
          fi
          python -m scripts.run_pipeline --repo "$REPO_NAME" "${ARGS[@]}"
        timeout-minutes: 120
      - name: Save status
        env:
          REPO_NAME: ${{ matrix.repo }}
        run: |
          mkdir -p data/.status
          STATUS="${{ steps.pipeline.outcome == 'success' && 'success' || 'failure' }}"
          echo "{\"repo\": \"$REPO_NAME\", \"status\": \"$STATUS\", \"timestamp\": \"$(date -u +%Y-%m-%dT%H:%M:%SZ)\"}" > "data/.status/$REPO_NAME.json"
      - name: Upload Artifact
        uses: actions/upload-artifact@043fb46d1a93c77aae656e7c1c64a875d1fc6a0a
        with:
          name: data-${{ matrix.repo }}
          path: |
            public/data/processed/${{ matrix.repo }}_graph.json
            data/processed/${{ matrix.repo }}_graph.json
            data/raw/${{ matrix.repo }}_history.jsonl
            data/raw/${{ matrix.repo }}_fossils.json
            data/state/${{ matrix.repo }}_state.json
            data/.status/${{ matrix.repo }}.json
          retention-days: 1
  create-pr:
    needs: analyze
    if: ${{ !cancelled() }}
    runs-on: ubuntu-latest
    permissions:
      contents: write
      pull-requests: write
    steps:
      - uses: actions/checkout@v4
      - name: Download all data artifacts
        uses: actions/download-artifact@3e5f45b2cfb9172054b4087a40e8e0b5a5461e7c
        with:
          path: .
          pattern: data-*
          merge-multiple: true
      - name: Build PR body
        run: python scripts/workflow.py build-pr-body
      - name: Validate graph files
        run: python scripts/workflow.py validate-graph-files
      - name: Create or update pull request
        env:
          GH_TOKEN: ${{ github.token }}
        run: |
          git config user.name "github-actions[bot]"
          git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
          git checkout -B chore/monthly-data-update
          rm -rf data/.status
          git add data/ public/data/
          if git diff --cached --quiet; then
            echo "No changes, skipping PR creation."
            exit 0
          fi
          git commit -m "chore: update persistence data"
          git push origin chore/monthly-data-update --force
          PR_NUMBER=$(gh pr list --head chore/monthly-data-update --json number --jq '.[0].number')
          if [ -z "$PR_NUMBER" ]; then
            gh pr create \
              --base main \
              --head chore/monthly-data-update \
              --title "chore: monthly theseus data pipeline update" \
              --body-file pr-body.md \
              --label "automated pr,data update"
          else
            gh pr edit "$PR_NUMBER" \
              --title "chore: monthly theseus data pipeline update" \
              --body-file pr-body.md \
              --add-label "automated pr,data update"
          fi
```
#EF:.github/workflows/theseus-engine.yml

#SF:.github/workflows/unit-tests.yml
```yml
name: Unit Tests
on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main, develop]
jobs:
  test:
    name: Run Unit Tests
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@34e114876b0b11c390a56381ad16ebd13914f8d5
        with:
          persist-credentials: false
      - name: Set up Python
        uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065
        with:
          python-version: "3.12"
          cache: pip
      - name: Install Poetry
        run: pipx install poetry
      - name: Install dependencies
        run: poetry install --with dev
      - name: Run Python linter
        run: poetry run pylint scripts/ --output-format=colorized
        continue-on-error: true
      - name: Run Python tests
        run: poetry run pytest tests/ -v --tb=short
      - name: Rust Cache
        uses: Swatinem/rust-cache@e18b497796c12c097a38f9edb9d0641fb99eee32
        with:
          workspaces: "engine -> target"
      - name: Run Rust Lints & Formatting
        working-directory: engine
        run: |
          cargo fmt --check
          cargo clippy -- -D warnings
        continue-on-error: true
      - name: Run Rust tests
        working-directory: engine
        run: cargo test
```
#EF:.github/workflows/unit-tests.yml

#SF:.github/workflows/update-fossils.yml
```yml
name: Update Fossils
on:
  workflow_dispatch:
concurrency:
  group: update-fossils
  cancel-in-progress: false
jobs:
  update-fossils:
    runs-on: ubuntu-latest
    permissions:
      contents: write
    steps:
      - uses: actions/checkout@34e114876b0b11c390a56381ad16ebd13914f8d5
        with:
          persist-credentials: false
      - name: Set up Python
        uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065
        with:
          python-version: "3.12"
          cache: pip
      - name: Install Poetry
        run: pipx install poetry
      - name: Install dependencies
        run: poetry install --no-interaction --no-root
      - name: Update fossils
        run: |
          poetry run python -m scripts.add_fossils
          poetry run python -m scripts.cleanup_data
      - name: Push to chore/fossil-update
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        run: |
          git config user.name "github-actions[bot]"
          git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
          git checkout -B chore/fossil-update
          git add data/
          if git diff --cached --quiet; then
            echo "No fossil changes to commit."
            exit 0
          fi
          git commit -m "chore: update fossils for $(date -u +%Y-%m-%d)"
          git push https://x-access-token:${GITHUB_TOKEN}@github.com/${{ github.repository }}.git chore/fossil-update --force
```
#EF:.github/workflows/update-fossils.yml

#SF:.pre-commit-config.yaml
```yaml
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v6.0.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-added-large-files
  - repo: local
    hooks:
      - id: black
        name: black
        entry: poetry run black
        language: system
        types: [python]
      - id: isort
        name: isort (python)
        entry: poetry run isort
        language: system
        types: [python]
      - id: pylint
        name: pylint
        entry: poetry run pylint
        language: system
        types: [python]
        args: ["--rcfile=pyproject.toml"]
      - id: update-index-date
        name: update-index-date
        entry: poetry run python scripts/update_index_date.py
        language: system
        pass_filenames: false
```
#EF:.pre-commit-config.yaml

#SF:data/processed/claude-code_graph.json
```json
{"snapshots":[{"snapshot_date":"2025-02","composition":{"2025":315}},{"snapshot_date":"2025-03","composition":{"2025":368}},{"snapshot_date":"2025-04","composition":{"2025":752}},{"snapshot_date":"2025-05","composition":{"2025":847}},{"snapshot_date":"2025-06","composition":{"2025":77617}},{"snapshot_date":"2025-07","composition":{"2025":77977}},{"snapshot_date":"2025-08","composition":{"2025":78851}},{"snapshot_date":"2025-09","composition":{"2025":56419}},{"snapshot_date":"2025-10","composition":{"2025":60375}},{"snapshot_date":"2025-11","composition":{"2025":86353}},{"snapshot_date":"2025-12","composition":{"2025":86746}},{"snapshot_date":"2026-01","composition":{"2025":86493,"2026":716}},{"snapshot_date":"2026-02","composition":{"2026":1694,"2025":86216}},{"snapshot_date":"2026-03","composition":{"2025":86216,"2026":2376}},{"snapshot_date":"2026-04","composition":{"2026":3326,"2025":86210}},{"snapshot_date":"2026-05","composition":{"2025":85997,"2026":11450}},{"snapshot_date":"2026-06","composition":{"2025":85997,"2026":11506}},{"snapshot_date":"2026-07","composition":{"2026":16536,"2025":32501}},{"snapshot_date":"2026-08","composition":{"2026":17460,"2025":32500}},{"snapshot_date":"2026-09","composition":{"2026":60991,"2025":32495}},{"snapshot_date":"2026-10","composition":{"2026":67422,"2025":32495}}],"fossils":{"genesis":{"timestamp":1740245022,"file":".devcontainer/Dockerfile","content":"FROM node:20","year":"2025","commit":"bd5ca70","view_commit":"bd5ca708adf82c4b81857abf40fe36d9d9cc3d1c","line":1},"survivor":{"timestamp":1740245022,"file":".devcontainer/Dockerfile","content":"FROM node:20","year":"2025","commit":"bd5ca70","view_commit":"318b7e6ac4e726e88a4ad326214866a93c373b1b","line":1}}}
```
#EF:data/processed/claude-code_graph.json

#SF:data/processed/fastapi_graph.json
```json
{"snapshots":[{"snapshot_date":"2018-12","composition":{"2018":18121}},{"snapshot_date":"2019-03","composition":{"2019":5558,"2018":17360}},{"snapshot_date":"2019-06","composition":{"2018":15812,"2019":17256}},{"snapshot_date":"2019-09","composition":{"2018":15744,"2019":19160}},{"snapshot_date":"2019-12","composition":{"2018":15481,"2019":24028}},{"snapshot_date":"2020-03","composition":{"2020":7998,"2019":22568,"2018":14742}},{"snapshot_date":"2020-06","composition":{"2020":19061,"2019":21639,"2018":14223}},{"snapshot_date":"2020-09","composition":{"2018":13927,"2019":20670,"2020":23627}},{"snapshot_date":"2020-12","composition":{"2020":41506,"2018":13811,"2019":20158}},{"snapshot_date":"2021-03","composition":{"2018":13810,"2019":20152,"2020":41270,"2021":4729}},{"snapshot_date":"2021-06","composition":{"2021":10851,"2019":20150,"2020":41079,"2018":13805}},{"snapshot_date":"2021-09","composition":{"2019":20017,"2018":13729,"2020":40451,"2021":24311}},{"snapshot_date":"2021-12","composition":{"2021":32188,"2019":19885,"2018":13709,"2020":39656}},{"snapshot_date":"2022-03","composition":{"2019":19791,"2022":19326,"2020":39196,"2021":31724,"2018":13561}},{"snapshot_date":"2022-06","composition":{"2020":38686,"2021":31378,"2018":13326,"2019":19678,"2022":22439}},{"snapshot_date":"2022-09","composition":{"2019":19586,"2020":38243,"2018":13296,"2022":28348,"2021":31126}},{"snapshot_date":"2022-12","composition":{"2020":38140,"2022":33053,"2018":13270,"2021":30938,"2019":19559}},{"snapshot_date":"2023-03","composition":{"2022":31626,"2021":30460,"2020":37916,"2019":19452,"2023":30959,"2018":13145}},{"snapshot_date":"2023-06","composition":{"2019":14111,"2023":85330,"2018":9753,"2020":26876,"2021":26688,"2022":22909}}],"fossils":{}}
```
#EF:data/processed/fastapi_graph.json

#SF:data/processed/langchain_graph.json
```json
{"snapshots":[{"snapshot_date":"2022-12","composition":{"2022":33781}},{"snapshot_date":"2023-03","composition":{"2022":23173,"2023":155877}},{"snapshot_date":"2023-06","composition":{"2022":18477,"2023":757942}},{"snapshot_date":"2023-09","composition":{"2022":15981,"2023":838285}},{"snapshot_date":"2023-12","composition":{"2022":11103,"2023":1557525}},{"snapshot_date":"2024-03","composition":{"2022":10564,"2023":1386240,"2024":568276}},{"snapshot_date":"2024-06","composition":{"2022":7568,"2023":1206697,"2024":654425}},{"snapshot_date":"2024-09","composition":{"2023":1160144,"2022":7143,"2024":746004}},{"snapshot_date":"2024-12","composition":{"2023":733276,"2022":7123,"2024":732133}},{"snapshot_date":"2025-01","composition":{"2023":731790,"2022":7107,"2024":719180,"2025":59154}},{"snapshot_date":"2025-02","composition":{"2023":722523,"2022":6530,"2024":668520,"2025":126752}},{"snapshot_date":"2025-03","composition":{"2023":718523,"2022":6507,"2024":651370,"2025":159375}},{"snapshot_date":"2025-04","composition":{"2023":388277,"2022":5673,"2024":460145,"2025":144485}},{"snapshot_date":"2025-05","composition":{"2023":386269,"2022":5672,"2024":455777,"2025":158148}},{"snapshot_date":"2025-06","composition":{"2023":385741,"2022":5672,"2024":453298,"2025":170247}},{"snapshot_date":"2025-07","composition":{"2023":381504,"2022":5430,"2024":446762,"2025":203623}},{"snapshot_date":"2025-08","composition":{"2023":381147,"2022":5428,"2024":444978,"2025":222608}},{"snapshot_date":"2025-09","composition":{"2023":379381,"2022":5410,"2024":440924,"2025":253200}},{"snapshot_date":"2025-10","composition":{"2023":127952,"2022":3633,"2024":138310,"2025":213219}},{"snapshot_date":"2025-11","composition":{"2023":127614,"2022":3490,"2024":137738,"2025":213381}},{"snapshot_date":"2025-12","composition":{"2023":127352,"2022":3486,"2024":136936,"2025":221811}},{"snapshot_date":"2026-01","composition":{"2023":125495,"2022":3486,"2024":128469,"2025":207615,"2026":12522}},{"snapshot_date":"2026-02","composition":{"2023":125476,"2022":3485,"2024":126788,"2025":198810,"2026":35847}},{"snapshot_date":"2026-03","composition":{"2023":125434,"2022":3476,"2024":126636,"2025":195107,"2026":47775}},{"snapshot_date":"2026-04","composition":{"2023":125390,"2022":3476,"2024":126480,"2025":194170,"2026":71163}},{"snapshot_date":"2026-05","composition":{"2023":125367,"2022":3476,"2024":125964,"2025":192543,"2026":86912}},{"snapshot_date":"2026-06","composition":{"2023":125367,"2022":3476,"2024":125964,"2025":192540,"2026":87375}},{"snapshot_date":"2026-07","composition":{"2024":118766,"2025":191845,"2023":68758,"2026":115147,"2022":2426}},{"snapshot_date":"2026-08","composition":{"2026":127834,"2023":68731,"2022":2426,"2025":190089,"2024":118657}},{"snapshot_date":"2026-09","composition":{"2024":118354,"2025":189309,"2026":167914,"2022":2426,"2023":68729}},{"snapshot_date":"2026-10","composition":{"2025":188090,"2024":118318,"2023":68686,"2022":2426,"2026":181071}}],"fossils":{"genesis":{"timestamp":1666648275,"file":".flake8","content":"[flake8]","year":"2022","commit":"18aeb72","view_commit":"18aeb720126a68201c7e3b5a617139c27c779496","line":1},"survivor":{"timestamp":1666648275,"file":".github/workflows/_lint.yml","content":"jobs:","year":"2022","commit":"18aeb72","view_commit":"8d34066f4249578bda025eb80c0c146e89016544","line":33}}}
```
#EF:data/processed/langchain_graph.json

#SF:data/processed/numpy_graph.json
```json
{"snapshots":[{"snapshot_date":"2001-12","composition":{"2001":1865}},{"snapshot_date":"2002-03","composition":{"2001":1472,"2002":94339}},{"snapshot_date":"2002-06","composition":{"2001":1179,"2002":102869}},{"snapshot_date":"2002-09","composition":{"2001":1167,"2002":130360}},{"snapshot_date":"2002-12","composition":{"2001":1130,"2002":132966}},{"snapshot_date":"2003-03","composition":{"2001":1052,"2002":132607,"2003":2305}},{"snapshot_date":"2003-06","composition":{"2001":1047,"2002":132569,"2003":2688}},{"snapshot_date":"2003-09","composition":{"2001":1036,"2002":132461,"2003":3793}},{"snapshot_date":"2003-12","composition":{"2001":1009,"2002":131017,"2003":5328}},{"snapshot_date":"2004-03","composition":{"2001":449,"2002":129547,"2003":3964,"2004":5960}},{"snapshot_date":"2004-06","composition":{"2001":443,"2002":129500,"2003":3916,"2004":9689}},{"snapshot_date":"2004-09","composition":{"2001":443,"2002":128923,"2003":3868,"2004":10562}},{"snapshot_date":"2004-12","composition":{"2001":437,"2002":128553,"2003":3680,"2004":13270}},{"snapshot_date":"2005-03","composition":{"2001":437,"2002":128546,"2003":3676,"2004":13125,"2005":352}},{"snapshot_date":"2005-06","composition":{"2001":437,"2002":128527,"2003":3655,"2004":13106,"2005":1801}},{"snapshot_date":"2005-09","composition":{"2005":150609,"2002":120948,"2004":2743,"2003":2178}},{"snapshot_date":"2005-12","composition":{"2005":192483,"2002":95435,"2003":1868,"2004":2503}},{"snapshot_date":"2006-03","composition":{"2006":24364,"2005":147165,"2002":1852,"2004":152,"2003":357}},{"snapshot_date":"2006-06","composition":{"2006":42884,"2005":144357,"2003":355,"2002":1837,"2004":148}},{"snapshot_date":"2006-09","composition":{"2006":183906,"2005":135202,"2002":1809,"2003":339,"2004":145}},{"snapshot_date":"2006-12","composition":{"2006":82176,"2005":134844,"2002":1803,"2004":144,"2003":339}},{"snapshot_date":"2007-03","composition":{"2006":76163,"2005":134591,"2002":1749,"2004":144,"2003":333,"2007":15279}},{"snapshot_date":"2007-06","composition":{"2006":74427,"2005":133132,"2003":333,"2004":144,"2002":1747,"2007":24475}},{"snapshot_date":"2007-09","composition":{"2006":61136,"2005":124879,"2003":333,"2004":144,"2002":1742,"2007":52695}},{"snapshot_date":"2007-12","composition":{"2006":60016,"2005":123821,"2003":332,"2004":144,"2007":61339,"2002":1739}},{"snapshot_date":"2008-03","composition":{"2006":58723,"2005":122014,"2003":328,"2004":144,"2007":64866,"2002":1736,"2008":11648}},{"snapshot_date":"2008-06","composition":{"2006":52922,"2005":120599,"2003":316,"2007":57156,"2002":1602,"2004":141,"2008":35857}},{"snapshot_date":"2008-09","composition":{"2006":33511,"2005":119750,"2003":281,"2007":50022,"2008":136424,"2002":1353,"2004":138}},{"snapshot_date":"2008-12","composition":{"2006":33032,"2005":118888,"2003":281,"2007":48729,"2008":162917,"2002":1352,"2004":138}},{"snapshot_date":"2009-03","composition":{"2005":118011,"2006":31300,"2003":278,"2007":43932,"2008":156040,"2002":1351,"2004":138,"2009":45418}},{"snapshot_date":"2009-06","composition":{"2005":116213,"2006":26011,"2003":278,"2007":33119,"2008":149336,"2002":1346,"2004":138,"2009":87758}},{"snapshot_date":"2009-09","composition":{"2005":116065,"2006":25778,"2003":278,"2007":32856,"2008":147763,"2004":136,"2002":1158,"2009":100827}},{"snapshot_date":"2009-12","composition":{"2005":113855,"2006":25011,"2003":273,"2007":31771,"2008":144480,"2004":136,"2002":1158,"2009":145005}},{"snapshot_date":"2010-03","composition":{"2005":111850,"2006":24474,"2003":259,"2007":31484,"2008":142999,"2009":136932,"2002":1064,"2004":123,"2010":17329}},{"snapshot_date":"2010-06","composition":{"2005":111719,"2006":23646,"2003":259,"2007":31058,"2008":142769,"2009":136184,"2002":1057,"2004":123,"2010":23093}},{"snapshot_date":"2010-09","composition":{"2005":111669,"2006":23589,"2003":259,"2007":25037,"2008":142302,"2009":135219,"2002":1055,"2004":123,"2010":28562}},{"snapshot_date":"2010-12","composition":{"2005":111642,"2006":23469,"2003":259,"2007":24957,"2008":140889,"2009":125155,"2002":1046,"2004":123,"2010":43152}},{"snapshot_date":"2011-03","composition":{"2005":111319,"2006":23132,"2003":257,"2007":23654,"2008":139599,"2009":119000,"2002":1039,"2004":123,"2010":49445,"2011":38997}},{"snapshot_date":"2011-06","composition":{"2005":111133,"2006":22996,"2003":257,"2007":23524,"2008":139157,"2009":115195,"2010":48692,"2002":995,"2004":122,"2011":58195}},{"snapshot_date":"2011-09","composition":{"2005":110990,"2006":22699,"2003":257,"2007":22880,"2008":137916,"2009":112421,"2010":46487,"2002":995,"2004":121,"2011":88031}},{"snapshot_date":"2011-12","composition":{"2005":110983,"2006":22541,"2003":257,"2007":22841,"2008":137860,"2009":110759,"2010":46148,"2002":995,"2004":121,"2011":92965}},{"snapshot_date":"2012-03","composition":{"2005":110401,"2006":22193,"2003":257,"2007":22505,"2008":137210,"2009":108210,"2010":42510,"2002":995,"2004":121,"2011":95632,"2012":12933}},{"snapshot_date":"2012-06","composition":{"2005":110335,"2006":21976,"2003":255,"2007":22419,"2008":137043,"2009":107301,"2010":41767,"2002":990,"2004":121,"2011":82718,"2012":20487}},{"snapshot_date":"2012-09","composition":{"2005":110282,"2006":21736,"2003":255,"2007":22074,"2008":136685,"2009":105328,"2010":41149,"2002":990,"2004":121,"2011":79589,"2012":30421}},{"snapshot_date":"2012-12","composition":{"2005":110248,"2006":21734,"2003":255,"2007":22062,"2008":136643,"2009":104923,"2010":40909,"2002":990,"2004":121,"2011":79086,"2012":32983}},{"snapshot_date":"2013-03","composition":{"2005":109997,"2006":21580,"2007":21690,"2008":135070,"2009":103977,"2010":40794,"2011":78031,"2012":29693,"2013":7110,"2002":989,"2004":121,"2003":254}},{"snapshot_date":"2013-06","composition":{"2005":35090,"2006":21080,"2007":21351,"2008":134381,"2009":101933,"2010":39837,"2011":77317,"2012":183454,"2013":24040,"2002":987,"2004":120,"2003":253}},{"snapshot_date":"2013-09","composition":{"2005":33008,"2006":14587,"2007":20078,"2008":128024,"2009":97168,"2010":37648,"2011":75123,"2012":181910,"2013":44136,"2003":252,"2002":711,"2004":78}},{"snapshot_date":"2013-12","composition":{"2005":32818,"2006":14451,"2007":19912,"2008":127625,"2009":96747,"2010":37466,"2011":74810,"2012":180411,"2013":46300,"2003":252,"2002":709,"2004":77}},{"snapshot_date":"2014-03","composition":{"2005":30275,"2006":13029,"2007":19769,"2008":46260,"2009":94906,"2010":36757,"2011":73040,"2012":178530,"2013":43606,"2003":252,"2002":696,"2004":77,"2014":18221}},{"snapshot_date":"2014-06","composition":{"2005":30163,"2006":12022,"2007":18289,"2008":45515,"2009":87463,"2010":36197,"2011":70672,"2012":171754,"2013":41708,"2003":252,"2002":695,"2004":77,"2014":13695}},{"snapshot_date":"2014-09","composition":{"2005":29304,"2006":11875,"2007":18123,"2008":45160,"2009":86046,"2010":35612,"2011":69888,"2012":171112,"2013":40712,"2003":252,"2002":635,"2004":60,"2014":22343}},{"snapshot_date":"2014-12","composition":{"2005":29177,"2006":11771,"2007":17939,"2008":44540,"2009":85671,"2010":35498,"2011":69766,"2012":170931,"2013":40593,"2003":252,"2002":634,"2004":60,"2014":25552}},{"snapshot_date":"2015-03","composition":{"2005":29095,"2006":11512,"2007":17877,"2008":44081,"2009":84825,"2010":35083,"2011":69486,"2012":170636,"2013":39957,"2003":252,"2004":60,"2002":634,"2014":26685,"2015":6679}},{"snapshot_date":"2015-06","composition":{"2005":29020,"2006":11386,"2007":17747,"2008":43651,"2009":84293,"2010":34960,"2011":68961,"2012":170329,"2013":39699,"2003":252,"2004":60,"2002":631,"2014":27710,"2015":12670}},{"snapshot_date":"2015-09","composition":{"2005":26685,"2006":10984,"2007":16829,"2008":42136,"2009":83646,"2010":34469,"2011":67345,"2012":169803,"2013":37171,"2003":234,"2014":27200,"2002":630,"2004":56,"2015":29669}},{"snapshot_date":"2015-12","composition":{"2005":26566,"2006":10946,"2007":16737,"2008":41813,"2009":83086,"2010":34274,"2011":66650,"2012":169642,"2013":37010,"2003":234,"2014":26998,"2002":629,"2004":56,"2015":35389}},{"snapshot_date":"2016-03","composition":{"2005":26355,"2006":10683,"2007":16482,"2008":41465,"2009":82603,"2010":34125,"2011":65856,"2012":169383,"2013":36586,"2014":26521,"2002":629,"2003":234,"2004":56,"2015":36532,"2016":7772}},{"snapshot_date":"2016-06","composition":{"2005":26319,"2006":10650,"2007":16319,"2008":41263,"2009":82403,"2010":34002,"2011":65774,"2012":169365,"2013":36522,"2014":26371,"2002":623,"2003":234,"2004":56,"2015":36608,"2016":10755}},{"snapshot_date":"2016-09","composition":{"2005":26245,"2006":10609,"2007":16285,"2008":41142,"2009":82284,"2010":33913,"2011":65666,"2012":169253,"2013":36265,"2014":26125,"2002":623,"2003":234,"2004":56,"2015":36237,"2016":15735}},{"snapshot_date":"2016-12","composition":{"2005":26216,"2006":10541,"2007":16223,"2008":41009,"2009":82163,"2010":33535,"2011":65332,"2012":169155,"2013":35985,"2014":25757,"2002":622,"2003":233,"2004":56,"2015":36071,"2016":21595}},{"snapshot_date":"2017-03","composition":{"2005":25919,"2007":16089,"2008":40033,"2009":68413,"2010":33095,"2006":10382,"2011":65019,"2012":62863,"2013":35176,"2014":25576,"2002":570,"2003":233,"2004":51,"2015":35648,"2016":39453,"2017":110922}},{"snapshot_date":"2017-06","composition":{"2005":17793,"2007":15934,"2008":39707,"2009":66773,"2010":32885,"2006":10225,"2011":64813,"2012":62775,"2013":33867,"2014":24843,"2002":563,"2003":233,"2004":49,"2015":35392,"2016":38979,"2017":120751}},{"snapshot_date":"2017-09","composition":{"2005":17186,"2007":15636,"2008":38656,"2009":65072,"2010":32136,"2006":10061,"2011":63614,"2012":62537,"2013":33024,"2014":24395,"2002":559,"2003":233,"2004":49,"2015":34827,"2016":38010,"2017":133109}},{"snapshot_date":"2017-12","composition":{"2005":17051,"2007":15468,"2008":38109,"2009":64466,"2010":31890,"2006":9933,"2011":63049,"2012":62341,"2013":32565,"2014":24265,"2002":559,"2003":233,"2004":49,"2015":34262,"2016":37401,"2017":149938}},{"snapshot_date":"2018-03","composition":{"2005":16919,"2007":15411,"2008":37937,"2009":64198,"2010":31760,"2006":9853,"2011":62550,"2012":61939,"2013":32357,"2014":22677,"2002":559,"2003":233,"2004":49,"2015":33944,"2016":37000,"2017":150498,"2018":5510}},{"snapshot_date":"2018-06","composition":{"2005":16840,"2007":15269,"2008":37313,"2009":63381,"2010":31401,"2006":9774,"2011":61256,"2012":61569,"2013":31673,"2014":22274,"2015":33690,"2016":36365,"2003":232,"2017":150670,"2002":550,"2004":49,"2018":19708}},{"snapshot_date":"2018-09","composition":{"2005":16558,"2007":15145,"2008":36880,"2009":62752,"2010":31239,"2006":9397,"2011":60402,"2012":61426,"2013":31339,"2014":21992,"2015":33569,"2016":36174,"2003":232,"2017":150375,"2002":543,"2004":49,"2018":30527}},{"snapshot_date":"2018-12","composition":{"2005":14910,"2007":15047,"2008":36169,"2009":60872,"2010":31055,"2006":9063,"2011":59340,"2012":61190,"2013":31020,"2014":21809,"2015":32778,"2016":35741,"2003":232,"2017":149585,"2018":48265,"2004":49,"2002":539}},{"snapshot_date":"2019-03","composition":{"2005":14835,"2007":15001,"2008":35934,"2009":60367,"2010":30642,"2006":9016,"2011":58341,"2012":60851,"2013":30072,"2014":21280,"2015":32514,"2016":35564,"2003":232,"2017":149531,"2018":49111,"2004":49,"2002":539,"2019":9272}},{"snapshot_date":"2019-06","composition":{"2005":16430,"2007":15084,"2008":36639,"2009":61872,"2010":31147,"2006":9065,"2011":59492,"2012":61227,"2013":31076,"2014":21938,"2015":32943,"2016":36017,"2003":232,"2017":149695,"2018":41877,"2004":49,"2002":539,"2019":64}},{"snapshot_date":"2019-09","composition":{"2005":12783,"2007":14521,"2008":33651,"2009":57563,"2010":30023,"2006":8623,"2011":57507,"2012":60316,"2013":29628,"2014":20457,"2015":31132,"2016":34764,"2017":149155,"2018":66238,"2002":538,"2019":47674,"2004":49,"2003":231}},{"snapshot_date":"2019-12","composition":{"2005":12717,"2007":14497,"2008":33276,"2009":57304,"2010":29927,"2006":8557,"2011":57286,"2012":60141,"2013":29363,"2014":19795,"2015":30832,"2016":34565,"2017":148851,"2018":65394,"2002":537,"2019":56813,"2004":49,"2003":231}},{"snapshot_date":"2020-03","composition":{"2005":12409,"2007":14306,"2008":32708,"2009":55012,"2010":27781,"2006":8293,"2011":55546,"2012":59428,"2013":28115,"2014":19448,"2015":30240,"2016":33939,"2017":147161,"2018":64016,"2019":57180,"2020":24182,"2002":531,"2004":49,"2003":230}},{"snapshot_date":"2020-06","composition":{"2005":12251,"2007":14291,"2008":32562,"2009":54186,"2010":27613,"2006":8235,"2011":54685,"2012":59098,"2013":27979,"2014":19034,"2015":30033,"2016":33750,"2017":147034,"2018":63130,"2019":56788,"2020":48902,"2002":531,"2003":230,"2004":49}},{"snapshot_date":"2020-09","composition":{"2005":12176,"2007":14242,"2008":30829,"2009":47014,"2010":19266,"2006":8067,"2011":51167,"2012":58501,"2013":27478,"2014":18764,"2015":29338,"2016":33581,"2017":145552,"2018":62241,"2019":55423,"2020":77583,"2002":527,"2004":49,"2003":230}},{"snapshot_date":"2020-12","composition":{"2005":12142,"2007":14182,"2008":30410,"2009":46735,"2010":19070,"2006":8047,"2011":50577,"2012":58445,"2013":26876,"2014":18594,"2015":28817,"2016":33480,"2017":145129,"2018":61019,"2019":54318,"2020":114532,"2002":526,"2004":49,"2003":230}},{"snapshot_date":"2021-03","composition":{"2005":12145,"2007":14189,"2008":30458,"2009":46855,"2010":19104,"2006":8051,"2011":50614,"2012":58457,"2013":27231,"2014":18621,"2015":29101,"2016":33526,"2017":145434,"2018":61349,"2019":54846,"2020":104739,"2002":527,"2004":49,"2003":230,"2021":2222}},{"snapshot_date":"2021-06","composition":{"2005":12104,"2007":14141,"2008":30260,"2009":46200,"2010":18935,"2006":8013,"2011":47525,"2012":58314,"2013":26466,"2014":18363,"2015":28456,"2016":33218,"2017":144293,"2018":59930,"2019":53019,"2020":112040,"2002":524,"2004":49,"2003":230,"2021":45058}},{"snapshot_date":"2021-09","composition":{"2005":11659,"2007":13859,"2008":29288,"2009":45809,"2010":18656,"2006":7931,"2011":46683,"2012":58200,"2013":25955,"2014":17505,"2015":27816,"2016":33061,"2017":143713,"2018":59052,"2019":52651,"2020":109279,"2002":519,"2004":48,"2021":97405,"2003":230}},{"snapshot_date":"2021-12","composition":{"2005":11544,"2007":13832,"2008":29088,"2009":45709,"2010":17939,"2006":7907,"2011":46229,"2012":57388,"2013":25758,"2014":16983,"2015":27360,"2016":32977,"2017":143312,"2018":58489,"2019":52145,"2020":106660,"2004":48,"2002":519,"2021":121837,"2003":230}},{"snapshot_date":"2022-03","composition":{"2005":11537,"2007":13822,"2008":28815,"2009":45556,"2010":17808,"2006":7895,"2011":46017,"2012":56311,"2013":25031,"2014":16635,"2015":26951,"2016":32844,"2017":143069,"2018":58156,"2019":51279,"2020":105378,"2004":48,"2002":519,"2021":125506,"2022":17766,"2003":230}},{"snapshot_date":"2022-06","composition":{"2005":11438,"2007":13733,"2008":28642,"2009":44994,"2010":17599,"2006":7797,"2011":45697,"2012":55823,"2013":24376,"2014":16534,"2015":26535,"2016":32719,"2017":142586,"2018":57807,"2019":50945,"2020":104276,"2004":48,"2002":516,"2021":126200,"2022":37666,"2003":229}},{"snapshot_date":"2022-09","composition":{"2005":11438,"2007":13668,"2008":28526,"2009":44517,"2010":17534,"2006":7794,"2011":45687,"2012":55811,"2013":24318,"2014":16422,"2015":26468,"2016":32655,"2017":142510,"2018":57726,"2019":50800,"2020":104008,"2004":48,"2002":516,"2021":125733,"2022":42875,"2003":229}},{"snapshot_date":"2022-12","composition":{"2005":11405,"2007":13577,"2008":28450,"2009":44247,"2010":17490,"2006":7761,"2011":45494,"2012":55746,"2013":23784,"2014":16365,"2015":25906,"2016":32562,"2017":142115,"2018":57356,"2019":50605,"2020":103301,"2004":48,"2002":516,"2021":124792,"2022":55955,"2003":229}},{"snapshot_date":"2023-03","composition":{"2005":11389,"2007":13558,"2008":28012,"2009":44088,"2006":7683,"2011":45145,"2012":55648,"2010":17341,"2013":23482,"2014":16282,"2015":25710,"2016":32315,"2017":140355,"2018":56770,"2019":49742,"2020":100987,"2021":120525,"2022":59168,"2002":516,"2003":228,"2004":48,"2023":10359}},{"snapshot_date":"2023-06","composition":{"2005":11334,"2007":13493,"2008":27784,"2009":43728,"2006":7209,"2011":44806,"2012":55502,"2010":16797,"2013":23319,"2014":16125,"2015":25495,"2016":32250,"2017":139946,"2018":56379,"2019":49163,"2020":100184,"2021":107985,"2022":58437,"2002":516,"2003":227,"2004":48,"2023":34201}},{"snapshot_date":"2023-09","composition":{"2005":11158,"2007":13056,"2008":26921,"2009":41512,"2006":6928,"2011":44120,"2012":55265,"2010":16400,"2013":22552,"2014":15672,"2015":24632,"2016":30433,"2017":138546,"2018":55441,"2019":47753,"2020":94592,"2021":100402,"2022":55701,"2023":62486,"2002":509,"2004":48,"2003":220}},{"snapshot_date":"2023-12","composition":{"2005":10910,"2007":12624,"2008":26233,"2009":40323,"2006":6464,"2011":43821,"2013":21937,"2014":15179,"2015":24157,"2016":30177,"2010":15736,"2017":137828,"2018":53945,"2019":47068,"2012":54822,"2020":93527,"2021":98880,"2022":54600,"2023":91902,"2002":486,"2004":31,"2003":217}},{"snapshot_date":"2024-03","composition":{"2005":10883,"2007":12600,"2008":26095,"2009":39081,"2006":6389,"2011":43446,"2013":21678,"2014":15119,"2015":24045,"2016":30014,"2010":15661,"2017":137644,"2018":50761,"2019":46691,"2012":54601,"2020":92796,"2021":93663,"2022":52840,"2023":83919,"2002":485,"2004":31,"2003":217,"2024":30108}},{"snapshot_date":"2024-06","composition":{"2005":10869,"2007":12593,"2008":26022,"2009":39036,"2006":6379,"2011":43348,"2013":21640,"2014":15091,"2015":23986,"2016":29981,"2010":15623,"2017":137433,"2018":50598,"2019":46371,"2012":54472,"2020":92289,"2021":93119,"2022":52335,"2023":82879,"2002":485,"2004":31,"2003":217,"2024":39429}},{"snapshot_date":"2024-09","composition":{"2005":10829,"2007":12568,"2008":25874,"2009":38030,"2006":6362,"2011":42777,"2013":21558,"2014":14959,"2015":23851,"2016":29872,"2010":15329,"2017":137201,"2018":49868,"2019":45868,"2012":54407,"2020":91665,"2021":91300,"2022":51246,"2023":81060,"2002":485,"2004":31,"2024":58495,"2003":217}},{"snapshot_date":"2024-12","composition":{"2005":10787,"2007":12206,"2008":25636,"2009":37605,"2006":6288,"2011":40920,"2013":20957,"2014":14558,"2015":23478,"2016":29631,"2010":15070,"2017":136825,"2018":49399,"2019":45459,"2012":54260,"2020":90816,"2021":89442,"2022":50652,"2023":79580,"2024":79718,"2004":23,"2003":211,"2002":469}},{"snapshot_date":"2025-01","composition":{"2005":10787,"2007":12206,"2008":25635,"2009":37562,"2006":6288,"2011":40903,"2013":20932,"2014":14557,"2015":23478,"2016":29621,"2010":15065,"2017":136711,"2018":49378,"2019":45451,"2012":54234,"2020":90760,"2021":89244,"2022":50616,"2023":79451,"2024":80020,"2004":23,"2003":211,"2002":469,"2025":2383}},{"snapshot_date":"2025-02","composition":{"2005":10787,"2007":12204,"2008":25633,"2009":37544,"2006":6278,"2011":40815,"2013":20915,"2014":14553,"2015":23474,"2016":29571,"2010":15058,"2017":136630,"2018":49255,"2019":45295,"2012":54148,"2020":90255,"2021":89104,"2022":50497,"2023":79170,"2024":79734,"2004":23,"2003":211,"2002":469,"2025":6210}},{"snapshot_date":"2025-03","composition":{"2005":10787,"2007":11959,"2008":25623,"2009":37543,"2006":6278,"2011":40815,"2013":20864,"2014":14545,"2015":23424,"2016":29570,"2010":15051,"2017":136627,"2018":49216,"2019":45287,"2012":54148,"2020":90085,"2021":88042,"2022":49805,"2023":78817,"2024":78977,"2004":23,"2003":211,"2002":469,"2025":12625}},{"snapshot_date":"2025-04","composition":{"2005":10762,"2007":11951,"2008":25591,"2009":37512,"2006":6270,"2011":40682,"2013":20769,"2014":14525,"2015":23102,"2016":29497,"2010":15012,"2017":136524,"2018":49092,"2019":45201,"2012":54125,"2020":89805,"2021":86817,"2022":49392,"2023":77780,"2024":77274,"2004":23,"2002":464,"2025":19503,"2003":211}},{"snapshot_date":"2025-05","composition":{"2005":10703,"2007":11866,"2008":25546,"2009":37291,"2006":6254,"2011":40637,"2013":20628,"2014":14458,"2015":22923,"2016":29405,"2010":14979,"2017":136356,"2018":48737,"2019":45009,"2012":54096,"2020":89333,"2021":85761,"2022":49090,"2023":77083,"2024":76096,"2025":27815,"2004":22,"2003":211,"2002":450}},{"snapshot_date":"2025-06","composition":{"2005":10703,"2007":11865,"2008":25546,"2009":37289,"2006":6254,"2011":40621,"2013":20607,"2014":14454,"2015":22919,"2016":29396,"2010":14972,"2017":136354,"2018":48697,"2019":44978,"2012":54070,"2020":89213,"2021":85570,"2022":49034,"2023":76925,"2024":75818,"2025":32977,"2004":22,"2003":211,"2002":450}},{"snapshot_date":"2025-07","composition":{"2005":10699,"2007":11858,"2008":25513,"2009":37219,"2006":6254,"2011":40589,"2013":20592,"2014":14447,"2015":22890,"2016":29238,"2010":14950,"2017":136300,"2018":48554,"2019":44888,"2012":54062,"2020":89067,"2021":85459,"2022":48965,"2023":76778,"2024":75473,"2025":35930,"2004":22,"2003":211,"2002":450}},{"snapshot_date":"2025-08","composition":{"2005":10699,"2007":11844,"2008":25462,"2009":36955,"2006":6254,"2011":40518,"2013":20457,"2014":14425,"2015":22809,"2016":29174,"2010":14906,"2017":136261,"2018":48540,"2019":44846,"2012":54022,"2020":88972,"2021":84949,"2022":48746,"2023":76487,"2024":75168,"2025":39378,"2004":22,"2003":211,"2002":450}},{"snapshot_date":"2025-09","composition":{"2005":10693,"2007":11841,"2008":25414,"2009":36912,"2006":6223,"2011":40432,"2013":20405,"2014":14395,"2015":22727,"2016":28894,"2010":14874,"2017":136220,"2018":48164,"2019":44345,"2012":53973,"2020":88807,"2021":81877,"2022":48341,"2023":76041,"2024":74576,"2025":44888,"2004":22,"2003":211,"2002":450}},{"snapshot_date":"2025-10","composition":{"2005":10677,"2007":11833,"2008":25189,"2009":36813,"2006":6195,"2011":40375,"2013":20347,"2014":14375,"2015":22561,"2016":28862,"2010":14854,"2017":136093,"2018":47992,"2019":44311,"2012":53957,"2020":88604,"2021":80322,"2022":48193,"2023":75293,"2024":72867,"2025":53114,"2002":442,"2004":17,"2003":46}},{"snapshot_date":"2025-11","composition":{"2005":10673,"2007":11780,"2008":25102,"2009":36633,"2006":6059,"2011":40175,"2013":20274,"2014":14359,"2015":22537,"2016":28752,"2010":14843,"2017":135910,"2018":47831,"2019":44191,"2012":53950,"2020":88251,"2021":79606,"2022":47944,"2023":74782,"2024":72354,"2025":59992,"2002":439,"2004":17,"2003":46}},{"snapshot_date":"2025-12","composition":{"2005":6078,"2007":9963,"2008":24669,"2009":34785,"2006":4411,"2011":39948,"2013":19504,"2014":13988,"2015":21873,"2016":28263,"2010":14549,"2017":134788,"2018":47273,"2019":42674,"2012":53465,"2020":83382,"2021":77625,"2022":47372,"2023":72787,"2024":70724,"2025":66882,"2002":439,"2004":17,"2003":46}},{"snapshot_date":"2026-01","composition":{"2005":6067,"2007":9953,"2008":24649,"2009":34693,"2006":4399,"2011":39886,"2013":19463,"2014":13972,"2015":21829,"2016":28262,"2010":14537,"2017":134734,"2018":47222,"2019":42563,"2012":53457,"2020":83215,"2021":76903,"2022":47319,"2023":72372,"2024":70327,"2025":66534,"2002":439,"2004":17,"2003":46,"2026":5958}},{"snapshot_date":"2026-02","composition":{"2005":6064,"2007":9946,"2008":24622,"2009":34684,"2006":4398,"2011":39882,"2013":19456,"2014":13935,"2015":21821,"2016":28172,"2010":14529,"2017":134717,"2018":46641,"2019":42547,"2012":53453,"2020":82838,"2021":76792,"2022":47279,"2023":72221,"2024":69905,"2025":66399,"2002":439,"2004":17,"2003":46,"2026":7958}},{"snapshot_date":"2026-03","composition":{"2005":6057,"2007":9938,"2008":24608,"2009":34566,"2006":4397,"2011":39765,"2013":19444,"2014":13906,"2015":21647,"2016":28145,"2010":14494,"2017":134676,"2018":46580,"2019":42499,"2012":53430,"2020":82576,"2021":76470,"2022":47222,"2023":72001,"2024":69743,"2025":66092,"2002":439,"2004":17,"2003":46,"2026":12114}},{"snapshot_date":"2026-04","composition":{"2005":6057,"2007":9933,"2008":24570,"2009":34442,"2006":4392,"2011":39360,"2013":19408,"2014":13899,"2015":21593,"2016":28127,"2010":14488,"2017":134598,"2018":46533,"2019":42465,"2012":53406,"2020":82479,"2021":76068,"2022":46950,"2023":71633,"2024":69500,"2025":65188,"2002":439,"2004":17,"2003":46,"2026":22321}},{"snapshot_date":"2026-05","composition":{"2005":6057,"2007":9932,"2008":24569,"2009":34416,"2006":4384,"2011":39224,"2013":19370,"2014":13881,"2015":21574,"2016":28123,"2010":14393,"2017":134591,"2018":46067,"2019":40932,"2012":53303,"2020":82388,"2021":75838,"2022":44333,"2023":71355,"2024":69295,"2025":64924,"2002":439,"2004":17,"2026":30358,"2003":46}},{"snapshot_date":"2026-06","composition":{"2005":6057,"2007":9932,"2008":24569,"2009":34416,"2006":4384,"2011":39224,"2013":19370,"2014":13881,"2015":21574,"2016":28123,"2010":14393,"2017":134591,"2018":46067,"2019":40932,"2012":53303,"2020":82388,"2021":75838,"2022":44333,"2023":71355,"2024":69295,"2025":64924,"2002":439,"2004":17,"2026":30450,"2003":46}},{"snapshot_date":"2026-07","composition":{"2022":43501,"2019":45949,"2016":25987,"2017":151227,"2021":74466,"2013":19859,"2009":34420,"2006":4413,"2024":68632,"2020":76376,"2010":14245,"2004":17,"2014":13329,"2018":41745,"2026":70897,"2012":37957,"2015":21555,"2011":39090,"2025":63843,"2002":437,"2005":6276,"2008":24423,"2003":46,"2007":9930,"2023":70571}},{"snapshot_date":"2026-08","composition":{"2005":6275,"2015":21542,"2020":76264,"2004":17,"2006":4411,"2021":74308,"2023":70194,"2013":19769,"2008":24408,"2011":39007,"2026":87600,"2012":37843,"2024":68078,"2007":9927,"2016":25976,"2002":437,"2010":14235,"2025":62771,"2019":45933,"2014":13310,"2018":41702,"2009":34158,"2017":151214,"2003":46,"2022":43342}},{"snapshot_date":"2026-09","composition":{"2005":6250,"2011":38848,"2024":66573,"2002":437,"2019":45866,"2021":73555,"2018":41611,"2026":120031,"2014":13256,"2022":43200,"2025":60364,"2023":69601,"2017":151103,"2006":4398,"2013":19693,"2007":9900,"2009":33880,"2008":24363,"2010":14215,"2004":17,"2012":37795,"2015":21494,"2003":46,"2016":25968,"2020":73745}},{"snapshot_date":"2026-10","composition":{"2008":24309,"2017":151086,"2021":73424,"2016":25957,"2004":17,"2024":65934,"2011":38841,"2014":13250,"2022":43155,"2019":45851,"2009":33856,"2025":58950,"2013":19682,"2002":437,"2015":21487,"2006":4391,"2020":73380,"2010":14214,"2023":69398,"2005":6249,"2012":37794,"2018":41594,"2007":9898,"2026":134661,"2003":46}}],"fossils":{"genesis":{"timestamp":1008690310,"file":"scipy_distutils/__init__.py","content":"\"\"\"scipy_distutils","year":"2001","commit":"f1a2d63","view_commit":"f1a2d6376c430f65550efa235209b86c1a0967e3","line":1},"survivor":{"timestamp":1017446578,"file":"numpy/lib/_polynomial_impl.py","content":"def poly(seq_of_zeros):","year":"2002","commit":"0562713","view_commit":"f9f1772ce010001208475f751d19253469788410","line":40}}}
```
#EF:data/processed/numpy_graph.json

#SF:data/processed/react_graph.json
```json
{"snapshots":[{"snapshot_date":"2013-06","composition":{"2013":49299}},{"snapshot_date":"2013-09","composition":{"2013":61256}},{"snapshot_date":"2013-12","composition":{"2013":130512}},{"snapshot_date":"2014-03","composition":{"2014":23020,"2013":123687}},{"snapshot_date":"2014-06","composition":{"2014":30244,"2013":122493}},{"snapshot_date":"2014-09","composition":{"2014":44148,"2013":120244}},{"snapshot_date":"2014-12","composition":{"2014":70090,"2013":114261}},{"snapshot_date":"2015-03","composition":{"2015":84107,"2014":67640,"2013":110637}},{"snapshot_date":"2015-06","composition":{"2015":103761,"2014":63060,"2013":107612}},{"snapshot_date":"2015-09","composition":{"2015":128842,"2014":61104,"2013":99577}},{"snapshot_date":"2015-12","composition":{"2014":65919,"2015":152156,"2013":97668}},{"snapshot_date":"2016-03","composition":{"2016":15687,"2013":97380,"2015":151704,"2014":59135}},{"snapshot_date":"2016-06","composition":{"2016":60253,"2014":58094,"2015":144933,"2013":92596}},{"snapshot_date":"2016-09","composition":{"2016":107146,"2014":56579,"2015":127449,"2013":90605}},{"snapshot_date":"2016-12","composition":{"2016":171100,"2014":53620,"2015":93767,"2013":87505}},{"snapshot_date":"2017-03","composition":{"2016":153719,"2017":40564,"2014":51722,"2015":90162,"2013":85813}},{"snapshot_date":"2017-06","composition":{"2016":112177,"2017":100865,"2014":49079,"2015":85364,"2013":80747}},{"snapshot_date":"2017-09","composition":{"2016":95520,"2017":170284,"2013":71880,"2015":78029,"2014":42959}},{"snapshot_date":"2017-12","composition":{"2016":32719,"2017":141395,"2013":4275,"2015":9115,"2014":3091}},{"snapshot_date":"2018-03","composition":{"2016":31430,"2017":132927,"2013":4240,"2015":8893,"2014":2840,"2018":29527}},{"snapshot_date":"2018-06","composition":{"2017":125268,"2013":4144,"2015":8742,"2014":2801,"2016":28845,"2018":50483}},{"snapshot_date":"2018-09","composition":{"2017":121416,"2013":4030,"2015":8679,"2014":2750,"2016":27784,"2018":89214}},{"snapshot_date":"2018-12","composition":{"2017":119427,"2013":4028,"2015":8663,"2014":2745,"2016":27687,"2018":110439}},{"snapshot_date":"2019-03","composition":{"2019":27130}},{"snapshot_date":"2019-06","composition":{"2017":117513,"2015":8651,"2016":26894,"2019":65595,"2018":88585,"2013":4006,"2014":2733}},{"snapshot_date":"2019-09","composition":{"2017":116862,"2016":26444,"2018":85418,"2013":4006,"2015":8633,"2014":2731,"2019":154937}},{"snapshot_date":"2019-12","composition":{"2017":115372,"2016":26181,"2018":80928,"2013":4002,"2015":8651,"2014":2731,"2019":178970}},{"snapshot_date":"2020-03","composition":{"2014":2625,"2017":112486,"2018":75209,"2015":8488,"2016":25817,"2013":3752,"2019":158285,"2020":42763}},{"snapshot_date":"2020-06","composition":{"2014":2635,"2017":111555,"2018":74018,"2015":8475,"2016":24821,"2013":3705,"2019":149673,"2020":109784}},{"snapshot_date":"2020-09","composition":{"2014":2109,"2017":109414,"2018":71448,"2015":8365,"2016":24599,"2013":3381,"2019":132660,"2020":140259}},{"snapshot_date":"2020-12","composition":{"2014":2109,"2017":106757,"2018":71579,"2015":8365,"2016":24570,"2013":3381,"2019":127258,"2020":182414}},{"snapshot_date":"2021-03","composition":{"2014":2109,"2017":106643,"2018":70556,"2013":3381,"2016":24558,"2019":122226,"2015":8363,"2020":172337,"2021":25608}},{"snapshot_date":"2021-06","composition":{"2014":2097,"2017":104705,"2013":3366,"2016":24421,"2018":64631,"2019":116232,"2015":8330,"2020":162219,"2021":70696}},{"snapshot_date":"2021-09","composition":{"2014":2047,"2017":104170,"2013":3347,"2016":24311,"2018":63965,"2019":114210,"2015":8185,"2020":154014,"2021":116867}},{"snapshot_date":"2021-12","composition":{"2014":2047,"2017":103766,"2013":3347,"2016":24244,"2018":63744,"2019":112942,"2015":8119,"2020":151144,"2021":136701}},{"snapshot_date":"2022-03","composition":{"2014":2036,"2017":103594,"2013":3347,"2016":24233,"2018":63532,"2019":107110,"2015":8093,"2020":148006,"2021":130244,"2022":24390}},{"snapshot_date":"2022-06","composition":{"2014":2036,"2017":103566,"2013":3343,"2016":24217,"2018":62376,"2019":105930,"2015":8081,"2020":146015,"2021":127435,"2022":49308}},{"snapshot_date":"2022-09","composition":{"2014":2036,"2017":102772,"2013":3343,"2016":24203,"2018":61129,"2019":100145,"2015":8069,"2020":139690,"2021":124157,"2022":81257}},{"snapshot_date":"2022-12","composition":{"2014":2030,"2017":101538,"2019":97170,"2018":59936,"2016":24147,"2013":3308,"2015":8036,"2020":119747,"2021":116918,"2022":90699}},{"snapshot_date":"2023-03","composition":{"2014":1943,"2017":97452,"2019":92352,"2018":57599,"2016":23525,"2013":3211,"2015":7685,"2020":98520,"2021":109360,"2022":74007,"2023":49082}},{"snapshot_date":"2023-06","composition":{"2014":1942,"2017":96874,"2019":90613,"2018":57140,"2016":23444,"2013":3203,"2015":7678,"2020":95367,"2021":105316,"2022":71043,"2023":71261}},{"snapshot_date":"2023-09","composition":{"2014":1942,"2017":96761,"2019":89688,"2018":56939,"2016":23437,"2013":3203,"2015":7678,"2020":94878,"2021":104279,"2022":70204,"2023":89080}},{"snapshot_date":"2023-12","composition":{"2023":322197,"2021":58572,"2022":9860}},{"snapshot_date":"2024-03","composition":{"2019":78286,"2021":98780,"2023":91993,"2020":89985,"2024":56403,"2017":92511,"2015":6865,"2016":21601,"2022":64120,"2018":52282,"2014":1611,"2013":2982}},{"snapshot_date":"2024-06","composition":{"2019":76480,"2021":109652,"2023":387233,"2020":86381,"2024":146685,"2014":1434,"2013":2827,"2015":6452,"2016":21191,"2017":91403,"2022":69399,"2018":51183}},{"snapshot_date":"2024-09","composition":{"2019":73735,"2021":106605,"2023":372743,"2020":84491,"2014":1434,"2013":2827,"2015":6451,"2024":207296,"2016":21079,"2017":91320,"2022":66008,"2018":50733}},{"snapshot_date":"2024-12","composition":{"2019":72870,"2021":105683,"2023":369720,"2020":83431,"2014":1424,"2024":235387,"2015":6410,"2016":21012,"2013":2798,"2017":91081,"2022":64957,"2018":49953}},{"snapshot_date":"2025-01","composition":{"2019":72002,"2021":105296,"2023":146990,"2020":81905,"2014":1412,"2024":228968,"2015":6345,"2016":20947,"2013":2794,"2017":90755,"2022":64653,"2018":48956,"2025":30519}},{"snapshot_date":"2025-02","composition":{"2019":70686,"2021":105236,"2023":145909,"2020":81740,"2014":1412,"2024":226795,"2015":6342,"2016":20947,"2013":2793,"2017":90723,"2022":64519,"2018":48860,"2025":43401}},{"snapshot_date":"2025-03","composition":{"2019":70527,"2021":105087,"2023":144980,"2020":81491,"2014":1412,"2024":221545,"2015":6342,"2016":20945,"2013":2793,"2017":90714,"2022":63742,"2018":48783,"2025":76771}},{"snapshot_date":"2025-04","composition":{"2021":103831,"2020":81428,"2023":143787,"2014":1412,"2015":6342,"2016":20945,"2013":2793,"2019":70455,"2017":90708,"2022":63508,"2018":48776,"2024":220565,"2025":94565}},{"snapshot_date":"2025-05","composition":{"2021":103778,"2020":81289,"2023":142803,"2014":1412,"2015":6342,"2016":20944,"2013":2793,"2019":70364,"2017":90703,"2022":63378,"2018":48755,"2024":218209,"2025":112418}},{"snapshot_date":"2025-06","composition":{"2021":103737,"2020":81261,"2023":142390,"2014":1412,"2015":6342,"2016":20941,"2013":2793,"2019":70223,"2017":90702,"2022":63159,"2018":48712,"2024":215908,"2025":137267}},{"snapshot_date":"2025-07","composition":{"2021":103393,"2020":81061,"2023":141863,"2014":1412,"2015":6335,"2016":20931,"2013":2793,"2019":69635,"2017":90691,"2022":62740,"2018":48349,"2024":212807,"2025":153709}},{"snapshot_date":"2025-08","composition":{"2021":103254,"2020":80847,"2023":140413,"2014":1412,"2015":6335,"2016":20931,"2013":2793,"2019":69501,"2017":90686,"2022":62013,"2018":48336,"2024":209381,"2025":185031}},{"snapshot_date":"2025-09","composition":{"2021":103075,"2020":80758,"2023":139985,"2014":1412,"2015":6335,"2016":20931,"2013":2793,"2019":69356,"2017":90685,"2022":61753,"2018":48330,"2024":208310,"2025":199691}},{"snapshot_date":"2025-10","composition":{"2021":103037,"2020":80677,"2023":139654,"2014":1412,"2015":6335,"2016":20931,"2013":2793,"2019":69273,"2017":90685,"2022":61695,"2018":48328,"2024":207461,"2025":209322}},{"snapshot_date":"2025-11","composition":{"2021":103016,"2020":80599,"2023":136907,"2014":1412,"2015":6335,"2016":20917,"2013":2793,"2019":69018,"2017":90653,"2022":61679,"2018":48295,"2024":205805,"2025":220640}},{"snapshot_date":"2025-12","composition":{"2021":103003,"2020":80579,"2023":136618,"2014":1412,"2015":4435,"2016":20917,"2013":2793,"2019":68969,"2017":90638,"2022":61658,"2018":48295,"2024":205455,"2025":226917}},{"snapshot_date":"2026-01","composition":{"2021":102930,"2020":80546,"2023":136222,"2014":1412,"2015":4434,"2016":20909,"2013":2793,"2019":68845,"2017":90635,"2022":61557,"2018":48216,"2024":203674,"2025":223569,"2026":19721}},{"snapshot_date":"2026-02","composition":{"2021":102920,"2020":80409,"2023":134346,"2014":1412,"2015":4434,"2016":20909,"2013":2792,"2019":68809,"2017":90635,"2022":61380,"2018":48216,"2024":195516,"2025":215579,"2026":33079}},{"snapshot_date":"2026-03","composition":{"2021":102785,"2020":80280,"2023":134230,"2014":1412,"2015":4434,"2016":20909,"2013":2792,"2019":68487,"2017":90631,"2022":61321,"2018":48110,"2024":195272,"2025":215130,"2026":38138}},{"snapshot_date":"2026-04","composition":{"2021":102512,"2020":79804,"2023":133999,"2014":1412,"2015":4434,"2016":20263,"2013":2792,"2019":68006,"2017":89470,"2022":61254,"2018":47423,"2024":194882,"2025":214773,"2026":45336}},{"snapshot_date":"2026-05","composition":{"2021":102167,"2020":79676,"2023":133880,"2014":1412,"2015":4434,"2016":20263,"2013":2792,"2019":67825,"2017":89432,"2022":61236,"2018":46997,"2024":194535,"2025":214162,"2026":48949}},{"snapshot_date":"2026-06","composition":{"2021":102167,"2020":79676,"2023":133880,"2014":1412,"2015":4434,"2016":20263,"2013":2792,"2019":67825,"2017":89432,"2022":61235,"2018":46997,"2024":194527,"2025":214155,"2026":49187}}],"fossils":{"genesis":{"timestamp":1369771850,"file":"vendor/jasmine/SpecView.js","content":"var jasmine = require(\"./jasmine\");","year":"2013","commit":"f8af932","view_commit":"f8af93237adaa7c02df9edcbfccd07e6fdaaa0ed","line":1},"survivor":{"timestamp":1369856771,"file":".editorconfig","content":"root = true","year":"2013","commit":"75897c2","view_commit":"main","line":2}}}
```
#EF:data/processed/react_graph.json

#SF:data/processed/zed_graph.json
```json
{"snapshots":[{"snapshot_date":"2021-03","composition":{"2021":25386}},{"snapshot_date":"2021-06","composition":{"2021":44898}},{"snapshot_date":"2021-09","composition":{"2021":76985}},{"snapshot_date":"2021-12","composition":{"2021":94004}},{"snapshot_date":"2022-03","composition":{"2022":388259,"2021":73693}},{"snapshot_date":"2022-06","composition":{"2021":51112,"2022":439377}},{"snapshot_date":"2022-09","composition":{"2021":47923,"2022":461990}},{"snapshot_date":"2022-12","composition":{"2022":491700,"2021":42941}},{"snapshot_date":"2023-03","composition":{"2022":476276,"2021":39796,"2023":50012}},{"snapshot_date":"2023-06","composition":{"2022":453854,"2021":36084,"2023":113735}},{"snapshot_date":"2023-09","composition":{"2022":444855,"2021":35315,"2023":201622}},{"snapshot_date":"2023-12","composition":{"2022":439861,"2021":34914,"2023":568503}},{"snapshot_date":"2024-03","composition":{"2022":411349,"2021":22893,"2023":147338,"2024":190862}},{"snapshot_date":"2024-06","composition":{"2024":309684,"2023":130767,"2022":66650,"2021":21876}},{"snapshot_date":"2024-09","composition":{"2024":441567,"2023":116364,"2022":61998,"2021":20941}},{"snapshot_date":"2024-12","composition":{"2024":522378,"2023":111939,"2022":58847,"2021":19618}},{"snapshot_date":"2025-01","composition":{"2024":473250,"2023":106560,"2022":56482,"2021":19030,"2025":87363}},{"snapshot_date":"2025-02","composition":{"2024":446129,"2023":104630,"2022":55702,"2021":18947,"2025":136428}},{"snapshot_date":"2025-03","composition":{"2024":420530,"2023":100255,"2022":53006,"2021":18700,"2025":231921}},{"snapshot_date":"2025-04","composition":{"2024":406104,"2023":98899,"2022":51575,"2021":18379,"2025":295582}},{"snapshot_date":"2025-05","composition":{"2024":389392,"2023":97957,"2022":51081,"2021":18342,"2025":383458}},{"snapshot_date":"2025-06","composition":{"2024":382249,"2023":96914,"2022":50497,"2021":18310,"2025":435377}},{"snapshot_date":"2025-07","composition":{"2024":371286,"2023":96087,"2022":50139,"2021":18028,"2025":505575}},{"snapshot_date":"2025-08","composition":{"2024":342521,"2023":94193,"2022":49279,"2021":17791,"2025":587254}},{"snapshot_date":"2025-09","composition":{"2024":323240,"2023":89361,"2022":48441,"2021":17312,"2025":647226}},{"snapshot_date":"2025-10","composition":{"2024":314037,"2022":47531,"2023":87171,"2021":16776,"2025":785370}},{"snapshot_date":"2025-11","composition":{"2024":308411,"2022":46995,"2023":85882,"2021":16515,"2025":829239}},{"snapshot_date":"2025-12","composition":{"2024":303566,"2022":46561,"2023":85007,"2021":16345,"2025":878630}},{"snapshot_date":"2026-01","composition":{"2024":296206,"2022":46183,"2023":83015,"2021":16051,"2025":833257,"2026":149418}},{"snapshot_date":"2026-02","composition":{"2024":287167,"2022":44769,"2023":81769,"2021":15713,"2025":798501,"2026":281147}},{"snapshot_date":"2026-03","composition":{"2024":272137,"2022":44357,"2023":80746,"2021":15498,"2025":765181,"2026":418263}},{"snapshot_date":"2026-04","composition":{"2024":267663,"2022":43488,"2023":78982,"2021":15278,"2025":743892,"2026":530604}},{"snapshot_date":"2026-05","composition":{"2024":262526,"2022":41738,"2023":77867,"2021":15214,"2025":684322,"2026":641873}},{"snapshot_date":"2026-06","composition":{"2024":261896,"2022":41413,"2023":77655,"2021":15202,"2025":665037,"2026":671787}},{"snapshot_date":"2026-07","composition":{"2021":15200,"2025":610019,"2023":69628,"2026":859643,"2022":40451,"2024":226993}},{"snapshot_date":"2026-08","composition":{"2022":40104,"2026":940259,"2021":15104,"2025":603656,"2024":225047,"2023":69402}},{"snapshot_date":"2026-09","composition":{"2025":594124,"2024":222110,"2022":39169,"2026":1061971,"2023":69038,"2021":15070}},{"snapshot_date":"2026-10","composition":{"2024":219720,"2026":1157988,"2022":38937,"2023":68493,"2021":14903,"2025":587679}}],"fossils":{"genesis":{"timestamp":1613840554,"file":".gitignore","content":"/target","year":"2021","commit":"b400449","view_commit":"b400449a58507cca1fa007197929c2cfd6beabbe","line":1},"survivor":{"timestamp":1613840554,"file":"Cargo.lock","content":"# This file is automatically @generated by Cargo.","year":"2021","commit":"b400449","view_commit":"347f171a3fd00a3b672382d78348b37bd969d17c","line":1}}}
```
#EF:data/processed/zed_graph.json

#SF:data/raw/claude-code_fossils.json
```json
{"genesis":{"timestamp":1740245022,"file":".devcontainer/Dockerfile","content":"FROM node:20","year":"2025","commit":"bd5ca70","view_commit":"bd5ca708adf82c4b81857abf40fe36d9d9cc3d1c","line":1},"survivor":{"timestamp":1740245022,"file":".devcontainer/Dockerfile","content":"FROM node:20","year":"2025","commit":"bd5ca70","view_commit":"318b7e6ac4e726e88a4ad326214866a93c373b1b","line":1}}
```
#EF:data/raw/claude-code_fossils.json

#SF:data/raw/langchain_fossils.json
```json
{"genesis":{"timestamp":1666648275,"file":".flake8","content":"[flake8]","year":"2022","commit":"18aeb72","view_commit":"18aeb720126a68201c7e3b5a617139c27c779496","line":1},"survivor":{"timestamp":1666648275,"file":".github/workflows/_lint.yml","content":"jobs:","year":"2022","commit":"18aeb72","view_commit":"8d34066f4249578bda025eb80c0c146e89016544","line":33}}
```
#EF:data/raw/langchain_fossils.json

#SF:data/raw/numpy_fossils.json
```json
{"genesis":{"timestamp":1008690310,"file":"scipy_distutils/__init__.py","content":"\"\"\"scipy_distutils","year":"2001","commit":"f1a2d63","view_commit":"f1a2d6376c430f65550efa235209b86c1a0967e3","line":1},"survivor":{"timestamp":1017446578,"file":"numpy/lib/_polynomial_impl.py","content":"def poly(seq_of_zeros):","year":"2002","commit":"0562713","view_commit":"f9f1772ce010001208475f751d19253469788410","line":40}}
```
#EF:data/raw/numpy_fossils.json

#SF:data/raw/react_fossils.json
```json
{"genesis":{"timestamp":1369771850,"file":"vendor/jasmine/SpecView.js","content":"var jasmine = require(\"./jasmine\");","year":"2013","commit":"f8af932","view_commit":"f8af93237adaa7c02df9edcbfccd07e6fdaaa0ed","line":1},"survivor":{"timestamp":1369856771,"file":".editorconfig","content":"root = true","year":"2013","commit":"75897c2","view_commit":"main","line":2}}
```
#EF:data/raw/react_fossils.json

#SF:data/raw/zed_fossils.json
```json
{"genesis":{"timestamp":1613840554,"file":".gitignore","content":"/target","year":"2021","commit":"b400449","view_commit":"b400449a58507cca1fa007197929c2cfd6beabbe","line":1},"survivor":{"timestamp":1613840554,"file":"Cargo.lock","content":"# This file is automatically @generated by Cargo.","year":"2021","commit":"b400449","view_commit":"347f171a3fd00a3b672382d78348b37bd969d17c","line":1}}
```
#EF:data/raw/zed_fossils.json

#SF:data/state/claude-code_state.json
*File skipped: size (102.9 KB) exceeds limit (100 KB)*
#EF:data/state/claude-code_state.json

#SF:data/state/fastapi_state.json
*File skipped: size (106.4 KB) exceeds limit (100 KB)*
#EF:data/state/fastapi_state.json

#SF:data/state/langchain_state.json
*File skipped: size (233.0 KB) exceeds limit (100 KB)*
#EF:data/state/langchain_state.json

#SF:data/state/numpy_state.json
*File skipped: size (191.7 KB) exceeds limit (100 KB)*
#EF:data/state/numpy_state.json

#SF:data/state/react_state.json
*File skipped: size (807.3 KB) exceeds limit (100 KB)*
#EF:data/state/react_state.json

#SF:data/state/zed_state.json
*File skipped: size (261.8 KB) exceeds limit (100 KB)*
#EF:data/state/zed_state.json

#SF:DESIGN.md
```md
---
name: Ship of Theseus
description: Visualizing codebase entropy through the Ship of Theseus paradox
colors:
  abyss: "oklch(2.5% 0.005 260)"
  surface: "oklch(7% 0.008 260)"
  surface-raised: "oklch(10% 0.01 260)"
  seafoam: "oklch(68% 0.14 195)"
  nebula: "oklch(52% 0.22 285)"
  ember: "oklch(72% 0.16 65)"
  ice: "oklch(96% 0.003 255)"
  mist: "oklch(65% 0.015 255)"
  frost: "oklch(45% 0.015 255)"
  border: "oklch(20% 0.01 260 / 0.4)"
  border-hover: "oklch(35% 0.02 260 / 0.5)"
  error-bg: "oklch(20% 0.08 25 / 0.3)"
  error-text: "oklch(70% 0.12 25)"
typography:
  display:
    fontFamily: "'Playfair Display', Georgia, serif"
    fontSize: "clamp(2.5rem, 6vw, 4rem)"
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: "-0.02em"
  title:
    fontFamily: "'Playfair Display', Georgia, serif"
    fontSize: "clamp(1.5rem, 3vw, 2.2rem)"
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: "normal"
  body:
    fontFamily: "'JetBrains Mono', 'SF Mono', 'Cascadia Code', monospace"
    fontSize: "0.9rem"
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: "'JetBrains Mono', 'SF Mono', 'Cascadia Code', monospace"
    fontSize: "0.7rem"
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: "0.1em"
    textTransform: "uppercase"
  mono:
    fontFamily: "'JetBrains Mono', 'SF Mono', 'Cascadia Code', monospace"
    fontSize: "0.85rem"
    fontWeight: 400
    lineHeight: 1.5
rounded:
  sm: "0.5rem"
  md: "1rem"
  lg: "1.5rem"
  xl: "2rem"
  full: "9999px"
spacing:
  xs: "0.5rem"
  sm: "1rem"
  md: "1.5rem"
  lg: "2rem"
  xl: "3rem"
  xxl: "4rem"
components:
  button-active:
    backgroundColor: "{colors.seafoam}"
    textColor: "{colors.abyss}"
    rounded: "{rounded.sm}"
    padding: "0.4rem 1rem"
  button-default:
    backgroundColor: "transparent"
    textColor: "{colors.mist}"
    rounded: "{rounded.sm}"
    padding: "0.4rem 1rem"
  insight-card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ice}"
    rounded: "{rounded.xl}"
    padding: "2.5rem"
  glass-panel:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ice}"
    rounded: "{rounded.xl}"
    padding: "2.5rem"
  badge:
    backgroundColor: "oklch(100% 0 0 / 0.03)"
    textColor: "{colors.mist}"
    rounded: "{rounded.full}"
    padding: "0.4rem 0.9rem"
  selector-pill:
    backgroundColor: "oklch(100% 0 0 / 0.05)"
    rounded: "{rounded.full}"
    padding: "0.5rem"
  fossil-card:
    backgroundColor: "oklch(100% 0 0 / 0.02)"
    textColor: "{colors.ice}"
    rounded: "{rounded.lg}"
    padding: "1.5rem 2rem"
  pill-small:
    backgroundColor: "oklch(100% 0 0 / 0.05)"
    rounded: "{rounded.md}"
    padding: "0.25rem"
  code-block:
    backgroundColor: "oklch(0% 0 0 / 0.4)"
    rounded: "{rounded.md}"
    padding: "0.6rem 1rem"
  tooltip:
    backgroundColor: "oklch(2.5% 0.005 260 / 0.98)"
    rounded: "{rounded.md}"
    padding: "1.75rem"
---
# Design System: Ship of Theseus
## 1. Overview
**Creative North Star: "The Observatory"**
The Observatory is a place of patient observation. You stand at the instrument, peering through the lens at something vast and slow-moving: the evolution of a codebase across years. The interface around you recedes. The data is the view. Every element is designed to keep you in that state of focused attention.
This system is dark not because tools look cool in dark mode, but because the scene demands it: a developer late at night, studying the strata of their repository on a large monitor in a dim room. The dark is planetarium dark, not nightclub dark. Surfaces are distinguished by tonal layering, not blurs or shadows. The palette is restrained by default, with a single seafoam accent providing navigational and interactive signal.
This system explicitly rejects glassmorphism, gradient text, neon-on-black cyberpunk aesthetics, and generic SaaS dashboard conventions.
### Key Characteristics:
- Dark tonal surfaces with subtle light steps for hierarchy
- One accent color (seafoam) for active and interactive elements
- Serif display for narrative weight, monospace body for technical precision
- Flat with tonal layering; no shadows, no blur
- Sharp, responsive state transitions
- Planetarium atmosphere, not dashboard utility
## 2. Colors
The palette is dark with restrained chroma. Neutrals are tinted subtly toward a cool blue hue (chroma 0.005-0.01). The single accent carries the full interactive burden: active buttons, metric highlights, links.
### Primary
- **Seafoam** (oklch(68% 0.14 195)): The single accent. Active button states, metric values, philosophy links, help icon hover, year labels. Used sparingly; its rarity is what gives it weight.
### Secondary
- **Nebula** (oklch(52% 0.22 285)): Secondary signal. The milestone marker star, gradient hints in fossil cards. Rare.
### Tertiary
- **Ember** (oklch(72% 0.16 65)): Tertiary accent. Commit hash badges and fossil year highlights for warmth.
### Neutral
- **Abyss** (oklch(2.5% 0.005 260)): Primary background. The full-canvas ground.
- **Surface** (oklch(7% 0.008 260)): Card and panel background. The raised layer.
- **Surface-raised** (oklch(10% 0.01 260)): Hovered or interactive container state.
- **Ice** (oklch(96% 0.003 255)): Primary text color. High-emphasis content.
- **Mist** (oklch(65% 0.015 255)): Secondary text, labels, muted content.
- **Frost** (oklch(45% 0.015 255)): Tertiary text, placeholder, disabled.
- **Border** (oklch(20% 0.01 260 / 0.4)): Default dividers and container borders.
- **Border-hover** (oklch(35% 0.02 260 / 0.5)): Hovered container borders.
### Named Rules
**The Observatory Dimming Rule.** Chroma decreases as lightness approaches 0 or 100. High-chroma colors at extreme lightness values look garish on a dark canvas. Seafoam at oklch(68% 0.14) is the brightest and most saturated point; nothing exceeds it.
**The One Accent Rule.** Seafoam is the only saturated accent. Purple and orange are used for data differentiation only (chart layers, fossil tags), never for navigation or interactive signal.
## 3. Typography
**Display Font:** Playfair Display (Georgia, serif fallback)
**Body Font:** JetBrains Mono (SF Mono, Cascadia Code fallback)
**Label/Mono Font:** JetBrains Mono (SF Mono, Cascadia Code fallback)
**Character:** The pairing is deliberate: serif for philosophy and narrative weight, monospace for data and engineering precision. The serif is warm and classical; the mono is technical and sharp. They coexist without compromise, each owning its domain.
### Hierarchy
- **Display** (Bold 700, clamp(2.5rem, 6vw, 4rem), 1.1): The main title. Hero only. One line maximum. Solid color, never gradient.
- **Title** (Semibold 600, clamp(1.5rem, 3vw, 2.2rem), 1.2): Section headings, narrative titles, fossil section headings.
- **Body** (Regular 400, 0.9rem, 1.6): All reading text, tooltip content, card descriptions. Capped at 65-75ch.
- **Label** (Medium 500, 0.7rem, 1.4, uppercase, 0.1em letter-spacing): Control labels, card titles, legend items, badge text.
- **Mono** (Regular 400, 0.85rem, 1.5): Code blocks, fossil code content, axis labels, metric values.
## 4. Elevation
This system uses tonal layering, not shadows or blur. Depth is conveyed purely by lightness steps: background (abyss) sits below surface, which sits below surface-raised. There are no box shadows, no backdrop filters. The absence of shadows is deliberate: it keeps the interface quiet and reduces visual noise, letting the data layers in the chart command attention.
### Tonal Layers
- **Depth 0** (abyss): Full-canvas background.
- **Depth 1** (surface): Cards, panels, container backgrounds.
- **Depth 2** (surface-raised): Hovered containers, focused controls, the tooltip backdrop.
### Named Rules
**The Flat-By-Default Rule.** No surface casts a shadow at rest. The only depth cue is tonal. Hovered elements may shift up one tonal layer or translate upward by 2-4px, but they never grow a shadow.
## 5. Components
### Buttons (Repo Selector, Mode/Scale Toggles)
- **Shape:** Sharply curved corners (0.5rem).
- **Default:** Transparent background, mist text color. Blends into the surface.
- **Active:** Seafoam background, abyss text color, no shadow. The color switch is the signal.
- **Hover:** Text transitions to ice (from mist). Active state text uses abyss (white on seafoam).
- **Transition:** 0.2s ease-out on background-color + color.
### Chips (Selector Pills)
- **Not used as standalone chips.** The selector-pill is a group container (full border-radius, dark surface). Buttons sit inside it as described above.
### Cards / Containers (Glass Panels, Insight Cards, Info Cards)
- **Corner Style:** Generous curve (2rem).
- **Background:** Surface tonal layer (oklch(7% 0.008 260)).
- **Shadow Strategy:** None. Flat by default.
- **Border:** 1px solid border color. On hover, border transitions to border-hover.
- **Internal Padding:** 2.5rem (insight card), 1.5rem (info card), 3rem (fossil finder).
- **Hover:** Container translates up 4-8px with same easing, border color shifts to border-hover.
### Inputs / Fields
- None in current scope. The chart interaction is pointer-based, not form-driven.
### Navigation
- Not applicable. Single-page application with no navigation chrome. The repo selector bar serves as navigation.
### Fossil Cards
- **Corner Style:** Curved corners (1.5rem).
- **Background:** Slightly transparent (oklch(100% 0 0 / 0.02)).
- **Border:** 1px solid subtle white (rgba(255,255,255,0.1)). On hover, border shifts toward seafoam.
- **Hover:** 4px upward translate, seafoam glow via box-shadow (no blur backdrop).
- **Padding:** 1.5rem top/bottom, 2rem sides.
### Tooltip (Chart Hover)
- **Background:** Near-opaque abyss (oklch(2.5% 0.005 260 / 0.98)).
- **Border:** 1px solid border color.
- **Corner Style:** 1.25rem.
- **Padding:** 1.75rem.
- **Width:** Minimum 340px.
- **Shadow:** Strong diffuse shadow (box-shadow, not backdrop-filter) for separation from the chart.
### Code Block (Fossil Content)
- **Background:** Near-black (oklch(0% 0 0 / 0.4)).
- **Border:** 1px solid border color.
- **Corner Style:** 0.75rem.
- **Font:** Mono, 0.85rem.
- **Prefix:** Seafoam `>` character (opacity 0.5).
### Badge (Author Badge)
- **Shape:** Full pill (9999px).
- **Background:** Near-white at 3% opacity.
- **Border:** 1px solid border color.
- **Text:** Mist, uppercase, 0.6rem, letter-spacing 0.15em.
- **Hover:** Background intensifies, border lightens, text shifts to ice.
## 6. Do's and Don'ts
### Do:
- **Do** use tonal layering for depth: abyss, surface, surface-raised. No shadows, no blurs.
- **Do** use seafoam as the single interactive accent. Its rarity is the source of its signal.
- **Do** use Playfair Display for narrative, JetBrains Mono for data. Never mix them in the same element.
- **Do** use solid text colors. The main title must never use gradient text.
- **Do** use the flat-by-default rule. Surfaces sit flat until hovered.
- **Do** cap body text at 65-75 characters per line.
- **Do** use ease-out (quart or quint) for transitions. No bounce, no elastic.
### Don't:
- **Don't** use glassmorphism. No backdrop-filter: blur on any surface. The planetarium is not a kaleidoscope.
- **Don't** use gradient text (background-clip: text with gradient). The title is one solid color.
- **Don't** use side-stripe borders. No border-left or border-right over 1px as decorative accent.
- **Don't** replicate the hero-metric template (big number, small label, gradient accent).
- **Don't** create identical card grids with icon + heading + text patterns.
- **Don't** use cyberpunk or hacker aesthetics. No neon-on-black, no glowing borders, no scanlines.
- **Don't** use generic AI slop patterns. If it looks like it was templated, redesign it.
- **Don't** use em dashes. Use commas, colons, or periods.
- **Don't** use `#000` or `#fff`. Tint every neutral toward cool blue (chroma 0.005-0.01).
- **Don't** animate CSS layout properties. Use transform and opacity only.
```
#EF:DESIGN.md

#SF:docs/ARCHITECTURE.md
```md
# Architecture & internals
The project has a Python script to generate data and a web frontend to display it. They communicate via static JSON files.
This setup allows the site to be hosted on static platforms like GitHub Pages.
## The data pipeline (`analyse_repository.py`)
The data generator runs `git` shell commands directly instead of using Python libraries like `GitPython` or `pygit2`. This is significantly faster because the native `git` binary is optimized in C.
### Incremental snapshot generation
The script needs snapshots of the codebase over time. Rather than parsing every commit, it works incrementally.
```mermaid
flowchart TD
    A[Start: read `theseus.config.json`] --> B{Has Data File?}
    B -- No --> C[Full Clone & 1st Commit]
    B -- Yes --> D[Look at Last Snapshot Date]
    D --> E[Is Last Snapshot < Current Period?]
    E -- Yes --> F[Clone & Jump to Next Period]
    E -- No --> G[Skip: Up to Date]
    C --> H[Run Git Blame Parallel]
    F --> H
    H --> I[Count Lines by Authorship Year]
    I --> J[Append Snapshot to JSON]
```
### Git blame parallelization
When checking out a specific month's commit, the script runs `git blame` on every tracked file.
1. **ls-files filter:** Runs `git ls-files` to get only tracked text files.
2. **ThreadPool execution:** Uses multiple workers to run `git blame --line-porcelain` concurrently.
3. **Regex extraction:** Extracts UNIX timestamps from the porcelain output and groups them by year.
## Fossil extraction (`add_fossils.py`)
Fossils are pointers to the oldest lines of code. They are calculated independently so they don't slow down the main pipeline.
```mermaid
stateDiagram-v2
    direction LR
    [*] --> ReadManifest
    state "Fossil Extractor" as extractor {
        GenesisFossil: Historical Genesis
        SurvivorFossil: Living Survivor
        GenesisFossil --> SortCommits
        SortCommits --> ExtractFirstLineFromOldestCommit
        SurvivorFossil --> CheckoutHEAD
        CheckoutHEAD --> FindOldestStillAlive
    }
    ReadManifest --> extractor
    extractor --> AppendMetadataJSON
```
### Historical (Genesis) protocol
Repositories imported from SVN or Mercurial often have inaccurate committer timestamps. We resolve this by running `git log --all --pretty=format:%H %at` to sort commits by `author-time`, finding the absolute oldest commit. We then use `git diff-tree` to find files added in this commit and `git show` to directly extract the first line of code pushed to the history, avoiding the overhead of checking out the working tree or running `git blame`.
### Living (Survivor) protocol
This runs strictly on the default branch `HEAD`. It recursively blames the latest state of the codebase to find the oldest line still in use. This value shifts as old code gets refactored out.
## Data delivery via UI (`app.js`)
The frontend uses Vanilla JavaScript without a build system to keep the repository simple.
The UI fetches `theseus.config.json` via the browser Fetch API, builds a repository selection grid, and loads the corresponding `data/{repo}_data.json` when a user selects a repository.
```mermaid
sequenceDiagram
    participant Browser
    participant app.js
    participant config.json
    participant data.json
    Browser->>app.js: Load index.html
    app.js->>config.json: fetch("theseus.config.json")
    config.json-->>app.js: Returns [{repo1}, {repo2}]
    app.js->>Browser: Renders UI Selection Grid
    Browser->>app.js: Click Repo 1
    app.js->>Browser: Shows CSS Skeleton Loader Overlay
    app.js->>data.json: fetch("data/repo1_data.json")
    data.json-->>app.js: Loads Timeseries + Fossils
    app.js->>Browser: Computes D3/DOM Chart & Hides Skeleton
```
```
#EF:docs/ARCHITECTURE.md

#SF:docs/CONFIGURATION.md
```md
# Configuration guide
The Python backend and the JavaScript frontend both read from `theseus.config.json` to determine which repositories to analyze and display.
## Base schema (`theseus.config.json`)
```json
{
  "dataDir": "./data",
  "repositories": [
    {
      "name": "react",
      "repo": "facebook/react",
      "description": "A JavaScript library for building user interfaces",
      "milestones": [
        { "date": "2013-05", "title": "Open Source", "description": "React is released." }
      ]
    }
  ]
}
```
### Global settings
* `dataDir` *(string)*: The relative path where the Python script saves JSON files. The frontend uses this to fetch data. Default is `"./data"`.
### Repositories array
The `repositories` array takes objects with the following keys:
| Key | Type | Description | Example |
| :--- | :---: | :--- | :--- |
| `name` | *String* | A unique identifier used for the repo slug (`--repo NAME`) and filenames. Must be kebab-case. | `"django"` |
| `repo` | *String* | The GitHub repository namespace (resolves to `https://github.com/owner/repo.git`). | `"django/django"` |
| `description` | *String* | A short subheading clarifying the project's purpose. | `"The web framework for perfectionists with deadlines."` |
| `milestones` | *Array* | An optional list of events to display on the timeline. | `[{"date": "2024-01", "title": "Launch"}]` |
## Milestone structure
Objects in the `milestones` array use these properties:
| Key | Type | Description | Example |
| :--- | :---: | :--- | :--- |
| `date` | *String* | The date in `YYYY-MM` format. | `"2024-06"` |
| `title` | *String* | The event name shown in tooltips. | `"Monorepo Migration"` |
| `description` | *String* | A short explanation of the event. | `"Unified all integrations into a single repository."` |
## Adding a new repository
Add this block to the `repositories` array in `theseus.config.json`:
```json
    {
      "name": "REPO-NAME",
      "description": "Short description displayed on the dashboard",
      "repo": "OWNER/REPO-SLUG",
      "milestones": [
        {
          "date": "YYYY-MM",
          "title": "Brief milestone title",
          "description": "Optional longer description"
        }
      ]
    }
```
Run the pipeline to generate the data:
```bash
python -m scripts.run_pipeline --repo REPO-NAME
```
This command clones the repository, runs the snapshot analysis, extracts the fossils, and writes two files:
- `data/raw/{name}_data.json` — raw data with per-file blame metadata.
- `data/processed/{name}_graph.json` — graph data formatted for the frontend.
The frontend automatically detects the new data in `data/processed/`.
> [!NOTE]
> Data filenames are derived directly from the `name` field. You do not need to specify file paths manually in the configuration.
> [!CAUTION]
> Do not modify the output data in `data/` manually. Doing so corrupts the incremental snapshot cache, forcing a full re-analysis.
```
#EF:docs/CONFIGURATION.md

#SF:docs/DEVOPS.md
```md
# DevOps and CI/CD
The system uses GitHub Actions to run monthly updates on the configured repositories.
## The GitHub Actions workflow (`.github/workflows/theseus-engine.yml`)
The primary workflow generates incremental JSON snapshots every month and commits any changes back to the repository.
```mermaid
journey
    title Monthly Pipeline Action execution
    section Bootstrapping
      Discover Configured Repositories: 5: GitHub Actions
      Checkout Specific Repositories: 3: Python
    section Analysis (run_pipeline.py)
      Perform Incremental Snapshot: 4: Python
      Update Survivor Fossils: 3: Python
      Clean & Minify data payloads: 4: Python
    section Persistence
      Build PR Body & Validate: 5: Python
      Commit Diff Data: 5: git config user.name "github-actions[bot]"
      Create Pull Request: 5: GitHub CLI (gh pr)
```
### 1. `run_pipeline.py`
The workflow orchestrates analysis across all configured repositories in a matrix job by calling `run_pipeline.py --update-survivor`. This script manages the three pipeline stages: incremental snapshot analysis, survivor fossil extraction, and payload cleanup.
### 2. Updating Survivor Fossils
Genesis fossils rarely change because they point to the very first commit. The UI primarily tracks the "Living Fossil," which moves when old code is deleted.
To save processing time during CI, the Action runs the pipeline with the `--update-survivor` flag, updating the `view_commit` tip to track code changes without re-evaluating the entire history.
### 3. Committing updates
After the pipeline runs across all repositories, the `create-pr` job downloads the combined data artifacts and checks if any files have changed.
If there are modifications, the GitHub Actions bot commits the new JSON payloads to a branch (`chore/monthly-data-update`) and automatically opens or updates a Pull Request to `main`.
> [!TIP]
> Ensure the Action has Write permissions in the repository settings: `Settings -> Actions -> General -> Workflow permissions -> Read and write permissions`. Otherwise, the PR creation attempt will return an `HTTP 403` error and fail silently.
## The GitHub Actions workflow (`.github/workflows/update-fossils.yml`)
An additional manual workflow to force-update fossils via `workflow_dispatch`. It runs `add_fossils.py` (which auto-detects and backfills Genesis/Survivor fossils) and `cleanup_data.py`, then commits changes directly to `chore/fossil-update`.
```
#EF:docs/DEVOPS.md

#SF:docs/internals/benchmark_pipeline.py
```python
import json
import os
import sys
import time
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))
from scripts.analyse_repository import (analyze_single_snapshot,
                                        ensure_repo_ready,
                                        get_snapshot_periods)
def format_bytes(size):
    for unit in ["B", "KB", "MB", "GB"]:
        if size < 1024.0:
            return f"{size:.2f} {unit}"
        size /= 1024.0
def run_benchmark():
    repo_slug = "anthropics/claude-code"
    repo_name = "claude-code"
    temp_repo_path = "../temp_workdir_benchmark"
    print(f"--- Benchmarking pipeline on {repo_name} ---")
    ensure_repo_ready(repo_slug, repo_name, temp_repo_path)
    periods = get_snapshot_periods(temp_repo_path)
    if not periods:
        print("No periods found.")
        return
    print(
        f"Found {len(periods)} snapshots. Benchmarking the first 3 (1 full, 2 incremental)...\n"
    )
    prev_file_data = None
    for i in range(3):
        period, commit = periods[i]
        print(f"[{i+1}/3] Profiling Snapshot: {period} (Commit: {commit[:7]})")
        mode = "FULL BLAME" if prev_file_data is None else "INCREMENTAL BLAME"
        t0 = time.perf_counter()
        distribution, file_compositions = analyze_single_snapshot(
            temp_repo_path, commit, prev_file_data
        )
        t1 = time.perf_counter()
        elapsed = t1 - t0
        total_lines = sum(distribution.values())
        print(f"  Mode: {mode}")
        print(f"  Time: {elapsed:.2f} seconds")
        print(f"  Lines processed: {total_lines}")
        print(f"  Speed: {(total_lines / elapsed) if elapsed > 0 else 0:.0f} lines/sec")
        comp_size = len(json.dumps(distribution).encode("utf-8"))
        file_comp_size = len(json.dumps(file_compositions).encode("utf-8"))
        print(f"  Data Storage:")
        print(f"    Aggregated Composition Size: {format_bytes(comp_size)}")
        print(f"    File Compositions Size:      {format_bytes(file_comp_size)}")
        print(f"    (Bloat factor: {file_comp_size/comp_size:.1f}x)\n")
        prev_file_data = (commit, file_compositions)
if __name__ == "__main__":
    run_benchmark()
```
#EF:docs/internals/benchmark_pipeline.py

#SF:docs/internals/journal.md
```md
# Project Journal
## Goal: Update Open Graph (Social Preview) Image
**Timestamp:** 2026-07-25T13:46:44+05:30
**What did we do:**
We updated the `og:image` and `twitter:image` meta tags in `index.html`. We changed the image paths from the old `theseus-og-picture.png` to the new `assets/og.webp` file.
**Why did we choose to do that:**
This was done so that whenever the project link is shared on platforms like X (Twitter) or Facebook, the new updated graphic is displayed in the link preview card instead of the old one.
## Goal: SEO Optimization & Domain Correction
**Timestamp:** 2026-07-25T13:48:25+05:30 & 2026-07-25T13:57:25+05:30
**What did we do:**
We reviewed the existing SEO setup (which already had good basics) and discovered that the absolute links were pointing to the wrong domain (`theseus.sayyedasif.com`). We replaced all instances of that old domain with the actual Cloudflare hosting domain (`theseus.asifdotexe.workers.dev`) across `index.html` (canonical, og:url, schema URL), `robots.txt`, and `sitemap.xml`.
**Why did we choose to do that:**
Having the wrong domain in canonical tags and sitemaps confuses search engines and can cause them to drop the site from indexing. Additionally, the social preview images wouldn't load if the absolute URL pointed to a domain where the images weren't actually hosted.
## Goal: Debugging 404 Error on Cloudflare Deployment
**Timestamp:** 2026-07-25T14:00:06+05:30 & 2026-07-25T14:32:58+05:30
**What did we do:**
We investigated why visiting `assets/og.webp` and `/data/` on the live Cloudflare site returned HTTP 404 errors. We identified that `og.webp` was an untracked local file that hadn't been committed to Git or deployed yet. We also verified that visiting the root `/data/` directory fails by design, but accessing a specific file like `/data/processed/react_graph.json` works perfectly.
**Why did we choose to do that:**
To clear up confusion regarding how web servers behave. Servers (like Cloudflare Workers) disable directory listings for security reasons, so visiting a folder without an `index.html` will always 404. Furthermore, the server cannot serve files that haven't been pushed to the remote build pipeline.
## Goal: Advanced Technical SEO Upgrades
**Timestamp:** 2026-07-25T15:06:13+05:30
**What did we do:**
- Created a Web App Manifest (`manifest.json`).
- Added `<link rel="manifest">` and Apple Touch icons to `index.html`.
- Added a `<link rel="preload">` tag for `style.css`.
- Added a `<noscript>` tag block summarizing the tool.
- Expanded the existing JSON-LD script from just `WebApplication` to also include a `SoftwareSourceCode` schema.
**Why did we choose to do that:**
We added the Web App Manifest to make the site mobile-friendly and improve Lighthouse scores. Preloading the CSS improves Core Web Vitals by forcing the browser to load styles faster. The `<noscript>` tag ensures that search engine crawlers that do not execute JavaScript can still read text explaining what the site is. The `SoftwareSourceCode` schema explicitly tells Google that this is an open-source developer tool.
## Goal: Generative Engine Optimization (GEO)
**Timestamp:** 2026-07-25T15:24:01+05:30
**What did we do:**
- Added a "TL;DR" summary text to the top of the webpage.
- Added a visible "Last Updated" timestamp to the UI next to the author badge.
- Added a Frequently Asked Questions (FAQ) section at the bottom of the page.
- Injected `FAQPage` structured data into the JSON-LD script.
- Added the author's `jobTitle` ("Data Scientist") and a `dateModified` field to the schema.
- Explicitly allowed AI crawlers (`GPTBot`, `Claude-Web`, `PerplexityBot`, `OAI-SearchBot`) in the `robots.txt` file.
**Why did we choose to do that:**
GEO makes the site highly attractive to AI-powered search engines (like ChatGPT and Perplexity). AI models are trained to extract concise summaries, direct Q&A formats, and authoritative sources. Adding timestamps signals content freshness, the schema provides easily parseable context, and the `robots.txt` changes grant explicit permission for these AI bots to ingest the site's content.
## Goal: Answer Engine Optimization (AEO)
**Timestamp:** 2026-07-25T15:30:50+05:30
**What did we do:**
- Converted the generic TL;DR text into an explicit AEO Extraction blockquote starting with a direct question: "What is the Ship of Theseus Code Visualizer?".
- Expanded the FAQ section in the HTML from 2 entries to 7 entries, including definitions of 'fossils'.
- Expanded the `FAQPage` structured data in the JSON-LD script to match the 7 entries.
- Ensured all FAQ answers were strictly kept under 50 words and were self-contained.
**Why did we choose to do that:**
AEO focuses heavily on Voice Search and AI answering engines (like Google's AI Overviews). These engines hunt for "Position Zero" featured snippets. By formatting our main description as a direct Q&A blockquote right after the H1, we feed the extraction engines exactly what they want. Furthermore, AEO best practices dictate having at least 6 concise, self-contained FAQs to signal that the page is a rich source of definitive answers. We specifically added the 'fossil' definition as it clarifies domain-specific terminology that AI models might otherwise misinterpret.
## Impeccable Layout Refactoring
**Goal:** `/impeccable layout faq-section`
**Timestamp:** 2026-07-25T15:43:00+05:30
**What did we do:**
- Removed arbitrary inline styles from the FAQ HTML markup in `index.html`.
- Added semantic `.faq-section`, `.faq-grid`, and `.faq-item` CSS classes to `style.css`.
- Reorganized the flat list of FAQ items into a responsive CSS Grid (`repeat(auto-fit, minmax(280px, 1fr))`).
- Standardized vertical and horizontal rhythm using the project's existing spacing scale (`var(--space-xxl)`, `var(--space-xl)`).
**Why did we choose to do that:**
Following the impeccable layout guidelines, space is treated as a design tool. The previous flat inline-styled list lacked structural grid alignment and rhythm. We moved away from arbitrary padding values toward semantic tokens and used CSS Grid for the 2D layout to provide a responsive, breathing arrangement of the FAQ content. We chose not to place the items in boxes/cards (to avoid 'card monotony') and instead relied on space and typography for hierarchy.
## Impeccable Layout Refactoring for AEO Extraction
**Goal:** `/impeccable layout aeo-extraction`
**Timestamp:** 2026-07-25T15:47:00+05:30
**What did we do:**
- Removed arbitrary inline styles from the `<blockquote class="aeo-extraction">` tag in `index.html`.
- Added the `.aeo-extraction` CSS class definition to `style.css` using the existing design system tokens for spacing (`var(--space-xs)`, `var(--space-md)`) and typography (`var(--mist)`, `var(--ice)`).
- Replaced the hardcoded, bordered, boxed layout with a clean text block that relies solely on spacing, semantic hierarchy, and the `flex-direction: column` structure to separate the bolded question from its answer.
**Why did we choose to do that:**
According to the `impeccable` layout principles, elements should not default to being cards unless there is a strong affordance reason. The AEO block is fundamentally an inline text summary, not an actionable component. By removing the harsh borders and background tint, and by utilizing the established spacing scales and font colors, the extraction snippet integrates seamlessly into the page's rhythm while retaining the semantic importance required for SEO/AEO.
## Impeccable Polish for FAQ and AEO Sections
**Goal:** `/impeccable polish faq-section and aeo-extraction`
**Timestamp:** 2026-07-25T15:55:00+05:30
**What did we do:**
- Corrected the `faq-section` heading class from `.title` (which was incorrectly applying the massive `clamp(2.5rem...)` hero display size) to `.section-title` to align with the rest of the page's section hierarchy.
- Updated `.faq-item h3` to use `var(--font-serif)` (Playfair Display) because these are narrative questions, following the DESIGN.md rule: "serif for philosophy and narrative weight, monospace for data".
- Updated `.aeo-extraction strong` to also use `var(--font-serif)` and increased the font size to `1.1rem` for better alignment with the FAQ structure.
- Polished the margins of the AEO block to perfectly integrate into the hero's flexbox gap rhythm, removing the arbitrary top and bottom margins so it flows naturally beneath the subtitle.
**Why did we choose to do that:**
The `impeccable polish` command demands strict alignment with the existing design system. The FAQ title was a glaring deviation (hero sizing in a regular section), and the typography lacked semantic separation. By assigning the serif font to the questions (narrative) and relying on the parent flex container's gap for spacing, the sections now adhere to the project's precise typography and tonal rules.
## Goal: Comprehensive Architectural and Codebase Audit
**Timestamp:** 2026-07-25T17:30:00+05:30
**What did we do:**
We conducted a highly critical, thorough architectural audit of the entire codebase (frontend and backend) to address scaling bottlenecks, brittleness, and the massive raw JSON dataset issue. We produced an artifact (`architecture_audit.md`) summarizing the findings, which included the recommendation to replace the raw JSON data storage with SQLite or an Append-Only Event Log (JSONL), as well as to modularize the 1,200-line `app.js` "God Object".
**Why did we choose to do that:**
The user specifically requested a review focused on KISS and SOLID principles to simplify the logic and replace the hard-to-review JSON datasets. Storing absolute snapshots of file compositions in JSON for every time period scales terribly (O(Files * Time Periods)) resulting in 21MB files for repos like React, which would break CI limits. Refactoring the data layer and frontend architecture will make the project significantly more predictable, scalable, and maintainable.
## Goal: Establish Baseline Unit Speed & Create Refactoring Plan
**Timestamp:** 2026-07-25T17:50:00+05:30
**What did we do:**
We wrote a benchmarking script (`scripts/benchmark_pipeline.py`) and ran it against the `claude-code` repository to measure the parsing speed of the data pipeline and the exact disk storage bloat. We also created a step-by-step `refactoring_plan.md` outlining exactly how we will decouple the data layer (using serverless append-only JSON) and modularize the frontend `app.js` file, ensuring we have safety nets (tests) before making breaking changes. We did not include a Go/Rust rewrite because the benchmark proved Python is fast enough (1600-3000 lines/sec on incremental blame).
**Why did we choose to do that:**
The user wanted to know the "unit speed" of our operations before we optimize upstream, to ensure our changes are data-driven. The benchmark confirmed that the data storage bloat (44x larger than necessary) is the real bottleneck, not the Python parsing logic. The refactoring plan was created to ensure we tackle these issues without breaking the existing codebase.
## Goal: Execute Refactoring Plan (Data Layer, Frontend Modularization, Security)
**Timestamp:** 2026-07-25T19:10:00+05:30
**What did we do:**
- **Data Layer Optimization**: Decoupled `file_compositions` from the snapshot history into a separate `{repo}_state.json`. Cleaned legacy bloat from history files using `scripts/cleanup_data.py`.
- **Frontend Modularization**: Extracted the monolithic 1200-line `app.js` into strictly scoped ES6 modules (`api.js`, `main.js`, `ui.js`, `chart.js`).
- **Security**: Implemented a Cloudflare Edge Function (`functions/api/request-repo.js`) to handle API requests and secret management securely, removing the `__WEB3FORM_ACCESS_KEY__` secret from the client-side code.
- **Pedagogical Documentation**: Added Sphinx-formatted docstrings and inline comments across all python scripts and javascript modules. We strictly maintained a professional tone while emphasizing the architectural "why" (e.g., explaining why incremental blame state is decoupled, why JS logic is modularized).
**Why did we choose to do that:**
Executing the planned refactoring resolves the core issues of data bloat and frontend brittleness in adherence to KISS and SOLID principles. The explicit, professional docstrings were requested by the user so that any future contributor (or the user themselves) can quickly understand the architectural rationale and prevent regressions.
## Goal: Refine Data Layer Optimization & Revert Frontend Modularization
**Timestamp:** 2026-07-26T14:00:00+05:30
**What did we do:**
- **Frontend Reversion**: Reverted the frontend back to the monolithic `app.js` and `index.html` structure per explicit user preference, completely removing the experimental `js/` folder.
- **JSONL Migration**: Refactored the data layer to use append-only JSON Lines (`_history.jsonl`) instead of giant monolithic JSON files, allowing for incremental appends and reducing full-file rewriting overhead.
- **Fossil Extraction**: Migrated fossil storage into dedicated `{repo}_fossils.json` files, preventing massive history files from being repeatedly read/written.
- **Data Script Robustness**: Rewrote `_data_io.py`, `analyse_repository.py`, and `add_fossils.py` to support the new JSONL schema, use atomic file replacements, and replaced all bare `except` blocks with specific exceptions.
**Why did we choose to do that:**
The user strictly preferred the simpler monolithic frontend architecture (`app.js`), so we reverted the modularization to align with their workflow. The data layer improvements were necessary because storing absolute snapshots of file compositions in a single JSON array was causing massive I/O overhead and pipeline brittleness. Switching to `JSONL` makes incremental appends significantly faster by eliminating the need to rewrite the entire file on every update. Splitting out fossils into their own files prevents unnecessary re-saving of the same historical data. We also addressed opaque error handling by replacing all bare exceptions.
## Goal: High-Performance Rust Rewrite (Data Pipeline)
**Timestamp:** 2026-07-26T15:25:00+05:30
**What did we do:**
- **Halted Python Pipeline:** Killed the Python background pipeline because even with the `JSONL` I/O optimizations, traversing and parsing massive repositories (like `langchain` or `react`) using a `subprocess.run(["git", "blame"])` loop takes 20+ hours. The Python implementation hit a fundamental execution bottleneck.
- **Architectural Shift:** Formulated a plan to rewrite the CPU-bound data pipeline as a standalone Rust CLI tool (`theseus_engine`), following the core advice from `python-to-rust.md`.
- **Ecosystem Swap Strategy:**
  - `argparse` -> `clap` (Command-line arguments).
  - `json` -> `serde` / `serde_json` (Blazing fast, statically-typed JSON serialization).
  - `subprocess.run(["git", "blame"])` -> `git2` (Running git traverse and blame in-memory using C-bindings for libgit2).
  - Single-threaded Python -> `rayon` (Trivially parallelize file-level blames across all CPU cores).
- **Migration Plan:** We will build this in a new `engine/` directory, focusing exclusively on the heavy snapshot analysis first (the most expensive operation).
**Why did we choose to do that:**
Following the `python-to-rust.md` guide, we identified this as the perfect candidate for a Rust migration: it is a pure CPU-bound task, it can be entirely self-contained as a CLI tool (avoiding complex PyO3 interop), and the performance gains from switching from subprocess execution to in-memory native bindings will be astronomical (minutes instead of days). Documenting this here ensures we have a clear, traceable transition path from Python prototyping to Rust production scale.
## Goal: Rust Engine Scaffolding & Developer Experience (DX)
**Timestamp:** 2026-07-26T15:32:00+05:30
**What did we do:**
- **Installed Rust:** Executed `rustup-init` locally to get the `cargo` and `rustc` toolchain online.
- **Engine Scaffolding:** Created a new `engine/` Cargo project and added dependencies for `serde`, `serde_json`, `clap`, `rayon`, `git2`, `log`, and `env_logger`.
- **Main Skeleton:** Set up the basic `src/main.rs` to use `clap` for parsing the identical CLI arguments expected by `analyse_repository.py` (`--repo-path`, `--output`, `--reprocess`).
- **Bat Scripts for DX:** Since the user isn't deeply familiar with Rust toolchains, we created two helper batch scripts in the project root:
  - `build_engine.bat`: Automates building the Rust binary in `--release` mode.
  - `run_engine.bat`: A wrapper script that lets the user execute the compiled engine exactly as they would a Python script, entirely hiding the underlying `cargo` complexities.
**Why did we choose to do that:**
While we are making a heavy architectural shift to Rust for raw performance, we cannot alienate the end-user or make the project harder to run. By creating simple, double-clickable or easy-to-invoke `.bat` wrappers (`build_engine.bat` / `run_engine.bat`), the user maintains the same ergonomic workflow they had with Python while transparently reaping the massive speed benefits of compiled Rust.
## Goal: Data Pipeline Robustness and Over-engineering Cleanup
**Timestamp:** 2026-07-26T15:10:00+05:30
**What did we do:**
- **Code Review & Cleanup**: Applied a ponytail review to `scripts/cleanup_data.py`, stripping out verbose docstrings, standard library explanations, and shrinking error aggregation logic to minimize the code footprint.
- **Accuracy Improvements**: Updated `get_tracked_files` in `scripts/_utils.py` to accurately filter out empty files, symlinks, and binaries instead of relying solely on `git ls-files`.
- **Validation Refinements**: Modified `_verify_line_count_guard` in `scripts/analyse_repository.py` to assert exact file counts rather than line counts, completely dropping the arbitrary 1-5% tolerance threshold.
- **Unit Testing**: Replaced the outdated tests in `test_analyse_repository.py` with comprehensive unit tests for `_data_io.py` that create mock file state data structures and strictly assert the output composition exactly matches the input state.
**Why did we choose to do that:**
The user requested a fix for a discrepancy in the `wc -l` guard caused by `git blame` skipping non-text or empty files, which lead to cache invalidation errors. By switching to an exact file-count comparison based on precisely filtered traceable files, we dramatically increase pipeline reliability. Additionally, over-engineered code and verbose docstrings were cleaned up to keep the codebase lean and readable, while unit tests ensure we don't regress the newly decoupled JSON storage mechanics.
## Comprehensive Python to Rust Architecture Mapping
To facilitate learning and guarantee that the reasoning behind the transition to Rust is clear, here is a verbose, 1-to-1 breakdown mapping the old Python data pipeline (`analyse_repository.py`) to the new Rust engine (`engine/src/main.rs`). We outline what Rust offers that Python lacks, and why these features yield a significantly better and faster architecture.
### 1. `get_snapshot_periods(repo_path)`
**Python approach:**
We previously spawned a subshell using `subprocess.run(["git", "log", "--pretty=format:%H|%cI"])`. Python would capture the massive string output, split it line by line, parse the dates into year-month buckets, and store the final commit hash.
**Rust approach (`get_snapshot_periods`):**
We use `git2::Repository::open()` and the `revwalk` iterator to walk the commit tree natively in memory. We sort it chronologically and group it by month right on the commit objects using the `chrono` crate.
**New Rust Concepts Introduced:**
- **In-Memory C Bindings (`git2`)**: Instead of shelling out to `git.exe` and incurring OS overhead for every command, `libgit2` links directly to our binary. We read the git internal data structures instantly from memory.
- **`Result<T, E>` & the `?` Operator**: In Python, functions implicitly raise arbitrary exceptions or return None. In Rust, any function that can fail returns a `Result`. The `?` syntax (`let oid = oid_res?;`) safely propagates errors up the chain without needing messy `try/except` blocks.
- **Strongly Typed Iterators**: `revwalk` is a lazy iterator. We don't load the entire git log into RAM; we yield one commit at a time, making it incredibly memory efficient.
### 2. `get_tracked_files(repo_path)`
**Python approach:**
We ran `subprocess.run(["git", "ls-files"])`, looped through them, and then used `git check-attr -a` or parsed extensions to figure out if files were binary or empty.
**Rust approach (`get_tracked_files`):**
We grab the snapshot's `Tree` object and call `tree.walk(git2::TreeWalkMode::PreOrder)`. For each file, we check `blob.is_binary()` and `blob.size() > 0`.
**New Rust Concepts Introduced:**
- **Pattern Matching (`if let`)**: Rust forces you to handle states correctly. `if let Ok(blob) = repo.find_blob(...)` cleanly extracts the blob from the Result *only* if it succeeded, elegantly skipping missing files without throwing exceptions.
- **Enums & Sum Types**: The `entry.kind() == Some(ObjectType::Blob)` checks against a strict Enum. You literally cannot compare a Tree to a Blob by accident; the compiler prevents logic bugs.
### 3. `get_changed_files(repo_path, prev_commit, commit)`
**Python approach:**
We used `subprocess.run(["git", "diff-tree", ...])` and parsed the file paths out of the terminal output to implement incremental cache diffing.
**Rust approach (`get_changed_files`):**
We use `repo.diff_tree_to_tree()` and iterate over the generated deltas.
**New Rust Concepts Introduced:**
- **Borrowing and References (`&Tree`, `&mut DiffOptions`)**: Python passes everything by reference natively but relies on the Garbage Collector to clean it up. Rust uses "Lifetimes". `diff_tree_to_tree` borrows the old and new trees via `&Tree`. The memory is strictly managed by the compiler at compile-time, completely eliminating the need for a Garbage Collector, resulting in flat and tiny memory usage charts.
### 4. `_blame_full_snapshot` vs `process_blame`
**Python approach:**
We used `concurrent.futures.ThreadPoolExecutor` to run `git blame --line-porcelain` in multiple sub-processes. This was our biggest bottleneck. Spawning thousands of `git blame` processes took upwards of 20+ hours for large repositories because of Python's Global Interpreter Lock (GIL) and process spawning overhead.
**Rust approach (`process_blame`):**
We use the `rayon` crate. We take a vector of file paths, call `files_to_blame.into_par_iter()`, and suddenly the workload is perfectly distributed across every core on your CPU. We open a `Repository` per thread and use `repo.blame_file()`.
**New Rust Concepts Introduced:**
- **Data Parallelism & Zero-Cost Abstractions (`rayon`)**: In Rust, turning a single-threaded loop into a multi-threaded parallel execution is literally as simple as changing `.iter()` to `.par_iter()`.
- **Fearless Concurrency (`Send` and `Sync`)**: Python’s GIL exists because threading is hard to do safely. In Rust, the compiler checks if objects are thread-safe (`Sync` trait). `git2::Repository` is *not* entirely thread-safe, so if we tried to share one instance across all threads, the code *literally would not compile*. Rust forces us to open a `Repository` handle *inside* the thread closure, preventing race conditions entirely.
- **Hunk Walking vs String Parsing**: Instead of parsing massive blocks of text from standard out, `repo.blame_file()` returns memory structures called "Hunks". We simply read `hunk.final_signature().when()` to get the timestamp, instantly bypassing all text parsing overhead.
### 5. Data Structuring and Output
**Python approach:**
We constructed Python dictionaries (e.g., `defaultdict(int)`) on the fly, relying on duck typing.
**Rust approach:**
We define a concrete `struct SnapshotData` and use the `serde` crate with `#[derive(Serialize)]`.
**New Rust Concepts Introduced:**
- **Macros (`#[derive(Serialize)]`)**: This attribute tells the Rust compiler to automatically generate lightning-fast JSON serialization code for our struct at compile-time.
- **Type Guarantee**: `HashMap<String, u32>` strictly enforces that years are strings and line counts are 32-bit unsigned integers (cannot be negative!). If we attempt to insert a float or None, it won't compile. Python would just let it happen and crash at runtime during the JSON dump.
## Goal: Rust Engine Refinement & Pipeline Stabilization
**Timestamp:** 2026-07-26T16:32:47+05:30
**What did we do:**
- **Engine Concurrency Fix:** Refactored the Rayon parallel iterator in `engine/src/main.rs` to use `map_init`, initializing the `git2::Repository` handle once per thread.
- **Incremental State Safety:** Moved the `file_compositions` JSON state persistence inside the main processing loop to save progress after every snapshot period.
- **JSONL Deduplication:** Added logic to rewrite the output JSONL file before appending when `--reprocess` is used, explicitly stripping out old lines for the reprocessed periods to prevent duplicated snapshot rows.
- **Workflow Security & Caching:** Hard-pinned the `Swatinem/rust-cache` action to a specific commit SHA (`e18b497796c12c097a38f9edb9d0641fb99eee32`) in both `theseus-engine.yml` and `unit-tests.yml`. Refactored the pipeline arguments using secure bash arrays (`ARGS=()`) and environment variables instead of string interpolation.
- **Binary Pre-building:** Added a `cargo build --release` step to the CI workflow and updated `analyse_repository.py` to invoke the pre-built `./engine/target/release/engine` binary directly on Linux, mirroring the batch script behavior on Windows.
- **Batch Script Resilience:** Updated `build_engine.bat` and `run_engine.bat` to use checked directory traversal (`pushd "%~dp0engine" || exit /b 1`) and preserve the exact exit codes from Cargo.
**Why did we choose to do that:**
We identified thread-safety constraints with `libgit2` (specifically, sharing a `git2::Repository` across threads safely), which `map_init` gracefully resolves without performance penalties. Pushing state saves into the loop ensures we don't lose hours of computation if a massive repository crashes mid-way. Deduplicating the JSONL on reprocess maintains data integrity for the downstream React frontend. Pinning GitHub Actions and sanitizing bash inputs follows strict CI security best practices. Using `pushd`/`popd` in the batch scripts prevents unpredictable path resolution bugs when scripts are invoked from arbitrary working directories.
## Goal: Legacy Data Migration & Pipeline Polish
**Timestamp:** 2026-07-26T21:30:00+05:30
**What did we do:**
- **Legacy Data Migration**: Authored and ran a one-off Python script to migrate all legacy monolithic `{repo}_data.json` files in `data/raw/` and `data/archive/` into the new JSONL format (`{repo}_history.jsonl`). Extracted the most recent commit and composition tracking data into `data/state/{repo}_state.json`.
- **Action UI & Pipeline Target Refinement**: Renamed the GitHub Actions dropdown inputs in `theseus-engine.yml` to clearly reflect "Resume Run" vs "Complete Extraction". Updated Python docstrings and CLI help text across `run_pipeline.py` and `analyse_repository.py` to document the full `--reprocess TARGET` contract (`all`, `last`, or `YYYY-MM`).
- **Code Quality (Pylint) Fixes**: Fixed severe false-positive Pylint import errors during pre-commit checks by correctly configuring `init-hook = "import sys; sys.path.insert(0, '.')"` inside `pyproject.toml`, successfully pushing the repository score to an impeccable 9.49/10.
**Why did we choose to do that:**
The user correctly identified the need for a "Resume Run" mode in case of failure or monthly increments. Rather than duplicating pipelines, we migrated the old dataset structures to exactly match the new architecture, proving that the Rust Engine's incremental saving (`_state.json`) naturally behaves as a robust resume system out of the box. Fixing Pylint reduces noise and keeps code quality strictly enforced, while the docstring updates formalize the implicit logic already built into the pipeline.
```
#EF:docs/internals/journal.md

#SF:docs/internals/python-to-rust.md
```md
Python is an incredibly versatile language that powers everything from web applications to data science pipelines. Before Rust, my main language was Python, and I loved it for its elegance and conciseness. However, eventually I hit its limits, particularly around performance, type safety, and robustness. I was reaching for more.
While Rust isn’t a direct replacement for Python, it has some answers to its challenges and that’s what made it attractive to me in the first place. That’s why I wrote this guide to help more Python developers understand the tradeoffs and benefits of Rust, and to perhaps make the transition themselves. I am obviously a little biased but my heart beats for both languages, so I will try to be as fair and objective as I can.
Is Rust the right choice for you?
Ultimately, that’s a question for you to answer, but at least I can give you as much guidance as possible to set you up for success.
In this article, you’ll learn:
How to evaluate whether Rust is the right choice for your Python codebase
How a Python-to-Rust migration looks in practice
Common pitfalls and how to avoid them
Ways to maintain productivity while switching the stack
How to retain Python’s strengths while adopting Rust
A First Look At The Most Important Commands
Python developers are used to assembling a toolchain from multiple tools. It has gotten a lot better with uv lately, but many real-world codebases still use a plethora of different tools for dependency management, testing, formatting, and so on.
Here’s how Rust maps to your daily workflow:
Python tool	Rust equivalent	Notes
requirements.txt / pyproject.toml	Cargo.toml	Project config and dependency manifest
pip / poetry / uv	cargo	Package manager, build tool, and task runner
python main.py	cargo run	Run your project
pytest / unittest	cargo test	Testing built into the toolchain
flake8 / ruff / pylint	cargo clippy	Linter with actionable suggestions
black / ruff format	cargo fmt	Auto-formatter, zero config
mypy / pyright	cargo check	Fast type-check without a full build
or, if you made the switch to uv (which is written in Rust, by the way):
Python tool	Rust equivalent	Notes
pyproject.toml / uv.lock	Cargo.toml / Cargo.lock	Project config and dependency manifest
uv	cargo	Package manager, build tool, and task runner
uv run main.py	cargo run	Run your project
uv run pytest	cargo test	Testing built into the toolchain
ruff check	cargo clippy	Linter with actionable suggestions
ruff format	cargo fmt	Auto-formatter, zero config
uv run mypy / uv run pyright	cargo check	Fast type-check without a full build
As you can see, everything comes with Rust. There’s no decision fatigue around which test framework, formatter, or linter to use. The ecosystem has converged on cargo as the single tool for almost everything.
Key Differences Between Python and Rust
Aspect	Python 🐍	Rust 🦀
Type System	Dynamic, optional type hints	Static, strong type system
Memory Management	Garbage collected	No GC, ownership and borrowing
Performance	Moderate	High performance, low-level control
Deployment	Runtime required	Single binary, minimal runtime
Package Manager	Multiple (pip, conda, uv)	cargo (built-in)
Error Handling	Exceptions	Results
Concurrency	Limited by GIL	Zero-cost abstractions, no GIL
Learning Curve	Gentle	Steep
Ecosystem Size	Large (800,000+ packages)	Medium (250,000+ crates)
Why Python Developers Consider Rust
“I know that we wouldn’t have scaled as fast as we did without Django and Python because we wouldn’t be able to roll features out as quickly as we did. … [But] what made it really good for scaling on day one has kind of like caught up and made it really difficult to understand and handle now.”
— Cian Butler, Staff Software Engineer at Cloudsmith (Rust in Production, S06E01)
Many Python developers don’t have a single reason to migrate to Rust; it’s rather a combination of factors:
Developers interested in Rust are likely willing to understand systems programming concepts. They outgrow Python’s limitations and are looking for more control over performance and memory management.
Python developers often long for stronger type guarantees. They appreciate Rust’s static type system and the “reliability” that comes with it.
Developers with a Python background often work on data processing or web applications. These are areas where Rust’s performance benefits shine, especially at scale.
While Python is very readable and great for prototyping, you often hit scaling challenges as your applications grow…
Performance Bottlenecks
Python’s Global Interpreter Lock (GIL) limits true parallelism. Past a certain point, this makes it challenging to fully utilize multi-core systems. There is an upcoming version of Python without the GIL, but it doesn’t solve the performance issues yet.
If your workloads are I/O-bound, asyncio is great and can get you very far. In this case, you might not need to switch for performance reasons alone.
However, if your workload is CPU-intensive, that’s a different story. That’s where teams often have to resort to complex workarounds involving multiple sub-processes or fall back to C extensions, which can be a security risk and are hard to maintain on multiple platforms (except if you use containers). I’ve hit that glass ceiling many times in Python, and it has never been fun. Typically, you run into bottlenecks at the exact worst possible time: when your application is under heavy load and in production. Those are the days you wish for more headroom, but you spend your time firefighting and monkey-patching your architecture to squeeze out every last bit of performance.
Type Safety Concerns
“…we were doing what we could to make sure that Python has a very rich type system. So I think we were already doing a fairly good job in terms of catching a lot of issues… But the problem with Python is that all the hacks that I mentioned were not real, right? It’s not really a type. It’s an annotation that we added. So we still had issues where we got the annotation wrong.”
— Tom Hacohen, Founder of Svix (Rust in Production, S04E02)
Despite Python’s type hints, runtime type errors still occur. Types are optional in Python. It’s all too easy to say: “I’ll add those type hints later” and then never get around to it. Or you add the famous Any type or a # type: ignore comment just to make the type checker stop complaining. I don’t blame you.
As developers it requires discipline to add and maintain type hints consistently, which can be challenging in large codebases. And even if you do, your colleagues might not, which can lead to discussions about type safety and code quality that can be frustrating and unproductive. Furthermore, adoption is inconsistent across the Python ecosystem (I’m looking at you, third-party libraries). As a consequence, large Python applications can become difficult to maintain and refactor confidently.
From my experience, there is a breaking point around the 10-100k lines of code mark where the lack of type safety becomes a significant liability.1
Overall, we see more and more Python code that’s written with type-safety in mind, but it’s a slow and tedious battle that consumes a lot of time and energy. In Rust, types are front and center, and the compiler enforces them. You simply can’t forget to handle any edge cases. Initially, that is super annoying, but the payoff when you’re knee-deep in a large refactor is priceless. I have done many large refactors in both languages, and I will take the Rust developer experience any day of the week.
Deployment Complexity
Python applications require managing runtime environments, dependencies, and potential version conflicts. A lot of the issues can be mitigated with containerization. However, bundling Python applications for deployment is never fun, especially when targeting platforms with different architectures. The dynamic nature of the language, paired with C extensions means that you will spend a lot of time testing and debugging release builds on different platforms.
A lot of the issues only surface once you execute the application and trigger a specific code path, which can be a nightmare to debug. In Rust, most of the time you can just cargo build --release and ship the resulting binary. Rust binaries are self-contained, statically linked binaries, which can be copied to any target system and just run forever. It’s pretty much night and day compared to Python, and it’s a huge relief for the ops team.
Resource Usage
Python has a relatively manageable memory profile, but it can be inefficient for certain workloads. For example, Python’s memory overhead can be significant for large-scale data processing or long-running services. If you ever had to deserialize a bunch of large JSON objects in Python, you know how memory usage can balloon out of control. Fortunately, CPU-bound tasks can often get offloaded to C extensions, which are fast and memory efficient, but they come with their own set of challenges, adding complexity and FFI overhead. People are shocked when they migrate to Rust and their memory chart shows a flat line around the 30% mark of whatever Python was using before. I’ve seen people double-check that the monitoring is working because it looked too good to be true.
In Summary
None of the above problems are dealbreakers for Python and you can get a lot of mileage out of it, but when you hit problem after problem, you start looking for alternatives. A lot of Rust developers started out as Python developers, and I think you can now see why. Rust just resolves some of the most common pain points of Python at the cost of a steeper learning curve and a smaller ecosystem. If that tradeoff is worth it for you is something only you can decide.
Comparing Both Languages Side by Side
The best way to understand Rust is to map its features to concepts you already know.
Error Handling: try/except vs Result<T, E>
Python uses exceptions for error handling:
import json
def read_config(path: str) -> dict:
    try:
        with open(path, "r") as f:
            return json.load(f)
    except Exception as err:
        raise RuntimeError(f"Failed to read config: {err}")
Rust makes errors part of the type signature. The ? operator propagates errors automatically:
use std::fs;
use std::error::Error;
fn read_config(path: &str) -> Result<Config, Box<dyn Error>> {
    let data = fs::read_to_string(path)?;
    let config = serde_json::from_str(&data)?;
    Ok(config)
}
If a function can fail, its return type must reflect that. You can’t forget to handle exceptions (because there are none!). Every error must be handled explicitly in Rust, which leads to more robust code.
Null Safety: None vs Option<T>
Python gives you None, and it’s easy to forget to check:
def get_user(user_id: str):
    for u in users:
        if u.id == user_id:
            return u
    return None
user = get_user("123")
print(user.name) # Oof, runtime crash if user is None.
On the other side, Rust uses Option<T> and the compiler always forces you to handle the missing case:
fn get_user(id: &str) -> Option<User> {
    users.iter().find(|u| u.id == id).cloned()
}
let user = get_user("123");
// unwraps will panic if user is None.
// You can search for "unwrap" in your entire codebase to find all the places you need to handle!
println!("{}", user.unwrap().name);
// or, safely:
if let Some(user) = get_user("123") {
    println!("{}", user.name);
}
Classes vs Structs and Traits
Python uses classes and duck-typing for object-oriented programming:
class Circle:
    def __init__(self, radius: float):
        self.radius = radius
    def area(self) -> float:
        return 3.14159 * self.radius ** 2
    def draw(self):
        print(f"Drawing a circle with radius {self.radius}")
Rust separates data (structs) from behavior (traits and impl blocks). It prefers composition over inheritance:
// The data
pub struct Circle {
    pub radius: f64,
}
// Behavior specific to Circle
impl Circle {
    pub fn new(radius: f64) -> Self {
        Self { radius }
    }
}
// Shared behavior (like a Protocol or Abstract Base Class in Python)
pub trait Shape {
    fn area(&self) -> f64;
}
impl Shape for Circle {
    fn area(&self) -> f64 {
        std::f64::consts::PI * self.radius.powi(2)
    }
}
Async: asyncio vs async fn
Python’s asyncio runs an event loop to handle concurrent I/O operations:
import asyncio
import httpx
async def fetch_user(user_id: str) -> dict:
    async with httpx.AsyncClient() as client:
        response = await client.get(f"/api/users/{user_id}")
        return response.json()
asyncio.run(fetch_user("123"))
Here is the equivalent in Rust using the reqwest and tokio crates:
async fn fetch_user(id: &str) -> Result<User, reqwest::Error> {
    let user = reqwest::get(format!("/api/users/{}", id))
        .await?
        .json::<User>()
        .await?;
    Ok(user)
}
#[tokio::main]
async fn main() {
    let result = fetch_user("123").await;
}
Rust async is different in one important way: there is no built-in runtime. Rust’s standard library includes the async/.await syntax, but executing futures requires a library like Tokio.
By contrast, in Python, the asyncio library is part of the standard library and provides a built-in event loop. That’s great because it’s ready to use out of the box, but it also means that Python imposes a runtime on you, which can be limiting (for example, if you like to run your code in an embedded environment).
In practice, almost 100% of production Rust applications use Tokio as their async runtime and it’s just one cargo add tokio away, so I’d say the tradeoff is worth it for the flexibility and performance benefits you get from Rust’s async model. But that’s just my personal opinion.
String Types: String vs &str
In Python, there is only one string type: str. It is immutable and garbage-collected. In Rust, you will encounter two main string types: String and &str. This is one of the most common stumbling blocks for beginners. Python developers rarely have to think about the difference between “stack” and “heap” memory or the difference between owned and borrowed data, but in Rust, these concepts are fundamental and non-trivial programs won’t compile until you understand them.
In Rust:
String is an owned, heap-allocated, type. It’s the closest thing to Python’s str.
&str is a borrowed string slice. It’s an immutable view into a string.
Both types are guaranteed to be valid UTF-8, just like strings in Python 3+.
// This is a &str (string literal)
let greeting = "Hello";
// This is a String
let mut owned_greeting = String::from("Hello");
owned_greeting.push_str(", world!");
// Functions often take &str so they can accept both String and &str
fn print_length(s: &str) {
    println!("Length is {}", s.len());
}
print_length(greeting); // Passing &str
print_length(&owned_greeting); // Passing String as &str via borrowing
Popular Packages And Their Rust Counterparts
“I’m going to grab SQLx… 10 years ago it would have been Flask or FastAPI… I have the equivalent of everything that I, you know, five years ago would have gone to something in Python. For me, I’d just pick Rust. It’s just easier. It’s a better experience.”
— Adam Hendel, Founding Engineer at Tembo (Rust in Production, S04E05)
Python’s rich ecosystem is a major draw. Rust’s ecosystem is smaller but highly capable, especially for backend and data tasks.
Python Package	Rust Equivalent	Notes
requests / httpx	reqwest	The standard HTTP client in Rust
FastAPI / Flask	axum / actix-web	Axum is highly recommended and built on Tokio
pydantic / marshmallow	serde	Serde is the universal serialization framework in Rust
SQLAlchemy	sqlx / diesel	SQLx offers compile-time checked SQL queries
click / argparse	clap	Clap is the gold standard for CLI argument parsing
pandas	polars	Polars is actually written in Rust!
pytest	cargo test	Built directly into the Rust toolchain
celery	faktory / river	Background job processing
Key Challenges in Transitioning to Rust
The transition from Python to Rust presents unique challenges:
Ownership and Borrowing
Python developers need to adjust to start “thinking in Rust” to avoid common pitfalls. Plan for a 3-4 month learning period where developers will need to understand concepts like:
Stack vs heap
Borrowing and move semantics
Trait-based composition (instead of Python’s OOP model)
These are fundamental concepts in Rust that Python developers are not used to, and it’s important to get them right to become really effective.
Lifetimes are another concept that can be challenging to grasp initially, but you can get a long way without fully understanding them. Don’t worry about lifetimes when you’re just starting out. Keep it simple.
Pointer handling and boxing is another area where Python developers need to adjust. However, beginners can often get by without understanding this in detail.
While these concepts are often cited as major hurdles for newcomers, the payoff is immense: once you understand the core mechanics, it becomes much easier to write code that safely handles parallelism without extra effort:
“I, myself, after learning Rust this way, have come back to various Python projects and found out that code that I thought was perfectly fine, that I wrote many years ago… in Python, there’s very little help for you to avoid [concurrency issues].”
— Sebastian, Software Engineer at Gama (Rust in Production, S05E09)
Type System Adaptation
Moving from Python’s dynamic typing to Rust’s static typing is another shift in mindset.
All of a sudden, you need to:
Think about types upfront
Understand generics and traits
Lean into Option<T> and Result<T, E> for error handling
Use enums for modeling complex states
This can feel intimidating at first, but it’s actually a lot of fun once you get the hang of it. The compiler is truly helpful and will guide you along the way, and you can start without a deep understanding of all the concepts. (Just make sure you always read the full error message!)
Many Pythonistas like one Rust feature in particular: pattern matching. It’s is often cited as one of the most enjoyable features of Rust.
match agent {
    Some(spy) if spy.is_double_o_seven() && spy.face() == Actor::Lazenby => println!("This never happened to the other fella."),
    Some(_) => println!("Just another blunt instrument."),
    None => println!("Must be an operative of SPECTRE."),
}
Integration Strategies
“But we also have a Python binding package around probe-rs so that we can use that in our system tests which are Python-based. And then you can essentially use it as any other Python library within our system tests.”
— Julius Gustavsson, Senior Software Engineer at Volvo (Rust in Production, S03E08)
There are several ways to integrate Rust into your Python codebase:
1. PyO3 (Python-Rust Bindings)
“And Rust, by the way, as we talked about, we use it from Python. And from Python, I can really recommend PyO3. It’s a game changer from the ways we did it before. So it’s actually very easy to use Rust from within other languages.”
— Arpad Borsos, Software Engineer at Sentry (Rust in Production, S01E06)
PyO3 lets you write Python extensions in Rust or call Rust functions from Python.
PyO3 is ideal for:
Optimizing performance-critical components
Gradually introducing Rust while maintaining Python interfaces
Creating Python packages with Rust internals
If you’d like to speed up a single Python code path which contains custom logic, using the foreign function interface (FFI) and PyO3 is the way to go.
“If you didn’t know it was written in Rust, you might not even have cared about it because it was yet another Python package that you just integrate into your workflow. And it was a drop-in replacement.”
— Cian Butler, Staff Software Engineer at Cloudsmith (Rust in Production, S06E01)
2. Microservices
For distributed systems, you can:
Build new services in Rust
Migrate existing services one at a time
Use REST or gRPC for inter-service communication
If you already have a microservices architecture, this can be a great way to start. You can build new services in Rust and gradually replace old Python services as needed. The new services can be deployed alongside the old ones, and you can ensure that the APIs are compatible.
3. CLI Tools and Utilities
If you’re just starting out, I recommend to write a command-line tool, which is an excellent candidate for getting your feet wet.
CLI tools have all the positive indicators for a successful first project:
They are self-contained, so you don’t have to worry about integrating with the rest of the codebase
The deployment is simple, as you can just ship a single binary
Rust shines in this area, as it’s very convenient to write command-line tools in Rust
There is no “startup cost” when a CLI tool runs with Rust (as opposed to Python where the interpreter needs to start up)
4. Worker Processes
Let’s say you have a web application that needs to do some heavy lifting. One common way is to offload the work to a worker queue. That’s a great place to test out Rust, as you can directly compare the performance and developer experience with Python.
You can use a message queue like RabbitMQ or Kafka to communicate between the Python web application and the Rust worker.
Data Processing Pipelines
Are you using Python for data science or ETL tasks? For example, you might be using Pandas or Dask for data processing.
Rust has some excellent libraries for data processing, like Polars and Apache Arrow. Many developers start by moving data preprocessing and ETL tasks to Rust, and they like it so much that they move more and more of the business logic over.
That worked extremely well for a few clients I worked with, as they could leverage Rust’s performance and reliability for the most critical parts of their data processing pipeline. After a short learning period, the team was as productive in Rust as they were in Python.
Planning Your Migration
A successful migration requires careful planning:
Start Small
Choose non-critical components first
Focus on areas where Rust’s benefits are most valuable
Build team confidence through early wins
Invest in Training
Allocate time for learning Rust fundamentals
Consider bringing in external expertise for guidance
Set realistic expectations for the learning curve
Measure Success
Define clear metrics (performance, resource usage, development velocity)
Document improvements and challenges
Adjust strategy based on results
Practical Migration Tips
Based on real-world experience from helping developers migrate from Python to Rust, here are some practical tips for a successful transition:
Identify Bounded Contexts
Focus on modules with clear interfaces to the rest of your system. No tangled spaghetti code! (That also means that you should refactor your Python codebase in case it’s a mess.)
Look for self-contained parts of your codebase that share common functionality
Document the data flow and dependencies between these contexts. This will help you understand the impact of migration and can serve as a blueprint for the migration process and a reference for future developers.
Map out how these components communicate with each other: which functions are called, which data is passed around, and which interfaces are used.
Prioritize CPU-Bound Tasks First
Start with computationally intensive operations that don’t require heavy I/O. That’s where Rust shines the most, as it can provide significant performance improvements over Python.
Look for tasks that are currently bottlenecked by Python’s performance (measure first!).
Avoid beginning with components that make heavy use of async/IO operations. Async Python is quite efficient and Rust might not provide a significant improvement. Be cautious with async operations between languages, as they can introduce significant overhead.
Minimize Calls Between Language Boundaries
Evaluate how frequently your Rust code needs to call back into Python and try to minimize the number of cross-language calls.
If you have a large number of small calls, the overhead of crossing the language boundary can add up. Instead, consider batching operations to reduce the number of transitions
Baby Steps
Break down the migration into small, measurable pieces. You want quick wins to keep the team motivated.
Start with a single component and validate its performance.
Add functionality piece by piece rather than attempting a complete rewrite.
Maintain comprehensive tests throughout the migration process.
Continuously Monitor Performance
Do you have a performance baseline for your Python code? If not, set one up before you start the migration. It’s very easy to get lost in the weeds and lose track of the performance improvements. If that happens, you have no clear way to measure the success of the migration.
Set up benchmarks before starting the migration.
Track performance metrics for each migrated component.
Use tools like cspeed to monitor improvements.
Document performance gains and any unexpected bottlenecks.
Make performance monitoring part of your PR review process.
Choose components where you can easily compare performance.
Look for opportunities to run old and new implementations in parallel.
Navigating the Rust Ecosystem
Rust’s ecosystem is smaller than Python’s.
On top of that, Rust has a much smaller standard library compared to Python. This means you’ll commonly rely on third-party crates for functionality that’s built into Python.
Depending on your use case, here are some comparisons between Python packages and their Rust equivalents:
Data Science
Python dominates data science with libraries like NumPy and Pandas. However, Rust is making inroads with libraries like Polars and Apache’s Arrow.
You don’t have to migrate your entire data science stack to Rust. Chances are, you have experts on your team who are comfortable with doing data analysis in Python. You can start by using the Rust libraries for data preprocessing and ETL tasks. They have Python bindings, so you get a lot of the benefits of Rust without having to do a full migration.
Backend Services
Rust wasn’t initially planned to be a strong contender in the web development space. This has changed in recent years with the rise of frameworks like Axum and Loco. Now, Rust is a viable option for building high-performance APIs and web applications. It is one key area the Rust team is investing in, and the ecosystem is maturing rapidly.
In combination with sqlx for database access and serde for serialization, Rust is a very effective choice for web backends. What surprises many Python developers is how similar it is to working with other web frameworks like Flask or FastAPI. Another surprise is how robust the final product is, as it catches many bugs at compile time and scales extremely well. Production Rust web applications are extremely robust. This lifts a lot of the burden from the operations team. I expect more backend services to be written in Rust in the future – especially for high-performance applications.
Keeping Python’s Strengths
Not everything needs to be migrated! Python excels at:
I personally prototype in Rust, but Python is still a fine choice for prototyping.
Data analysis and visualization are great in Python (e.g., Pandas, Matplotlib)
Machine learning workflows (e.g., TensorFlow, PyTorch)
Admin interfaces and tools (e.g., Django admin)
Consider a hybrid approach where each language handles what it does best.
One winning strategy is to explore a space in Python and moving production-workloads to Rust once the requirements are clear and the project can benefit from performance and scale. Speaking of which…
Expected Big Performance Improvements
Actual performance numbers vary significantly based on workload and implementation, so take these numbers with a grain of salt.
Based on my experience helping teams migrate, here are typical improvements:
CPU Usage: 2-10x reduction in CPU utilization
Memory Usage: 30-70% reduction in memory footprint
Latency: 50-90% improvement in response times
Throughput: 2-5x increase in requests/second
Especially the P90 latency improvements are often surprising to teams. There are very few outliers and things tend to run smoothly, no matter the load. In Python, this is a common source of frustration, where a single request can take significantly longer than the rest. Production payloads are extremely boring in Rust. The DevOps team will thank you.
Get Your Customized Migration Plan
I help teams migrate from Python to Rust, providing tailored guidance and training. If you’re considering a migration, answer a few questions about your project, and I’ll reach out with a customized plan.
Which languages are currently used in your codebase?
Python
Java
C++
Go
TypeScript
JavaScript
C#
Ruby
PHP
Swift
Kotlin
Other
Next →
Conclusion
“I didn’t think 10 years ago I’d be still writing Python or JavaScript, but I’m still writing Python and JavaScript. But you look at them, and they’re a lot different… I think Rust is here to stay. It’s in low-level libraries for Python. It’s in UV… It’s becoming a core part of our industry.”
— Cian Butler, Staff Software Engineer at Cloudsmith (Rust in Production, S06E01)
Migrating to a different programming language is a significant undertaking that requires careful planning and execution. The step from Python to Rust is no exception.
While the learning curve is steep, the benefits in terms of performance, reliability, and maintainability can be substantial.
Success depends on:
Realistic timeline expectations
Strong team support and training
Clear understanding of migration goals
A pragmatic approach to choosing what to migrate
Remember that this isn’t an all-or-nothing decision! Many organizations successfully use Python and Rust together. Before you start the migration, write down your reasoning for the migration. Many issues can be solved in Python, and changing the entire stack might not be necessary. However, if you do hit the limits of Python, Rust is a strong contender and I’ve seen many success stories of teams that made the switch and never looked back.
```
#EF:docs/internals/python-to-rust.md

#SF:docs/internals/SYSTEM_DESIGN_AUDIT.md
```md
# Ship of Theseus: Comprehensive System Design Audit, Critique & Refactoring Blueprint
> **Date:** October 18, 2026
> **Status:** Pre-Refactoring Architectural Appraisal
> **Target:** Full Codebase (`Theseus`) — Engine, Data Layer, CI/CD, Frontend, and Repository Hygiene
> **Verdict:** *A philosophically brilliant concept trapped inside an accidental Frankenstein architecture.*
---
## Table of Contents
1. [Executive Summary & The Unvarnished Truth](#1-executive-summary--the-unvarnished-truth)
2. [Domain & Specification: What This App Is Actually Supposed to Do](#2-domain--specification-what-this-app-is-actually-supposed-to-do)
3. [System Design Ratings & Detailed Audits](#3-system-design-ratings--detailed-audits)
   - [3.1 Engine & Git Traversal Architecture (Rating: 5.5 / 10)](#31-engine--git-traversal-architecture-rating-55--10)
   - [3.2 Data Storage, Persistence & Schema Design (Rating: 3.0 / 10)](#32-data-storage-persistence--schema-design-rating-30--10)
   - [3.3 Fossil Extraction Subsystem (Rating: 3.5 / 10)](#33-fossil-extraction-subsystem-rating-35--10)
   - [3.4 CI/CD & Pipeline Orchestration (Rating: 6.0 / 10)](#34-cicd--pipeline-orchestration-rating-60--10)
   - [3.5 Frontend Architecture & Client-Side Delivery (Rating: 6.5 / 10)](#35-frontend-architecture--client-side-delivery-rating-65--10)
   - [3.6 Codebase Hygiene & Repository Cleanliness (Rating: 4.0 / 10)](#36-codebase-hygiene--repository-cleanliness-rating-40--10)
   - [Overall System Scorecard](#overall-system-scorecard)
4. [The Good, The Bad, and The Catastrophic](#4-the-good-the-bad-and-the-catastrophic)
5. [The "Recursive" Core & The Lean Architecture Vision](#5-the-recursive-core--the-lean-architecture-vision)
6. [Critical System Design Questions for the Engineering Team](#6-critical-system-design-questions-for-the-engineering-team)
7. [Step-by-Step Refactoring Action Plan](#7-step-by-step-refactoring-action-plan)
---
## 1. Executive Summary & The Unvarnished Truth
The **Ship of Theseus** project has one of the most compelling narratives in open-source developer tooling: visualizing codebase entropy through the lens of ancient metaphysics. If Plutarch asked whether a ship whose wooden planks are gradually replaced remains the same vessel, Theseus asks whether a repository whose original commits have all been deleted remains the same software.
However, the current implementation has become what you accurately called a **"Goliath of a project."**
### How did a simple visualizer become a Goliath?
The project's commit history reveals an architectural tragedy in five acts:
1. **Act I (Prototype):** Started as a clean Python script (`analyse_repository.py`) + Vaaanilla JS chart.
2. **Act II (The Wall):** As soon as large repos like `facebook/react`, `numpy/numpy`, or `langchain` were analyzed, spawning thousands of `git blame` subprocesses choked Python’s Global Interpreter Lock (GIL), resulting in **20+ hour pipeline runs**.
3. **Act III (The Patch):** The team attempted to patch this by converting monolithic JSON into append-only JSONL files (`_history.jsonl`) and dumping granular state into `_state.json`.
4. **Act IV (The Half-Migration):** An in-memory Rust engine (`engine/src/main.rs`) was introduced using `libgit2` and `rayon`. The core snapshot analysis ran exponentially faster (minutes instead of hours). But instead of replacing the pipeline, Rust was grafted on as an opaque child process spawned by a Windows `.bat` script or Linux shell inside a Python wrapper.
5. **Act V (The Frankensystem):** The project now requires **two complete runtimes** (Python 3.12 via Poetry + Rust 2024 via Cargo), contains hundreds of lines of **zombie Python code**, suffers from a **silent schema desynchronization bug** between Python and Rust, commits **over 58 MB of uncompressed raw blame data** into Git history, and clones the same repository **twice** during a single CI run.
The good news? **The core problem is fundamentally small.** With 4 or 5 targeted architectural decisions, this Goliath can be reduced to a lean, lightning-fast, single-binary engine feeding a beautifully decoupled static frontend.
---
## 2. Domain & Specification: What This App Is Actually Supposed to Do
Before refactoring, we must cleanly define the target domain and functional contract of the application.
```
                      ┌──────────────────────────────────────┐
                      │    Target Git Repository (Remote)    │
                      └──────────────────┬───────────────────┘
                                         │ Clone / Fetch
                                         ▼
                      ┌──────────────────────────────────────┐
                      │            THESEUS ENGINE            │
                      │  • Walk Commit History (Quarterly/M) │
                      │  • Diff Git Tree to Tree             │
                      │  • Parallel Line-Porcelain Blame     │
                      │  • Track Fossil Identifiers          │
                      └──────────────────┬───────────────────┘
                                         │ Generates
                                         ▼
                      ┌──────────────────────────────────────┐
                      │        DATA PERSISTENCE LAYER        │
                      │  1. History Time-Series (Snapshots)  │
                      │  2. Fossils (Genesis + Living)       │
                      │  3. Milestones (Historical Context)  │
                      └──────────────────┬───────────────────┘
                                         │ Static Fetch (JSON)
                                         ▼
                      ┌──────────────────────────────────────┐
                      │        OBSERVATORY FRONTEND          │
                      │  • D3.js Stacked Area Graph          │
                      │  • Chronological vs Identity Modes   │
                      │  • Time Scrubber & Entropy Metrics   │
                      │  • Deep-linked Fossil Cards          │
                      └──────────────────────────────────────┘
```
### 2.1 The Core Domain Concepts
1. **Snapshot Periods:**
   - Pre-2025: Quarterly resolution (months `03`, `06`, `09`, `12`).
   - 2025+: Monthly resolution (`01` through `12`).
   - Each period selects the *chronologically latest commit* within that calendar month.
2. **Authorship Attribution:**
   - Every line of text in every tracked file at commit $C_t$ is mapped to its original `author-time` timestamp, bucketed by calendar year.
   - Generates a composition map: `{"2013": 45000, "2017": 12000, "2024": 85000}`.
3. **The Two Fossils:**
   - **Genesis Fossil (Historical):** The absolute oldest surviving line ever authored in the history of the repository (found in the root/initial commits). Frozen in time.
   - **Survivor Fossil (Living):** The single oldest line of code that is **still alive at HEAD today**. Shifts over time as developers refactor or delete legacy routines.
4. **Derived Entropy Metrics:**
   - **Birth Year:** The founding year of the codebase.
   - **Oldest Living Year:** The earliest year bucket with $>0$ surviving lines at HEAD.
   - **Foundation Retention Rate (Foundation Share):** Percentage of current lines from the founding year surviving at HEAD: $\frac{\text{Lines}_{\text{birth}}}{\text{Lines}_{\text{total}}} \times 100$ (or relative to Genesis: $\frac{\text{Lines}_{\text{birth at HEAD}}}{\text{Lines}_{\text{birth at Genesis}}} \times 100$).
   - **Mean Code Age:** Line-weighted average age of the codebase: $\frac{\sum (\text{Lines}_y \times (\text{Year}_{\text{current}} - y))}{\text{Lines}_{\text{total}}}$.
   - **Peak Preservation Year:** Historical year contributing the largest surviving block of code.
   - **Greatest Transformation Period:** Period of the single largest historical drop in original code lines (identifying major rewrites like React 16 Fiber or NumPy 2.0, reflecting quarterly granularity for pre-2025 snapshots).
5. **The Two Visualization Lenses:**
   - **Chronological Lens:** Standard stacked area chart displaying the gradual accumulation of new strata over time.
   - **Identity Lens:** Binary stacked view contrasting **Original Foundation Code** (Year 0) against all subsequent **Refactored Code** (Year $1 \dots N$).
---
## 3. System Design Ratings & Detailed Audits
### 3.1 Engine & Git Traversal Architecture (Rating: 5.5 / 10)
```
Current Reality:
[run_pipeline.py] ──> [analyse_repository.py] ──> [run_engine.bat] ──> [cargo run --release] ──> [engine.exe]
                               │
                       (340+ lines of dead
                        Python blame code)
```
#### What’s Wrong:
1. **The Zombie Code:** `scripts/analyse_repository.py` contains 556 lines of code. Approximately **340 lines** (lines 44 to 382) implement functions like `_blame_incremental_snapshot`, `analyze_single_snapshot`, and `_verify_line_count_guard`. **None of them are ever executed.** Line 434 delegates directly to `run_engine.bat` (or `./engine/target/release/engine`). Having 60% of a critical module exist as dead code is confusing and dangerous.
2. **The State Schema Desynchronization Timebomb *(Historical - Resolved in Issue #84)*:**
   - Previously, Python's `_data_io.py` wrote state formatted as `{"commit_hash": "...", "file_compositions": {...}}` while Rust wrote a flat dictionary, causing silent serde deserialization failures.
   - **Resolution:** `engine/src/main.rs` now shares the unified `StateData` struct with both `commit_hash` and `file_compositions`, verifies state commit match against git history, and logs deserialization warnings explicitly instead of failing silently.
3. **The `--reprocess` Temporal Corruption Bug *(Historical - Resolved in Issue #84)*:**
   - Previously, specifying `--reprocess <date>` skipped earlier snapshots while retaining the latest in-memory state file, causing historical diffs to apply against future state.
   - **Resolution:** The engine now enforces temporal sanity checks: reprocessing an earlier date wipes state from that target date forward and rebuilds history deterministically from the preceding snapshot boundary.
---
### 3.2 Data Storage, Persistence & Schema Design (Rating: 3.0 / 10)
```
Data Discrepancy:
data/processed/ (Served to browser):     43 KB  (Clean, fast, optimized)
data/raw/       (Committed to Git):   58,600 KB  (1,350x Bloated!)
```
#### What’s Wrong:
1. **The 1,465x Bloat Disaster:**
   - `data/raw/react_history.jsonl` is **21,918,963 bytes (21.9 MB)**.
   - We ran an audit on this file: every single snapshot entry still embeds the complete, uncompressed `file_compositions` tree for all ~3,000 files in the React repository.
   - When stripped of this redundant legacy key, the file is **14,960 bytes (14.9 KB)**.
   - **99.93% of the data committed to Git is dead weight.**
2. **Git Anti-Pattern:**
   - Committing 22 MB JSONL files to a Git repository is an anti-pattern. Git calculates binary and textual delta packs. With monthly CI jobs modifying counts across historical lines, the `.git` folder will balloon uncontrollably.
3. **State Loss Risk:**
   - State files (`data/state/{repo}_state.json`) do not store the tree OID or commit hash they correspond to in the Rust implementation. If the file is modified or out of sync, there is no validation check to verify that the state matches `prev_tree_oid`.
---
### 3.3 Fossil Extraction Subsystem (Rating: 3.5 / 10)
```
Pipeline Flow for 1 Repo:
Stage 1: Clone into ./temp_workdir -> Rust Blames HEAD -> Saves snapshots -> Deletes clone
Stage 2: Clone into ./temp_fossil  -> Python Blames HEAD -> Saves fossils   -> Deletes clone
```
#### What’s Wrong:
1. **Duplicate Clones:** In `run_pipeline.py`, Stage 1 clones the target repo into `./temp_workdir_{slug}`, runs Rust analysis, and deletes it. Then Stage 2 (`add_fossils.py`) clones the *exact same repository* into `./temp_fossil_repos/{name}`, runs fossil discovery, and deletes it. This doubles the network bandwidth and disk I/O in CI.
2. **Completely Redundant Blame:**
   - The "Survivor Fossil" is the oldest line alive at `HEAD`.
   - In Stage 1, the Rust engine **already blamed every single tracked file at HEAD** to calculate the latest snapshot composition!
   - Instead of tracking the single oldest line during the Rust blame loop, Stage 2 re-spawns Python, opens `subprocess.Popen(["git", "blame"])`, and blames thousands of files a second time in Python.
3. **Genesis Fossil Naivety:**
   - `get_genesis_fossil` runs `git log --all --pretty=format:%H %at`, pipes the entire commit log of projects like React or NumPy (tens of thousands of commits) into Python memory, sorts them in Python, and sequentially executes `git diff-tree` and `git show` until it finds non-empty lines.
   - In Git, root commits can be queried directly via `git rev-list --max-parents=0 HEAD`.
---
### 3.4 CI/CD & Pipeline Orchestration (Rating: 6.0 / 10)
```mermaid
flowchart LR
    A[Cron: 1st of Month] --> B[Discover Repos]
    B --> C[Matrix Runner: 5 Repos]
    subgraph Runner [Each GitHub Actions Runner]
        C1[Setup Python 3.12]
        C2[Setup Poetry]
        C3[Setup Rust Toolchain]
        C4[cargo build --release]
        C5[Clone Repo #1 -> Rust Blame]
        C6[Clone Repo #2 -> Python Blame]
        C7[Upload 25MB Artifacts]
    end
    C --> Runner
    Runner --> D[Create PR: Download & Commit 60MB Diff]
```
#### What’s Good:
- Matrix execution allows individual repositories to succeed or fail independently.
- Caching of Cargo dependencies via `Swatinem/rust-cache` with pinned commit SHA.
- Automatic PR creation with markdown status reports.
#### What’s Bad:
- **Massive Runner Overhead:** Because the pipeline is split between Python and Rust, every CI matrix job must install Python 3.12, install Poetry, download pip packages, install `cargo`, compile the Rust engine, and run both environments.
- **Artifact Quota Bloat:** The pipeline uploads full raw JSONL and state files as artifacts across matrix jobs. Uploading 25 MB per repository per month quickly consumes GitHub storage allowances.
- **Windows Batch Traps:** `build_engine.bat` and `run_engine.bat` have `pause` statements on lines 15 and 19. If executed by a headless service on Windows, any error causes the runner to hang indefinitely waiting for standard input.
---
### 3.5 Frontend Architecture & Client-Side Delivery (Rating: 6.5 / 10)
#### What’s Good:
- **Design Integrity:** The visual implementation of "The Observatory" is exceptional. The OKLCH palette, absence of cheesy glassmorphism/neon gradients, Playfair serif typography, and dark planetarium tones align with `DESIGN.md`.
- **Accessibility:** Keyboard shortcuts (`1`-`9` for repos, `M` for mode toggle, `S` for scale toggle, `Left`/`Right` arrow keys for scrubber navigation) are thoughtful.
- **Fast Client Payloads:** Processed JSON files in `data/processed/` are small (~1.5 KB to 25 KB), loading in under 50ms over broadband.
#### What’s Bad:
- **The 1,189-line God Object (`app.js`):** Everything is lumped into a single class: DOM event wiring, D3 SVG generation, SVG axis manipulation, tooltip positioning math, keyboard listeners, legend hover toggling, Web3Forms Ajax submissions, and fossil GitHub link formatting.
- **Unpinned CDN Dependency:** D3.js is imported via `<script src="https://d3js.org/d3.v7.min.js"></script>`. If the user is offline, on a restricted corporate proxy, or if d3js.org experiences CDN downtime, the entire site renders blank.
- **Security & Asset Leakage in `wrangler.jsonc`:**
  ```jsonc
  "assets": {
    "directory": "."
  }
  ```
  This setting exposes the **entire repository directory** via Cloudflare Workers. Anyone can curl:
  - `https://theseus.asifdotexe.workers.dev/data/raw/react_history.jsonl` (22 MB download)
  - `https://theseus.asifdotexe.workers.dev/engine/src/main.rs` (Internal Rust source)
  - `https://theseus.asifdotexe.workers.dev/build_engine.bat`
  Only frontend distribution assets (`index.html`, `style.css`, `app.js`, `manifest.json`, `assets/`, `data/processed/`) should ever be served.
- **Placeholder Secret in Client Code:** `app.js` line 144 contains `const WEB3FORM_KEY = "__WEB3FORM_ACCESS_KEY__";`. The journal mentions an edge function was written to handle this, but the client code was reverted to a static stub that fails unless edited before deployment.
---
### 3.6 Codebase Hygiene & Repository Cleanliness (Rating: 4.0 / 10)
#### What’s Wrong:
1. **The Root Directory Dumping Ground:**
   There are 26 files in the root folder!
   - `.gitignore`, `.nojekyll`, `.pre-commit-config.yaml`
   - `build_engine.bat`, `run_engine.bat`
   - `poetry.lock`, `pyproject.toml`
   - `manifest.json`, `robots.txt`, `sitemap.xml`, `wrangler.jsonc`
   - `theseus.config.json`
   - `app.js`, `index.html`, `style.css`
   - `DESIGN.md`, `PRODUCT.md`, `journal.md`, `python-to-rust.md`, `README.md`, `LICENSE`
   - `llms.txt`, `llms-full.txt`
   Build scripts, deployment manifests, articles, documentation, frontend assets, configuration, and lockfiles are intermingled without structure.
2. **The Broken Orphan Test:**
   `scripts/test_data_io.py` is located in `scripts/` instead of `tests/`. It imports functions (`load_snapshot_data`, `save_snapshot_data`) that were deleted from `_data_io.py`. Running `poetry run pytest` without arguments discovers this file and crashes immediately with `ModuleNotFoundError` / `ImportError`.
---
### Overall System Scorecard
| Subsystem | Rating | Primary Bottleneck / Risk |
| :--- | :---: | :--- |
| **Engine & Traversal** | **5.5 / 10** | Hybrid Python-to-Batch-to-Rust execution; 340 lines of zombie Python; silent serde state failure. |
| **Data & Storage** | **3.0 / 10** | 1,465x bloat (22MB file that should be 15KB); raw files committed directly to Git. |
| **Fossil Subsystem** | **3.5 / 10** | Redundant 2nd clone; full HEAD blame in Python duplicated after Rust already blamed HEAD. |
| **CI/CD Pipeline** | **6.0 / 10** | Matrix setup overhead (Poetry + Cargo on all runners); massive artifact transfers. |
| **Frontend & UI** | **6.5 / 10** | 1,200-line monolithic `app.js`; entire repo served publicly on Cloudflare; CDN unpinned. |
| **Repo Hygiene** | **4.0 / 10** | 26 files cluttering root; broken orphan test in `scripts/`; batch `pause` traps. |
| **Composite Score** | **4.75 / 10** | **Architecturally disjointed; high operational friction; high refactoring leverage.** |
---
## 4. The Good, The Bad, and The Catastrophic
```
┌─────────────────────────────────────────────────────────────────────────────┐
│                                  THE GOOD                                   │
├─────────────────────────────────────────────────────────────────────────────┤
│  ✓ Core Concept: The Ship of Theseus analogy is captivating and memorable.  │
│  ✓ Visual Language: Strict adherence to "The Observatory" aesthetic.        │
│  ✓ Typography: Playfair Display + JetBrains Mono pairing works cleanly.     │
│  ✓ Rust Performance: In-memory libgit2 + Rayon is the right compute choice. │
│  ✓ Frontend UX: Arrow-key scrubbing, keyboard shortcuts, smooth transitions.│
└─────────────────────────────────────────────────────────────────────────────┘
                                       │
┌─────────────────────────────────────────────────────────────────────────────┐
│                                  THE BAD                                    │
├─────────────────────────────────────────────────────────────────────────────┤
│  ✗ Dual Runtimes: Forcing both Python and Rust for a simple CLI pipeline.   │
│  ✗ Zombie Code: 340+ lines of unused Python blame algorithms left behind.   │
│  ✗ Double Clones: Cloning massive repos twice per pipeline invocation.      │
│  ✗ Monolithic JS: 1,200 lines in a single unstructured app.js file.         │
│  ✗ Root Clutter: 26 files competing for attention in repository root.       │
└─────────────────────────────────────────────────────────────────────────────┘
                                       │
┌─────────────────────────────────────────────────────────────────────────────┐
│                              THE CATASTROPHIC                               │
├─────────────────────────────────────────────────────────────────────────────┤
│  ⚠ 1,465x Data Bloat: react_history.jsonl is 22MB instead of 15KB.          │
│  ⚠ Silent State Desync: Rust fails silently on Python state, breaking cache.│
│  ⚠ Public Exposure: Cloudflare serves root dir, leaking raw data & scripts. │
│  ⚠ Reprocess Bug: Reprocessing old snapshots corrupts latest in-memory state.│
│  ⚠ CI Hang Traps: Windows batch files contain interactive pause statements. │
└─────────────────────────────────────────────────────────────────────────────┘
```
---
## 5. The "Recursive" Core & The Lean Architecture Vision
You noted: *"Since it's recursive, we can optimize it... ideally, it should be a few smart decisions that can probably make this tool a bit more leaner."*
Let’s unpack what is truly **recursive** in this problem and how we exploit it to eliminate 80% of the codebase:
### 5.1 The Mathematical Reality of Codebase Entropy
A Git repository is a directed acyclic graph (DAG) of trees. Each tree points to subtrees and blobs.
In an incremental pipeline, snapshot state is a recurrence relation:
$$S_t = S_{t-1} \oplus \Delta(T_{t-1}, T_t)$$
Where:
- $S_t$ is the line-ownership distribution at snapshot $t$.
- $T_t$ is the root Git Tree OID at snapshot $t$.
- $\Delta(T_{t-1}, T_t)$ is the set of files that were added, modified, or deleted between trees.
### 5.2 Why the Current System Misses the Recursive Optimization
Currently, the engine does a shallow flat file diff:
1. It compares tree $T_{t-1}$ to $T_t$ to get changed file paths.
2. For every changed file path, **it re-blames the entire file from scratch**, parsing every line.
3. If a 10,000-line file has 1 line edited, it blames all 10,000 lines.
4. It ignores tree-level Merkle hashes. If an entire directory (e.g. `src/components/`) was untouched between 2021 and 2023, its subtree OID is identical.
### 5.3 The 4 Smart Decisions to Make Theseus Lean
```
DECISION 1: Consolidate Engine into 100% Rust Binary
  Eliminate Python, Poetry, pyproject.toml, and .bat wrappers from the data pipeline.
  Rust handles: git clone -> snapshot traversal -> blame -> fossils -> minified graph JSON.
DECISION 2: Single-Pass Combined Blame & Fossil Discovery
  During the snapshot loop, the final snapshot at HEAD is blamed.
  The engine captures:
    a) Composition histogram: {year -> count}
    b) Survivor fossil: min(author_timestamp) across all blamed hunks
  The living fossil is produced as a free zero-cost side-effect of the snapshot blame!
  Fossil stage runtime drops from 10 minutes to 0.00 seconds.
DECISION 3: Purge Legacy File Compositions (58 MB -> 75 KB)
  Strip the dead 'file_compositions' key from all history files.
  Save state strictly as a compact binary or single-file state cache.
  Git repository shrinks by tens of megabytes; network transfers become instantaneous.
DECISION 4: Isolate Frontend Assets in a Clean 'public/' or 'dist/' Directory
  Move index.html, style.css, app.js, and assets/ into a dedicated web root.
  Cloudflare Workers only serves public distribution assets.
  Zero risk of data leakage; clean project root.
```
---
## 6. Critical System Design Questions for the Engineering Team
Before launching into the refactoring spree, reflect on these foundational questions:
### Category 1: Product Scope & Target Audience
1. **Who is the core user?** Is this an educational/philosophical showcase, or is it intended to become a production developer CLI tool that teams run against their private repositories in CI/CD?
-> In the current state it is educational / philosophical but ideally in future I want to make it like a CLI tool as well, but for the sake of this refactor, we must think of it as educational / philosophical
2. **Static Gallery vs. On-Demand Tool?** Currently, the site is a curated gallery of 5 open-source projects (React, NumPy, Zed, LangChain, Claude Code). Do you want it to remain a curated exhibit, or should any visitor be able to type `owner/repo` and generate an on-demand analysis?
-> That is tricky, so ideally I would want to expand the list of repositories but I don't want it to be user driven as of right now as the current architecture is built to be static and serverless, we can take requests and show them on the UI once we process them interally.
3. **Milestone Attribution:** Milestones are currently hardcoded in `theseus.config.json`. Should milestones be automatically extracted from Git release tags, GitHub Releases, or remain curated manually for narrative control?
-> Ideally it should be curated through the releases and git release tags, that would be the best as it is easy to flag and show relative process of thinngs. so no moving away from hardcoding is better.
### Category 2: Runtime & Engine Architecture
4. **Why keep Python in the data pipeline?** Since Rust already compiles with `git2`, `rayon`, `serde`, and `clap`, why shouldn't the Rust binary be the **sole** tool? What does Python provide in Stage 2 (fossils) and Stage 3 (cleanup) that Rust cannot do in 15 lines of code?
-> I am fine making that move, we can become completely rust based as long as code is written well and a lot of comments explain what is being done, the comments should nnot be written as code written verbatim but why behind the code written.
5. **Why batch scripts?** What was the motivation for `build_engine.bat` and `run_engine.bat`? If a CLI binary is compiled in release mode, why not invoke the binary directly or wrap it in a lightweight Taskfile/Makefile?
-> I think that was lazy implementation, make it a binary actually or do whatever is better in order to make it better, wrap it however you want in a taskfile or makefile.
6. **Error Recovery & Resume:** If an analysis job crashes at snapshot 45 of 60, does the pipeline resume cleanly? (Currently, `--reprocess` corrupts in-memory temporal state due to the unpinned `file_compositions` bug).
-> I really do not have any idea about this, I don't recall.
### Category 3: Git Traversal & Algorithms
7. **Temporal Bucketing Logic:** Why quarterly before 2025 and monthly after 2025? Does this arbitrary split create artificial density changes in the area chart curves? Would a dynamic bucketing strategy (e.g. 50 evenly spaced intervals across repository lifespan) provide smoother visualizations?
-> I mean, this would be hard because it won't make a consistent split across varying size of the repo, so smmaller repositories will have meaningless small slices, stick to the quarter and monthly split. I am fine with granularity density changes.
8. **Authorship vs. Committer Timestamp:** Repositories migrated from SVN/Perforce/Mercurial (or with rebased PRs) often have distorted `committer-time`. `add_fossils.py` uses `author-time`, but `engine/src/main.rs` uses `commit.committer().when()`. Which timestamp represents true code age?
-> You are more technically sound, you tell me what is more robust and justify your choice if we change things with a rationale.
9. **File Rename & Line Invalidation:** How does the current blame handle file renames? Libgit2's `BlameOptions` defaults without `track_copies_same_file` or `track_copies_any_commit_copies`. Does a directory reorganization falsely reset old lines to the reorganization year?
-> Yes current approach is naive and namechanges are considered file changed, is there a better a better way to handle it?
### Category 4: Data Layer, Persistence & Bloat
10. **Why are raw history files checked into Git?** Why are raw JSONL and state files tracked in Git rather than uploaded to GitHub Release assets, Cloudflare R2 / S3, or treated as ephemeral CI cache?
-> Release assets will die after some time right? why shouldn't they be tracked? also is Cloudflare R2 free to us to work with? as currently the constraintt is to keep the pipeline running at 0 INR
11. **Do we need JSON Lines at all?** Given that the frontend only reads `data/processed/{repo}_graph.json` (which is only ~10 KB), why not produce the final graph JSON directly in the engine and eliminate the three-tier `raw -> state -> processed` directory labyrinth?
-> I agree, make it leaner, we do not need it.
12. **Why not SQLite?** If we ever want granular queries (e.g., "Show me which files hold the 2013 code in React"), would a lightweight, single-file SQLite database like `theseus.db` be cleaner than dozens of `.jsonl`, `_state.json`, `_fossils.json`, and `_graph.json` files?
-> I  want to keep it free, not pay for anything hence SQL would add overhead right? they will have a load time, currentlty the application is really quick and instant. and also the constraint of not spending a single rupee
### Category 5: Frontend & Security Architecture
13. **Why Vanilla JS monolith over minimal ES6 modules?** The journal mentions frontend modularization into `js/` was attempted and then reverted. Why? Was it bundler fatigue? Can we have clean, native browser ES6 modules (`import { renderChart } from './chart.js'`) with zero build step?
-> We can make that change actually, if it is easier to maintain
14. **How should repo requests be handled?** The Web3Forms access key is currently a broken placeholder in client code. Should repo requests go through a free Cloudflare Worker edge endpoint with a ratelimit, or should the form simply open a pre-filled GitHub Issue template?
-> If it is free and can be implemented well, then go for it, if we can do it without Web3Forms. constraint is money actually need to keep it as zero INR
15. **Offline & CDN Resilience:** Should critical libraries like D3.js be vendor-pinned in `vendor/` to allow offline work, faster loading, and immunity to third-party outages?
-> Makes sesne do it.
---
## 7. Step-by-Step Refactoring Action Plan
Here is the tactical blueprint for the upcoming refactoring spree:
```mermaid
flowchart TD
    subgraph Phase 1: Repo Tidy & Hygiene
        P1A[Delete zombie code in scripts/]
        P1B[Delete broken scripts/test_data_io.py]
        P1C[Remove interactive pause from .bat]
        P1D[Move static web assets to public/]
    end
    subgraph Phase 2: Data Purge
        P2A[Strip file_compositions from JSONL]
        P2B[Shrink raw data from 58MB to 75KB]
        P2C[Update wrangler.jsonc assets dir]
    end
    subgraph Phase 3: Engine Unification
        P3A[Port fossil extraction into Rust]
        P3B[Port graph generation into Rust]
        P3C[Fix reprocess temporal bug in Rust]
        P3D[Fix state schema match commit_hash]
    end
    subgraph Phase 4: Frontend Polish
        P4A[Modularize app.js into ES6 modules]
        P4B[Vendor D3.js locally]
        P4C[Implement secure request endpoint]
    end
    Phase 1 --> Phase 2 --> Phase 3 --> Phase 4
```
### Phase 1: Rapid Cleanup & Hygiene (Immediate Wins)
- [ ] **Delete broken test:** Delete `scripts/test_data_io.py` or fix it and move it to `tests/`.
- [ ] **Delete dead Python code:** Remove lines 44–382 from `scripts/analyse_repository.py`.
- [ ] **Fix batch script traps:** Remove `pause` statements from `build_engine.bat` and `run_engine.bat`.
- [ ] **Structure root files:**
  - Move documentation drafts (`python-to-rust.md`, `journal.md`) into a `docs/internals/` or `archive/` folder.
  - Create a clean `web/` or `public/` directory for `index.html`, `style.css`, `app.js`, and `manifest.json`.
### Phase 2: The Data Layer Purge (Immediate 58 MB Saving)
- [ ] **Strip legacy compositions:** Run a one-liner cleanup script across `data/raw/*_history.jsonl` to strip the `file_compositions` key.
- [ ] **Commit clean data:** Watch the repository footprint drop from 58 MB to under 100 KB.
- [ ] **Secure Cloudflare configuration:** Update `wrangler.jsonc` so `assets.directory` points exclusively to `public/` or `web/`.
### Phase 3: Engine Unification (Eliminating the Frankenstein)
- [ ] **Single-Pass Blame & Fossils:** Update `engine/src/main.rs` to track the oldest alive line during the final snapshot blame.
- [ ] **Genesis via Root Commits:** Add root commit inspection in Rust to extract Genesis fossil in 5ms.
- [ ] **Direct Graph Output:** Let `engine` output `data/processed/{repo}_graph.json` directly.
- [ ] **Retire `add_fossils.py` & `cleanup_data.py`:** Eliminate Stage 2 and Stage 3 entirely. The pipeline becomes a single command:
  ```bash
  cargo run --release -p engine -- --repo facebook/react
  ```
### Phase 4: Frontend Modernization
- [ ] **Decouple `app.js`:** Split into 3 readable, native ES6 modules (no webpack/vite required):
  - `web/js/api.js`: Manifest and JSON fetching.
  - `web/js/chart.js`: D3 scales, area paths, axes, and scrubber logic.
  - `web/js/ui.js`: Tooltips, metrics calculation, keyboard navigation, and fossil cards.
- [ ] **Local D3 Dependency:** Vendor `d3.v7.min.js` in `web/vendor/d3.min.js`.
- [ ] **Edge API for Requests:** Either route repo requests through a Cloudflare Worker edge function or replace the form with a direct GitHub Issue redirect:
  `https://github.com/Asifdotexe/Theseus/issues/new?title=Repo+Request:+owner/repo`.
---
## Final Words
Theseus has all the raw ingredients of a showcase open-source project: philosophical depth, a clear aesthetic vision, and a fascinating data premise.
By eliminating the hybrid runtime friction, stripping the 58 MB data bloat, and consolidating the analysis into a single-pass engine, you will transform this project from a fragile Goliath into a lean, elegant instrument worthy of its mythological name.
```
#EF:docs/internals/SYSTEM_DESIGN_AUDIT.md

#SF:docs/internals/UI_UX_AUDIT_AND_VISION.md
```md
# Ship of Theseus: Comprehensive Frontend UI/UX Audit & Re-envisioning Blueprint
> **Date:** October 24, 2026
> **Status:** Strategic UI/UX Architecture & Experience Appraisal
> **Target:** Frontend Client (`public/index.html`, `public/style.css`, `public/chart.js`, `public/ui.js`, `public/app.js`)
> **Verdict:** *A profound metaphysical concept reduced to a generic developer dashboard. The core data is extraordinary, but its visual representation fails to evoke the contemplative wonder of Plutarch's paradox.*
---
## Table of Contents
1. [Executive Summary & The Visual Paradox](#1-executive-summary--the-visual-paradox)
2. [The Current Reality vs. The Observatory Ideal](#2-the-current-reality-vs-the-observatory-ideal)
3. [The 5 Core Experiential & Visual Sins](#3-the-5-core-experiential--visual-sins)
   - [3.1 The Rainbow Pastry Layer Cake (Perceptual Failure of Age)](#31-the-rainbow-pastry-layer-cake-perceptual-failure-of-age)
   - [3.2 The Temporal Disconnection (Scrubber vs. Static HUD)](#32-the-temporal-disconnection-scrubber-vs-static-hud)
   - [3.3 The SaaS Metric Card Cliché (Identical Box Grid)](#33-the-saas-metric-card-cliché-identical-box-grid)
   - [3.4 The Buried Relics (Under-staged Fossils)](#34-the-buried-relics-under-staged-fossils)
   - [3.5 The SEO Intrusion & Fragmented Narrative Arc](#35-the-seo-intrusion--fragmented-narrative-arc)
4. [Detailed Subsystem Ratings & Code Audits](#4-detailed-subsystem-ratings--code-audits)
   - [4.1 Visual Hierarchy & Spatial Architecture (Rating: 5.0 / 10)](#41-visual-hierarchy--spatial-architecture-rating-50--10)
   - [4.2 Data Visualization Ergonomics & D3 Craft (Rating: 6.0 / 10)](#42-data-visualization-ergonomics--d3-craft-rating-60--10)
   - [4.3 Interaction Design, Scrubber & Real-Time Feedback (Rating: 4.5 / 10)](#43-interaction-design-scrubber--real-time-feedback-rating-45--10)
   - [4.4 Design System Rigor & Token Fidelity (Rating: 6.5 / 10)](#44-design-system-rigor--token-fidelity-rating-65--10)
   - [4.5 Accessibility, Contrast & Responsive Adaptability (Rating: 5.5 / 10)](#45-accessibility-contrast--responsive-adaptability-rating-55--10)
   - [Overall Frontend Experience Scorecard](#overall-frontend-experience-scorecard)
5. [The Re-envisioned Concept: The Metaphysical Observatory](#5-the-re-envisioned-concept-the-metaphysical-observatory)
   - [5.1 The Metaphor: Software Geology & Archaeological Strata](#51-the-metaphor-software-geology--archaeological-strata)
   - [5.2 Chromatic Aging: The Geological Palette](#52-chromatic-aging-the-geological-palette)
   - [5.3 The Synchronized Temporal HUD (The Time Machine)](#53-the-synchronized-temporal-hud-the-time-machine)
   - [5.4 The Relic Chamber: Elevating Living and Genesis Fossils](#54-the-relic-chamber-elevating-living-and-genesis-fossils)
   - [5.5 The Core Sample Tool: Interactive Strata Cross-Section](#55-the-core-sample-tool-interactive-strata-cross-section)
6. [Component-by-Component Redesign Specifications](#6-component-by-component-redesign-specifications)
7. [Phased Implementation Roadmap](#7-phased-implementation-roadmap)
---
## 1. Executive Summary & The Visual Paradox
The **Ship of Theseus** project has solved one of the hardest engineering challenges in developer telemetry: high-speed, parallel, line-level historical provenance across a decade of git commits. Its Rust engine extracts deterministic Genesis and Survivor fossils in seconds.
Yet when a user opens the webpage, what do they experience?
They are greeted by a web page that looks like **every developer portfolio and AI SaaS dashboard built since 2024**:
- A dark background with artificial noise overlay.
- A rainbow stacked area chart where 2013 code is bright turquoise and 2014 code is lavender.
- Five identical rounded rectangles asking rhetorical questions with two-digit numbers and tiny labels.
- A "Request a repository" input field jammed awkwardly in the center of the reading experience.
- Two tiny monospace grey boxes at the bottom of the page containing the most astonishing discoveries in the entire project: the surviving lines of founding code.
- A massive wall of boilerplate FAQ accordion items pasted at the footer for search engine bots.
### The Unvarnished Truth
The current frontend commits the ultimate design mistake: **it treats a philosophical inquiry into software identity as a telemetry dashboard.**
Instead of feeling like an astronomer looking through a telescope at the slow, majestic drift of stellar matter, the user feels like a DevOps engineer glancing at a Datadog monitor. The visual language contradicts the creative north star defined in `PRODUCT.md`.
---
## 2. The Current Reality vs. The Observatory Ideal
| Aspect | Current Reality | The Observatory Ideal |
| :--- | :--- | :--- |
| **Atmospheric Register** | Generic dark-mode SaaS dashboard with CSS noise. | Quiet, reverent, astronomical observatory. The data is a deep window into time. |
| **Color Semantics** | Modulo rainbow hue spin: `(195 + yearIdx * 36) % 360`. | Geological aging ramp: ancient code has the warm patina of bronze and pyrite; modern code glows with crisp glacial seafoam. |
| **Temporal Relationship** | Scrubber moves an indicator line; metric cards stay frozen at HEAD. | Full temporal synchronization: scrubbing through time rewinds all metrics, strata shares, and living fossils to that exact month. |
| **Relic Artifacts (Fossils)** | Plain grey bash boxes placed below a submission form. | Museum relic pedestals: elevated historical code fragments with diff context, line pointers, and reverent typography. |
| **Information Architecture** | Vertical stack of disjointed sections interrupted by an input form. | Unified single-canvas narrative: Observatory Bridge -> The Living Strata -> Temporal HUD -> Relic Chamber -> Epilogue. |
| **Analytical Depth** | Static percentages at HEAD (`percent-replaced`). | Interactive Core Sampling: click or hover any year stratum to isolate its lifecycle from birth to extinction. |
---
## 3. The 5 Core Experiential & Visual Sins
### 3.1 The Rainbow Pastry Layer Cake (Perceptual Failure of Age)
In [public/chart.js:51-57](file:///C:/Users/sayye/dev/active/Theseus/public/chart.js#L51-L57), the chart calculates layer fill colors using:
```javascript
const yearIdx = years.indexOf(seriesName);
return `oklch(70% 0.14 ${(195 + yearIdx * 36) % 360})`;
```
This is a fatal visual flaw. In data visualization science (Bertin, Tufte, Cleveland), **hue represents categorical identity, not ordered continuous sequences like time**.
When 2016 is magenta, 2017 is green, and 2018 is amber, the human visual cortex cannot discern chronological progression. The chart looks like a pastry layer cake. A user looking at React or NumPy cannot intuitively tell whether the green band is older or newer than the purple band without constantly darting their eyes back and forth to the legend.
### 3.2 The Temporal Disconnection (Scrubber vs. Static HUD)
In [public/chart.js:401-447](file:///C:/Users/sayye/dev/active/Theseus/public/chart.js#L401-L447), the time scrubber allows users to drag a vertical guide line across the timeline.
However, in [public/ui.js:12-101](file:///C:/Users/sayye/dev/active/Theseus/public/ui.js#L12-L101), `updateInsights()` calculates metrics strictly against:
```javascript
const last = points[points.length - 1]; // HEAD only!
```
When a user scrubs to June 2016 (when React 15 shipped), the tooltip displays historical numbers, but the prominent insight cards below still scream:
- "0.0% of current codebase is foundation code"
- "Average code age: 8.4 yrs"
- "Earliest code still here: 2014"
The visual interface is schizophrenic: the canvas is in the past, but the dashboard is in the future.
### 3.3 The SaaS Metric Card Cliché (Identical Box Grid)
In [public/index.html:273-369](file:///C:/Users/sayye/dev/active/Theseus/public/index.html#L273-L369), five identical cards sit in an auto-fitting grid:
1. "How much foundation remains?"
2. "How old is the code?"
3. "When was the biggest rewrite?"
4. "Which year's code survives most?"
5. "What's the average code age?"
Each card repeats the exact same structure: question header -> question mark tooltip circle -> giant bold monospace number -> small muted label.
This explicitly violates `PRODUCT.md`:
> *"Anti-references: Generic SaaS dashboard conventions (hero-metric template, identical card grids, side-stripe borders)."*
Five identical metric cards dilute focus. There is no hierarchy. What is the single most vital truth about this repository? The interface refuses to tell you.
### 3.4 The Buried Relics (Under-staged Fossils)
The most magical discovery in Theseus is that lines of code written by Jordan Walke in 2013 or Travis Oliphant in 2006 are still running in production today without being edited.
Yet in [public/index.html:411-462](file:///C:/Users/sayye/dev/active/Theseus/public/index.html#L411-L462), the fossils are placed near the very bottom of the page, below a form asking users to submit a repository URL! They look like unformatted code blocks inside low-contrast cards.
This is an inversion of emotional value. The fossils are the climax of the story. They should feel like ancient archaeological artifacts recovered from the deep strata of digital history.
### 3.5 The SEO Intrusion & Fragmented Narrative Arc
At [public/index.html:152-155](file:///C:/Users/sayye/dev/active/Theseus/public/index.html#L152-L155), directly beneath the hero title, sits a blockquote:
```html
<blockquote class="aeo-extraction">
    <strong>What is the Ship of Theseus Code Visualizer?</strong>
    <span>Ship of Theseus is an open-source tool that analyzes Git histories...</span>
</blockquote>
```
And at [public/index.html:496-528](file:///C:/Users/sayye/dev/active/Theseus/public/index.html#L496-L528), seven nearly identical question-and-answer cards repeat basic marketing copy.
While SEO and AEO snippets have technical utility, inserting an informational definition block directly into the visual crescendo of the hero destroys the cinematic atmosphere. It reads as keyword stuffing rather than thoughtful exposition.
---
## 4. Detailed Subsystem Ratings & Code Audits
### 4.1 Visual Hierarchy & Spatial Architecture
**Rating: 5.0 / 10**
#### Critical Findings:
1. **Vertical Rhythm is Chaotic:** The container gap is set to `--space-xl: 3rem`, causing disjointed vertical wandering. The eye jumps from Hero -> AEO Box -> Controls Bar -> Chart -> 5 Metric Cards -> Request Form -> Fossil Cards -> Personal Details -> FAQ Grid.
2. **The Request Form Interrupts the Climax:** Inserting `.repo-request` at line 371 before `.fossil-finder` at line 411 breaks the cognitive flow of analysis.
3. **The Viewport is Constrained:** The chart max-width is boxed at 1400px with heavy margin padding. The visualization should feel panoramic and expansive.
---
### 4.2 Data Visualization Ergonomics & D3 Craft
**Rating: 6.0 / 10**
#### Critical Findings:
1. **Unnatural Monotone Smoothing:** [public/chart.js:121](file:///C:/Users/sayye/dev/active/Theseus/public/chart.js#L121) applies `d3.curveMonotoneX`. When sharp codebase transformations occur (e.g., massive file deletions in React 16 Fiber), monotone curves soften and blur the historical cliff into a gentle hill, disguising the true violence of code deprecation.
2. **Gradient Fade Sinks Legibility:** Each area layer uses a linear gradient fading from 0.9 to 0.4 opacity ([public/chart.js:68-78](file:///C:/Users/sayye/dev/active/Theseus/public/chart.js#L68-L78)). In stacked area charts, fading layers blend into the background abyss, making lower strata boundaries indistinguishable from chart empty space.
3. **Axis Typography is Undersized:** Axis text is hardcoded to 10px and 11px ([public/chart.js:180-201](file:///C:/Users/sayye/dev/active/Theseus/public/chart.js#L180-L201)), making date intervals difficult to read on 4K or high-DPI displays.
4. **Milestone Markers Lack Contextual Anchoring:** Milestone stars are rendered as tiny dots along a dashed vertical line. Hovering them relies on a secondary DOM inspection rather than an integrated historical bookmark on the timeline.
---
### 4.3 Interaction Design, Scrubber & Real-Time Feedback
**Rating: 4.5 / 10**
#### Critical Findings:
1. **Unidirectional Scrubber:** Dragging the scrubber across the canvas updates only the floating tooltip. It does not update:
   - The Foundation Retention percentage.
   - The Mean Code Age.
   - The Code Composition breakdown.
   - The Living Fossil at that point in time.
2. **Missing Stratum Isolation (Core Sampling):** Clicking a specific layer does nothing. Users cannot click "2015" to isolate only the code authored in 2015 and watch its survival curve decay over time.
3. **Tooltip Disorientation:** The tooltip floats with mouse movements and clamps near canvas edges, often obscuring the exact year boundary the user is trying to inspect.
---
### 4.4 Design System Rigor & Token Fidelity
**Rating: 6.5 / 10**
#### Critical Findings:
1. **Design System Drift:** The automated detector found 16 token drift violations:
   - Non-token border radii: `4px`, `0.75rem`, `0.25rem` ([public/style.css:345, 361, 478, 1051](file:///C:/Users/sayye/dev/active/Theseus/public/style.css#L345-L1051)).
   - Non-token raw OKLCH alphas: `oklch(100% 0 0 / 0.08)`, `oklch(100% 0 0 / 0.2)` ([public/style.css:735, 909](file:///C:/Users/sayye/dev/active/Theseus/public/style.css#L735-L909)).
   - Hardcoded hex colors in `noscript`: `#f8d7da`, `#721c24` ([public/index.html:135](file:///C:/Users/sayye/dev/active/Theseus/public/index.html#L135)).
2. **Font Pairing Underutilization:** `Playfair Display` is loaded via Google Fonts but only used on the single `.title` class. The rest of the interface defaults to `JetBrains Mono`, creating an unbalanced typographic hierarchy.
---
### 4.5 Accessibility, Contrast & Responsive Adaptability
**Rating: 5.5 / 10**
#### Critical Findings:
1. **Low Contrast Tertiary Text:** `--frost: oklch(45% 0.015 255)` on `--abyss: oklch(2.5% 0.005 260)` achieves a contrast ratio of only ~3.1:1, failing WCAG AA (4.5:1 required for small text) on hints, axis labels, and metric captions.
2. **Touch Target Deficits:** Mode toggle buttons (`Chrono`, `Identity`, `Linear`, `Log`) have a height of ~28px, failing the standard 44px touch target guideline on touchscreens.
3. **Screen Reader Blind Spot:** When interacting with the D3 chart via keyboard arrow keys, screen readers receive raw coordinates but no dynamic live region announcement summarizing the current snapshot state.
---
### Overall Frontend Experience Scorecard
| Dimension | Weight | Score | Verdict |
| :--- | :---: | :---: | :--- |
| Visual Hierarchy & Atmosphere | 20% | **5.0 / 10** | Cluttered hero, SaaS card repetition, buried relics. |
| Data Viz Ergonomics (D3) | 25% | **6.0 / 10** | Rainbow hue cake, opacity fading, washed strata. |
| Temporal Interaction & Scrubber | 20% | **4.5 / 10** | Scrubber does not update summary metrics or HUD. |
| Design System Rigor | 15% | **6.5 / 10** | Good palette foundation; token drift in radius and alphas. |
| Accessibility & Responsive Shell | 20% | **5.5 / 10** | Low contrast on tertiary text; small mobile touch targets. |
| **Composite UI/UX Score** | **100%** | **5.45 / 10** | **Mediocre (Urgent Re-envisioning Needed)** |
---
## 5. The Re-envisioned Concept: The Metaphysical Observatory
We do not need another dashboard. We need an **Observatory of Codebase Entropy**.
```
┌──────────────────────────────────────────────────────────────────────────────────┐
│  OBSERVATORY CREST                                                               │
│  "Does a codebase remain the same if every line is replaced?"                    │
│  [Repository Switcher: React ▾]          [Temporal Lens: Chrono | Identity]      │
├──────────────────────────────────────────────────────────────────────────────────┤
│                                                                                  │
│  THE LIVING STRATA (Panoramic Geological Canvas)                                 │
│                                                                                  │
│  Lines ▲                                                                         │
│  2.0M  │   ............................................... (2026 Head)           │
│        │                 ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ [Glacial Cyan - Fresh] │
│  1.0M  │         ▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒ [Basalt Gray - Middle] │
│        │   ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ [Bronze Ember - Origin]│
│     0  └───┴──────────┴──────────┴──────────┴──────────┴─────────────────────────►│
│            2014       2016       2018       2020       2022       2024      Time │
│                                ▲                                                 │
│                        [Scrubber Handle: June 2017]                              │
├──────────────────────────────────────────────────────────────────────────────────┤
│  SYNCHRONIZED TEMPORAL TELEMETRY (Updates dynamically as you scrub)              │
│  ┌───────────────────────┬───────────────────────┬────────────────────────────┐  │
│  │ TIME SNAPSHOT         │ FOUNDATION SURVIVAL   │ CODEBASE COMPOSITION       │  │
│  │ June 2017 (React 16)  │ 12.4% Remaining       │ 1,240,119 Total Lines      │  │
│  │ 4.2 yrs mean age      │ -64% drop from birth  │ 14 Active Age Strata       │  │
│  └───────────────────────┴───────────────────────┴────────────────────────────┘  │
├──────────────────────────────────────────────────────────────────────────────────┤
│  THE RELIC CHAMBER (Side-by-Side Archaeological Artifacts)                       │
│  ┌────────────────────────────────────┐ ┌────────────────────────────────────┐  │
│  │ ⟐ HISTORICAL GENESIS FOSSIL        │ │ ◈ LIVING SURVIVOR FOSSIL           │  │
│  │ Commit 7f81a9 (May 29, 2013)       │ │ Commit 3b92ec (June 14, 2013)      │  │
│  │ src/renderers/dom/shared/utils.js  │ │ packages/react/src/ReactShared.js  │  │
│  │ Line 14: var ReactCurrentOwner = … │ │ Line 102: function warn(format) { …│  │
│  │ [View Initial Commit on GitHub ↗]  │ │ [View Living Line on GitHub ↗]     │  │
│  └────────────────────────────────────┘ └────────────────────────────────────┘  │
├──────────────────────────────────────────────────────────────────────────────────┤
│  EPILOGUE: THE PHILOSOPHY & REPOSITORY VAULT                                     │
│  • Plutarch's Paradox Expanded                                                   │
│  • Suggest a Repository (Integrated Drawer, not an invasive form)                │
└──────────────────────────────────────────────────────────────────────────────────┘
```
---
### 5.1 The Metaphor: Software Geology & Archaeological Strata
Codebases are not graphs; they are **sedimentary rock formations**.
- The founding commits are the bedrock (deep tectonic crust).
- Framework migrations (like React 16 Fiber or NumPy 2.0) are catastrophic extinction events that shear away ancient sediment.
- Active feature branches are the topsoil.
When users interact with Theseus, they should feel like **software geologists drilling a core sample into the history of human thought**.
---
### 5.2 Chromatic Aging: The Geological Palette
Replace the arbitrary rainbow hue formula with a **Perceptual Chromatic Aging Scale**:
- **Ancient Foundation Code (Year 0):** Warm Bronzed Pyrite (`oklch(62% 0.16 65)` - Ember/Brass).
- **Early Strata (Years 1 to 3):** Deep Basalt Indigo (`oklch(48% 0.12 270)`).
- **Mid-Period Strata (Years 4 to 7):** Weathered Slate (`oklch(58% 0.08 240)`).
- **Recent Strata (Years 8 to Present):** Glacial Ice Cyan (`oklch(75% 0.13 200)`).
- **Current Year / Topsoil:** Electric Seafoam (`oklch(82% 0.16 175)`).
**Why this works:**
1. The human brain immediately interprets warm amber/bronze at the bottom as ancient, weathered material.
2. The bright, high-chroma seafoam on top is recognized instantly as fresh growth.
3. As the user watches the chart from left to right, they see the golden foundation slowly shrink and become buried under layers of deep slate and glacial blue.
---
### 5.3 The Synchronized Temporal HUD (The Time Machine)
When the user drags the time scrubber, **the entire interface travels through time with them**:
1. **The Telemetry Ribbon updates instantaneously:**
   - Instead of static numbers, the HUD displays: *"At June 2017: 142,000 lines from 2013 still alive (14.2% of codebase). Mean code age: 2.1 years."*
2. **Dynamic Strata Cross-Section:**
   - A companion horizontal bar shows the exact percentage slice of every year bucket for that specific month.
3. **Milestone Synchronicity:**
   - If the scrubber touches a milestone (e.g., September 2017: React 16.0 Fiber rewrite), a subtle luminous bookmark expands with the architectural story behind that snapshot.
---
### 5.4 The Relic Chamber: Elevating Living and Genesis Fossils
The fossils must be treated with archaeological reverence:
1. **Museum Pedestal Presentation:** Side-by-side archival cards with crisp, tactile borders and subtle surface elevation.
2. **Direct Code Window:** Clean syntax-highlighted code with the original line number, author, and commit message.
3. **Survival Metrics:** A dynamic pill indicating: *"Survived 4,782 commits and 12 years of continuous refactoring."*
4. **Permanent Deep Link:** A direct link to GitHub's blame interface at that exact commit revision.
---
### 5.5 The Core Sample Tool: Interactive Strata Cross-Section
Give power users the ability to click any year stratum:
- Clicking **"2014"** dims all other layers to 15% opacity and highlights the 2014 stratum across all time.
- The user can watch the birth of that specific year's code, its peak volume, and its gradual erosion until extinction.
---
## 6. Component-by-Component Redesign Specifications
### Component 1: The Observatory Header & Controls
- **Remove:** The intrusive `blockquote.aeo-extraction` block. (Move FAQ/AEO definitions into accessible metadata or collapsible footer documentation).
- **Unify Controls:** Consolidate Repository Selector, Mode (Chrono/Identity), and Scale (Linear/Log) into a unified **Navigation Deck** anchored directly above the chart.
- **Typography:** Display title in `Playfair Display` (font-weight 600, 3rem), accompanied by an atmospheric subtitle set in `JetBrains Mono` with generous letter spacing.
### Component 2: The Geological Visualization Canvas
- **Aspect Ratio:** Dynamic 16:9 widescreen canvas filling up to 1600px width.
- **Curve Fitting:** Switch from `curveMonotoneX` to `d3.curveLinear` or a restrained `d3.curveCatmullRom.alpha(0.5)` so sharp refactoring drops are not falsely smoothed out.
- **Layer Styling:** Flat solid OKLCH fills with crisp 1px borders between strata (`stroke: oklch(25% 0.01 260)`), eliminating muddy gradient washouts.
- **Interactive Milestone Flags:** Subtle vertical threads with glowing pins that blossom on hover with milestone details.
### Component 3: The Telemetry Ribbon (Replacing the 5 Metric Cards)
- **Replace:** The grid of 5 identical cards with a single horizontal **Telemetry Bar** divided into 4 semantic columns:
  1. **Temporal Coordinates:** Snapshot Date + Active Commits.
  2. **Foundation Retention:** Original lines remaining + Retention Rate.
  3. **Codebase Entropy:** Mean Code Age + Heaviest Surviving Era.
  4. **Metamorphic Event:** Date and magnitude of greatest transformation.
- **Real-Time Responsiveness:** The telemetry values update smoothly during mouseover and touch dragging.
### Component 4: The Relic Chamber (Fossils)
- **Positioning:** Moved immediately below the visualization and telemetry bar, completing the narrative journey.
- **Visual Design:** Archival cards styled with crisp borders, warm amber accents for Genesis, and vivid seafoam accents for Survivor.
- **Artifact Anatomy:**
  - Header: Relic Classification (`HISTORICAL GENESIS` vs. `LIVING SURVIVOR`).
  - Metadata: Date, Author, Commit Hash, and File Path with click-to-copy.
  - Code Frame: Numbered line container with highlighted code snippet and syntax styling.
### Component 5: Repository Request Drawer & Philosophy Epilogue
- **Drawer Pattern:** Replace the raw inline form with an elegant, non-intrusive action button: `[+ Request Repository]`. Clicking opens a sleek slide-out panel or dialog.
- **Philosophy Accordion:** An editorial closing essay reflecting on Plutarch, software mutability, and digital preservation.
---
## 7. Phased Implementation Roadmap
```mermaid
flowchart TD
    A["Phase 1: Palette & Token Cleansing"] --> B["Phase 2: D3 Geological Canvas & Scrubber Hook"]
    B --> C["Phase 3: Synchronized Telemetry HUD"]
    C --> D["Phase 4: Relic Chamber Redesign"]
    D --> E["Phase 5: Responsive & A11y Hardening"]
```
### Phase 1: Palette & Token Cleansing
- Replace the modulo rainbow hue rotation with the continuous **Chromatic Aging Scale** in OKLCH.
- Standardize all radii, borders, and text colors against `DESIGN.md`.
- Resolve all 16 detector warnings (eliminate hardcoded alphas, radii, and noscript hex values).
### Phase 2: D3 Geological Canvas & Scrubber Hook
- Implement crisp strata boundaries with restrained curve interpolation.
- Wire `chart.js` scrubber callback to fire on every mouse/touch frame:
  `onScrub(point, yearComposition)`.
- Enable Strata Isolation on click (Core Sample inspection).
### Phase 3: Synchronized Telemetry HUD
- Replace the 5 static metric cards in `index.html` with the unified, real-time Telemetry Ribbon.
- Update `ui.js` to compute instantaneous metrics for any arbitrary historical snapshot `P_t`.
### Phase 4: Relic Chamber Redesign
- Redesign the fossil cards into museum artifact pedestals with deep commit links, syntax styling, and survival statistics.
- Relocate `.repo-request` into an elegant drawer, unblocking the direct path from chart to relics.
### Phase 5: Responsive & A11y Hardening
- Enforce minimum 44px touch targets on all mobile controls.
- Add live region announcements for keyboard chart navigation.
- Ensure all tertiary text achieves WCAG AA (>= 4.5:1) contrast against `--abyss`.
```
#EF:docs/internals/UI_UX_AUDIT_AND_VISION.md

#SF:engine/Cargo.toml
```toml
[package]
name = "engine"
version = "0.1.0"
edition = "2024"
[dependencies]
chrono = "0.4.45"
env_logger = "0.11.11"
git2 = "0.21.0"
log = "0.4.33"
rayon = "1.12.0"
serde = { version = "1.0", features = ["derive"] }
serde_json = "1.0"
clap = { version = "4.5", features = ["derive"] }
[profile.release]
strip = true
opt-level = "z"
lto = true
codegen-units = 1
panic = "abort"
```
#EF:engine/Cargo.toml

#SF:engine/src/main.rs
```rs
#![allow(clippy::collapsible_if)]
use clap::Parser;
use log::{error, info};
use rayon::prelude::*;
use serde::{Deserialize, Serialize};
use std::collections::{HashMap, HashSet};
use std::fs::{self, OpenOptions};
use std::io::Write;
use std::path::{Path, PathBuf};
use std::process::exit;
use std::time::Instant;
use chrono::{TimeZone, Utc};
use git2::{BlameOptions, DiffFindOptions, DiffOptions, ObjectType, Oid, Repository, Tree};
#[derive(Parser, Debug)]
#[command(author, version, about, long_about = None)]
struct Args {
    #[arg(short, long)]
    repo_path: PathBuf,
    #[arg(short, long)]
    output: PathBuf,
    #[arg(short, long)]
    state: PathBuf,
    #[arg(long)]
    fossils: Option<PathBuf>,
    #[arg(long)]
    reprocess: Option<String>,
}
#[derive(Serialize, Deserialize, Debug, Clone)]
struct SnapshotData {
    snapshot_date: String,
    commit_hash: String,
    composition: HashMap<String, u32>,
}
type FileCompositions = HashMap<String, HashMap<String, u32>>;
#[derive(Serialize, Deserialize, Debug, Clone)]
struct StateData {
    commit_hash: String,
    file_compositions: FileCompositions,
}
#[derive(Serialize, Deserialize, Debug, Clone)]
struct Fossil {
    timestamp: i64,
    file: String,
    content: String,
    year: String,
    commit: String,
    view_commit: String,
    line: u32,
}
#[derive(Serialize, Deserialize, Debug, Clone)]
struct FossilsRecord {
    genesis: Fossil,
    survivor: Fossil,
}
#[derive(Serialize, Deserialize, Debug, Clone)]
struct FossilCandidate {
    timestamp: i64,
    file: String,
    content: String,
    year: String,
    commit: String,
    line: u32,
}
fn get_snapshot_periods(repo_path: &Path) -> Result<Vec<(String, Oid)>, git2::Error> {
    let repo = Repository::open(repo_path)?;
    let mut revwalk = repo.revwalk()?;
    revwalk.push_head()?;
    revwalk.set_sorting(git2::Sort::TIME | git2::Sort::REVERSE)?;
    let mut periods: HashMap<String, Oid> = HashMap::new();
    for oid_res in revwalk {
        let oid = oid_res?;
        let commit = repo.find_commit(oid)?;
        let time = commit.committer().when();
        let datetime = Utc.timestamp_opt(time.seconds(), 0).unwrap();
        let period = datetime.format("%Y-%m").to_string();
        periods.insert(period, oid);
    }
    let mut filtered = Vec::new();
    let quarterly_months = ["03", "06", "09", "12"];
    for (period, oid) in periods {
        let year: i32 = period[..4].parse().unwrap_or(0);
        let month = &period[5..7];
        if year >= 2025 || quarterly_months.contains(&month) {
            filtered.push((period, oid));
        }
    }
    filtered.sort_by(|a, b| a.0.cmp(&b.0));
    Ok(filtered)
}
fn get_tracked_files(repo: &Repository, tree: &Tree) -> Result<HashSet<String>, git2::Error> {
    let mut files = HashSet::new();
    tree.walk(git2::TreeWalkMode::PreOrder, |root, entry| {
        if entry.kind() == Some(ObjectType::Blob) {
            let path = format!("{}{}", root, entry.name().unwrap_or(""));
            if let Ok(blob) = repo.find_blob(entry.id()) {
                if !blob.is_binary() && blob.size() > 0 {
                    files.insert(path);
                }
            }
        }
        git2::TreeWalkResult::Ok
    })?;
    Ok(files)
}
fn get_changed_files(
    repo: &Repository,
    old_tree: &Tree,
    new_tree: &Tree,
) -> Result<HashSet<String>, git2::Error> {
    let mut diffopts = DiffOptions::new();
    let mut diff = repo.diff_tree_to_tree(Some(old_tree), Some(new_tree), Some(&mut diffopts))?;
    let mut find_opts = DiffFindOptions::new();
    find_opts.renames(true);
    find_opts.copies(true);
    let _ = diff.find_similar(Some(&mut find_opts));
    let mut changed_files = HashSet::new();
    diff.print(git2::DiffFormat::NameOnly, |delta, _, _| {
        if let Some(path) = delta.new_file().path() {
            if let Some(path_str) = path.to_str() {
                changed_files.insert(path_str.to_string());
            }
        }
        true
    })?;
    Ok(changed_files)
}
fn process_blame(
    repo_path: &Path,
    commit_oid: Oid,
    files_to_blame: Vec<String>,
) -> (FileCompositions, HashMap<String, FossilCandidate>) {
    let results: Vec<(String, HashMap<String, u32>, Option<FossilCandidate>)> = files_to_blame
        .into_par_iter()
        .map_init(
            || Repository::open(repo_path).ok(),
            |repo_opt, path| {
                let repo = repo_opt.as_ref()?;
                let mut opts = BlameOptions::new();
                opts.newest_commit(commit_oid);
                opts.track_copies_same_file(true);
                opts.track_copies_same_commit_moves(true);
                opts.track_copies_same_commit_copies(true);
                opts.track_copies_any_commit_copies(true);
                let blame = repo.blame_file(Path::new(&path), Some(&mut opts)).ok()?;
                let mut year_counts = HashMap::new();
                let mut hunks_info: Vec<(i64, u32, u32, Oid)> = Vec::new();
                for hunk in blame.iter() {
                    let sig = hunk.orig_signature().or_else(|| hunk.final_signature());
                    if let Some(sig) = sig {
                        let time = sig.when();
                        let datetime = Utc.timestamp_opt(time.seconds(), 0).unwrap();
                        let year = datetime.format("%Y").to_string();
                        let lines = hunk.lines_in_hunk() as u32;
                        *year_counts.entry(year).or_insert(0) += lines;
                        let commit_id = if hunk.orig_commit_id().is_zero() {
                            hunk.final_commit_id()
                        } else {
                            hunk.orig_commit_id()
                        };
                        hunks_info.push((
                            time.seconds(),
                            hunk.final_start_line() as u32,
                            lines,
                            commit_id,
                        ));
                    }
                }
                hunks_info.sort_by_key(|h| h.0);
                let mut candidate: Option<FossilCandidate> = None;
                if let Ok(commit) = repo.find_commit(commit_oid) {
                    if let Ok(tree) = commit.tree() {
                        if let Ok(entry) = tree.get_path(Path::new(&path)) {
                            if let Ok(blob) = repo.find_blob(entry.id()) {
                                if !blob.is_binary() && blob.size() > 0 {
                                    if let Ok(content_str) = std::str::from_utf8(blob.content()) {
                                        let file_lines: Vec<&str> = content_str.lines().collect();
                                        for (ts, start_line, num_lines, orig_oid) in hunks_info {
                                            let start_idx = (start_line.saturating_sub(1)) as usize;
                                            let end_idx = (start_idx + num_lines as usize)
                                                .min(file_lines.len());
                                            for (offset, line) in
                                                file_lines[start_idx..end_idx].iter().enumerate()
                                            {
                                                let trimmed = line.trim();
                                                if !trimmed.is_empty() {
                                                    let datetime =
                                                        Utc.timestamp_opt(ts, 0).unwrap();
                                                    let year = datetime.format("%Y").to_string();
                                                    let full_commit = orig_oid.to_string();
                                                    let short_commit = full_commit
                                                        [..full_commit.len().min(7)]
                                                        .to_string();
                                                    candidate = Some(FossilCandidate {
                                                        timestamp: ts,
                                                        file: path.clone(),
                                                        content: trimmed.to_string(),
                                                        year,
                                                        commit: short_commit,
                                                        line: (start_idx + offset + 1) as u32,
                                                    });
                                                    break;
                                                }
                                            }
                                            if candidate.is_some() {
                                                break;
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
                Some((path, year_counts, candidate))
            },
        )
        .filter_map(|x| x)
        .collect();
    let mut compositions = HashMap::new();
    let mut candidates = HashMap::new();
    for (path, year_counts, candidate) in results {
        compositions.insert(path.clone(), year_counts);
        if let Some(cand) = candidate {
            candidates.insert(path, cand);
        }
    }
    (compositions, candidates)
}
fn find_genesis_fossil(repo: &Repository) -> Result<Fossil, git2::Error> {
    let mut revwalk = repo.revwalk()?;
    revwalk.push_head()?;
    revwalk.set_sorting(git2::Sort::TIME | git2::Sort::REVERSE)?;
    let mut root_commits: Vec<(Oid, i64)> = Vec::new();
    for oid_res in revwalk {
        let oid = oid_res?;
        let commit = repo.find_commit(oid)?;
        if commit.parent_count() == 0 {
            let author_time = commit.author().when().seconds();
            root_commits.push((oid, author_time));
        }
    }
    root_commits.sort_by_key(|(_, ts)| *ts);
    for (root_oid, author_time) in root_commits {
        let commit = repo.find_commit(root_oid)?;
        let tree = commit.tree()?;
        let mut file_entries: Vec<(String, Oid)> = Vec::new();
        tree.walk(git2::TreeWalkMode::PreOrder, |root, entry| {
            if entry.kind() == Some(ObjectType::Blob) {
                let path = format!("{}{}", root, entry.name().unwrap_or(""));
                file_entries.push((path, entry.id()));
            }
            git2::TreeWalkResult::Ok
        })?;
        file_entries.sort_by(|a, b| a.0.cmp(&b.0));
        for (file_path, blob_oid) in file_entries {
            let blob = repo.find_blob(blob_oid)?;
            if blob.is_binary() || blob.size() == 0 {
                continue;
            }
            if let Ok(content_str) = std::str::from_utf8(blob.content()) {
                for (line_idx, line) in content_str.lines().enumerate() {
                    let trimmed = line.trim();
                    if !trimmed.is_empty() {
                        let datetime = Utc.timestamp_opt(author_time, 0).unwrap();
                        let year = datetime.format("%Y").to_string();
                        let full_hash = root_oid.to_string();
                        let short_hash = full_hash[..full_hash.len().min(7)].to_string();
                        return Ok(Fossil {
                            timestamp: author_time,
                            file: file_path,
                            content: trimmed.to_string(),
                            year,
                            commit: short_hash,
                            view_commit: full_hash,
                            line: (line_idx + 1) as u32,
                        });
                    }
                }
            }
        }
    }
    Err(git2::Error::from_str(
        "No non-empty lines found in root commits",
    ))
}
fn get_default_branch_name(repo: &Repository) -> String {
    if let Ok(head) = repo.head() {
        if let Ok(Some(target)) = head.symbolic_target() {
            return target.rsplit('/').next().unwrap_or("main").to_string();
        }
    }
    if let Ok(origin_head) = repo.find_reference("refs/remotes/origin/HEAD") {
        if let Ok(Some(target)) = origin_head.symbolic_target() {
            return target.rsplit('/').next().unwrap_or("main").to_string();
        }
    }
    if repo.find_branch("main", git2::BranchType::Local).is_ok()
        || repo
            .find_branch("origin/main", git2::BranchType::Remote)
            .is_ok()
    {
        return "main".to_string();
    }
    if repo.find_branch("master", git2::BranchType::Local).is_ok()
        || repo
            .find_branch("origin/master", git2::BranchType::Remote)
            .is_ok()
    {
        return "master".to_string();
    }
    "main".to_string()
}
fn main() {
    env_logger::Builder::from_env(env_logger::Env::default().default_filter_or("info")).init();
    let args = Args::parse();
    if !args.repo_path.exists() {
        error!("Repository path does not exist: {:?}", args.repo_path);
        exit(1);
    }
    info!("Starting Theseus Engine for {:?}", args.repo_path);
    let repo_path = args.repo_path.clone();
    let output_path = args.output.clone();
    let fossils_path = args.fossils.clone().unwrap_or_else(|| {
        let file_name = output_path
            .file_name()
            .and_then(|n| n.to_str())
            .unwrap_or("history.jsonl");
        let fossil_file_name = if file_name.ends_with("_history.jsonl") {
            file_name.replace("_history.jsonl", "_fossils.json")
        } else {
            format!("{}.fossils.json", file_name)
        };
        output_path.with_file_name(fossil_file_name)
    });
    let periods = get_snapshot_periods(&repo_path).unwrap_or_else(|e| {
        error!("Failed to get snapshot periods: {}", e);
        exit(1);
    });
    info!("Found {} snapshot periods to process.", periods.len());
    let mut prev_tree_oid: Option<Oid> = None;
    let mut file_compositions: FileCompositions = HashMap::new();
    let mut file_candidates: HashMap<String, FossilCandidate> = HashMap::new();
    if let Some(parent) = output_path.parent() {
        fs::create_dir_all(parent).unwrap();
    }
    let reprocess_val = args.reprocess.as_deref().unwrap_or("");
    let mut is_append = false;
    let mut processed_periods = HashSet::new();
    if reprocess_val != "all" && output_path.exists() {
        is_append = true;
        use std::io::{BufRead, BufReader};
        if let Ok(file) = std::fs::File::open(&output_path) {
            let reader = BufReader::new(file);
            for line in reader.lines().map_while(Result::ok) {
                if let Ok(snap) = serde_json::from_str::<SnapshotData>(&line) {
                    processed_periods.insert(snap.snapshot_date);
                }
            }
        }
    }
    if reprocess_val == "last" && !processed_periods.is_empty() {
        if let Some(max_period) = processed_periods.iter().max().cloned() {
            processed_periods.remove(&max_period);
        }
    } else if reprocess_val != "all" && !reprocess_val.is_empty() {
        processed_periods.retain(|p| p.as_str() < reprocess_val);
    }
    if !is_append && output_path.exists() {
        let _ = std::fs::remove_file(&output_path);
    } else if is_append && output_path.exists() {
        use std::io::{BufRead, BufReader};
        let mut valid_lines = Vec::new();
        if let Ok(file) = std::fs::File::open(&output_path) {
            let reader = BufReader::new(file);
            for line in reader.lines().map_while(Result::ok) {
                if let Ok(snap) = serde_json::from_str::<SnapshotData>(&line) {
                    if processed_periods.contains(&snap.snapshot_date) {
                        valid_lines.push(line);
                    }
                }
            }
        }
        if let Ok(mut temp_out) = std::fs::File::create(&output_path) {
            for line in valid_lines {
                let _ = writeln!(temp_out, "{}", line);
            }
        }
    }
    let last_processed_commit: Option<Oid> = periods
        .iter()
        .filter(|(p, _)| processed_periods.contains(p))
        .map(|(_, oid)| *oid)
        .next_back();
    if is_append && args.state.exists() {
        if let Ok(file) = std::fs::File::open(&args.state) {
            let reader = std::io::BufReader::new(file);
            match serde_json::from_reader::<_, StateData>(reader) {
                Ok(state) => {
                    let can_use_state = match last_processed_commit {
                        Some(last_oid) => state.commit_hash == last_oid.to_string(),
                        None => false,
                    };
                    if can_use_state {
                        info!(
                            "Restoring in-memory state from commit {}",
                            state.commit_hash
                        );
                        file_compositions = state.file_compositions;
                    } else {
                        info!(
                            "State commit ({}) does not match last processed snapshot commit. Starting fresh for unskipped periods.",
                            state.commit_hash
                        );
                    }
                }
                Err(e) => {
                    error!(
                        "Could not parse state file {:?}: {}. Starting with clean composition.",
                        args.state, e
                    );
                }
            }
        }
    }
    let mut out_file = OpenOptions::new()
        .create(true)
        .append(true)
        .open(&output_path)
        .unwrap();
    let start_overall = Instant::now();
    for (idx, (period, commit_oid)) in periods.iter().enumerate() {
        let repo = Repository::open(&repo_path).unwrap();
        let curr_commit = repo.find_commit(*commit_oid).unwrap();
        let curr_tree = curr_commit.tree().unwrap();
        if processed_periods.contains(period) {
            info!(
                "[{}/{}] Period {} already processed. Skipping.",
                idx + 1,
                periods.len(),
                period
            );
            prev_tree_oid = Some(curr_tree.id());
            continue;
        }
        let tracked_files = get_tracked_files(&repo, &curr_tree).unwrap();
        let files_to_blame = if let Some(old_oid) = prev_tree_oid {
            if file_compositions.is_empty() {
                tracked_files.iter().cloned().collect::<Vec<_>>()
            } else {
                let old_tree = repo.find_tree(old_oid).unwrap();
                let changed = get_changed_files(&repo, &old_tree, &curr_tree).unwrap();
                file_compositions.retain(|f, _| tracked_files.contains(f) && !changed.contains(f));
                file_candidates.retain(|f, _| tracked_files.contains(f) && !changed.contains(f));
                changed
                    .into_iter()
                    .filter(|f| tracked_files.contains(f))
                    .collect::<Vec<_>>()
            }
        } else {
            tracked_files.iter().cloned().collect::<Vec<_>>()
        };
        info!(
            "[{}/{}] Period {}: blaming {} files...",
            idx + 1,
            periods.len(),
            period,
            files_to_blame.len()
        );
        let start_blame = Instant::now();
        let (new_compositions, new_candidates) =
            process_blame(&repo_path, *commit_oid, files_to_blame);
        file_compositions.extend(new_compositions);
        file_candidates.extend(new_candidates);
        let mut age_distribution: HashMap<String, u32> = HashMap::new();
        for f_comp in file_compositions.values() {
            for (year, count) in f_comp {
                *age_distribution.entry(year.clone()).or_insert(0) += count;
            }
        }
        let total_lines: u32 = age_distribution.values().sum();
        info!(
            "Period {} done in {:.2?}. Total lines: {}",
            period,
            start_blame.elapsed(),
            total_lines
        );
        let snapshot = SnapshotData {
            snapshot_date: period.clone(),
            commit_hash: commit_oid.to_string(),
            composition: age_distribution,
        };
        let json = serde_json::to_string(&snapshot).unwrap();
        writeln!(out_file, "{}", json).unwrap();
        if let Some(parent) = args.state.parent() {
            let _ = fs::create_dir_all(parent);
        }
        let state_data = StateData {
            commit_hash: commit_oid.to_string(),
            file_compositions: file_compositions.clone(),
        };
        if let Ok(state_file) = std::fs::File::create(&args.state) {
            let writer = std::io::BufWriter::new(state_file);
            let _ = serde_json::to_writer(writer, &state_data);
        }
        prev_tree_oid = Some(curr_tree.id());
    }
    let repo = Repository::open(&repo_path).unwrap();
    info!("Extracting Genesis fossil...");
    let genesis = match find_genesis_fossil(&repo) {
        Ok(g) => g,
        Err(e) => {
            error!("Failed to find genesis fossil: {}", e);
            Fossil {
                timestamp: 0,
                file: String::new(),
                content: String::new(),
                year: String::new(),
                commit: String::new(),
                view_commit: String::new(),
                line: 0,
            }
        }
    };
    info!("Extracting Survivor fossil at HEAD...");
    let default_branch = get_default_branch_name(&repo);
    let survivor_view_commit = if let Some((_, last_commit_oid)) = periods.last() {
        last_commit_oid.to_string()
    } else {
        default_branch
    };
    if file_compositions.is_empty() {
        if let Some((_, last_commit_oid)) = periods.last() {
            if let Ok(commit) = repo.find_commit(*last_commit_oid) {
                if let Ok(tree) = commit.tree() {
                    if let Ok(files) = get_tracked_files(&repo, &tree) {
                        let file_list: Vec<String> = files.into_iter().collect();
                        if !file_list.is_empty() {
                            let (comps, cands) = process_blame(&repo_path, *last_commit_oid, file_list);
                            file_compositions.extend(comps);
                            file_candidates.extend(cands);
                        }
                    }
                }
            }
        }
    }
    if !file_compositions.is_empty() {
        let min_year = file_compositions
            .values()
            .flat_map(|c| c.keys())
            .filter_map(|y| y.parse::<u32>().ok())
            .min();
        if let Some(oldest_year) = min_year {
            let oldest_year_str = oldest_year.to_string();
            let candidate_files: Vec<String> = file_compositions
                .iter()
                .filter(|(f, comp)| {
                    comp.contains_key(&oldest_year_str) && !file_candidates.contains_key(*f)
                })
                .map(|(f, _)| f.clone())
                .collect();
            if !candidate_files.is_empty() {
                if let Some((_, last_commit_oid)) = periods.last() {
                    let (_, cands) = process_blame(&repo_path, *last_commit_oid, candidate_files);
                    file_candidates.extend(cands);
                }
            }
        }
    }
    let survivor = if let Some(oldest) = file_candidates.values().min_by(|a, b| {
        a.timestamp
            .cmp(&b.timestamp)
            .then_with(|| a.file.cmp(&b.file))
            .then_with(|| a.line.cmp(&b.line))
    }) {
        Fossil {
            timestamp: oldest.timestamp,
            file: oldest.file.clone(),
            content: oldest.content.clone(),
            year: oldest.year.clone(),
            commit: oldest.commit.clone(),
            view_commit: survivor_view_commit.clone(),
            line: oldest.line,
        }
    } else {
        Fossil {
            timestamp: 0,
            file: String::new(),
            content: String::new(),
            year: String::new(),
            commit: String::new(),
            view_commit: survivor_view_commit,
            line: 0,
        }
    };
    let is_complete = !genesis.file.is_empty()
        && !genesis.content.is_empty()
        && genesis.line > 0
        && !survivor.file.is_empty()
        && !survivor.content.is_empty()
        && survivor.line > 0;
    if is_complete {
        let fossils_record = FossilsRecord { genesis, survivor };
        if let Some(parent) = fossils_path.parent() {
            let _ = fs::create_dir_all(parent);
        }
        match std::fs::File::create(&fossils_path) {
            Ok(fossils_file) => {
                let writer = std::io::BufWriter::new(fossils_file);
                if let Err(e) = serde_json::to_writer(writer, &fossils_record) {
                    error!(
                        "Failed to write fossil records to {:?}: {}",
                        fossils_path, e
                    );
                } else {
                    info!("Saved fossil records to {:?}", fossils_path);
                }
            }
            Err(e) => {
                error!(
                    "Failed to create fossil records file at {:?}: {}",
                    fossils_path, e
                );
            }
        }
    } else {
        if fossils_path.exists() {
            let _ = std::fs::remove_file(&fossils_path);
        }
        error!(
            "Fossils incomplete (genesis file: {:?}, survivor file: {:?}). Omitting fossil output so fallback can execute.",
            genesis.file, survivor.file
        );
    }
    info!("Engine finished in {:.2?}", start_overall.elapsed());
}
#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_state_data_serde_roundtrip() {
        let mut comps = HashMap::new();
        let mut file1 = HashMap::new();
        file1.insert("2024".to_string(), 100);
        file1.insert("2025".to_string(), 250);
        comps.insert("src/lib.rs".to_string(), file1);
        let state = StateData {
            commit_hash: "abcdef1234567890".to_string(),
            file_compositions: comps,
        };
        let json_str = serde_json::to_string(&state).expect("Serialization failed");
        assert!(json_str.contains("\"commit_hash\":\"abcdef1234567890\""));
        assert!(json_str.contains("\"file_compositions\":"));
        let deserialized: StateData =
            serde_json::from_str(&json_str).expect("Deserialization failed");
        assert_eq!(deserialized.commit_hash, "abcdef1234567890");
        assert_eq!(deserialized.file_compositions["src/lib.rs"]["2024"], 100);
        assert_eq!(deserialized.file_compositions["src/lib.rs"]["2025"], 250);
    }
    #[test]
    fn test_fossils_record_serde_roundtrip() {
        let fossils = FossilsRecord {
            genesis: Fossil {
                timestamp: 1600000000,
                file: "README.md".to_string(),
                content: "# Title".to_string(),
                year: "2020".to_string(),
                commit: "abc1234".to_string(),
                view_commit: "abc1234567890".to_string(),
                line: 1,
            },
            survivor: Fossil {
                timestamp: 1650000000,
                file: "src/main.rs".to_string(),
                content: "fn main() {}".to_string(),
                year: "2022".to_string(),
                commit: "def5678".to_string(),
                view_commit: "main".to_string(),
                line: 1,
            },
        };
        let json_str = serde_json::to_string(&fossils).expect("Serialization failed");
        let deserialized: FossilsRecord =
            serde_json::from_str(&json_str).expect("Deserialization failed");
        assert_eq!(deserialized.genesis.file, "README.md");
        assert_eq!(deserialized.genesis.commit, "abc1234");
        assert_eq!(deserialized.survivor.file, "src/main.rs");
        assert_eq!(deserialized.survivor.view_commit, "main");
    }
}
```
#EF:engine/src/main.rs

#SF:llms-full.txt
```txt
# Ship of Theseus - Full Context
Ship of Theseus is a D3.js visualization tool built by Asif Sayyed.
## Technical Architecture
- **Frontend:** HTML, CSS, and Vanilla JavaScript
- **Visualization:** D3.js for SVG rendering, stacked area charts, scale conversions (Linear/Log), and view toggling.
- **Data Source:** Pre-processed JSON configurations (`theseus.config.json`) and data files (`data/repo_name.json`) containing code survival matrices over time.
## Philosophy
The project takes its name from the Ship of Theseus paradox: if you replace every line of code over time, is it still the same repository?
## Features
- **Chrono vs Identity Modes:** Switch between a chronological timeline and an identity view to see how code from different years overlaps and survives.
- **Fossil Finder:** Highlights the "Historical Fossil" (the oldest line ever written in the repo) and the "Living Fossil" (the oldest line still present today).
- **Tooltips & Scrubber:** An interactive scrubber that shows the exact breakdown of surviving lines per year at any given point in time.
## Author
Built by Asif Sayyed, a data scientist interested in data visualization and philosophy.
```
#EF:llms-full.txt

#SF:llms.txt
```txt
# Ship of Theseus - Code Visualizer
> An interactive codebase visualization tool built by Asif Sayyed that tracks how much of a project's original code survives over time.
## Quick Links
- [Author Portfolio](https://sayyedasif.com/)
- [Author Github](https://github.com/asifdotexe)
- [Project Philosophy](https://second-brain.asifdotexe.workers.dev/?stackedNotes=ship-of-theseus)
- [Project Blog](https://sayyedasif.com/blogs/ship-of-theseus-codebase-entropy/)
## Core Features
- **Visualizes Git History:** Maps line survival over time using a stacked area chart.
- **Milestones:** Highlights major version releases or events like the ChatGPT release.
- **Insights:** Calculates the percentage of foundation code remaining, birth year, oldest surviving code, peak survival year, and average code age.
## Full Context
For a complete dump of this project's capabilities and architecture, AI agents can read the full context file at:
[Full Project Details](https://theseus.sayyedasif.com/llms-full.txt)
```
#EF:llms.txt

#SF:PRODUCT.md
```md
# Product
## Register
product
## Users
An intersection of software engineers, open-source maintainers, and philosophy-curious developers. They range from engineering leads assessing codebase health to solo developers exploring how their projects evolve over time. Their context is analytical but reflective — they're not just crunching numbers, they're contemplating the nature of software identity.
## Product Purpose
Visualize codebase entropy through the lens of the Ship of Theseus paradox. Every month, the engine snapshots which lines of code survive and which are replaced, rendering a stacked area chart that shows the age composition of a repository over time. Success means giving users a visceral, data-driven understanding of how their codebases are constantly being reborn.
## Brand Personality
Atmospheric, bold, narrative. The tone is confident and thoughtful — a data scientist who also reads philosophy. Not academic, not bro-y. Think observatory dark, not cave dark. The interface should feel like peering through a telescope at codebase evolution, not like monitoring server alerts.
## Anti-references
- Generic AI slop patterns
- Glassmorphism as a decorative default
- Cyberpunk / hacker / neon-on-black aesthetics
- Generic SaaS dashboard conventions (hero-metric template, identical card grids, side-stripe borders)
- Gradient text
- Overly playful or childish UI patterns
## Design Principles
1. **Narrative through data** — The visualization tells a story of codebase evolution. Every element should serve that narrative, not distract from it. The chart is the hero; everything else supports it.
2. **Philosophical depth, not decoration** — The Ship of Theseus is an ancient paradox. The interface should feel considered and intentional, not assembled from a template. Every visual choice should have a reason rooted in the concept.
3. **Atmosphere with restraint** — Bold and atmospheric is the goal, but not through glass, gradients, or neon. Use typography, spacing, light, and subtle color to create depth. The dark should feel like a planetarium, not a nightclub.
4. **Precision earns boldness** — Small details (tooltips, transitions, skeleton states) should be meticulously crafted. That precision is what earns the right to be bold with scale, typography, and the narrative voice.
5. **Accessibility is craft** — WCAG AA minimum, prefer AAA. Contrast, focus states, reduced motion, and screen reader support are not checkboxes — they are part of the design. Atmospheric does not mean inaccessible.
## Accessibility & Inclusion
- WCAG AA minimum, prefer AAA where practical
- Support reduced motion preferences
- Ensure sufficient color contrast for all data visualization layers
- Keyboard-navigable controls and chart interaction
- Screen reader friendly tooltips and data descriptions
```
#EF:PRODUCT.md

#SF:public/api.js
```javascript
export async function fetchConfig() {
  const response = await fetch("theseus.config.json");
  if (!response.ok) {
    throw new Error(`HTTP ${response.status}`);
  }
  const data = await response.json();
  const manifest = data.repositories || (Array.isArray(data) ? data : [data]);
  const globalMilestones = data.globalMilestones || [];
  return { manifest, globalMilestones };
}
export async function fetchRepoData(repoName, signal) {
  const response = await fetch(`data/processed/${repoName}_graph.json`, { signal });
  if (!response.ok) {
    throw new Error(`HTTP ${response.status}`);
  }
  const rawData = await response.json();
  if (Array.isArray(rawData)) {
    return {
      snapshots: rawData,
      fossils: {},
    };
  }
  return {
    snapshots: rawData.snapshots || [],
    fossils: rawData.fossils || {},
  };
}
export function processSnapshots(rawSnapshots) {
  if (!rawSnapshots || !Array.isArray(rawSnapshots)) {
    return { currentData: [], years: [], points: [] };
  }
  const currentData = rawSnapshots.filter((d) => {
    const ts = new Date(d.snapshot_date).getTime();
    return !isNaN(ts);
  });
  currentData.sort(
    (a, b) =>
      new Date(a.snapshot_date).getTime() - new Date(b.snapshot_date).getTime()
  );
  const yearSet = new Set();
  currentData.forEach((d) => {
    if (d.composition && typeof d.composition === "object") {
      Object.keys(d.composition).forEach((y) => yearSet.add(y));
    }
  });
  const years = Array.from(yearSet).sort();
  const points = currentData.map((d) => {
    const comp = d.composition || {};
    const totalLines = Object.values(comp).reduce(
      (acc, val) => acc + (typeof val === "number" ? val : 0),
      0
    );
    const point = {
      date: new Date(d.snapshot_date),
      total: totalLines,
    };
    years.forEach((year) => {
      point[year] = comp[year] || 0;
    });
    return point;
  });
  return { currentData, years, points };
}
```
#EF:public/api.js

#SF:public/app.js
```javascript
import { fetchConfig, fetchRepoData, processSnapshots } from "./api.js";
import { ChartRenderer } from "./chart.js";
import {
  attachLegendHandlers,
  hideError,
  renderFossils,
  renderLegend,
  setupKeyboardShortcuts,
  setupRepoRequest,
  showError,
  showLoading,
  TooltipManager,
  updateInsights,
} from "./ui.js";
class TheseusVisualizer {
  constructor() {
    this.manifest = [];
    this.globalMilestones = [];
    this.currentData = null;
    this.currentRepo = null;
    this.years = [];
    this.points = [];
    this.fossils = {};
    this.vizMode = "chronological";
    this.yScaleMode = "linear";
    this.canvas = document.getElementById("main-chart");
    this.tooltipEl = document.getElementById("tooltip");
    this.legend = document.getElementById("chart-legend");
    this.repoSelector = document.getElementById("repo-selector");
    this.repoDescription = document.getElementById("repo-description");
    this.vizToggle = document.getElementById("viz-mode-toggle");
    this.scaleToggle = document.getElementById("scale-toggle");
    this.loadingState = document.getElementById("chart-loading");
    this.chartContainer = document.getElementById("chart-container");
    this.chartError = document.getElementById("chart-error");
    this.reducedMotion = window.matchMedia(
      "(prefers-reduced-motion: reduce)"
    ).matches;
    this.animDuration = this.reducedMotion ? 0 : 800;
    this.abortController = null;
    this.resizeTimer = null;
    this.tooltipManager = new TooltipManager(this.tooltipEl, this.canvas);
    this.chartRenderer = new ChartRenderer(this.canvas, {
      margin: { top: 10, right: 20, bottom: 50, left: 60 },
      onHover: (point, x, y) => {
        this.tooltipManager.show(
          point,
          x,
          y,
          this.years,
          this.getCurrentMilestones(),
          this.chartRenderer.margin
        );
      },
      onLeave: () => {
        this.tooltipManager.hide();
      },
    });
    this.init();
  }
  async init() {
    try {
      const { manifest, globalMilestones } = await fetchConfig();
      this.manifest = manifest;
      this.globalMilestones = globalMilestones;
      this.renderSelectors();
      this.setupModeToggle();
      this.setupScaleToggle();
      if (this.manifest.length > 0) {
        this.loadRepo(this.manifest[0].name);
      }
    } catch (err) {
      showError(this.chartError, "Failed to load repository manifest: " + err.message);
    }
    window.addEventListener("resize", () => this.debouncedRender());
    setupKeyboardShortcuts({
      onSelectRepoIndex: (idx) => {
        const btns = document.querySelectorAll(".repo-btn");
        if (idx < btns.length) btns[idx].click();
      },
      onToggleMode: () => {
        const active = document.querySelector(".mode-btn.active");
        if (active) {
          const next =
            active.nextElementSibling || active.previousElementSibling;
          if (next) next.click();
        }
      },
      onToggleScale: () => {
        const active = document.querySelector(".scale-btn.active");
        if (active) {
          const next =
            active.nextElementSibling || active.previousElementSibling;
          if (next) next.click();
        }
      },
    });
    setupRepoRequest();
    attachLegendHandlers(this.legend);
  }
  setupModeToggle() {
    if (!this.vizToggle) return;
    this.vizToggle.addEventListener("click", (e) => {
      const btn = e.target.closest(".mode-btn");
      if (!btn || btn.classList.contains("active")) return;
      document
        .querySelectorAll(".mode-btn")
        .forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      this.vizMode = btn.dataset.mode;
      if (this.currentData) this.renderChart();
    });
  }
  setupScaleToggle() {
    if (!this.scaleToggle) return;
    this.scaleToggle.addEventListener("click", (e) => {
      const btn = e.target.closest(".scale-btn");
      if (!btn || btn.classList.contains("active")) return;
      document
        .querySelectorAll(".scale-btn")
        .forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      this.yScaleMode = btn.dataset.scale;
      if (this.currentData) this.renderChart();
    });
  }
  renderSelectors() {
    if (!this.repoSelector) return;
    this.repoSelector.innerHTML = "";
    this.manifest.forEach((repo) => {
      const btn = document.createElement("button");
      btn.className = "repo-btn";
      btn.textContent = repo.name.replace(/-/g, " ");
      btn.dataset.repo = repo.name;
      btn.onclick = () => this.loadRepo(repo.name);
      this.repoSelector.appendChild(btn);
    });
  }
  updateActiveBtn(name) {
    document.querySelectorAll(".repo-btn").forEach((btn) => {
      btn.classList.toggle("active", btn.dataset.repo === name);
    });
  }
  getCurrentMilestones() {
    const repoInfo = this.manifest.find((r) => r.name === this.currentRepo);
    const repoMilestones = repoInfo && repoInfo.milestones ? repoInfo.milestones : [];
    return [...this.globalMilestones, ...repoMilestones];
  }
  async loadRepo(repoName) {
    if (this.currentRepo === repoName && this.currentData) return;
    if (this.abortController) {
      this.abortController.abort();
    }
    this.abortController = new AbortController();
    const signal = this.abortController.signal;
    showLoading(this.loadingState, this.chartContainer, true);
    hideError(this.chartError);
    try {
      const repoInfo = this.manifest.find((r) => r.name === repoName);
      if (!repoInfo) {
        showError(this.chartError, "Repository not found: " + repoName);
        return;
      }
      if (this.repoDescription) {
        this.repoDescription.textContent = repoInfo.description || "";
      }
      const { snapshots, fossils } = await fetchRepoData(repoInfo.name, signal);
      const { currentData, years, points } = processSnapshots(snapshots);
      this.currentData = currentData;
      this.years = years;
      this.points = points;
      this.fossils = fossils;
      this.currentRepo = repoName;
      this.updateActiveBtn(repoName);
      this.renderChart();
      updateInsights(this.points, this.years);
      renderFossils(this.fossils, repoInfo.repo);
    } catch (err) {
      if (err.name === "AbortError") return;
      console.error(err);
      showError(this.chartError, `Failed to load data for ${repoName}`);
    } finally {
      if (!signal.aborted) {
        showLoading(this.loadingState, this.chartContainer, false);
      }
    }
  }
  renderChart() {
    if (!this.points || this.points.length === 0) {
      showError(this.chartError, "No snapshot data to display.");
      return;
    }
    this.chartRenderer.render({
      points: this.points,
      years: this.years,
      vizMode: this.vizMode,
      yScaleMode: this.yScaleMode,
      milestones: this.getCurrentMilestones(),
      animDuration: this.animDuration,
      reducedMotion: this.reducedMotion,
    });
    renderLegend(this.legend, this.years, this.vizMode);
  }
  debouncedRender() {
    clearTimeout(this.resizeTimer);
    this.resizeTimer = setTimeout(() => {
      if (this.currentData) this.renderChart();
    }, 100);
  }
}
document.addEventListener("DOMContentLoaded", () => {
  new TheseusVisualizer();
});
```
#EF:public/app.js

#SF:public/chart.js
```javascript
export class ChartRenderer {
  constructor(canvas, options = {}) {
    this.canvas = canvas;
    this.margin = options.margin || { top: 10, right: 20, bottom: 50, left: 60 };
    this.built = false;
    this.chartWidth = 0;
    this.chartHeight = 0;
    this.xScale = null;
    this.yScale = null;
    this.scrubber = null;
    this.focusIndex = undefined;
    this.points = [];
    this.years = [];
    this.vizMode = "chronological";
    this.yScaleMode = "linear";
    this.onHover = options.onHover || null;
    this.onLeave = options.onLeave || null;
  }
  createXScale(points, width) {
    const d3 = window.d3;
    return d3
      .scaleTime()
      .domain(d3.extent(points, (d) => d.date))
      .range([0, width]);
  }
  createYScale(points, height, yScaleMode) {
    const d3 = window.d3;
    const maxTotal = d3.max(points, (d) => d.total) || 1;
    if (yScaleMode === "log") {
      return d3
        .scaleLog()
        .domain([1, maxTotal * 1.1])
        .range([height, 0])
        .clamp(true);
    }
    return d3
      .scaleLinear()
      .domain([0, maxTotal * 1.05])
      .range([height, 0]);
  }
  createGradients(defs, years, vizMode) {
    defs.selectAll("linearGradient").remove();
    const getBaseColor = (seriesName, seriesIndex) => {
      if (vizMode === "identity") {
        return seriesIndex === 0 ? "oklch(68% 0.14 195)" : "oklch(72% 0.16 65)";
      }
      const yearIdx = years.indexOf(seriesName);
      return `oklch(70% 0.14 ${(195 + yearIdx * 36) % 360})`;
    };
    years.forEach((year, i) => {
      const color = getBaseColor(year, i);
      const grad = defs
        .append("linearGradient")
        .attr("id", `grad-${year}`)
        .attr("x1", "0%")
        .attr("y1", "0%")
        .attr("x2", "0%")
        .attr("y2", "100%");
      grad
        .append("stop")
        .attr("offset", "0%")
        .attr("stop-color", color)
        .attr("stop-opacity", 0.9);
      grad
        .append("stop")
        .attr("offset", "100%")
        .attr("stop-color", color)
        .attr("stop-opacity", 0.4);
    });
    if (vizMode === "identity") {
      ["original", "refactored"].forEach((id) => {
        const color =
          id === "original" ? "oklch(68% 0.14 195)" : "oklch(72% 0.16 65)";
        const grad = defs
          .append("linearGradient")
          .attr("id", `grad-id-${id}`)
          .attr("x1", "0%")
          .attr("y1", "0%")
          .attr("x2", "0%")
          .attr("y2", "100%");
        grad
          .append("stop")
          .attr("offset", "0%")
          .attr("stop-color", color)
          .attr("stop-opacity", 0.9);
        grad
          .append("stop")
          .attr("offset", "100%")
          .attr("stop-color", color)
          .attr("stop-opacity", 0.4);
      });
    }
  }
  renderStackedLayers(
    g,
    stackedData,
    xScale,
    yScale,
    yScaleMode,
    vizMode,
    animDuration,
    reducedMotion
  ) {
    const d3 = window.d3;
    const areaGenerator = d3
      .area()
      .x((d) => xScale(d.data.date))
      .y0((d) => yScale(yScaleMode === "log" ? Math.max(1, d[0]) : d[0]))
      .y1((d) => yScale(yScaleMode === "log" ? Math.max(1, d[1]) : d[1]))
      .curve(d3.curveMonotoneX);
    const layers = g.selectAll(".layer").data(stackedData, (d) => d.key);
    const getFill = (d, i) => {
      if (vizMode === "identity") {
        const id = i === 0 ? "original" : "refactored";
        return `url(#grad-id-${id})`;
      }
      return `url(#grad-${d.key})`;
    };
    layers
      .enter()
      .append("path")
      .attr("class", "chart-area layer")
      .attr("data-year", (d) => d.key)
      .attr("fill", getFill)
      .attr("d", areaGenerator)
      .style("opacity", 0)
      .transition()
      .duration(animDuration)
      .delay((_d, i) => (reducedMotion ? 0 : i * 50))
      .style("opacity", 1);
    layers
      .transition()
      .duration(animDuration)
      .attr("d", areaGenerator)
      .attr("fill", getFill);
    layers.exit().remove();
  }
  renderAxes(g, width, height, xScale, yScale, pointsLength) {
    const d3 = window.d3;
    const yAxis = d3
      .axisLeft(yScale)
      .ticks(5)
      .tickFormat((v) => {
        if (v >= 1000000) return `${(v / 1000000).toFixed(1)}M`;
        if (v >= 1000) return `${(v / 1000).toFixed(1)}k`;
        return Math.round(v);
      })
      .tickSize(-width);
    const yGroup = g.append("g").attr("class", "axis-y").call(yAxis);
    yGroup
      .selectAll(".tick line")
      .attr("stroke", "oklch(30% 0.01 260)")
      .attr("stroke-dasharray", "3,3")
      .attr("stroke-opacity", 0.5);
    yGroup
      .selectAll("text")
      .attr("x", -10)
      .attr("fill", "oklch(55% 0.015 255)")
      .attr("font-size", "10px")
      .attr("font-family", "inherit");
    yGroup.select(".domain").remove();
    const xAxis = d3
      .axisBottom(xScale)
      .ticks(Math.min(pointsLength, 6))
      .tickFormat(d3.timeFormat("%Y"));
    const xGroup = g
      .append("g")
      .attr("class", "axis-x")
      .attr("transform", `translate(0,${height})`)
      .call(xAxis);
    xGroup
      .selectAll("text")
      .attr("y", 15)
      .attr("fill", "oklch(55% 0.015 255)")
      .attr("font-size", "11px")
      .attr("letter-spacing", "0.05em")
      .attr("font-family", "inherit");
    xGroup.select(".domain").attr("stroke", "oklch(100% 0 0 / 0.1)");
    xGroup.selectAll(".tick line").attr("stroke", "oklch(100% 0 0 / 0.1)");
    g.append("text")
      .attr("class", "axis-label")
      .attr("x", width / 2)
      .attr("y", height + 40)
      .attr("fill", "oklch(55% 0.015 255)")
      .attr("font-size", "12px")
      .attr("text-anchor", "middle")
      .text("Time");
    g.append("text")
      .attr("class", "axis-label")
      .attr("transform", "rotate(-90)")
      .attr("x", -height / 2)
      .attr("y", -45)
      .attr("fill", "oklch(55% 0.015 255)")
      .attr("font-size", "12px")
      .attr("text-anchor", "middle")
      .text("Lines of Code");
  }
  renderMilestones(g, chartWidth, chartHeight, xScale, milestones, reducedMotion) {
    if (!milestones || milestones.length === 0) return;
    const d3 = window.d3;
    milestones.forEach((m) => {
      const milestoneDate = new Date(m.date + "-01");
      const xPos = xScale(milestoneDate);
      if (xPos >= 0 && xPos <= chartWidth) {
        const marker = g
          .append("g")
          .attr("class", "milestone-marker")
          .attr("transform", `translate(${xPos}, 0)`)
          .attr("tabindex", "0")
          .attr("role", "button")
          .attr("aria-label", `${m.title}: ${m.description}`)
          .style("cursor", "pointer");
        marker
          .append("line")
          .attr("x1", 0)
          .attr("y1", 16)
          .attr("x2", 0)
          .attr("y2", chartHeight)
          .attr("stroke", "var(--nebula)")
          .attr("stroke-width", 1)
          .attr("stroke-dasharray", "4,4")
          .style("opacity", 0.5);
        marker
          .append("text")
          .attr("x", 0)
          .attr("y", 8)
          .attr("text-anchor", "middle")
          .attr("font-size", "14px")
          .attr("fill", "var(--nebula)")
          .text("★")
          .style("opacity", 0.8)
          .style("filter", "drop-shadow(0 0 4px oklch(52% 0.22 285 / 0.6))");
        marker.append("title").text(m.title + ": " + m.description);
        const animDur = reducedMotion ? 0 : 200;
        const enlarge = function () {
          d3.select(this)
            .select("text")
            .transition()
            .duration(animDur)
            .attr("font-size", "18px")
            .style("opacity", 1);
          d3.select(this)
            .select("line")
            .transition()
            .duration(animDur)
            .style("opacity", 1)
            .attr("stroke-width", 2);
        };
        const shrink = function () {
          d3.select(this)
            .select("text")
            .transition()
            .duration(animDur)
            .attr("font-size", "14px")
            .style("opacity", 0.8);
          d3.select(this)
            .select("line")
            .transition()
            .duration(animDur)
            .style("opacity", 0.5)
            .attr("stroke-width", 1);
        };
        marker
          .on("mouseenter", enlarge)
          .on("mouseleave", shrink)
          .on("focus", enlarge)
          .on("blur", shrink);
      }
    });
  }
  setupInteractivity(g, width, height, xScale) {
    const d3 = window.d3;
    const scrubber = g
      .append("line")
      .attr("class", "scrubber-line hidden")
      .attr("y1", 0)
      .attr("y2", height)
      .attr("stroke", "oklch(100% 0 0 / 0.2)")
      .attr("stroke-width", 1);
    this.scrubber = scrubber;
    const bisect = d3.bisector((d) => d.date).left;
    const self = this;
    g.append("rect")
      .attr("width", width)
      .attr("height", height)
      .attr("fill", "transparent")
      .attr("tabindex", "0")
      .attr("role", "img")
      .attr(
        "aria-label",
        "Chart of code composition by year. Use Arrow Left and Arrow Right to navigate data points."
      )
      .on("mousemove", function (event) {
        const mouseX = d3.pointer(event)[0];
        const date = xScale.invert(mouseX);
        const idx = bisect(self.points, date, 1);
        const d0 = self.points[idx - 1];
        const d1 = self.points[idx];
        if (!d0 && !d1) return;
        let d;
        if (!d0) d = d1;
        else if (!d1) d = d0;
        else d = date - d0.date > d1.date - date ? d1 : d0;
        const snappedX = xScale(d.date);
        scrubber
          .attr("x1", snappedX)
          .attr("x2", snappedX)
          .classed("hidden", false);
        if (self.onHover) {
          self.onHover(
            d,
            snappedX + self.margin.left,
            d3.pointer(event)[1] + self.margin.top
          );
        }
      })
      .on("mouseleave", () => {
        scrubber.classed("hidden", true);
        if (self.onLeave) self.onLeave();
      })
      .on("focus", () => {
        if (
          self.focusIndex === undefined ||
          self.focusIndex >= self.points.length
        ) {
          self.focusIndex = self.points.length - 1;
        }
        self.updateFocusPoint(xScale, scrubber);
      })
      .on("blur", () => {
        scrubber.classed("hidden", true);
        if (self.onLeave) self.onLeave();
      })
      .on("keydown", (event) => {
        if (event.key === "ArrowLeft" || event.key === "ArrowRight") {
          event.preventDefault();
          const len = self.points.length;
          if (len === 0) return;
          if (self.focusIndex === undefined) {
            self.focusIndex = len - 1;
          }
          if (event.key === "ArrowLeft") {
            self.focusIndex = Math.max(0, self.focusIndex - 1);
          } else {
            self.focusIndex = Math.min(len - 1, self.focusIndex + 1);
          }
          self.updateFocusPoint(xScale, scrubber);
        }
      });
  }
  updateFocusPoint(xScale, scrubber) {
    const d = this.points[this.focusIndex];
    if (!d) return;
    const snappedX = xScale(d.date);
    scrubber.attr("x1", snappedX).attr("x2", snappedX).classed("hidden", false);
    if (this.onHover) {
      this.onHover(d, snappedX + this.margin.left, null);
    }
  }
  render({
    points,
    years,
    vizMode,
    yScaleMode,
    milestones = [],
    animDuration = 800,
    reducedMotion = false,
  }) {
    this.points = points;
    this.years = years;
    this.vizMode = vizMode;
    this.yScaleMode = yScaleMode;
    const width = this.canvas.clientWidth;
    const height = this.canvas.clientHeight;
    if (!width || !height) return;
    const chartWidth = width - this.margin.left - this.margin.right;
    const chartHeight = height - this.margin.top - this.margin.bottom;
    const d3 = window.d3;
    const svg = d3.select(this.canvas);
    const needsBuild = !this.built;
    const dimsChanged =
      this.chartWidth !== chartWidth || this.chartHeight !== chartHeight;
    this.focusIndex = undefined;
    if (needsBuild || dimsChanged) {
      svg.selectAll("*").remove();
      svg.append("defs");
      this.g = svg
        .append("g")
        .attr("class", "chart-container")
        .attr("transform", `translate(${this.margin.left},${this.margin.top})`);
      this.chartWidth = chartWidth;
      this.chartHeight = chartHeight;
      this.built = true;
    }
    const g = this.g;
    g.selectAll(
      "g.axis-y, g.axis-x, .milestone-marker, path.layer, .scrubber-line, rect[fill='transparent'], text.axis-label"
    ).remove();
    const xScale = this.createXScale(points, chartWidth);
    this.xScale = xScale;
    const yScale = this.createYScale(points, chartHeight, yScaleMode);
    this.yScale = yScale;
    this.createGradients(svg.select("defs"), years, vizMode);
    const stackGenerator = d3.stack().keys(years);
    const stackedData = stackGenerator(points);
    this.renderStackedLayers(
      g,
      stackedData,
      xScale,
      yScale,
      yScaleMode,
      vizMode,
      animDuration,
      reducedMotion
    );
    this.renderAxes(g, chartWidth, chartHeight, xScale, yScale, points.length);
    this.renderMilestones(g, chartWidth, chartHeight, xScale, milestones, reducedMotion);
    this.setupInteractivity(g, chartWidth, chartHeight, xScale);
  }
}
```
#EF:public/chart.js

#SF:public/data/processed/claude-code_graph.json
```json
{"snapshots":[{"snapshot_date":"2025-02","composition":{"2025":315}},{"snapshot_date":"2025-03","composition":{"2025":368}},{"snapshot_date":"2025-04","composition":{"2025":752}},{"snapshot_date":"2025-05","composition":{"2025":847}},{"snapshot_date":"2025-06","composition":{"2025":77617}},{"snapshot_date":"2025-07","composition":{"2025":77977}},{"snapshot_date":"2025-08","composition":{"2025":78851}},{"snapshot_date":"2025-09","composition":{"2025":56419}},{"snapshot_date":"2025-10","composition":{"2025":60375}},{"snapshot_date":"2025-11","composition":{"2025":86353}},{"snapshot_date":"2025-12","composition":{"2025":86746}},{"snapshot_date":"2026-01","composition":{"2025":86493,"2026":716}},{"snapshot_date":"2026-02","composition":{"2026":1694,"2025":86216}},{"snapshot_date":"2026-03","composition":{"2025":86216,"2026":2376}},{"snapshot_date":"2026-04","composition":{"2026":3326,"2025":86210}},{"snapshot_date":"2026-05","composition":{"2025":85997,"2026":11450}},{"snapshot_date":"2026-06","composition":{"2025":85997,"2026":11506}},{"snapshot_date":"2026-07","composition":{"2026":16536,"2025":32501}},{"snapshot_date":"2026-08","composition":{"2026":17460,"2025":32500}},{"snapshot_date":"2026-09","composition":{"2026":60991,"2025":32495}},{"snapshot_date":"2026-10","composition":{"2026":67422,"2025":32495}}],"fossils":{"genesis":{"timestamp":1740245022,"file":".devcontainer/Dockerfile","content":"FROM node:20","year":"2025","commit":"bd5ca70","view_commit":"bd5ca708adf82c4b81857abf40fe36d9d9cc3d1c","line":1},"survivor":{"timestamp":1740245022,"file":".devcontainer/Dockerfile","content":"FROM node:20","year":"2025","commit":"bd5ca70","view_commit":"318b7e6ac4e726e88a4ad326214866a93c373b1b","line":1}}}
```
#EF:public/data/processed/claude-code_graph.json

#SF:public/data/processed/fastapi_graph.json
```json
{"snapshots":[{"snapshot_date":"2018-12","composition":{"2018":18121}},{"snapshot_date":"2019-03","composition":{"2019":5558,"2018":17360}},{"snapshot_date":"2019-06","composition":{"2018":15812,"2019":17256}},{"snapshot_date":"2019-09","composition":{"2018":15744,"2019":19160}},{"snapshot_date":"2019-12","composition":{"2018":15481,"2019":24028}},{"snapshot_date":"2020-03","composition":{"2020":7998,"2019":22568,"2018":14742}},{"snapshot_date":"2020-06","composition":{"2020":19061,"2019":21639,"2018":14223}},{"snapshot_date":"2020-09","composition":{"2018":13927,"2019":20670,"2020":23627}},{"snapshot_date":"2020-12","composition":{"2020":41506,"2018":13811,"2019":20158}},{"snapshot_date":"2021-03","composition":{"2018":13810,"2019":20152,"2020":41270,"2021":4729}},{"snapshot_date":"2021-06","composition":{"2021":10851,"2019":20150,"2020":41079,"2018":13805}},{"snapshot_date":"2021-09","composition":{"2019":20017,"2018":13729,"2020":40451,"2021":24311}},{"snapshot_date":"2021-12","composition":{"2021":32188,"2019":19885,"2018":13709,"2020":39656}},{"snapshot_date":"2022-03","composition":{"2019":19791,"2022":19326,"2020":39196,"2021":31724,"2018":13561}},{"snapshot_date":"2022-06","composition":{"2020":38686,"2021":31378,"2018":13326,"2019":19678,"2022":22439}},{"snapshot_date":"2022-09","composition":{"2019":19586,"2020":38243,"2018":13296,"2022":28348,"2021":31126}},{"snapshot_date":"2022-12","composition":{"2020":38140,"2022":33053,"2018":13270,"2021":30938,"2019":19559}},{"snapshot_date":"2023-03","composition":{"2022":31626,"2021":30460,"2020":37916,"2019":19452,"2023":30959,"2018":13145}},{"snapshot_date":"2023-06","composition":{"2019":14111,"2023":85330,"2018":9753,"2020":26876,"2021":26688,"2022":22909}}],"fossils":{}}
```
#EF:public/data/processed/fastapi_graph.json

#SF:public/data/processed/langchain_graph.json
```json
{"snapshots":[{"snapshot_date":"2022-12","composition":{"2022":33781}},{"snapshot_date":"2023-03","composition":{"2022":23173,"2023":155877}},{"snapshot_date":"2023-06","composition":{"2022":18477,"2023":757942}},{"snapshot_date":"2023-09","composition":{"2022":15981,"2023":838285}},{"snapshot_date":"2023-12","composition":{"2022":11103,"2023":1557525}},{"snapshot_date":"2024-03","composition":{"2022":10564,"2023":1386240,"2024":568276}},{"snapshot_date":"2024-06","composition":{"2022":7568,"2023":1206697,"2024":654425}},{"snapshot_date":"2024-09","composition":{"2023":1160144,"2022":7143,"2024":746004}},{"snapshot_date":"2024-12","composition":{"2023":733276,"2022":7123,"2024":732133}},{"snapshot_date":"2025-01","composition":{"2023":731790,"2022":7107,"2024":719180,"2025":59154}},{"snapshot_date":"2025-02","composition":{"2023":722523,"2022":6530,"2024":668520,"2025":126752}},{"snapshot_date":"2025-03","composition":{"2023":718523,"2022":6507,"2024":651370,"2025":159375}},{"snapshot_date":"2025-04","composition":{"2023":388277,"2022":5673,"2024":460145,"2025":144485}},{"snapshot_date":"2025-05","composition":{"2023":386269,"2022":5672,"2024":455777,"2025":158148}},{"snapshot_date":"2025-06","composition":{"2023":385741,"2022":5672,"2024":453298,"2025":170247}},{"snapshot_date":"2025-07","composition":{"2023":381504,"2022":5430,"2024":446762,"2025":203623}},{"snapshot_date":"2025-08","composition":{"2023":381147,"2022":5428,"2024":444978,"2025":222608}},{"snapshot_date":"2025-09","composition":{"2023":379381,"2022":5410,"2024":440924,"2025":253200}},{"snapshot_date":"2025-10","composition":{"2023":127952,"2022":3633,"2024":138310,"2025":213219}},{"snapshot_date":"2025-11","composition":{"2023":127614,"2022":3490,"2024":137738,"2025":213381}},{"snapshot_date":"2025-12","composition":{"2023":127352,"2022":3486,"2024":136936,"2025":221811}},{"snapshot_date":"2026-01","composition":{"2023":125495,"2022":3486,"2024":128469,"2025":207615,"2026":12522}},{"snapshot_date":"2026-02","composition":{"2023":125476,"2022":3485,"2024":126788,"2025":198810,"2026":35847}},{"snapshot_date":"2026-03","composition":{"2023":125434,"2022":3476,"2024":126636,"2025":195107,"2026":47775}},{"snapshot_date":"2026-04","composition":{"2023":125390,"2022":3476,"2024":126480,"2025":194170,"2026":71163}},{"snapshot_date":"2026-05","composition":{"2023":125367,"2022":3476,"2024":125964,"2025":192543,"2026":86912}},{"snapshot_date":"2026-06","composition":{"2023":125367,"2022":3476,"2024":125964,"2025":192540,"2026":87375}},{"snapshot_date":"2026-07","composition":{"2024":118766,"2025":191845,"2023":68758,"2026":115147,"2022":2426}},{"snapshot_date":"2026-08","composition":{"2026":127834,"2023":68731,"2022":2426,"2025":190089,"2024":118657}},{"snapshot_date":"2026-09","composition":{"2024":118354,"2025":189309,"2026":167914,"2022":2426,"2023":68729}},{"snapshot_date":"2026-10","composition":{"2025":188090,"2024":118318,"2023":68686,"2022":2426,"2026":181071}}],"fossils":{"genesis":{"timestamp":1666648275,"file":".flake8","content":"[flake8]","year":"2022","commit":"18aeb72","view_commit":"18aeb720126a68201c7e3b5a617139c27c779496","line":1},"survivor":{"timestamp":1666648275,"file":".github/workflows/_lint.yml","content":"jobs:","year":"2022","commit":"18aeb72","view_commit":"8d34066f4249578bda025eb80c0c146e89016544","line":33}}}
```
#EF:public/data/processed/langchain_graph.json

#SF:public/data/processed/numpy_graph.json
```json
{"snapshots":[{"snapshot_date":"2001-12","composition":{"2001":1865}},{"snapshot_date":"2002-03","composition":{"2001":1472,"2002":94339}},{"snapshot_date":"2002-06","composition":{"2001":1179,"2002":102869}},{"snapshot_date":"2002-09","composition":{"2001":1167,"2002":130360}},{"snapshot_date":"2002-12","composition":{"2001":1130,"2002":132966}},{"snapshot_date":"2003-03","composition":{"2001":1052,"2002":132607,"2003":2305}},{"snapshot_date":"2003-06","composition":{"2001":1047,"2002":132569,"2003":2688}},{"snapshot_date":"2003-09","composition":{"2001":1036,"2002":132461,"2003":3793}},{"snapshot_date":"2003-12","composition":{"2001":1009,"2002":131017,"2003":5328}},{"snapshot_date":"2004-03","composition":{"2001":449,"2002":129547,"2003":3964,"2004":5960}},{"snapshot_date":"2004-06","composition":{"2001":443,"2002":129500,"2003":3916,"2004":9689}},{"snapshot_date":"2004-09","composition":{"2001":443,"2002":128923,"2003":3868,"2004":10562}},{"snapshot_date":"2004-12","composition":{"2001":437,"2002":128553,"2003":3680,"2004":13270}},{"snapshot_date":"2005-03","composition":{"2001":437,"2002":128546,"2003":3676,"2004":13125,"2005":352}},{"snapshot_date":"2005-06","composition":{"2001":437,"2002":128527,"2003":3655,"2004":13106,"2005":1801}},{"snapshot_date":"2005-09","composition":{"2005":150609,"2002":120948,"2004":2743,"2003":2178}},{"snapshot_date":"2005-12","composition":{"2005":192483,"2002":95435,"2003":1868,"2004":2503}},{"snapshot_date":"2006-03","composition":{"2006":24364,"2005":147165,"2002":1852,"2004":152,"2003":357}},{"snapshot_date":"2006-06","composition":{"2006":42884,"2005":144357,"2003":355,"2002":1837,"2004":148}},{"snapshot_date":"2006-09","composition":{"2006":183906,"2005":135202,"2002":1809,"2003":339,"2004":145}},{"snapshot_date":"2006-12","composition":{"2006":82176,"2005":134844,"2002":1803,"2004":144,"2003":339}},{"snapshot_date":"2007-03","composition":{"2006":76163,"2005":134591,"2002":1749,"2004":144,"2003":333,"2007":15279}},{"snapshot_date":"2007-06","composition":{"2006":74427,"2005":133132,"2003":333,"2004":144,"2002":1747,"2007":24475}},{"snapshot_date":"2007-09","composition":{"2006":61136,"2005":124879,"2003":333,"2004":144,"2002":1742,"2007":52695}},{"snapshot_date":"2007-12","composition":{"2006":60016,"2005":123821,"2003":332,"2004":144,"2007":61339,"2002":1739}},{"snapshot_date":"2008-03","composition":{"2006":58723,"2005":122014,"2003":328,"2004":144,"2007":64866,"2002":1736,"2008":11648}},{"snapshot_date":"2008-06","composition":{"2006":52922,"2005":120599,"2003":316,"2007":57156,"2002":1602,"2004":141,"2008":35857}},{"snapshot_date":"2008-09","composition":{"2006":33511,"2005":119750,"2003":281,"2007":50022,"2008":136424,"2002":1353,"2004":138}},{"snapshot_date":"2008-12","composition":{"2006":33032,"2005":118888,"2003":281,"2007":48729,"2008":162917,"2002":1352,"2004":138}},{"snapshot_date":"2009-03","composition":{"2005":118011,"2006":31300,"2003":278,"2007":43932,"2008":156040,"2002":1351,"2004":138,"2009":45418}},{"snapshot_date":"2009-06","composition":{"2005":116213,"2006":26011,"2003":278,"2007":33119,"2008":149336,"2002":1346,"2004":138,"2009":87758}},{"snapshot_date":"2009-09","composition":{"2005":116065,"2006":25778,"2003":278,"2007":32856,"2008":147763,"2004":136,"2002":1158,"2009":100827}},{"snapshot_date":"2009-12","composition":{"2005":113855,"2006":25011,"2003":273,"2007":31771,"2008":144480,"2004":136,"2002":1158,"2009":145005}},{"snapshot_date":"2010-03","composition":{"2005":111850,"2006":24474,"2003":259,"2007":31484,"2008":142999,"2009":136932,"2002":1064,"2004":123,"2010":17329}},{"snapshot_date":"2010-06","composition":{"2005":111719,"2006":23646,"2003":259,"2007":31058,"2008":142769,"2009":136184,"2002":1057,"2004":123,"2010":23093}},{"snapshot_date":"2010-09","composition":{"2005":111669,"2006":23589,"2003":259,"2007":25037,"2008":142302,"2009":135219,"2002":1055,"2004":123,"2010":28562}},{"snapshot_date":"2010-12","composition":{"2005":111642,"2006":23469,"2003":259,"2007":24957,"2008":140889,"2009":125155,"2002":1046,"2004":123,"2010":43152}},{"snapshot_date":"2011-03","composition":{"2005":111319,"2006":23132,"2003":257,"2007":23654,"2008":139599,"2009":119000,"2002":1039,"2004":123,"2010":49445,"2011":38997}},{"snapshot_date":"2011-06","composition":{"2005":111133,"2006":22996,"2003":257,"2007":23524,"2008":139157,"2009":115195,"2010":48692,"2002":995,"2004":122,"2011":58195}},{"snapshot_date":"2011-09","composition":{"2005":110990,"2006":22699,"2003":257,"2007":22880,"2008":137916,"2009":112421,"2010":46487,"2002":995,"2004":121,"2011":88031}},{"snapshot_date":"2011-12","composition":{"2005":110983,"2006":22541,"2003":257,"2007":22841,"2008":137860,"2009":110759,"2010":46148,"2002":995,"2004":121,"2011":92965}},{"snapshot_date":"2012-03","composition":{"2005":110401,"2006":22193,"2003":257,"2007":22505,"2008":137210,"2009":108210,"2010":42510,"2002":995,"2004":121,"2011":95632,"2012":12933}},{"snapshot_date":"2012-06","composition":{"2005":110335,"2006":21976,"2003":255,"2007":22419,"2008":137043,"2009":107301,"2010":41767,"2002":990,"2004":121,"2011":82718,"2012":20487}},{"snapshot_date":"2012-09","composition":{"2005":110282,"2006":21736,"2003":255,"2007":22074,"2008":136685,"2009":105328,"2010":41149,"2002":990,"2004":121,"2011":79589,"2012":30421}},{"snapshot_date":"2012-12","composition":{"2005":110248,"2006":21734,"2003":255,"2007":22062,"2008":136643,"2009":104923,"2010":40909,"2002":990,"2004":121,"2011":79086,"2012":32983}},{"snapshot_date":"2013-03","composition":{"2005":109997,"2006":21580,"2007":21690,"2008":135070,"2009":103977,"2010":40794,"2011":78031,"2012":29693,"2013":7110,"2002":989,"2004":121,"2003":254}},{"snapshot_date":"2013-06","composition":{"2005":35090,"2006":21080,"2007":21351,"2008":134381,"2009":101933,"2010":39837,"2011":77317,"2012":183454,"2013":24040,"2002":987,"2004":120,"2003":253}},{"snapshot_date":"2013-09","composition":{"2005":33008,"2006":14587,"2007":20078,"2008":128024,"2009":97168,"2010":37648,"2011":75123,"2012":181910,"2013":44136,"2003":252,"2002":711,"2004":78}},{"snapshot_date":"2013-12","composition":{"2005":32818,"2006":14451,"2007":19912,"2008":127625,"2009":96747,"2010":37466,"2011":74810,"2012":180411,"2013":46300,"2003":252,"2002":709,"2004":77}},{"snapshot_date":"2014-03","composition":{"2005":30275,"2006":13029,"2007":19769,"2008":46260,"2009":94906,"2010":36757,"2011":73040,"2012":178530,"2013":43606,"2003":252,"2002":696,"2004":77,"2014":18221}},{"snapshot_date":"2014-06","composition":{"2005":30163,"2006":12022,"2007":18289,"2008":45515,"2009":87463,"2010":36197,"2011":70672,"2012":171754,"2013":41708,"2003":252,"2002":695,"2004":77,"2014":13695}},{"snapshot_date":"2014-09","composition":{"2005":29304,"2006":11875,"2007":18123,"2008":45160,"2009":86046,"2010":35612,"2011":69888,"2012":171112,"2013":40712,"2003":252,"2002":635,"2004":60,"2014":22343}},{"snapshot_date":"2014-12","composition":{"2005":29177,"2006":11771,"2007":17939,"2008":44540,"2009":85671,"2010":35498,"2011":69766,"2012":170931,"2013":40593,"2003":252,"2002":634,"2004":60,"2014":25552}},{"snapshot_date":"2015-03","composition":{"2005":29095,"2006":11512,"2007":17877,"2008":44081,"2009":84825,"2010":35083,"2011":69486,"2012":170636,"2013":39957,"2003":252,"2004":60,"2002":634,"2014":26685,"2015":6679}},{"snapshot_date":"2015-06","composition":{"2005":29020,"2006":11386,"2007":17747,"2008":43651,"2009":84293,"2010":34960,"2011":68961,"2012":170329,"2013":39699,"2003":252,"2004":60,"2002":631,"2014":27710,"2015":12670}},{"snapshot_date":"2015-09","composition":{"2005":26685,"2006":10984,"2007":16829,"2008":42136,"2009":83646,"2010":34469,"2011":67345,"2012":169803,"2013":37171,"2003":234,"2014":27200,"2002":630,"2004":56,"2015":29669}},{"snapshot_date":"2015-12","composition":{"2005":26566,"2006":10946,"2007":16737,"2008":41813,"2009":83086,"2010":34274,"2011":66650,"2012":169642,"2013":37010,"2003":234,"2014":26998,"2002":629,"2004":56,"2015":35389}},{"snapshot_date":"2016-03","composition":{"2005":26355,"2006":10683,"2007":16482,"2008":41465,"2009":82603,"2010":34125,"2011":65856,"2012":169383,"2013":36586,"2014":26521,"2002":629,"2003":234,"2004":56,"2015":36532,"2016":7772}},{"snapshot_date":"2016-06","composition":{"2005":26319,"2006":10650,"2007":16319,"2008":41263,"2009":82403,"2010":34002,"2011":65774,"2012":169365,"2013":36522,"2014":26371,"2002":623,"2003":234,"2004":56,"2015":36608,"2016":10755}},{"snapshot_date":"2016-09","composition":{"2005":26245,"2006":10609,"2007":16285,"2008":41142,"2009":82284,"2010":33913,"2011":65666,"2012":169253,"2013":36265,"2014":26125,"2002":623,"2003":234,"2004":56,"2015":36237,"2016":15735}},{"snapshot_date":"2016-12","composition":{"2005":26216,"2006":10541,"2007":16223,"2008":41009,"2009":82163,"2010":33535,"2011":65332,"2012":169155,"2013":35985,"2014":25757,"2002":622,"2003":233,"2004":56,"2015":36071,"2016":21595}},{"snapshot_date":"2017-03","composition":{"2005":25919,"2007":16089,"2008":40033,"2009":68413,"2010":33095,"2006":10382,"2011":65019,"2012":62863,"2013":35176,"2014":25576,"2002":570,"2003":233,"2004":51,"2015":35648,"2016":39453,"2017":110922}},{"snapshot_date":"2017-06","composition":{"2005":17793,"2007":15934,"2008":39707,"2009":66773,"2010":32885,"2006":10225,"2011":64813,"2012":62775,"2013":33867,"2014":24843,"2002":563,"2003":233,"2004":49,"2015":35392,"2016":38979,"2017":120751}},{"snapshot_date":"2017-09","composition":{"2005":17186,"2007":15636,"2008":38656,"2009":65072,"2010":32136,"2006":10061,"2011":63614,"2012":62537,"2013":33024,"2014":24395,"2002":559,"2003":233,"2004":49,"2015":34827,"2016":38010,"2017":133109}},{"snapshot_date":"2017-12","composition":{"2005":17051,"2007":15468,"2008":38109,"2009":64466,"2010":31890,"2006":9933,"2011":63049,"2012":62341,"2013":32565,"2014":24265,"2002":559,"2003":233,"2004":49,"2015":34262,"2016":37401,"2017":149938}},{"snapshot_date":"2018-03","composition":{"2005":16919,"2007":15411,"2008":37937,"2009":64198,"2010":31760,"2006":9853,"2011":62550,"2012":61939,"2013":32357,"2014":22677,"2002":559,"2003":233,"2004":49,"2015":33944,"2016":37000,"2017":150498,"2018":5510}},{"snapshot_date":"2018-06","composition":{"2005":16840,"2007":15269,"2008":37313,"2009":63381,"2010":31401,"2006":9774,"2011":61256,"2012":61569,"2013":31673,"2014":22274,"2015":33690,"2016":36365,"2003":232,"2017":150670,"2002":550,"2004":49,"2018":19708}},{"snapshot_date":"2018-09","composition":{"2005":16558,"2007":15145,"2008":36880,"2009":62752,"2010":31239,"2006":9397,"2011":60402,"2012":61426,"2013":31339,"2014":21992,"2015":33569,"2016":36174,"2003":232,"2017":150375,"2002":543,"2004":49,"2018":30527}},{"snapshot_date":"2018-12","composition":{"2005":14910,"2007":15047,"2008":36169,"2009":60872,"2010":31055,"2006":9063,"2011":59340,"2012":61190,"2013":31020,"2014":21809,"2015":32778,"2016":35741,"2003":232,"2017":149585,"2018":48265,"2004":49,"2002":539}},{"snapshot_date":"2019-03","composition":{"2005":14835,"2007":15001,"2008":35934,"2009":60367,"2010":30642,"2006":9016,"2011":58341,"2012":60851,"2013":30072,"2014":21280,"2015":32514,"2016":35564,"2003":232,"2017":149531,"2018":49111,"2004":49,"2002":539,"2019":9272}},{"snapshot_date":"2019-06","composition":{"2005":16430,"2007":15084,"2008":36639,"2009":61872,"2010":31147,"2006":9065,"2011":59492,"2012":61227,"2013":31076,"2014":21938,"2015":32943,"2016":36017,"2003":232,"2017":149695,"2018":41877,"2004":49,"2002":539,"2019":64}},{"snapshot_date":"2019-09","composition":{"2005":12783,"2007":14521,"2008":33651,"2009":57563,"2010":30023,"2006":8623,"2011":57507,"2012":60316,"2013":29628,"2014":20457,"2015":31132,"2016":34764,"2017":149155,"2018":66238,"2002":538,"2019":47674,"2004":49,"2003":231}},{"snapshot_date":"2019-12","composition":{"2005":12717,"2007":14497,"2008":33276,"2009":57304,"2010":29927,"2006":8557,"2011":57286,"2012":60141,"2013":29363,"2014":19795,"2015":30832,"2016":34565,"2017":148851,"2018":65394,"2002":537,"2019":56813,"2004":49,"2003":231}},{"snapshot_date":"2020-03","composition":{"2005":12409,"2007":14306,"2008":32708,"2009":55012,"2010":27781,"2006":8293,"2011":55546,"2012":59428,"2013":28115,"2014":19448,"2015":30240,"2016":33939,"2017":147161,"2018":64016,"2019":57180,"2020":24182,"2002":531,"2004":49,"2003":230}},{"snapshot_date":"2020-06","composition":{"2005":12251,"2007":14291,"2008":32562,"2009":54186,"2010":27613,"2006":8235,"2011":54685,"2012":59098,"2013":27979,"2014":19034,"2015":30033,"2016":33750,"2017":147034,"2018":63130,"2019":56788,"2020":48902,"2002":531,"2003":230,"2004":49}},{"snapshot_date":"2020-09","composition":{"2005":12176,"2007":14242,"2008":30829,"2009":47014,"2010":19266,"2006":8067,"2011":51167,"2012":58501,"2013":27478,"2014":18764,"2015":29338,"2016":33581,"2017":145552,"2018":62241,"2019":55423,"2020":77583,"2002":527,"2004":49,"2003":230}},{"snapshot_date":"2020-12","composition":{"2005":12142,"2007":14182,"2008":30410,"2009":46735,"2010":19070,"2006":8047,"2011":50577,"2012":58445,"2013":26876,"2014":18594,"2015":28817,"2016":33480,"2017":145129,"2018":61019,"2019":54318,"2020":114532,"2002":526,"2004":49,"2003":230}},{"snapshot_date":"2021-03","composition":{"2005":12145,"2007":14189,"2008":30458,"2009":46855,"2010":19104,"2006":8051,"2011":50614,"2012":58457,"2013":27231,"2014":18621,"2015":29101,"2016":33526,"2017":145434,"2018":61349,"2019":54846,"2020":104739,"2002":527,"2004":49,"2003":230,"2021":2222}},{"snapshot_date":"2021-06","composition":{"2005":12104,"2007":14141,"2008":30260,"2009":46200,"2010":18935,"2006":8013,"2011":47525,"2012":58314,"2013":26466,"2014":18363,"2015":28456,"2016":33218,"2017":144293,"2018":59930,"2019":53019,"2020":112040,"2002":524,"2004":49,"2003":230,"2021":45058}},{"snapshot_date":"2021-09","composition":{"2005":11659,"2007":13859,"2008":29288,"2009":45809,"2010":18656,"2006":7931,"2011":46683,"2012":58200,"2013":25955,"2014":17505,"2015":27816,"2016":33061,"2017":143713,"2018":59052,"2019":52651,"2020":109279,"2002":519,"2004":48,"2021":97405,"2003":230}},{"snapshot_date":"2021-12","composition":{"2005":11544,"2007":13832,"2008":29088,"2009":45709,"2010":17939,"2006":7907,"2011":46229,"2012":57388,"2013":25758,"2014":16983,"2015":27360,"2016":32977,"2017":143312,"2018":58489,"2019":52145,"2020":106660,"2004":48,"2002":519,"2021":121837,"2003":230}},{"snapshot_date":"2022-03","composition":{"2005":11537,"2007":13822,"2008":28815,"2009":45556,"2010":17808,"2006":7895,"2011":46017,"2012":56311,"2013":25031,"2014":16635,"2015":26951,"2016":32844,"2017":143069,"2018":58156,"2019":51279,"2020":105378,"2004":48,"2002":519,"2021":125506,"2022":17766,"2003":230}},{"snapshot_date":"2022-06","composition":{"2005":11438,"2007":13733,"2008":28642,"2009":44994,"2010":17599,"2006":7797,"2011":45697,"2012":55823,"2013":24376,"2014":16534,"2015":26535,"2016":32719,"2017":142586,"2018":57807,"2019":50945,"2020":104276,"2004":48,"2002":516,"2021":126200,"2022":37666,"2003":229}},{"snapshot_date":"2022-09","composition":{"2005":11438,"2007":13668,"2008":28526,"2009":44517,"2010":17534,"2006":7794,"2011":45687,"2012":55811,"2013":24318,"2014":16422,"2015":26468,"2016":32655,"2017":142510,"2018":57726,"2019":50800,"2020":104008,"2004":48,"2002":516,"2021":125733,"2022":42875,"2003":229}},{"snapshot_date":"2022-12","composition":{"2005":11405,"2007":13577,"2008":28450,"2009":44247,"2010":17490,"2006":7761,"2011":45494,"2012":55746,"2013":23784,"2014":16365,"2015":25906,"2016":32562,"2017":142115,"2018":57356,"2019":50605,"2020":103301,"2004":48,"2002":516,"2021":124792,"2022":55955,"2003":229}},{"snapshot_date":"2023-03","composition":{"2005":11389,"2007":13558,"2008":28012,"2009":44088,"2006":7683,"2011":45145,"2012":55648,"2010":17341,"2013":23482,"2014":16282,"2015":25710,"2016":32315,"2017":140355,"2018":56770,"2019":49742,"2020":100987,"2021":120525,"2022":59168,"2002":516,"2003":228,"2004":48,"2023":10359}},{"snapshot_date":"2023-06","composition":{"2005":11334,"2007":13493,"2008":27784,"2009":43728,"2006":7209,"2011":44806,"2012":55502,"2010":16797,"2013":23319,"2014":16125,"2015":25495,"2016":32250,"2017":139946,"2018":56379,"2019":49163,"2020":100184,"2021":107985,"2022":58437,"2002":516,"2003":227,"2004":48,"2023":34201}},{"snapshot_date":"2023-09","composition":{"2005":11158,"2007":13056,"2008":26921,"2009":41512,"2006":6928,"2011":44120,"2012":55265,"2010":16400,"2013":22552,"2014":15672,"2015":24632,"2016":30433,"2017":138546,"2018":55441,"2019":47753,"2020":94592,"2021":100402,"2022":55701,"2023":62486,"2002":509,"2004":48,"2003":220}},{"snapshot_date":"2023-12","composition":{"2005":10910,"2007":12624,"2008":26233,"2009":40323,"2006":6464,"2011":43821,"2013":21937,"2014":15179,"2015":24157,"2016":30177,"2010":15736,"2017":137828,"2018":53945,"2019":47068,"2012":54822,"2020":93527,"2021":98880,"2022":54600,"2023":91902,"2002":486,"2004":31,"2003":217}},{"snapshot_date":"2024-03","composition":{"2005":10883,"2007":12600,"2008":26095,"2009":39081,"2006":6389,"2011":43446,"2013":21678,"2014":15119,"2015":24045,"2016":30014,"2010":15661,"2017":137644,"2018":50761,"2019":46691,"2012":54601,"2020":92796,"2021":93663,"2022":52840,"2023":83919,"2002":485,"2004":31,"2003":217,"2024":30108}},{"snapshot_date":"2024-06","composition":{"2005":10869,"2007":12593,"2008":26022,"2009":39036,"2006":6379,"2011":43348,"2013":21640,"2014":15091,"2015":23986,"2016":29981,"2010":15623,"2017":137433,"2018":50598,"2019":46371,"2012":54472,"2020":92289,"2021":93119,"2022":52335,"2023":82879,"2002":485,"2004":31,"2003":217,"2024":39429}},{"snapshot_date":"2024-09","composition":{"2005":10829,"2007":12568,"2008":25874,"2009":38030,"2006":6362,"2011":42777,"2013":21558,"2014":14959,"2015":23851,"2016":29872,"2010":15329,"2017":137201,"2018":49868,"2019":45868,"2012":54407,"2020":91665,"2021":91300,"2022":51246,"2023":81060,"2002":485,"2004":31,"2024":58495,"2003":217}},{"snapshot_date":"2024-12","composition":{"2005":10787,"2007":12206,"2008":25636,"2009":37605,"2006":6288,"2011":40920,"2013":20957,"2014":14558,"2015":23478,"2016":29631,"2010":15070,"2017":136825,"2018":49399,"2019":45459,"2012":54260,"2020":90816,"2021":89442,"2022":50652,"2023":79580,"2024":79718,"2004":23,"2003":211,"2002":469}},{"snapshot_date":"2025-01","composition":{"2005":10787,"2007":12206,"2008":25635,"2009":37562,"2006":6288,"2011":40903,"2013":20932,"2014":14557,"2015":23478,"2016":29621,"2010":15065,"2017":136711,"2018":49378,"2019":45451,"2012":54234,"2020":90760,"2021":89244,"2022":50616,"2023":79451,"2024":80020,"2004":23,"2003":211,"2002":469,"2025":2383}},{"snapshot_date":"2025-02","composition":{"2005":10787,"2007":12204,"2008":25633,"2009":37544,"2006":6278,"2011":40815,"2013":20915,"2014":14553,"2015":23474,"2016":29571,"2010":15058,"2017":136630,"2018":49255,"2019":45295,"2012":54148,"2020":90255,"2021":89104,"2022":50497,"2023":79170,"2024":79734,"2004":23,"2003":211,"2002":469,"2025":6210}},{"snapshot_date":"2025-03","composition":{"2005":10787,"2007":11959,"2008":25623,"2009":37543,"2006":6278,"2011":40815,"2013":20864,"2014":14545,"2015":23424,"2016":29570,"2010":15051,"2017":136627,"2018":49216,"2019":45287,"2012":54148,"2020":90085,"2021":88042,"2022":49805,"2023":78817,"2024":78977,"2004":23,"2003":211,"2002":469,"2025":12625}},{"snapshot_date":"2025-04","composition":{"2005":10762,"2007":11951,"2008":25591,"2009":37512,"2006":6270,"2011":40682,"2013":20769,"2014":14525,"2015":23102,"2016":29497,"2010":15012,"2017":136524,"2018":49092,"2019":45201,"2012":54125,"2020":89805,"2021":86817,"2022":49392,"2023":77780,"2024":77274,"2004":23,"2002":464,"2025":19503,"2003":211}},{"snapshot_date":"2025-05","composition":{"2005":10703,"2007":11866,"2008":25546,"2009":37291,"2006":6254,"2011":40637,"2013":20628,"2014":14458,"2015":22923,"2016":29405,"2010":14979,"2017":136356,"2018":48737,"2019":45009,"2012":54096,"2020":89333,"2021":85761,"2022":49090,"2023":77083,"2024":76096,"2025":27815,"2004":22,"2003":211,"2002":450}},{"snapshot_date":"2025-06","composition":{"2005":10703,"2007":11865,"2008":25546,"2009":37289,"2006":6254,"2011":40621,"2013":20607,"2014":14454,"2015":22919,"2016":29396,"2010":14972,"2017":136354,"2018":48697,"2019":44978,"2012":54070,"2020":89213,"2021":85570,"2022":49034,"2023":76925,"2024":75818,"2025":32977,"2004":22,"2003":211,"2002":450}},{"snapshot_date":"2025-07","composition":{"2005":10699,"2007":11858,"2008":25513,"2009":37219,"2006":6254,"2011":40589,"2013":20592,"2014":14447,"2015":22890,"2016":29238,"2010":14950,"2017":136300,"2018":48554,"2019":44888,"2012":54062,"2020":89067,"2021":85459,"2022":48965,"2023":76778,"2024":75473,"2025":35930,"2004":22,"2003":211,"2002":450}},{"snapshot_date":"2025-08","composition":{"2005":10699,"2007":11844,"2008":25462,"2009":36955,"2006":6254,"2011":40518,"2013":20457,"2014":14425,"2015":22809,"2016":29174,"2010":14906,"2017":136261,"2018":48540,"2019":44846,"2012":54022,"2020":88972,"2021":84949,"2022":48746,"2023":76487,"2024":75168,"2025":39378,"2004":22,"2003":211,"2002":450}},{"snapshot_date":"2025-09","composition":{"2005":10693,"2007":11841,"2008":25414,"2009":36912,"2006":6223,"2011":40432,"2013":20405,"2014":14395,"2015":22727,"2016":28894,"2010":14874,"2017":136220,"2018":48164,"2019":44345,"2012":53973,"2020":88807,"2021":81877,"2022":48341,"2023":76041,"2024":74576,"2025":44888,"2004":22,"2003":211,"2002":450}},{"snapshot_date":"2025-10","composition":{"2005":10677,"2007":11833,"2008":25189,"2009":36813,"2006":6195,"2011":40375,"2013":20347,"2014":14375,"2015":22561,"2016":28862,"2010":14854,"2017":136093,"2018":47992,"2019":44311,"2012":53957,"2020":88604,"2021":80322,"2022":48193,"2023":75293,"2024":72867,"2025":53114,"2002":442,"2004":17,"2003":46}},{"snapshot_date":"2025-11","composition":{"2005":10673,"2007":11780,"2008":25102,"2009":36633,"2006":6059,"2011":40175,"2013":20274,"2014":14359,"2015":22537,"2016":28752,"2010":14843,"2017":135910,"2018":47831,"2019":44191,"2012":53950,"2020":88251,"2021":79606,"2022":47944,"2023":74782,"2024":72354,"2025":59992,"2002":439,"2004":17,"2003":46}},{"snapshot_date":"2025-12","composition":{"2005":6078,"2007":9963,"2008":24669,"2009":34785,"2006":4411,"2011":39948,"2013":19504,"2014":13988,"2015":21873,"2016":28263,"2010":14549,"2017":134788,"2018":47273,"2019":42674,"2012":53465,"2020":83382,"2021":77625,"2022":47372,"2023":72787,"2024":70724,"2025":66882,"2002":439,"2004":17,"2003":46}},{"snapshot_date":"2026-01","composition":{"2005":6067,"2007":9953,"2008":24649,"2009":34693,"2006":4399,"2011":39886,"2013":19463,"2014":13972,"2015":21829,"2016":28262,"2010":14537,"2017":134734,"2018":47222,"2019":42563,"2012":53457,"2020":83215,"2021":76903,"2022":47319,"2023":72372,"2024":70327,"2025":66534,"2002":439,"2004":17,"2003":46,"2026":5958}},{"snapshot_date":"2026-02","composition":{"2005":6064,"2007":9946,"2008":24622,"2009":34684,"2006":4398,"2011":39882,"2013":19456,"2014":13935,"2015":21821,"2016":28172,"2010":14529,"2017":134717,"2018":46641,"2019":42547,"2012":53453,"2020":82838,"2021":76792,"2022":47279,"2023":72221,"2024":69905,"2025":66399,"2002":439,"2004":17,"2003":46,"2026":7958}},{"snapshot_date":"2026-03","composition":{"2005":6057,"2007":9938,"2008":24608,"2009":34566,"2006":4397,"2011":39765,"2013":19444,"2014":13906,"2015":21647,"2016":28145,"2010":14494,"2017":134676,"2018":46580,"2019":42499,"2012":53430,"2020":82576,"2021":76470,"2022":47222,"2023":72001,"2024":69743,"2025":66092,"2002":439,"2004":17,"2003":46,"2026":12114}},{"snapshot_date":"2026-04","composition":{"2005":6057,"2007":9933,"2008":24570,"2009":34442,"2006":4392,"2011":39360,"2013":19408,"2014":13899,"2015":21593,"2016":28127,"2010":14488,"2017":134598,"2018":46533,"2019":42465,"2012":53406,"2020":82479,"2021":76068,"2022":46950,"2023":71633,"2024":69500,"2025":65188,"2002":439,"2004":17,"2003":46,"2026":22321}},{"snapshot_date":"2026-05","composition":{"2005":6057,"2007":9932,"2008":24569,"2009":34416,"2006":4384,"2011":39224,"2013":19370,"2014":13881,"2015":21574,"2016":28123,"2010":14393,"2017":134591,"2018":46067,"2019":40932,"2012":53303,"2020":82388,"2021":75838,"2022":44333,"2023":71355,"2024":69295,"2025":64924,"2002":439,"2004":17,"2026":30358,"2003":46}},{"snapshot_date":"2026-06","composition":{"2005":6057,"2007":9932,"2008":24569,"2009":34416,"2006":4384,"2011":39224,"2013":19370,"2014":13881,"2015":21574,"2016":28123,"2010":14393,"2017":134591,"2018":46067,"2019":40932,"2012":53303,"2020":82388,"2021":75838,"2022":44333,"2023":71355,"2024":69295,"2025":64924,"2002":439,"2004":17,"2026":30450,"2003":46}},{"snapshot_date":"2026-07","composition":{"2022":43501,"2019":45949,"2016":25987,"2017":151227,"2021":74466,"2013":19859,"2009":34420,"2006":4413,"2024":68632,"2020":76376,"2010":14245,"2004":17,"2014":13329,"2018":41745,"2026":70897,"2012":37957,"2015":21555,"2011":39090,"2025":63843,"2002":437,"2005":6276,"2008":24423,"2003":46,"2007":9930,"2023":70571}},{"snapshot_date":"2026-08","composition":{"2005":6275,"2015":21542,"2020":76264,"2004":17,"2006":4411,"2021":74308,"2023":70194,"2013":19769,"2008":24408,"2011":39007,"2026":87600,"2012":37843,"2024":68078,"2007":9927,"2016":25976,"2002":437,"2010":14235,"2025":62771,"2019":45933,"2014":13310,"2018":41702,"2009":34158,"2017":151214,"2003":46,"2022":43342}},{"snapshot_date":"2026-09","composition":{"2005":6250,"2011":38848,"2024":66573,"2002":437,"2019":45866,"2021":73555,"2018":41611,"2026":120031,"2014":13256,"2022":43200,"2025":60364,"2023":69601,"2017":151103,"2006":4398,"2013":19693,"2007":9900,"2009":33880,"2008":24363,"2010":14215,"2004":17,"2012":37795,"2015":21494,"2003":46,"2016":25968,"2020":73745}},{"snapshot_date":"2026-10","composition":{"2008":24309,"2017":151086,"2021":73424,"2016":25957,"2004":17,"2024":65934,"2011":38841,"2014":13250,"2022":43155,"2019":45851,"2009":33856,"2025":58950,"2013":19682,"2002":437,"2015":21487,"2006":4391,"2020":73380,"2010":14214,"2023":69398,"2005":6249,"2012":37794,"2018":41594,"2007":9898,"2026":134661,"2003":46}}],"fossils":{"genesis":{"timestamp":1008690310,"file":"scipy_distutils/__init__.py","content":"\"\"\"scipy_distutils","year":"2001","commit":"f1a2d63","view_commit":"f1a2d6376c430f65550efa235209b86c1a0967e3","line":1},"survivor":{"timestamp":1017446578,"file":"numpy/lib/_polynomial_impl.py","content":"def poly(seq_of_zeros):","year":"2002","commit":"0562713","view_commit":"f9f1772ce010001208475f751d19253469788410","line":40}}}
```
#EF:public/data/processed/numpy_graph.json

#SF:public/data/processed/react_graph.json
```json
{"snapshots":[{"snapshot_date":"2013-06","composition":{"2013":49299}},{"snapshot_date":"2013-09","composition":{"2013":61256}},{"snapshot_date":"2013-12","composition":{"2013":130512}},{"snapshot_date":"2014-03","composition":{"2014":23020,"2013":123687}},{"snapshot_date":"2014-06","composition":{"2014":30244,"2013":122493}},{"snapshot_date":"2014-09","composition":{"2014":44148,"2013":120244}},{"snapshot_date":"2014-12","composition":{"2014":70090,"2013":114261}},{"snapshot_date":"2015-03","composition":{"2015":84107,"2014":67640,"2013":110637}},{"snapshot_date":"2015-06","composition":{"2015":103761,"2014":63060,"2013":107612}},{"snapshot_date":"2015-09","composition":{"2015":128842,"2014":61104,"2013":99577}},{"snapshot_date":"2015-12","composition":{"2014":65919,"2015":152156,"2013":97668}},{"snapshot_date":"2016-03","composition":{"2016":15687,"2013":97380,"2015":151704,"2014":59135}},{"snapshot_date":"2016-06","composition":{"2016":60253,"2014":58094,"2015":144933,"2013":92596}},{"snapshot_date":"2016-09","composition":{"2016":107146,"2014":56579,"2015":127449,"2013":90605}},{"snapshot_date":"2016-12","composition":{"2016":171100,"2014":53620,"2015":93767,"2013":87505}},{"snapshot_date":"2017-03","composition":{"2016":153719,"2017":40564,"2014":51722,"2015":90162,"2013":85813}},{"snapshot_date":"2017-06","composition":{"2016":112177,"2017":100865,"2014":49079,"2015":85364,"2013":80747}},{"snapshot_date":"2017-09","composition":{"2016":95520,"2017":170284,"2013":71880,"2015":78029,"2014":42959}},{"snapshot_date":"2017-12","composition":{"2016":32719,"2017":141395,"2013":4275,"2015":9115,"2014":3091}},{"snapshot_date":"2018-03","composition":{"2016":31430,"2017":132927,"2013":4240,"2015":8893,"2014":2840,"2018":29527}},{"snapshot_date":"2018-06","composition":{"2017":125268,"2013":4144,"2015":8742,"2014":2801,"2016":28845,"2018":50483}},{"snapshot_date":"2018-09","composition":{"2017":121416,"2013":4030,"2015":8679,"2014":2750,"2016":27784,"2018":89214}},{"snapshot_date":"2018-12","composition":{"2017":119427,"2013":4028,"2015":8663,"2014":2745,"2016":27687,"2018":110439}},{"snapshot_date":"2019-03","composition":{"2019":27130}},{"snapshot_date":"2019-06","composition":{"2017":117513,"2015":8651,"2016":26894,"2019":65595,"2018":88585,"2013":4006,"2014":2733}},{"snapshot_date":"2019-09","composition":{"2017":116862,"2016":26444,"2018":85418,"2013":4006,"2015":8633,"2014":2731,"2019":154937}},{"snapshot_date":"2019-12","composition":{"2017":115372,"2016":26181,"2018":80928,"2013":4002,"2015":8651,"2014":2731,"2019":178970}},{"snapshot_date":"2020-03","composition":{"2014":2625,"2017":112486,"2018":75209,"2015":8488,"2016":25817,"2013":3752,"2019":158285,"2020":42763}},{"snapshot_date":"2020-06","composition":{"2014":2635,"2017":111555,"2018":74018,"2015":8475,"2016":24821,"2013":3705,"2019":149673,"2020":109784}},{"snapshot_date":"2020-09","composition":{"2014":2109,"2017":109414,"2018":71448,"2015":8365,"2016":24599,"2013":3381,"2019":132660,"2020":140259}},{"snapshot_date":"2020-12","composition":{"2014":2109,"2017":106757,"2018":71579,"2015":8365,"2016":24570,"2013":3381,"2019":127258,"2020":182414}},{"snapshot_date":"2021-03","composition":{"2014":2109,"2017":106643,"2018":70556,"2013":3381,"2016":24558,"2019":122226,"2015":8363,"2020":172337,"2021":25608}},{"snapshot_date":"2021-06","composition":{"2014":2097,"2017":104705,"2013":3366,"2016":24421,"2018":64631,"2019":116232,"2015":8330,"2020":162219,"2021":70696}},{"snapshot_date":"2021-09","composition":{"2014":2047,"2017":104170,"2013":3347,"2016":24311,"2018":63965,"2019":114210,"2015":8185,"2020":154014,"2021":116867}},{"snapshot_date":"2021-12","composition":{"2014":2047,"2017":103766,"2013":3347,"2016":24244,"2018":63744,"2019":112942,"2015":8119,"2020":151144,"2021":136701}},{"snapshot_date":"2022-03","composition":{"2014":2036,"2017":103594,"2013":3347,"2016":24233,"2018":63532,"2019":107110,"2015":8093,"2020":148006,"2021":130244,"2022":24390}},{"snapshot_date":"2022-06","composition":{"2014":2036,"2017":103566,"2013":3343,"2016":24217,"2018":62376,"2019":105930,"2015":8081,"2020":146015,"2021":127435,"2022":49308}},{"snapshot_date":"2022-09","composition":{"2014":2036,"2017":102772,"2013":3343,"2016":24203,"2018":61129,"2019":100145,"2015":8069,"2020":139690,"2021":124157,"2022":81257}},{"snapshot_date":"2022-12","composition":{"2014":2030,"2017":101538,"2019":97170,"2018":59936,"2016":24147,"2013":3308,"2015":8036,"2020":119747,"2021":116918,"2022":90699}},{"snapshot_date":"2023-03","composition":{"2014":1943,"2017":97452,"2019":92352,"2018":57599,"2016":23525,"2013":3211,"2015":7685,"2020":98520,"2021":109360,"2022":74007,"2023":49082}},{"snapshot_date":"2023-06","composition":{"2014":1942,"2017":96874,"2019":90613,"2018":57140,"2016":23444,"2013":3203,"2015":7678,"2020":95367,"2021":105316,"2022":71043,"2023":71261}},{"snapshot_date":"2023-09","composition":{"2014":1942,"2017":96761,"2019":89688,"2018":56939,"2016":23437,"2013":3203,"2015":7678,"2020":94878,"2021":104279,"2022":70204,"2023":89080}},{"snapshot_date":"2023-12","composition":{"2023":322197,"2021":58572,"2022":9860}},{"snapshot_date":"2024-03","composition":{"2019":78286,"2021":98780,"2023":91993,"2020":89985,"2024":56403,"2017":92511,"2015":6865,"2016":21601,"2022":64120,"2018":52282,"2014":1611,"2013":2982}},{"snapshot_date":"2024-06","composition":{"2019":76480,"2021":109652,"2023":387233,"2020":86381,"2024":146685,"2014":1434,"2013":2827,"2015":6452,"2016":21191,"2017":91403,"2022":69399,"2018":51183}},{"snapshot_date":"2024-09","composition":{"2019":73735,"2021":106605,"2023":372743,"2020":84491,"2014":1434,"2013":2827,"2015":6451,"2024":207296,"2016":21079,"2017":91320,"2022":66008,"2018":50733}},{"snapshot_date":"2024-12","composition":{"2019":72870,"2021":105683,"2023":369720,"2020":83431,"2014":1424,"2024":235387,"2015":6410,"2016":21012,"2013":2798,"2017":91081,"2022":64957,"2018":49953}},{"snapshot_date":"2025-01","composition":{"2019":72002,"2021":105296,"2023":146990,"2020":81905,"2014":1412,"2024":228968,"2015":6345,"2016":20947,"2013":2794,"2017":90755,"2022":64653,"2018":48956,"2025":30519}},{"snapshot_date":"2025-02","composition":{"2019":70686,"2021":105236,"2023":145909,"2020":81740,"2014":1412,"2024":226795,"2015":6342,"2016":20947,"2013":2793,"2017":90723,"2022":64519,"2018":48860,"2025":43401}},{"snapshot_date":"2025-03","composition":{"2019":70527,"2021":105087,"2023":144980,"2020":81491,"2014":1412,"2024":221545,"2015":6342,"2016":20945,"2013":2793,"2017":90714,"2022":63742,"2018":48783,"2025":76771}},{"snapshot_date":"2025-04","composition":{"2021":103831,"2020":81428,"2023":143787,"2014":1412,"2015":6342,"2016":20945,"2013":2793,"2019":70455,"2017":90708,"2022":63508,"2018":48776,"2024":220565,"2025":94565}},{"snapshot_date":"2025-05","composition":{"2021":103778,"2020":81289,"2023":142803,"2014":1412,"2015":6342,"2016":20944,"2013":2793,"2019":70364,"2017":90703,"2022":63378,"2018":48755,"2024":218209,"2025":112418}},{"snapshot_date":"2025-06","composition":{"2021":103737,"2020":81261,"2023":142390,"2014":1412,"2015":6342,"2016":20941,"2013":2793,"2019":70223,"2017":90702,"2022":63159,"2018":48712,"2024":215908,"2025":137267}},{"snapshot_date":"2025-07","composition":{"2021":103393,"2020":81061,"2023":141863,"2014":1412,"2015":6335,"2016":20931,"2013":2793,"2019":69635,"2017":90691,"2022":62740,"2018":48349,"2024":212807,"2025":153709}},{"snapshot_date":"2025-08","composition":{"2021":103254,"2020":80847,"2023":140413,"2014":1412,"2015":6335,"2016":20931,"2013":2793,"2019":69501,"2017":90686,"2022":62013,"2018":48336,"2024":209381,"2025":185031}},{"snapshot_date":"2025-09","composition":{"2021":103075,"2020":80758,"2023":139985,"2014":1412,"2015":6335,"2016":20931,"2013":2793,"2019":69356,"2017":90685,"2022":61753,"2018":48330,"2024":208310,"2025":199691}},{"snapshot_date":"2025-10","composition":{"2021":103037,"2020":80677,"2023":139654,"2014":1412,"2015":6335,"2016":20931,"2013":2793,"2019":69273,"2017":90685,"2022":61695,"2018":48328,"2024":207461,"2025":209322}},{"snapshot_date":"2025-11","composition":{"2021":103016,"2020":80599,"2023":136907,"2014":1412,"2015":6335,"2016":20917,"2013":2793,"2019":69018,"2017":90653,"2022":61679,"2018":48295,"2024":205805,"2025":220640}},{"snapshot_date":"2025-12","composition":{"2021":103003,"2020":80579,"2023":136618,"2014":1412,"2015":4435,"2016":20917,"2013":2793,"2019":68969,"2017":90638,"2022":61658,"2018":48295,"2024":205455,"2025":226917}},{"snapshot_date":"2026-01","composition":{"2021":102930,"2020":80546,"2023":136222,"2014":1412,"2015":4434,"2016":20909,"2013":2793,"2019":68845,"2017":90635,"2022":61557,"2018":48216,"2024":203674,"2025":223569,"2026":19721}},{"snapshot_date":"2026-02","composition":{"2021":102920,"2020":80409,"2023":134346,"2014":1412,"2015":4434,"2016":20909,"2013":2792,"2019":68809,"2017":90635,"2022":61380,"2018":48216,"2024":195516,"2025":215579,"2026":33079}},{"snapshot_date":"2026-03","composition":{"2021":102785,"2020":80280,"2023":134230,"2014":1412,"2015":4434,"2016":20909,"2013":2792,"2019":68487,"2017":90631,"2022":61321,"2018":48110,"2024":195272,"2025":215130,"2026":38138}},{"snapshot_date":"2026-04","composition":{"2021":102512,"2020":79804,"2023":133999,"2014":1412,"2015":4434,"2016":20263,"2013":2792,"2019":68006,"2017":89470,"2022":61254,"2018":47423,"2024":194882,"2025":214773,"2026":45336}},{"snapshot_date":"2026-05","composition":{"2021":102167,"2020":79676,"2023":133880,"2014":1412,"2015":4434,"2016":20263,"2013":2792,"2019":67825,"2017":89432,"2022":61236,"2018":46997,"2024":194535,"2025":214162,"2026":48949}},{"snapshot_date":"2026-06","composition":{"2021":102167,"2020":79676,"2023":133880,"2014":1412,"2015":4434,"2016":20263,"2013":2792,"2019":67825,"2017":89432,"2022":61235,"2018":46997,"2024":194527,"2025":214155,"2026":49187}}],"fossils":{"genesis":{"timestamp":1369771850,"file":"vendor/jasmine/SpecView.js","content":"var jasmine = require(\"./jasmine\");","year":"2013","commit":"f8af932","view_commit":"f8af93237adaa7c02df9edcbfccd07e6fdaaa0ed","line":1},"survivor":{"timestamp":1369856771,"file":".editorconfig","content":"root = true","year":"2013","commit":"75897c2","view_commit":"main","line":2}}}
```
#EF:public/data/processed/react_graph.json

#SF:public/data/processed/zed_graph.json
```json
{"snapshots":[{"snapshot_date":"2021-03","composition":{"2021":25386}},{"snapshot_date":"2021-06","composition":{"2021":44898}},{"snapshot_date":"2021-09","composition":{"2021":76985}},{"snapshot_date":"2021-12","composition":{"2021":94004}},{"snapshot_date":"2022-03","composition":{"2022":388259,"2021":73693}},{"snapshot_date":"2022-06","composition":{"2021":51112,"2022":439377}},{"snapshot_date":"2022-09","composition":{"2021":47923,"2022":461990}},{"snapshot_date":"2022-12","composition":{"2022":491700,"2021":42941}},{"snapshot_date":"2023-03","composition":{"2022":476276,"2021":39796,"2023":50012}},{"snapshot_date":"2023-06","composition":{"2022":453854,"2021":36084,"2023":113735}},{"snapshot_date":"2023-09","composition":{"2022":444855,"2021":35315,"2023":201622}},{"snapshot_date":"2023-12","composition":{"2022":439861,"2021":34914,"2023":568503}},{"snapshot_date":"2024-03","composition":{"2022":411349,"2021":22893,"2023":147338,"2024":190862}},{"snapshot_date":"2024-06","composition":{"2024":309684,"2023":130767,"2022":66650,"2021":21876}},{"snapshot_date":"2024-09","composition":{"2024":441567,"2023":116364,"2022":61998,"2021":20941}},{"snapshot_date":"2024-12","composition":{"2024":522378,"2023":111939,"2022":58847,"2021":19618}},{"snapshot_date":"2025-01","composition":{"2024":473250,"2023":106560,"2022":56482,"2021":19030,"2025":87363}},{"snapshot_date":"2025-02","composition":{"2024":446129,"2023":104630,"2022":55702,"2021":18947,"2025":136428}},{"snapshot_date":"2025-03","composition":{"2024":420530,"2023":100255,"2022":53006,"2021":18700,"2025":231921}},{"snapshot_date":"2025-04","composition":{"2024":406104,"2023":98899,"2022":51575,"2021":18379,"2025":295582}},{"snapshot_date":"2025-05","composition":{"2024":389392,"2023":97957,"2022":51081,"2021":18342,"2025":383458}},{"snapshot_date":"2025-06","composition":{"2024":382249,"2023":96914,"2022":50497,"2021":18310,"2025":435377}},{"snapshot_date":"2025-07","composition":{"2024":371286,"2023":96087,"2022":50139,"2021":18028,"2025":505575}},{"snapshot_date":"2025-08","composition":{"2024":342521,"2023":94193,"2022":49279,"2021":17791,"2025":587254}},{"snapshot_date":"2025-09","composition":{"2024":323240,"2023":89361,"2022":48441,"2021":17312,"2025":647226}},{"snapshot_date":"2025-10","composition":{"2024":314037,"2022":47531,"2023":87171,"2021":16776,"2025":785370}},{"snapshot_date":"2025-11","composition":{"2024":308411,"2022":46995,"2023":85882,"2021":16515,"2025":829239}},{"snapshot_date":"2025-12","composition":{"2024":303566,"2022":46561,"2023":85007,"2021":16345,"2025":878630}},{"snapshot_date":"2026-01","composition":{"2024":296206,"2022":46183,"2023":83015,"2021":16051,"2025":833257,"2026":149418}},{"snapshot_date":"2026-02","composition":{"2024":287167,"2022":44769,"2023":81769,"2021":15713,"2025":798501,"2026":281147}},{"snapshot_date":"2026-03","composition":{"2024":272137,"2022":44357,"2023":80746,"2021":15498,"2025":765181,"2026":418263}},{"snapshot_date":"2026-04","composition":{"2024":267663,"2022":43488,"2023":78982,"2021":15278,"2025":743892,"2026":530604}},{"snapshot_date":"2026-05","composition":{"2024":262526,"2022":41738,"2023":77867,"2021":15214,"2025":684322,"2026":641873}},{"snapshot_date":"2026-06","composition":{"2024":261896,"2022":41413,"2023":77655,"2021":15202,"2025":665037,"2026":671787}},{"snapshot_date":"2026-07","composition":{"2021":15200,"2025":610019,"2023":69628,"2026":859643,"2022":40451,"2024":226993}},{"snapshot_date":"2026-08","composition":{"2022":40104,"2026":940259,"2021":15104,"2025":603656,"2024":225047,"2023":69402}},{"snapshot_date":"2026-09","composition":{"2025":594124,"2024":222110,"2022":39169,"2026":1061971,"2023":69038,"2021":15070}},{"snapshot_date":"2026-10","composition":{"2024":219720,"2026":1157988,"2022":38937,"2023":68493,"2021":14903,"2025":587679}}],"fossils":{"genesis":{"timestamp":1613840554,"file":".gitignore","content":"/target","year":"2021","commit":"b400449","view_commit":"b400449a58507cca1fa007197929c2cfd6beabbe","line":1},"survivor":{"timestamp":1613840554,"file":"Cargo.lock","content":"# This file is automatically @generated by Cargo.","year":"2021","commit":"b400449","view_commit":"347f171a3fd00a3b672382d78348b37bd969d17c","line":1}}}
```
#EF:public/data/processed/zed_graph.json

#SF:public/index.html
```html
<!doctype html>
<html lang="en">
    <head>
        <meta charset="UTF-8" />
        <meta name="viewport" content="width=device-width, initial-scale=1.0" />
        <title>Ship of Theseus | Code Visualizer</title>
        <meta name="description" content="Ship of Theseus is an interactive code visualizer that tracks how much of a codebase's original code survives over time. Built by Asif Sayyed." />
        <meta name="keywords" content="Code Visualizer, Ship of Theseus, Git History, Data Visualization, Code Evolution, D3.js, Asif Sayyed" />
        <meta name="author" content="Asif Sayyed" />
        <meta name="robots" content="index, follow" />
        <link rel="canonical" href="https://theseus.asifdotexe.workers.dev/" />
        <meta property="og:type" content="website" />
        <meta property="og:url" content="https://theseus.asifdotexe.workers.dev/" />
        <meta property="og:title" content="Ship of Theseus | Code Visualizer" />
        <meta property="og:description" content="Track how much of your codebase's original code still survives over time. Built by Asif Sayyed." />
        <meta property="og:image" content="https://theseus.asifdotexe.workers.dev/assets/og.png" />
        <meta name="twitter:card" content="summary_large_image" />
        <meta name="twitter:title" content="Ship of Theseus | Code Visualizer" />
        <meta name="twitter:description" content="Track how much of your codebase's original code still survives over time." />
        <meta name="twitter:image" content="https://theseus.asifdotexe.workers.dev/assets/og.png" />
        <script type="application/ld+json">
        [
            {
                "@context": "https://schema.org",
                "@type": "WebApplication",
                "name": "Ship of Theseus Code Visualizer",
                "url": "https://theseus.asifdotexe.workers.dev/",
                "description": "An interactive data visualization tool that tracks codebase evolution over time.",
                "applicationCategory": "DeveloperApplication",
                "author": {
                    "@type": "Person",
                    "name": "Asif Sayyed",
                    "url": "https://sayyedasif.com/",
                    "jobTitle": "Data Scientist"
                },
                "dateModified": "2026-07-26"
            },
            {
                "@context": "https://schema.org",
                "@type": "SoftwareSourceCode",
                "name": "Ship of Theseus",
                "codeRepository": "https://github.com/Asifdotexe/Theseus",
                "programmingLanguage": ["Python", "JavaScript", "HTML", "CSS"],
                "description": "A tool that tracks how much of a codebase's original code still survives over time.",
                "author": {
                    "@type": "Person",
                    "name": "Asif Sayyed",
                    "url": "https://sayyedasif.com/"
                },
                "dateModified": "2026-07-26"
            },
            {
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": [{
                    "@type": "Question",
                    "name": "What is the Ship of Theseus Code Visualizer?",
                    "acceptedAnswer": {
                        "@type": "Answer",
                        "text": "The Ship of Theseus Code Visualizer is an open-source tool that analyzes Git repository histories to show how much of a codebase's original code still survives over time."
                    }
                }, {
                    "@type": "Question",
                    "name": "Why is codebase entropy important?",
                    "acceptedAnswer": {
                        "@type": "Answer",
                        "text": "Codebase entropy shows how quickly software is changing. A stable architecture holds onto old code, while frequent rewrites result in high entropy and rapid loss of original lines."
                    }
                }, {
                    "@type": "Question",
                    "name": "How does the Ship of Theseus visualizer calculate codebase survival?",
                    "acceptedAnswer": {
                        "@type": "Answer",
                        "text": "It uses Git history to track each line of code from its creation commit. By comparing historical snapshots, it calculates the exact percentage of original lines still present today."
                    }
                }, {
                    "@type": "Question",
                    "name": "What programming languages does the visualizer support?",
                    "acceptedAnswer": {
                        "@type": "Answer",
                        "text": "The Ship of Theseus tool analyzes Git commits directly, meaning it is entirely language-agnostic. It works out-of-the-box with Python, JavaScript, HTML, CSS, C++, Rust, and any other text-based language."
                    }
                }, {
                    "@type": "Question",
                    "name": "Is this tool free to use?",
                    "acceptedAnswer": {
                        "@type": "Answer",
                        "text": "Yes, the Ship of Theseus Code Visualizer is completely free and open-source. You can access the source code on GitHub and use it to analyze your own repositories."
                    }
                }, {
                    "@type": "Question",
                    "name": "How do I interpret the visualizer graphs?",
                    "acceptedAnswer": {
                        "@type": "Answer",
                        "text": "The chronological mode shows code loss over time, while the identity mode groups remaining code by its original commit. A steep drop indicates major rewrites, while a flat line suggests stable architecture."
                    }
                }, {
                    "@type": "Question",
                    "name": "What is a 'fossil' in this context?",
                    "acceptedAnswer": {
                        "@type": "Answer",
                        "text": "A fossil is a specific line of code that has survived unchanged over a long period. We track two types: the Historical Fossil (from the repository's origin), and the Living Fossil (the absolute oldest line of code still present in the codebase today)."
                    }
                }]
            }
        ]
        </script>
        <link rel="icon" type="image/png" href="assets/theseus_favicon.png" />
        <link rel="apple-touch-icon" href="assets/theseus_favicon.png" />
        <link rel="manifest" href="manifest.json" />
        <link rel="preload" href="style.css" as="style" />
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
        <link
            href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:ital,wght@0,100..800;1,100..800&family=Playfair+Display:ital,wght@0,400..900;1,400..900&display=swap"
            rel="stylesheet"
        />
        <link rel="stylesheet" href="style.css" />
        <script src="vendor/d3.v7.min.js"></script>
    </head>
    <body>
        <noscript>
            <div style="padding: 20px; background-color: #f8d7da; color: #721c24; text-align: center; font-family: sans-serif;">
                <strong>JavaScript is required to run the Ship of Theseus code visualizer.</strong><br/>
                This interactive tool visualizes Git history data using D3.js.
                <a href="https://github.com/Asifdotexe/Theseus" style="color: #721c24; font-weight: bold; text-decoration: underline;">Visit the GitHub Repository</a> for more details and screenshots.
            </div>
        </noscript>
        <div class="noise-overlay"></div>
        <main class="container">
            <header class="hero">
                <div class="author-badge">Project by Asif Sayyed <span style="opacity: 0.7; margin-left: 10px;">| Last Updated: <time datetime="2026-07-26">July 26, 2026</time></span></div>
                <h1 class="title">The Ship of Theseus</h1>
                <p class="subtitle">
                    Track how much of your codebase's original code still
                    survives over time.
                </p>
                <blockquote class="aeo-extraction">
                    <strong>What is the Ship of Theseus Code Visualizer?</strong>
                    <span>Ship of Theseus is an open-source tool that analyzes Git histories to show how quickly software evolves and how much of its original foundation remains.</span>
                </blockquote>
                <div class="controls-bar">
                    <div
                        id="repo-selector"
                        class="selector-pill"
                        role="group"
                        aria-label="Repository Selection"
                    >
                    </div>
                    <div class="settings-row">
                        <div class="settings-group">
                            <span class="control-label">Mode:</span>
                            <div
                                id="viz-mode-toggle"
                                class="selector-pill small"
                                role="group"
                            >
                                <button
                                    class="mode-btn active"
                                    data-mode="chronological"
                                >
                                    Chrono
                                </button>
                                <button class="mode-btn" data-mode="identity">
                                    Identity
                                </button>
                            </div>
                        </div>
                        <div class="settings-group">
                            <span class="control-label">Scale:</span>
                            <div
                                id="scale-toggle"
                                class="selector-pill small"
                                role="group"
                            >
                                <button
                                    class="scale-btn active"
                                    data-scale="linear"
                                >
                                    Linear
                                </button>
                                <button class="scale-btn" data-scale="log">
                                    Log
                                </button>
                            </div>
                        </div>
                    </div>
                </div>
                <p id="repo-description" class="repo-description"></p>
            </header>
            <section class="visualization-canvas">
                <div
                    id="chart-loading"
                    class="skeleton-loading-overlay hidden"
                    aria-hidden="true"
                >
                    <div class="skeleton-legend">
                        <div class="skeleton-pill"></div>
                        <div class="skeleton-pill"></div>
                        <div class="skeleton-pill"></div>
                        <div class="skeleton-pill"></div>
                    </div>
                    <div class="skeleton-chart">
                        <div class="skeleton-chart-inner">
                            <div class="skeleton-y-axis">
                                <div class="skeleton-tick"></div>
                                <div class="skeleton-tick"></div>
                                <div class="skeleton-tick"></div>
                                <div class="skeleton-tick"></div>
                                <div class="skeleton-tick"></div>
                            </div>
                            <div class="skeleton-area">
                                <div class="skeleton-wave wave-1"></div>
                                <div class="skeleton-wave wave-2"></div>
                                <div class="skeleton-wave wave-3"></div>
                            </div>
                        </div>
                        <div class="skeleton-x-axis">
                            <div class="skeleton-tick short"></div>
                            <div class="skeleton-tick short"></div>
                            <div class="skeleton-tick short"></div>
                            <div class="skeleton-tick short"></div>
                            <div class="skeleton-tick short"></div>
                            <div class="skeleton-tick short"></div>
                        </div>
                    </div>
                </div>
                <div
                    id="chart-error"
                    class="error-banner hidden"
                    role="alert"
                ></div>
                <div id="chart-container" class="chart-wrapper">
                    <div id="chart-legend" class="chart-legend"></div>
                    <svg
                        id="main-chart"
                        preserveAspectRatio="none"
                        role="group"
                        aria-label="Lines of code over time, stacked area chart showing code composition by year of origin"
                        aria-describedby="tooltip"
                    ></svg>
                    <div
                        id="tooltip"
                        class="custom-tooltip hidden"
                        role="tooltip"
                    ></div>
                </div>
            </section>
            <section
                class="insights-grid"
                aria-live="polite"
                aria-atomic="true"
            >
                <h2 class="visually-hidden">Insights</h2>
                <div class="insight-card surface-panel" id="card-evolution">
                    <h3 class="card-title">
                        How much foundation remains?
                        <span
                            class="help-icon"
                            tabindex="0"
                            data-tooltip="Percentage of the current codebase that originated in the foundation year"
                            >?</span
                        >
                    </h3>
                    <div class="card-content">
                        <p class="metric-value" id="percent-replaced">--</p>
                        <p class="metric-label">
                            of current codebase is foundation code
                        </p>
                    </div>
                </div>
                <div class="insight-card surface-panel" id="card-ancestry">
                    <h3 class="card-title">
                        How old is the code?
                        <span
                            class="help-icon"
                            tabindex="0"
                            data-tooltip="Earliest year when any code in the current codebase was originally written"
                            >?</span
                        >
                    </h3>
                    <div class="card-content-split">
                        <div class="metric-group">
                            <p class="metric-value small" id="birth-year">--</p>
                            <p class="metric-label">Repository birth year</p>
                        </div>
                        <div class="metric-group">
                            <p class="metric-value small" id="oldest-line">
                                --
                            </p>
                            <p class="metric-label">Earliest code still here</p>
                        </div>
                    </div>
                </div>
                <div
                    class="insight-card surface-panel"
                    id="card-transformation"
                >
                    <h3 class="card-title">
                        When was the biggest rewrite?
                        <span
                            class="help-icon"
                            tabindex="0"
                            data-tooltip="Date when the largest single drop in original code occurred"
                            >?</span
                        >
                    </h3>
                    <div class="card-content">
                        <p class="metric-value" id="transformation-date">--</p>
                        <p class="metric-label">Biggest rewrite date</p>
                    </div>
                </div>
                <div class="insight-card surface-panel" id="card-peak">
                    <h3 class="card-title">
                        Which year's code survives most?
                        <span
                            class="help-icon"
                            tabindex="0"
                            data-tooltip="Year of origin with the most lines still present in today's codebase"
                            >?</span
                        >
                    </h3>
                    <div class="card-content">
                        <p class="metric-value" id="peak-year">--</p>
                        <p class="metric-label">
                            Year with most surviving code
                        </p>
                    </div>
                </div>
                <div class="insight-card surface-panel" id="card-age">
                    <h3 class="card-title">
                        What's the average code age?
                        <span
                            class="help-icon"
                            tabindex="0"
                            data-tooltip="Average age of all code lines in today's codebase"
                            >?</span
                        >
                    </h3>
                    <div class="card-content">
                        <p class="metric-value" id="mean-code-age">--</p>
                        <p class="metric-label">Average code age</p>
                    </div>
                </div>
            </section>
            <section class="repo-request surface-panel">
                <h2 class="repo-request-title">
                    <span class="repo-request-icon">&#9733;</span>
                    Request a repository
                </h2>
                <p class="repo-request-desc">
                    Don't see your favourite open source repository? Drop the URL
                    below.
                </p>
                <form class="repo-request-form" id="repo-request-form">
                    <div class="repo-request-field">
                        <label for="repo-url" class="visually-hidden"
                            >Repository URL</label
                        >
                        <input
                            type="text"
                            id="repo-url"
                            class="repo-request-input"
                            placeholder="github.com/owner/repo"
                            required
                            maxlength="200"
                            aria-describedby="repo-url-hint"
                        />
                        <span id="repo-url-hint" class="repo-request-hint"
                            >Full URL or owner/repo format</span
                        >
                    </div>
                    <button type="submit" class="repo-request-submit">
                        Submit request
                    </button>
                    <p
                        class="repo-request-feedback"
                        id="repo-request-feedback"
                        aria-live="polite"
                    ></p>
                </form>
                <p class="repo-request-note">
                    Opens a pre-filled GitHub issue template. Zero cost, no tracking.
                </p>
            </section>
            <section class="fossil-finder surface-panel">
                <h2 class="section-title">Ancient Code Fragments</h2>
                <p class="fossil-hint">
                    Click the file path below to view on GitHub
                </p>
                <div class="fossil-grid">
                    <div class="fossil-card" id="fossil-genesis">
                        <div class="fossil-header">
                            <span class="fossil-label">Historical Fossil</span>
                            <span class="fossil-year" id="genesis-year"
                                >----</span
                            >
                        </div>
                        <div class="fossil-meta">
                            <span id="genesis-file">--</span>
                            <span
                                class="fossil-commit"
                                id="genesis-commit"
                            ></span>
                        </div>
                        <div class="fossil-code">
                            <code id="genesis-content">Loading...</code>
                        </div>
                        <p class="fossil-description">
                            The oldest line ever written in this repo's history,
                            even if deleted long ago.
                        </p>
                    </div>
                    <div class="fossil-card" id="fossil-survivor">
                        <div class="fossil-header">
                            <span class="fossil-label">Living Fossil</span>
                            <span class="fossil-year" id="survivor-year"
                                >----</span
                            >
                        </div>
                        <div class="fossil-meta">
                            <span id="survivor-file">--</span>
                            <span
                                class="fossil-commit"
                                id="survivor-commit"
                            ></span>
                        </div>
                        <div class="fossil-code">
                            <code id="survivor-content">Loading...</code>
                        </div>
                        <p class="fossil-description">
                            The oldest line that is still alive in the codebase
                            today.
                        </p>
                    </div>
                </div>
            </section>
            <section class="personal-narrative">
                <details>
                    <summary class="narrative-title">
                        Where did this all come from?
                    </summary>
                    <div class="narrative-content">
                        <p>
                            Built by Asif Sayyed, a data scientist wondering if
                            the
                            <a
                                href="https://second-brain.asifdotexe.workers.dev/?stackedNotes=ship-of-theseus"
                                target="_blank"
                                rel="noopener noreferrer"
                                class="philosophy-link"
                                >Ship of Theseus</a
                            >
                            paradox applies to codebases, if you replace every
                            line over time, is it still the same repo? This tool
                            tracks how much original code survives as projects
                            evolve.
                        </p>
                        <div class="signature">
                            Asif Sayyed<br />
                            <span class="signature-subtitle"
                                >Data Scientist who also happens to read far too
                                much philosophy</span
                            >
                        </div>
                    </div>
                </details>
            </section>
            <section class="faq-section">
                <h2 class="section-title">Frequently Asked Questions</h2>
                <div class="faq-grid">
                    <div class="faq-item">
                        <h3>What is the Ship of Theseus Code Visualizer?</h3>
                        <p>The Ship of Theseus Code Visualizer is an open-source tool that analyzes Git repository histories to show how much of a codebase's original code still survives over time.</p>
                    </div>
                    <div class="faq-item">
                        <h3>Why is codebase entropy important?</h3>
                        <p>Codebase entropy shows how quickly software is changing. A stable architecture holds onto old code, while frequent rewrites result in high entropy and rapid loss of original lines.</p>
                    </div>
                    <div class="faq-item">
                        <h3>How does the visualizer calculate codebase survival?</h3>
                        <p>It uses Git history to track each line of code from its creation commit. By comparing historical snapshots, it calculates the exact percentage of original lines still present today.</p>
                    </div>
                    <div class="faq-item">
                        <h3>What programming languages does the visualizer support?</h3>
                        <p>The Ship of Theseus tool analyzes Git commits directly, meaning it is entirely language-agnostic. It works out-of-the-box with Python, JavaScript, HTML, CSS, C++, Rust, and any other text-based language.</p>
                    </div>
                    <div class="faq-item">
                        <h3>Is this tool free to use?</h3>
                        <p>Yes, the Ship of Theseus Code Visualizer is completely free and open-source. You can access the source code on GitHub and use it to analyze your own repositories.</p>
                    </div>
                    <div class="faq-item">
                        <h3>How do I interpret the visualizer graphs?</h3>
                        <p>The chronological mode shows code loss over time, while the identity mode groups remaining code by its original commit. A steep drop indicates major rewrites, while a flat line suggests stable architecture.</p>
                    </div>
                    <div class="faq-item">
                        <h3>What is a 'fossil' in this context?</h3>
                        <p>A fossil is a specific line of code that has survived unchanged over a long period. We track two types: the Historical Fossil (from the repository's origin), and the Living Fossil (the absolute oldest line of code still present in the codebase today).</p>
                    </div>
                </div>
            </section>
            <footer class="footer">
                <p class="footer-text">
                    &copy; 2026 Made by Asif Sayyed. Reflecting the nature of
                    change.
                </p>
            </footer>
        </main>
        <script type="module" src="app.js"></script>
    </body>
</html>
```
#EF:public/index.html

#SF:public/llms-full.txt
```txt
# Ship of Theseus - Full Context
Ship of Theseus is a D3.js visualization tool built by Asif Sayyed.
## Technical Architecture
- **Frontend:** HTML, CSS, and Vanilla JavaScript
- **Visualization:** D3.js for SVG rendering, stacked area charts, scale conversions (Linear/Log), and view toggling.
- **Data Source:** Pre-processed JSON configurations (`theseus.config.json`) and data files (`data/repo_name.json`) containing code survival matrices over time.
## Philosophy
The project takes its name from the Ship of Theseus paradox: if you replace every line of code over time, is it still the same repository?
## Features
- **Chrono vs Identity Modes:** Switch between a chronological timeline and an identity view to see how code from different years overlaps and survives.
- **Fossil Finder:** Highlights the "Historical Fossil" (the oldest line ever written in the repo) and the "Living Fossil" (the oldest line still present today).
- **Tooltips & Scrubber:** An interactive scrubber that shows the exact breakdown of surviving lines per year at any given point in time.
## Author
Built by Asif Sayyed, a data scientist interested in data visualization and philosophy.
```
#EF:public/llms-full.txt

#SF:public/llms.txt
```txt
# Ship of Theseus - Code Visualizer
> An interactive codebase visualization tool built by Asif Sayyed that tracks how much of a project's original code survives over time.
## Quick Links
- [Author Portfolio](https://sayyedasif.com/)
- [Author Github](https://github.com/asifdotexe)
- [Project Philosophy](https://second-brain.asifdotexe.workers.dev/?stackedNotes=ship-of-theseus)
- [Project Blog](https://sayyedasif.com/blogs/ship-of-theseus-codebase-entropy/)
## Core Features
- **Visualizes Git History:** Maps line survival over time using a stacked area chart.
- **Milestones:** Highlights major version releases or events like the ChatGPT release.
- **Insights:** Calculates the percentage of foundation code remaining, birth year, oldest surviving code, peak survival year, and average code age.
## Full Context
For a complete dump of this project's capabilities and architecture, AI agents can read the full context file at:
[Full Project Details](https://theseus.sayyedasif.com/llms-full.txt)
```
#EF:public/llms.txt

#SF:public/manifest.json
```json
{
  "name": "Ship of Theseus Code Visualizer",
  "short_name": "Theseus",
  "description": "An interactive data visualization tool that tracks codebase evolution over time.",
  "start_url": "/",
  "display": "standalone",
  "background_color": "#ffffff",
  "theme_color": "#ffffff",
  "icons": [
    {
      "src": "assets/theseus_favicon.png",
      "sizes": "192x192",
      "type": "image/png"
    },
    {
      "src": "assets/theseus_favicon.png",
      "sizes": "512x512",
      "type": "image/png"
    }
  ]
}
```
#EF:public/manifest.json

#SF:public/robots.txt
```txt
User-agent: *
Allow: /
# Explicitly allow AI crawlers for GEO (Generative Engine Optimization)
User-agent: GPTBot
Allow: /
User-agent: Claude-Web
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: OAI-SearchBot
Allow: /
Sitemap: https://theseus.asifdotexe.workers.dev/sitemap.xml
```
#EF:public/robots.txt

#SF:public/style.css
```css
:root {
    --abyss: oklch(2.5% 0.005 260);
    --surface: oklch(7% 0.008 260);
    --surface-raised: oklch(10% 0.01 260);
    --seafoam: oklch(68% 0.14 195);
    --nebula: oklch(52% 0.22 285);
    --ember: oklch(72% 0.16 65);
    --ice: oklch(96% 0.003 255);
    --mist: oklch(65% 0.015 255);
    --frost: oklch(45% 0.015 255);
    --border: oklch(20% 0.01 260 / 0.4);
    --border-hover: oklch(35% 0.02 260 / 0.5);
    --error-bg: oklch(20% 0.08 25 / 0.3);
    --error-text: oklch(70% 0.12 25);
    --font-serif: 'Playfair Display', Georgia, serif;
    --font-mono: 'JetBrains Mono', 'SF Mono', 'Cascadia Code', monospace;
    --text-xs: 0.65rem;
    --text-sm: 0.85rem;
    --weight-semibold: 600;
    --space-xs: 0.5rem;
    --space-sm: 1rem;
    --space-md: 1.5rem;
    --space-lg: 2rem;
    --space-xl: 3rem;
    --space-xxl: 4rem;
    --radius-sm: 0.5rem;
    --radius-md: 1rem;
    --radius-lg: 1.5rem;
    --radius-xl: 2rem;
    --radius-full: 9999px;
    --ease-out-quart: cubic-bezier(0.25, 0.46, 0.45, 0.94);
    --ease-out-quint: cubic-bezier(0.22, 1, 0.36, 1);
    --duration-instant: 150ms;
    --duration-short: 200ms;
    --duration-medium: 400ms;
    --duration-long: 800ms;
}
.visually-hidden {
    position: absolute;
    width: 1px;
    height: 1px;
    padding: 0;
    margin: -1px;
    overflow: hidden;
    clip: rect(0, 0, 0, 0);
    -webkit-clip-path: inset(50%);
    clip-path: inset(50%);
    white-space: nowrap;
    border: 0;
}
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}
body {
    background-color: var(--abyss);
    color: var(--ice);
    font-family: var(--font-mono);
    font-size: 0.9rem;
    line-height: 1.6;
    margin: 0;
    overflow-x: hidden;
    min-height: 100vh;
}
.noise-overlay {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
    opacity: 0.05;
    z-index: 1000;
}
.container {
    max-width: 1400px;
    margin: 0 auto;
    padding: var(--space-xxl) var(--space-lg);
    display: flex;
    flex-direction: column;
    gap: var(--space-xl);
}
.hero {
    text-align: center;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: var(--space-md);
}
.author-badge {
    display: inline-block;
    padding: 0.4rem 0.9rem;
    background: oklch(100% 0 0 / 0.03);
    border: 1px solid var(--border);
    border-radius: var(--radius-full);
    font-family: var(--font-mono);
    font-size: 0.6rem;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.15em;
    color: var(--mist);
    cursor: default;
    transition: background var(--duration-short) var(--ease-out-quart),
        border-color var(--duration-short) var(--ease-out-quart),
        color var(--duration-short) var(--ease-out-quart),
        transform var(--duration-short) var(--ease-out-quart);
}
.author-badge:hover {
    background: oklch(100% 0 0 / 0.06);
    border-color: var(--border-hover);
    color: var(--ice);
    transform: translateY(-1px);
}
.title {
    font-family: var(--font-serif);
    font-size: clamp(2.5rem, 6vw, 4rem);
    font-weight: 700;
    letter-spacing: -0.02em;
    line-height: 1.1;
    margin: 0;
    color: var(--ice);
}
.subtitle {
    font-size: 1.1rem;
    color: var(--mist);
    max-width: 600px;
}
.selector-pill {
    display: flex;
    gap: var(--space-xs);
    padding: var(--space-xs);
    background: oklch(100% 0 0 / 0.05);
    border: 1px solid var(--border);
    border-radius: var(--radius-full);
}
.controls-bar {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: var(--space-md);
    width: 100%;
}
.settings-row {
    display: flex;
    gap: var(--space-lg);
    flex-wrap: wrap;
    justify-content: center;
    align-items: center;
}
.settings-group {
    display: flex;
    align-items: center;
    gap: 0.75rem;
}
.control-label {
    font-size: 0.7rem;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: var(--mist);
    opacity: 0.8;
}
.selector-pill.small {
    padding: 0.25rem;
    gap: 0.25rem;
    border-radius: var(--radius-md);
}
.repo-btn,
.mode-btn,
.scale-btn {
    padding: 0.75rem 1.5rem;
    border-radius: var(--radius-full);
    border: none;
    background: transparent;
    color: var(--mist);
    font-family: var(--font-mono);
    font-size: 0.9rem;
    cursor: pointer;
    transition: color var(--duration-instant) var(--ease-out-quart),
        background-color var(--duration-instant) var(--ease-out-quart),
        transform var(--duration-instant) var(--ease-out-quart);
}
.mode-btn,
.scale-btn {
    padding: 0.4rem 1rem;
    font-size: 0.75rem;
    border-radius: var(--radius-sm);
    text-transform: uppercase;
    letter-spacing: 0.05em;
}
.repo-btn:hover,
.mode-btn:hover,
.scale-btn:hover {
    color: var(--ice);
    transform: translateY(-1px);
}
.repo-btn:active,
.mode-btn:active,
.scale-btn:active {
    transform: scale(0.97);
}
.repo-btn:focus-visible,
.mode-btn:focus-visible,
.scale-btn:focus-visible {
    outline: 2px solid var(--seafoam);
    outline-offset: 2px;
}
.repo-btn.active,
.mode-btn.active,
.scale-btn.active {
    background: var(--seafoam);
    color: var(--abyss);
    font-weight: 600;
}
.repo-description {
    font-style: italic;
    font-size: 0.9rem;
    color: var(--mist);
    margin-top: var(--space-xs);
}
.surface-panel {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius-xl);
    overflow: hidden;
    position: relative;
    transition: border-color var(--duration-short) var(--ease-out-quart);
}
.surface-panel:hover {
    border-color: var(--border-hover);
}
.visualization-canvas {
    min-height: 700px;
    display: flex;
    flex-direction: column;
    padding-bottom: var(--space-xl);
    position: relative;
}
@keyframes shimmer {
    0% { background-position: -1000px 0; }
    100% { background-position: 1000px 0; }
}
.skeleton-loading-overlay {
    position: absolute;
    inset: 0;
    z-index: 10;
    display: flex;
    flex-direction: column;
    gap: 1.25rem;
    padding: 1.5rem 1rem 1rem;
    background: transparent;
    pointer-events: auto;
}
.skeleton-loading-overlay > * {
    pointer-events: none;
}
.skeleton-pill,
.skeleton-tick,
.skeleton-wave {
    background: linear-gradient(
        90deg,
        oklch(100% 0 0 / 0.04) 0%,
        oklch(100% 0 0 / 0.10) 40%,
        oklch(68% 0.14 195 / 0.08) 55%,
        oklch(100% 0 0 / 0.04) 100%
    );
    background-size: 1000px 100%;
    animation: shimmer 1.8s infinite linear;
    border-radius: var(--radius-full);
}
.skeleton-legend {
    display: flex;
    justify-content: center;
    gap: var(--space-lg);
    padding-bottom: var(--space-sm);
    border-bottom: 1px solid oklch(100% 0 0 / 0.04);
}
.skeleton-pill {
    height: 14px;
    border-radius: var(--radius-full);
}
.skeleton-pill:nth-child(1) { width: 60px; animation-delay: 0s; }
.skeleton-pill:nth-child(2) { width: 80px; animation-delay: 0.15s; }
.skeleton-pill:nth-child(3) { width: 70px; animation-delay: 0.3s; }
.skeleton-pill:nth-child(4) { width: 65px; animation-delay: 0.45s; }
.skeleton-chart {
    flex: 1;
    display: flex;
    flex-direction: column;
    gap: var(--space-xs);
}
.skeleton-chart-inner {
    flex: 1;
    display: flex;
    gap: 0.75rem;
    min-height: 400px;
}
.skeleton-y-axis {
    width: 40px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    align-items: flex-end;
    padding: 0.25rem 0;
}
.skeleton-tick {
    height: 10px;
    border-radius: 4px;
}
.skeleton-y-axis .skeleton-tick { width: 32px; }
.skeleton-y-axis .skeleton-tick:nth-child(1) { animation-delay: 0s; }
.skeleton-y-axis .skeleton-tick:nth-child(2) { animation-delay: 0.1s; }
.skeleton-y-axis .skeleton-tick:nth-child(3) { animation-delay: 0.2s; }
.skeleton-y-axis .skeleton-tick:nth-child(4) { animation-delay: 0.3s; }
.skeleton-y-axis .skeleton-tick:nth-child(5) { animation-delay: 0.4s; }
.skeleton-area {
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: flex-end;
    gap: 0;
    border-radius: 0.75rem;
    overflow: hidden;
    position: relative;
}
.skeleton-wave {
    border-radius: 0;
    animation-timing-function: var(--ease-out-quart);
}
.skeleton-wave.wave-1 { flex: 2; animation-delay: 0.05s; opacity: 0.8; }
.skeleton-wave.wave-2 { flex: 3; animation-delay: 0.2s; opacity: 0.6; }
.skeleton-wave.wave-3 { flex: 4; animation-delay: 0.35s; opacity: 0.4; }
.skeleton-x-axis {
    display: flex;
    justify-content: space-between;
    padding: 0 44px 0 48px;
}
.skeleton-x-axis .skeleton-tick.short {
    width: 30px;
    height: 10px;
}
.skeleton-x-axis .skeleton-tick:nth-child(1) { animation-delay: 0s; }
.skeleton-x-axis .skeleton-tick:nth-child(2) { animation-delay: 0.1s; }
.skeleton-x-axis .skeleton-tick:nth-child(3) { animation-delay: 0.2s; }
.skeleton-x-axis .skeleton-tick:nth-child(4) { animation-delay: 0.3s; }
.skeleton-x-axis .skeleton-tick:nth-child(5) { animation-delay: 0.4s; }
.skeleton-x-axis .skeleton-tick:nth-child(6) { animation-delay: 0.5s; }
@keyframes pulse {
    0% { opacity: 0.3; }
    50% { opacity: 0.8; }
    100% { opacity: 0.3; }
}
@keyframes error-slide {
    from {
        opacity: 0;
        transform: translateY(-8px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}
.error-banner {
    background: var(--error-bg);
    color: var(--error-text);
    border: 1px solid oklch(20% 0.08 25 / 0.4);
    padding: var(--space-sm);
    border-radius: var(--radius-sm);
    margin-bottom: var(--space-sm);
    text-align: center;
    animation: error-slide var(--duration-short) var(--ease-out-quart) both;
}
.hidden {
    display: none;
}
.chart-wrapper {
    flex: 1;
    width: 100%;
    position: relative;
    display: flex;
    flex-direction: column;
}
svg#main-chart {
    width: 100%;
    flex: 1;
    min-height: 550px;
}
svg#main-chart rect[tabindex="0"]:focus {
    outline: 2px solid var(--seafoam);
    outline-offset: -2px;
}
.custom-tooltip {
    position: absolute;
    pointer-events: none;
    background: var(--abyss);
    border: 1px solid var(--border);
    padding: 1.25rem;
    border-radius: var(--radius-md);
    z-index: 100;
    min-width: 340px;
    max-width: min(340px, 90vw);
    overflow-wrap: break-word;
    box-shadow: 0 30px 60px oklch(0% 0 0 / 0.8);
    opacity: 0;
    visibility: hidden;
    transform: scale(0.96);
    transform-origin: top left;
    transition: opacity var(--duration-short) var(--ease-out-quart),
        transform var(--duration-short) var(--ease-out-quart),
        visibility 0s var(--duration-short);
}
.custom-tooltip.hidden {
    display: block;
}
.custom-tooltip:not(.hidden) {
    opacity: 1;
    visibility: visible;
    transform: scale(1);
    transition-delay: 0s;
}
.milestone-banner {
    border: 1px solid oklch(52% 0.22 285 / 0.3);
    border-radius: 0.75rem;
    padding: var(--space-xs) var(--space-sm);
    margin-bottom: 1rem;
}
.milestone-title {
    font-weight: 600;
    font-size: 0.85rem;
    color: var(--ice);
    margin-bottom: 0.2rem;
}
.milestone-desc {
    font-size: 0.7rem;
    color: var(--mist);
    line-height: 1.4;
}
.milestone-marker text {
    transition: all var(--duration-short) var(--ease-out-quart);
}
.milestone-marker:hover text {
    filter: drop-shadow(0 0 8px oklch(68% 0.14 195 / 0.8));
}
.tooltip-header {
    font-size: 0.65rem;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: var(--frost);
    margin-bottom: 0.6rem;
}
.tooltip-total {
    font-size: 1.1rem;
    font-weight: 600;
    color: var(--ice);
    margin-bottom: 0.75rem;
}
.tooltip-breakdown {
    border-top: 1px solid var(--border);
    padding-top: 0.6rem;
}
.tooltip-row {
    display: flex;
    align-items: center;
    gap: 0.4rem;
    font-size: 0.8rem;
    padding: 0.2rem 0;
}
.color-dot {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    flex-shrink: 0;
}
.tooltip-row-label {
    color: var(--mist);
    margin-right: auto;
}
.tooltip-row-value {
    color: var(--ice);
    font-variant-numeric: tabular-nums;
}
.tooltip-row-pct {
    font-size: 0.7rem;
    color: var(--frost);
    min-width: 4.2ch;
    text-align: right;
    font-variant-numeric: tabular-nums;
}
.chart-legend {
    position: relative;
    display: flex;
    justify-content: center;
    padding: var(--space-xs) 0;
    margin-bottom: var(--space-md);
    border-bottom: 1px solid oklch(100% 0 0 / 0.05);
}
.legend-trigger {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    padding: 0.35rem 0.85rem;
    font-family: var(--font-mono);
    font-size: var(--text-xs);
    color: var(--mist);
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius-full);
    cursor: pointer;
    transition: color var(--duration-instant) var(--ease-out-quart),
        border-color var(--duration-instant) var(--ease-out-quart);
    -webkit-user-select: none;
    user-select: none;
}
.legend-trigger:hover,
.legend-trigger:focus-visible {
    color: var(--ice);
    border-color: var(--seafoam);
    outline: none;
}
.legend-trigger-icon {
    display: inline-block;
    width: 0.45rem;
    height: 0.45rem;
    border-right: 1.5px solid currentColor;
    border-bottom: 1.5px solid currentColor;
    transform: rotate(-45deg);
    margin-top: -0.1rem;
    transition: transform var(--duration-short) var(--ease-out-quart);
}
.legend-trigger[aria-expanded="true"] .legend-trigger-icon {
    transform: rotate(45deg);
}
.legend-panel {
    position: absolute;
    top: calc(100% + 0.5rem);
    left: 50%;
    transform: translateX(-50%);
    display: flex;
    flex-wrap: wrap;
    gap: 0.4rem 1rem;
    padding: 1rem 1.25rem;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius-md);
    z-index: 50;
    min-width: 200px;
    max-width: min(420px, 90vw);
    opacity: 0;
    visibility: hidden;
    transition: opacity var(--duration-short) var(--ease-out-quart),
        visibility 0s var(--duration-short);
    box-shadow: 0 20px 50px oklch(0% 0 0 / 0.7);
}
.chart-legend:hover .legend-panel,
.chart-legend:focus-within .legend-panel {
    opacity: 1;
    visibility: visible;
    transition-delay: 0s;
}
.legend-item {
    display: inline-flex;
    align-items: center;
    gap: 0.3rem;
    font-size: 0.65rem;
    font-family: var(--font-mono);
    color: var(--mist);
    cursor: pointer;
    padding: 0.15rem 0;
    white-space: nowrap;
    transition: color var(--duration-instant) var(--ease-out-quart);
}
.legend-item:hover {
    color: var(--ice);
}
.legend-item .color-dot {
    width: 5px;
    height: 5px;
    border-radius: 50%;
    flex-shrink: 0;
}
@media (prefers-reduced-motion: reduce) {
    .legend-panel {
        transition: none;
    }
}
.legend-item:hover {
    color: var(--ice);
}
.insights-grid {
    display: grid;
    grid-template-columns: 1fr;
    gap: var(--space-lg);
    position: relative;
}
@media (min-width: 640px) {
    .insights-grid {
        grid-template-columns: repeat(2, 1fr);
    }
}
@media (min-width: 1024px) {
    .insights-grid {
        grid-template-columns: repeat(3, 1fr);
        z-index: 1;
    }
    #card-ancestry {
        grid-column: span 2;
    }
}
#card-ancestry .card-content-split {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: var(--space-md);
    align-items: end;
}
.insight-card {
    padding: 2.5rem;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius-xl);
    transition: transform var(--duration-medium) var(--ease-out-quint),
        border-color var(--duration-short) var(--ease-out-quart);
}
.insight-card:hover {
    transform: translateY(-8px);
    border-color: var(--border-hover);
}
.card-title {
    font-size: 0.7rem;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    font-weight: 500;
    color: var(--mist);
    margin-bottom: var(--space-md);
    display: flex;
    align-items: center;
    gap: var(--space-xs);
}
.help-icon {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 1.1rem;
    height: 1.1rem;
    font-size: 0.7rem;
    font-weight: 700;
    color: var(--mist);
    background: oklch(100% 0 0 / 0.08);
    border: 1px solid oklch(100% 0 0 / 0.15);
    border-radius: 50%;
    cursor: help;
    position: relative;
    flex-shrink: 0;
    transition: all var(--duration-short) var(--ease-out-quart);
    z-index: 10;
}
.help-icon:hover,
.help-icon:focus-visible {
    background: var(--seafoam);
    color: var(--abyss);
    border-color: var(--seafoam);
    outline: none;
}
.help-icon::after {
    content: attr(data-tooltip);
    position: fixed;
    left: 50%;
    top: 50%;
    transform: translateX(-50%);
    margin-top: -100px;
    background: oklch(0% 0 0 / 0.95);
    border: 1px solid var(--border);
    color: var(--ice);
    padding: var(--space-xs) 0.75rem;
    border-radius: var(--radius-sm);
    font-size: 0.7rem;
    font-weight: 400;
    text-transform: none;
    letter-spacing: normal;
    line-height: 1.4;
    opacity: 0;
    pointer-events: none;
    transition: opacity var(--duration-short) var(--ease-out-quart);
    z-index: 10000;
    width: max-content;
    max-width: 300px;
    min-width: 180px;
    box-shadow: 0 10px 30px oklch(0% 0 0 / 0.5);
    text-align: center;
}
.help-icon:hover::after,
.help-icon:focus-visible::after {
    opacity: 1;
}
.metric-value {
    font-family: var(--font-serif);
    font-size: 3.5rem;
    font-weight: 700;
    line-height: 1;
    margin-bottom: var(--space-xs);
    color: var(--seafoam);
}
.metric-value.small {
    font-size: 2.2rem;
}
.metric-label {
    font-size: 0.9rem;
    color: var(--mist);
    line-height: 1.4;
}
.footer {
    text-align: center;
    padding-top: var(--space-lg);
    border-top: 1px solid var(--border);
}
.footer-text {
    font-size: 0.8rem;
    color: var(--mist);
}
.personal-narrative {
    width: 100%;
    margin: var(--space-xl) 0;
    padding: var(--space-lg);
    border-radius: var(--radius-lg);
    border: 1px solid var(--border);
    text-align: center;
}
.narrative-title {
    font-family: var(--font-serif);
    font-size: clamp(1.25rem, 2.5vw, 1.8rem);
    font-weight: 500;
    color: var(--ice);
    cursor: pointer;
    user-select: none;
}
.narrative-title::-webkit-details-marker {
    color: var(--mist);
}
.narrative-title::marker {
    color: var(--mist);
    font-size: 0.8em;
}
.narrative-title:hover {
    opacity: 0.85;
}
.narrative-content {
    font-family: var(--font-serif);
    font-size: 1rem;
    font-weight: 400;
    line-height: 1.6;
    color: var(--mist);
    display: flex;
    flex-direction: column;
    gap: var(--space-md);
    max-width: 75ch;
    margin: 1.5rem auto 0;
}
.narrative-content p {
    margin: 0;
}
.philosophy-link {
    color: var(--seafoam);
    text-decoration: none;
    border-bottom: 1px solid oklch(68% 0.14 195 / 0.3);
    transition: all var(--duration-short) var(--ease-out-quart);
}
.philosophy-link:hover {
    border-bottom-color: var(--seafoam);
    background: oklch(68% 0.14 195 / 0.05);
}
.signature {
    margin-top: 3.5rem;
    font-family: var(--font-serif);
    font-style: italic;
    font-size: 1.4rem;
    color: var(--ice);
    opacity: 0.9;
    line-height: 1.4;
}
.signature-subtitle {
    font-style: normal;
    font-size: 0.85rem;
    color: var(--mist);
    display: block;
    margin-top: var(--space-xs);
    letter-spacing: 0.05em;
}
::-webkit-scrollbar {
    width: 8px;
}
::-webkit-scrollbar-track {
    background: var(--abyss);
}
::-webkit-scrollbar-thumb {
    background: oklch(100% 0 0 / 0.1);
    border-radius: 4px;
}
::-webkit-scrollbar-thumb:hover {
    background: oklch(100% 0 0 / 0.2);
}
.fossil-finder {
    padding: var(--space-xl);
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius-xl);
}
.section-title {
    font-family: var(--font-serif);
    font-size: clamp(1.5rem, 3vw, 2rem);
    font-weight: 600;
    margin-bottom: var(--space-xs);
    color: var(--ice);
    text-align: center;
}
.fossil-hint {
    text-align: center;
    font-size: 0.8rem;
    color: var(--mist);
    margin-bottom: 2.5rem;
    font-style: italic;
}
.fossil-grid {
    display: grid;
    grid-template-columns: 1fr;
    gap: 2.5rem;
}
@media (min-width: 768px) {
    .fossil-grid {
        grid-template-columns: repeat(2, 1fr);
    }
}
@keyframes fossil-enter {
    from {
        opacity: 0;
        transform: translateY(12px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}
.fossil-card {
    background: oklch(100% 0 0 / 0.02);
    border: 1px solid oklch(100% 0 0 / 0.1);
    border-radius: var(--radius-lg);
    padding: var(--space-md) var(--space-lg);
    position: relative;
    overflow: hidden;
    text-align: left;
    cursor: pointer;
    animation: fossil-enter var(--duration-medium) var(--ease-out-quint) both;
    transition: transform var(--duration-medium) var(--ease-out-quint),
        border-color var(--duration-short) var(--ease-out-quart),
        box-shadow var(--duration-medium) var(--ease-out-quint);
}
.fossil-card:nth-child(2) {
    animation-delay: 100ms;
}
.fossil-card::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: radial-gradient(ellipse at top left, oklch(68% 0.14 195 / 0.08), transparent 50%),
        radial-gradient(ellipse at bottom right, oklch(72% 0.16 65 / 0.08), transparent 50%);
    pointer-events: none;
    opacity: 0.6;
}
.fossil-card:hover {
    border-color: oklch(68% 0.14 195 / 0.3);
    box-shadow: 0 0 40px oklch(68% 0.14 195 / 0.1);
    transform: translateY(-4px);
}
.fossil-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: var(--space-sm);
}
.fossil-label {
    font-size: 0.8rem;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: var(--seafoam);
    display: flex;
    align-items: center;
    gap: var(--space-xs);
}
.fossil-label::after {
    content: '\2197';
    font-size: 0.7rem;
    opacity: 0;
    transition: opacity var(--duration-medium) var(--ease-out-quart);
}
.fossil-card:hover .fossil-label::after {
    opacity: 0.6;
}
.fossil-year {
    font-family: var(--font-mono);
    font-size: 1.5rem;
    font-weight: 700;
    color: var(--ice);
    opacity: 0.8;
}
.fossil-meta {
    font-size: 0.8rem;
    color: var(--mist);
    margin-bottom: 1.25rem;
    display: flex;
    gap: 0.75rem;
    align-items: center;
    flex-wrap: wrap;
}
.fossil-link {
    color: var(--seafoam);
    text-decoration: underline;
    text-underline-offset: 3px;
    text-decoration-color: oklch(68% 0.14 195 / 0.4);
    cursor: pointer;
    transition: all var(--duration-short) var(--ease-out-quart);
    padding: 0.25rem 0.5rem;
    border-radius: 0.25rem;
    background: oklch(68% 0.14 195 / 0.05);
    display: inline-block;
}
.fossil-link:hover {
    background: oklch(68% 0.14 195 / 0.15);
    text-decoration-color: oklch(68% 0.14 195 / 0.8);
}
.fossil-commit {
    font-family: var(--font-mono);
    font-size: 0.7rem;
    color: var(--ember);
    background: oklch(72% 0.16 65 / 0.1);
    padding: 0.15rem 0.4rem;
    border-radius: 0.25rem;
}
.fossil-code {
    background: oklch(0% 0 0 / 0.4);
    border: 1px solid oklch(100% 0 0 / 0.08);
    border-radius: 0.75rem;
    padding: 0.6rem var(--space-sm);
    font-family: var(--font-mono);
    font-size: 0.85rem;
    color: var(--ice);
    opacity: 0.8;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    display: flex;
    align-items: center;
    gap: var(--space-xs);
    text-align: left;
}
.fossil-code::before {
    content: '>';
    color: var(--seafoam);
    opacity: 0.5;
    flex-shrink: 0;
    display: inline;
}
.fossil-description {
    font-size: 0.75rem;
    font-style: italic;
    color: var(--mist);
    margin-top: 1.25rem;
    line-height: 1.5;
}
.repo-request {
    text-align: center;
    padding: var(--space-lg);
}
.repo-request-title {
    font-family: var(--font-serif);
    font-size: 1.75rem;
    font-weight: var(--weight-semibold);
    color: var(--ice);
    margin-bottom: 0.75rem;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 0.75rem;
}
.repo-request-icon {
    display: inline-block;
    font-size: var(--text-sm);
    color: var(--mist);
    opacity: 0.6;
    transition: color 0.4s var(--ease-out-quart),
        transform 0.6s var(--ease-out-quint);
}
.repo-request-title:hover .repo-request-icon {
    transform: rotate(-3deg);
}
.repo-request-desc {
    font-family: var(--font-mono);
    font-size: 0.9rem;
    font-weight: 400;
    color: var(--mist);
    margin-bottom: var(--space-md);
}
.repo-request-form {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: var(--space-sm);
    flex-wrap: wrap;
}
.repo-request-field {
    position: relative;
}
.repo-request-input {
    padding: 0.6rem 1rem;
    font-family: var(--font-mono);
    font-size: var(--text-sm);
    color: var(--ice);
    background: oklch(0% 0 0 / 0.4);
    border: 1px solid var(--border);
    border-radius: var(--radius-md);
    width: 240px;
    max-width: 100%;
    outline: none;
    transition: border-color var(--duration-instant) var(--ease-out-quart);
}
.repo-request-input::placeholder {
    color: var(--mist);
    opacity: 0.5;
}
.repo-request-input:focus {
    border-color: var(--seafoam);
}
.repo-request-input:focus-visible {
    border-color: var(--seafoam);
    box-shadow: 0 0 0 2px var(--seafoam);
}
.repo-request-hint {
    display: block;
    font-family: var(--font-mono);
    font-size: 0.7rem;
    color: var(--mist);
    opacity: 0.75;
    margin-top: 0.25rem;
    text-align: left;
}
.repo-request-submit {
    padding: 0.6rem 1.25rem;
    font-family: var(--font-mono);
    font-size: 0.85rem;
    font-weight: 600;
    color: var(--abyss);
    background: var(--seafoam);
    border: none;
    border-radius: var(--radius-md);
    cursor: pointer;
    transition: opacity var(--duration-instant) var(--ease-out-quart),
        transform var(--duration-instant) var(--ease-out-quart);
    white-space: nowrap;
}
.repo-request-submit:focus-visible {
    outline: 2px solid var(--seafoam);
    outline-offset: 2px;
}
.repo-request-submit:hover {
    opacity: 0.85;
}
.repo-request-submit:active {
    transform: scale(0.97);
}
.repo-request-note {
    font-family: var(--font-mono);
    font-size: 0.65rem;
    color: var(--mist);
    opacity: 0.6;
    margin-top: var(--space-sm);
}
.repo-request-feedback {
    flex-basis: 100%;
    font-family: var(--font-mono);
    font-size: var(--text-sm);
    min-height: 1.5em;
    opacity: 0;
    transition: opacity var(--duration-short) var(--ease-out-quart);
}
.repo-request-feedback.visible {
    opacity: 1;
}
.repo-request-feedback.error {
    color: var(--ember);
}
.repo-request-feedback.success {
    color: var(--seafoam);
}
.repo-request-input.invalid {
    border-color: var(--ember);
}
.repo-request-icon.seafoam {
    color: var(--seafoam);
    opacity: 1;
}
.repo-request-icon.pulse {
    animation: starPulse 0.7s var(--ease-out-quart);
}
@keyframes starPulse {
    0% { transform: scale(1); }
    40% { transform: scale(1.35); opacity: 0.75; }
    100% { transform: scale(1); opacity: 1; }
}
.repo-request-submit.loading {
    animation: buttonBreath 1.4s ease-in-out infinite;
}
@keyframes buttonBreath {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.65; }
}
.repo-request.glow {
    border-color: var(--seafoam);
    transition: border-color 0.5s var(--ease-out-quart);
}
@media (max-width: 639px) {
    .visualization-canvas {
        min-height: auto;
        aspect-ratio: 4 / 3;
    }
    svg#main-chart {
        min-height: auto;
    }
    .noise-overlay {
        opacity: 0;
    }
    .selector-pill {
        overflow-x: auto;
        -webkit-overflow-scrolling: touch;
        scrollbar-width: none;
    }
    .selector-pill::-webkit-scrollbar {
        display: none;
    }
    .settings-group .control-label {
        display: none;
    }
    .insight-card {
        padding: var(--space-md);
        border-radius: var(--radius-md);
    }
    .fossil-card {
        padding: var(--space-sm) var(--space-md);
    }
    .repo-request,
    .fossil-finder {
        padding: var(--space-md);
    }
    .repo-request-submit {
        width: 100%;
    }
}
@media (min-width: 640px) and (max-width: 1023px) {
    .visualization-canvas {
        min-height: auto;
        aspect-ratio: 16 / 9;
    }
    svg#main-chart {
        min-height: auto;
    }
}
@media (max-width: 480px) {
    .repo-request-input {
        width: 100%;
    }
    .repo-request-form {
        flex-direction: column;
        align-items: stretch;
    }
    .repo-request-submit {
        width: 100%;
    }
}
@media (max-height: 480px) and (orientation: landscape) {
    .visualization-canvas {
        min-height: auto;
        aspect-ratio: 16 / 9;
    }
    svg#main-chart {
        min-height: auto;
    }
}
@media (pointer: coarse) {
    .repo-btn,
    .mode-btn,
    .scale-btn {
        min-height: 44px;
    }
    .fossil-card,
    .repo-request-input,
    .repo-request-submit {
        min-height: 44px;
    }
    .help-icon {
        width: 44px;
        height: 44px;
    }
    .repo-btn:active,
    .mode-btn:active,
    .scale-btn:active {
        background: oklch(100% 0 0 / 0.08);
    }
    .fossil-card:active,
    .insight-card:active {
        transform: scale(0.98);
    }
}
.faq-section {
    display: flex;
    flex-direction: column;
    gap: var(--space-xl);
    margin-top: var(--space-xxl);
}
.faq-section .title {
    margin-bottom: var(--space-lg);
}
.faq-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: var(--space-xl) var(--space-xxl);
}
.faq-item {
    display: flex;
    flex-direction: column;
    gap: var(--space-xs);
}
.faq-item h3 {
    font-family: var(--font-serif);
    font-size: 1.1rem;
    font-weight: var(--weight-semibold);
    color: var(--ice);
    line-height: 1.3;
}
.faq-item p {
    color: var(--mist);
    margin: 0;
}
.aeo-extraction {
    max-width: 65ch;
    margin: 0;
    color: var(--mist);
    font-size: 0.95rem;
    line-height: 1.6;
    text-align: center;
    display: flex;
    flex-direction: column;
    gap: var(--space-xs);
}
.aeo-extraction strong {
    font-family: var(--font-serif);
    font-size: 1.1rem;
    color: var(--ice);
    font-weight: var(--weight-semibold);
}
@media (prefers-reduced-motion: reduce) {
    *,
    *::before,
    *::after {
        animation-duration: 0.01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: 0.01ms !important;
        scroll-behavior: auto !important;
    }
    .insight-card:hover,
    .fossil-card:hover {
        transform: none;
    }
    .author-badge:hover {
        transform: none;
    }
    .repo-btn:hover,
    .mode-btn:hover,
    .scale-btn:hover {
        transform: none;
    }
    .skeleton-pill,
    .skeleton-tick,
    .skeleton-wave {
        animation: none;
    }
}
```
#EF:public/style.css

#SF:public/theseus.config.json
```json
{
  "dataDir": "data",
  "globalMilestones": [
    {
      "date": "2022-12",
      "title": "ChatGPT Released",
      "description": "OpenAI releases ChatGPT to the public, marking a major milestone in AI coding tools."
    }
  ],
  "repositories": [
    {
      "name": "langchain",
      "description": "Framework for developing LLM-driven applications and agents.",
      "repo": "langchain-ai/langchain",
      "milestones": [
        {
          "date": "2023-12",
          "title": "LangChain v0.1",
          "description": "First stable architecture release with standardized core components."
        },
        {
          "date": "2025-10",
          "title": "LangChain v1.0 (The Pruning)",
          "description": "Legacy code moved to langchain-classic for a leaner, faster core."
        }
      ]
    },
    {
      "name": "react",
      "description": "Component-based JavaScript library for building user interfaces.",
      "repo": "facebook/react",
      "milestones": [
        {
          "date": "2013-05",
          "title": "React open sourced",
          "description": "Public release of React at JSConf 2013."
        },
        {
          "date": "2017-09",
          "title": "React rebuilt from scratch",
          "description": "React 16 rewrite for better performance."
        },
        {
          "date": "2019-02",
          "title": "Hooks changed everything",
          "description": "Introduced Hooks for state management without classes."
        },
        {
          "date": "2024-12",
          "title": "React 19 major update",
          "description": "Added Server Components and new form handling."
        }
      ]
    },
    {
      "name": "numpy",
      "description": "The fundamental package for scientific computing in Python.",
      "repo": "numpy/numpy",
      "milestones": [
        {
          "date": "2005-09",
          "title": "NumPy is born",
          "description": "Created by merging Numeric and Numarray."
        },
        {
          "date": "2013-04",
          "title": "Python 2 & 3 unified",
          "description": "Unified support for Python 2 and 3."
        },
        {
          "date": "2024-06",
          "title": "NumPy 2.0 released",
          "description": "NumPy 2.0: Major update with new dtype system."
        }
      ]
    },
    {
      "name": "zed",
      "description": "High-performance, GPU-accelerated code editor for teamwork.",
      "repo": "zed-industries/zed",
      "milestones": [
        {
          "date": "2023-12",
          "title": "GPUI2 Transition and Open Sourced",
          "description": "Major rewrite of the UI framework for 120 FPS performance and The Zed source code is made available to the public."
        }
      ]
    },
    {
      "name": "claude-code",
      "description": "Claude's agentic CLI tool for local coding tasks.",
      "repo": "anthropics/claude-code",
      "milestones": [
        {
          "date": "2025-05",
          "title": "Official v1.0 Launch",
          "description": "General availability alongside the Claude 4 model family."
        },
        {
          "date": "2025-09",
          "title": "v2.0 Major Overhaul",
          "description": "Foundational rewrite with terminal-first architecture."
        },
        {
          "date": "2026-03",
          "title": "Source Code Leak (v2.1.88)",
          "description": "Accidental exposure of source code via npm map files."
        }
      ]
    }
  ]
}
```
#EF:public/theseus.config.json

#SF:public/ui.js
```javascript
export function updateInsights(points, years) {
  if (!points || points.length === 0) return;
  const last = points[points.length - 1];
  const birthYear = years[0];
  const birthYearEl = document.getElementById("birth-year");
  if (birthYearEl) birthYearEl.textContent = birthYear || "----";
  let oldestSurviving = "--";
  for (const year of years) {
    if (last[year] > 0) {
      oldestSurviving = year;
      break;
    }
  }
  const oldestLineEl = document.getElementById("oldest-line");
  if (oldestLineEl) oldestLineEl.textContent = oldestSurviving;
  const foundationLines = last[birthYear] || 0;
  const totalLines = last.total || 0;
  const percentReplacedEl = document.getElementById("percent-replaced");
  if (percentReplacedEl) {
    if (birthYear && totalLines > 0) {
      const foundationPercent = (foundationLines / totalLines) * 100;
      percentReplacedEl.textContent = `${foundationPercent.toFixed(1)}%`;
    } else if (totalLines > 0) {
      percentReplacedEl.textContent = "0.0%";
    } else {
      percentReplacedEl.textContent = "--";
    }
  }
  const lastDate = new Date(last.date);
  const currentYear = lastDate.getFullYear();
  const meanCodeAgeEl = document.getElementById("mean-code-age");
  if (meanCodeAgeEl) {
    if (totalLines > 0) {
      let totalAge = 0;
      years.forEach((y) => {
        const lines = last[y] || 0;
        const age = currentYear - parseInt(y, 10);
        totalAge += lines * age;
      });
      const meanAge = totalAge / totalLines;
      meanCodeAgeEl.textContent = `${meanAge.toFixed(1)} yrs`;
    } else {
      meanCodeAgeEl.textContent = "0.0 yrs";
    }
  }
  let peakYear = "--";
  let peakVal = 0;
  years.forEach((y) => {
    if (parseInt(y, 10) < currentYear) {
      const val = last[y] || 0;
      if (val > peakVal) {
        peakVal = val;
        peakYear = y;
      }
    }
  });
  const peakYearEl = document.getElementById("peak-year");
  if (peakYearEl) peakYearEl.textContent = peakYear;
  let maxDrop = 0;
  let dropDate = "--";
  if (birthYear && points.length > 1) {
    for (let i = 1; i < points.length; i++) {
      const prev = points[i - 1][birthYear] || 0;
      const curr = points[i][birthYear] || 0;
      const drop = prev - curr;
      if (drop > maxDrop) {
        maxDrop = drop;
        const d = new Date(points[i].date);
        dropDate = d.toLocaleDateString("en-US", {
          month: "short",
          year: "numeric",
        });
      }
    }
  }
  const transformationDateEl = document.getElementById("transformation-date");
  if (transformationDateEl) transformationDateEl.textContent = dropDate;
}
export class TooltipManager {
  constructor(tooltipEl, canvasEl) {
    this.tooltip = tooltipEl;
    this.canvas = canvasEl;
  }
  show(point, x, y, years, milestones = [], margin = { left: 60, top: 10 }) {
    if (!this.tooltip || !point) return;
    this.tooltip.classList.remove("hidden");
    this.tooltip.setAttribute("role", "tooltip");
    const dateStr =
      point.date instanceof Date
        ? point.date.toISOString().split("T")[0]
        : point.date;
    const foundationYear = years[0];
    const foundationVal = point[foundationYear] || 0;
    const existingYears = Object.keys(point)
      .filter((k) => k !== "date" && k !== "total" && point[k] > 0)
      .sort();
    const oldestSurvivingYear = existingYears[0];
    const oldestSurvivingVal = point[oldestSurvivingYear] || 0;
    const isFoundationAlive = foundationVal > 0;
    const refactoredVal = point.total - foundationVal;
    let milestoneHTML = "";
    if (milestones && milestones.length > 0) {
      const pointDate = new Date(point.date);
      for (const m of milestones) {
        const milestoneDate = new Date(m.date + "-01");
        const monthsDiff = Math.abs(
          (pointDate - milestoneDate) / (1000 * 60 * 60 * 24 * 30)
        );
        if (monthsDiff <= 3) {
          milestoneHTML = `
            <div class="milestone-banner">
              <div class="milestone-title">${m.title}</div>
              <div class="milestone-desc">${m.description}</div>
            </div>
          `;
          break;
        }
      }
    }
    const pct = (val) =>
      point.total > 0 ? ((val / point.total) * 100).toFixed(1) + "%" : "0.0%";
    this.tooltip.innerHTML = `
      ${milestoneHTML}
      <div class="tooltip-header">${dateStr}</div>
      <div class="tooltip-total">${point.total.toLocaleString()} lines</div>
      <div class="tooltip-breakdown">
        <div class="tooltip-row">
          <span class="color-dot" style="background:oklch(68% 0.14 195)"></span>
          <span class="tooltip-row-label">Foundation (${foundationYear})</span>
          <span class="tooltip-row-value">${foundationVal.toLocaleString()}</span>
          <span class="tooltip-row-pct">${pct(foundationVal)}</span>
        </div>
        <div class="tooltip-row">
          <span class="color-dot" style="background:oklch(72% 0.16 65)"></span>
          <span class="tooltip-row-label">Refactored</span>
          <span class="tooltip-row-value">${refactoredVal.toLocaleString()}</span>
          <span class="tooltip-row-pct">${pct(refactoredVal)}</span>
        </div>
        ${
          !isFoundationAlive &&
          oldestSurvivingYear &&
          oldestSurvivingYear !== foundationYear
            ? `
        <div class="tooltip-row">
          <span class="color-dot" style="background:oklch(52% 0.22 285)"></span>
          <span class="tooltip-row-label">Oldest (${oldestSurvivingYear})</span>
          <span class="tooltip-row-value">${oldestSurvivingVal.toLocaleString()}</span>
          <span class="tooltip-row-pct">${pct(oldestSurvivingVal)}</span>
        </div>
        `
            : ""
        }
      </div>
    `;
    const tooltipWidth = this.tooltip.offsetWidth || 340;
    const tooltipHeight = this.tooltip.offsetHeight || 220;
    const svgRect = this.canvas.getBoundingClientRect();
    const targetY = y !== null ? y : this.tooltip.offsetHeight + 20;
    let left = x + 15;
    let top = targetY + 15;
    if (svgRect.left + left + tooltipWidth > window.innerWidth - 20) {
      left = x - tooltipWidth - 15;
    }
    if (svgRect.top + top + tooltipHeight > window.innerHeight - 20) {
      top = targetY - tooltipHeight - 15;
    }
    this.tooltip.style.left = `${left}px`;
    this.tooltip.style.top = `${top}px`;
  }
  hide() {
    if (this.tooltip) {
      this.tooltip.classList.add("hidden");
    }
  }
}
export function setupKeyboardShortcuts({ onSelectRepoIndex, onToggleMode, onToggleScale }) {
  document.addEventListener("keydown", (e) => {
    if (["INPUT", "TEXTAREA", "SELECT"].includes(e.target.tagName)) return;
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    const key = e.key;
    if (key >= "1" && key <= "9") {
      const idx = parseInt(key, 10) - 1;
      if (onSelectRepoIndex) {
        onSelectRepoIndex(idx);
      } else {
        const btns = document.querySelectorAll(".repo-btn");
        if (idx < btns.length) btns[idx].click();
      }
      return;
    }
    if (key === "m" || key === "M") {
      if (onToggleMode) {
        onToggleMode();
      } else {
        const active = document.querySelector(".mode-btn.active");
        if (active) {
          const next =
            active.nextElementSibling || active.previousElementSibling;
          if (next) next.click();
        }
      }
      return;
    }
    if (key === "s" || key === "S") {
      if (onToggleScale) {
        onToggleScale();
      } else {
        const active = document.querySelector(".scale-btn.active");
        if (active) {
          const next =
            active.nextElementSibling || active.previousElementSibling;
          if (next) next.click();
        }
      }
    }
  });
}
export function renderFossils(fossils = {}, repoPath = null) {
  const genesis = fossils.genesis || {};
  const survivor = fossils.survivor || {};
  const buildLink = (fossil) => {
    const display = fossil.file ? `${fossil.file}:${fossil.line}` : "--";
    if (!fossil.file || !repoPath) return document.createTextNode(display);
    const linkCommit = fossil.view_commit || fossil.commit;
    if (!linkCommit) return document.createTextNode(display);
    const safeFile = fossil.file.split("/").map(encodeURIComponent).join("/");
    const safeCommit = encodeURIComponent(linkCommit);
    const safeLine = parseInt(fossil.line, 10) || 0;
    const url = `https://github.com/${repoPath}/blob/${safeCommit}/${safeFile}#L${safeLine}`;
    const a = document.createElement("a");
    a.href = url;
    a.target = "_blank";
    a.rel = "noopener noreferrer";
    a.textContent = display;
    a.className = "fossil-link";
    return a;
  };
  const genesisYear = document.getElementById("genesis-year");
  if (genesisYear) genesisYear.textContent = genesis.year || "----";
  const genesisFile = document.getElementById("genesis-file");
  if (genesisFile) genesisFile.replaceChildren(buildLink(genesis));
  const genesisContent = document.getElementById("genesis-content");
  if (genesisContent) {
    genesisContent.textContent = genesis.content
      ? genesis.content.trim()
      : "No fossil data";
  }
  const genesisCommit = document.getElementById("genesis-commit");
  if (genesisCommit) genesisCommit.textContent = genesis.commit || "";
  const survivorYear = document.getElementById("survivor-year");
  if (survivorYear) survivorYear.textContent = survivor.year || "----";
  const survivorFile = document.getElementById("survivor-file");
  if (survivorFile) survivorFile.replaceChildren(buildLink(survivor));
  const survivorContent = document.getElementById("survivor-content");
  if (survivorContent) {
    survivorContent.textContent = survivor.content
      ? survivor.content.trim()
      : "No fossil data";
  }
  const survivorCommit = document.getElementById("survivor-commit");
  if (survivorCommit) {
    survivorCommit.textContent = survivor.view_commit || survivor.commit || "";
  }
  ["fossil-genesis", "fossil-survivor"].forEach((id) => {
    const card = document.getElementById(id);
    if (!card || card.dataset.fossilInited) return;
    card.dataset.fossilInited = "true";
    card.setAttribute("tabindex", "0");
    card.setAttribute("role", "link");
    const openLink = () => {
      const link = card.querySelector(".fossil-link");
      if (link && link.href) window.open(link.href, "_blank");
    };
    card.addEventListener("click", (e) => {
      if (e.target.closest(".fossil-link")) return;
      openLink();
    });
    card.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        openLink();
      }
    });
  });
}
export function setupRepoRequest() {
  const form = document.getElementById("repo-request-form");
  const input = document.getElementById("repo-url");
  const feedback = document.getElementById("repo-request-feedback");
  if (!form || !input || !feedback) return;
  const section = form.closest(".repo-request");
  const star = section?.querySelector(".repo-request-icon");
  function setFeedback(html, type) {
    feedback.innerHTML = html;
    feedback.className = "repo-request-feedback" + (type ? " " + type : "");
    feedback.classList.toggle("visible", !!html);
  }
  function validateUrl(raw) {
    const cleaned = raw
      .replace(/^https?:\/\
      .replace(/^www\./, "")
      .replace(/\/$/, "")
      .replace(/^github\.com\
    return /^[\w.-]+\/[\w.-]+$/.test(cleaned) ? cleaned : null;
  }
  if (star) {
    input.addEventListener("focus", () => star.classList.add("seafoam"));
    input.addEventListener("blur", () => star.classList.remove("seafoam"));
  }
  input.addEventListener("input", () => {
    input.classList.remove("invalid");
    if (feedback.textContent) setFeedback("", "");
  });
  form.addEventListener("submit", (e) => {
    e.preventDefault();
    const raw = input.value.trim();
    if (!raw) {
      input.classList.add("invalid");
      setFeedback("Enter a repository URL or owner/repo name.", "error");
      return;
    }
    const slug = validateUrl(raw);
    if (!slug) {
      input.classList.add("invalid");
      setFeedback("Enter a valid GitHub URL (e.g. owner/repo)", "error");
      return;
    }
    const title = encodeURIComponent(`Repository Request: ${slug}`);
    const body = encodeURIComponent(
      `### Repository Request\n\n` +
      `**Repository:** https://github.com/${slug}\n\n` +
      `**Why should this repository be added to Ship of Theseus?**\n` +
      `(Add any context or reasons here)\n\n` +
      `---\n*Submitted via Ship of Theseus web app*`
    );
    const issueUrl = `https://github.com/Asifdotexe/Theseus/issues/new?title=${title}&body=${body}`;
    const newWindow = window.open(issueUrl, "_blank", "noopener,noreferrer");
    if (!newWindow || newWindow.closed || typeof newWindow.closed === "undefined") {
      setFeedback(
        `Popup blocked. <a href="${issueUrl}" target="_blank" rel="noopener noreferrer" style="color:var(--seafoam);text-decoration:underline;">Click here to open the GitHub issue</a>.`,
        "success"
      );
    } else {
      setFeedback(
        `Opening GitHub issue template. <a href="${issueUrl}" target="_blank" rel="noopener noreferrer" style="color:var(--seafoam);text-decoration:underline;">Click here if not redirected</a>.`,
        "success"
      );
    }
    input.value = "";
    if (star) {
      star.classList.remove("seafoam");
      star.classList.add("pulse");
      setTimeout(() => star.classList.remove("pulse"), 800);
    }
    if (section) {
      section.classList.add("glow");
      setTimeout(() => section.classList.remove("glow"), 2000);
    }
  });
}
export function renderLegend(legendEl, years, vizMode) {
  if (!legendEl) return;
  legendEl.innerHTML = "";
  let items;
  if (vizMode === "identity") {
    items = [
      { label: "Original Code", color: "oklch(68% 0.14 195)" },
      { label: "Refactored", color: "oklch(72% 0.16 65)" },
    ];
  } else {
    items = years.map((y, i) => ({
      label: y,
      color: `oklch(70% 0.14 ${(195 + i * 36) % 360})`,
    }));
  }
  const triggerText =
    vizMode === "identity"
      ? "Original + Refactored · 2 layers"
      : `${years[0]}–${years[years.length - 1]} · ${years.length} years`;
  const trigger = document.createElement("button");
  trigger.className = "legend-trigger";
  trigger.setAttribute("aria-expanded", "false");
  trigger.setAttribute(
    "aria-label",
    `Legend: ${triggerText}. Hover or focus to expand.`
  );
  trigger.innerHTML = `${triggerText}<span class="legend-trigger-icon"></span>`;
  legendEl.appendChild(trigger);
  const panel = document.createElement("div");
  panel.className = "legend-panel";
  panel.setAttribute("role", "tooltip");
  legendEl.appendChild(panel);
  const d3 = window.d3;
  items.forEach((item) => {
    const el = document.createElement("div");
    el.className = "legend-item";
    el.innerHTML = `<span class="color-dot" style="background: ${item.color}"></span><span>${item.label}</span>`;
    el.onmouseenter = () => {
      if (!d3) return;
      const label = item.label;
      const firstYear = years[0];
      d3.selectAll(".chart-area").style("opacity", 0.1);
      if (vizMode === "identity") {
        if (label === "Original Code") {
          d3.selectAll(`.chart-area[data-year='${firstYear}']`).style(
            "opacity",
            1
          );
        } else {
          d3.selectAll(".chart-area")
            .filter(function () {
              return d3.select(this).attr("data-year") !== firstYear;
            })
            .style("opacity", 1);
        }
      } else {
        d3.selectAll(`.chart-area[data-year='${label}']`).style("opacity", 1);
      }
    };
    el.onmouseleave = () => {
      if (!d3) return;
      d3.selectAll(".chart-area").style("opacity", 1);
    };
    panel.appendChild(el);
  });
}
export function attachLegendHandlers(legendEl) {
  if (!legendEl || legendEl.dataset.legendInited) return;
  legendEl.dataset.legendInited = "true";
  const toggleExpanded = (expanded) => {
    const trigger = legendEl.querySelector(".legend-trigger");
    if (trigger) trigger.setAttribute("aria-expanded", String(expanded));
  };
  legendEl.addEventListener("mouseenter", () => toggleExpanded(true));
  legendEl.addEventListener("mouseleave", () => toggleExpanded(false));
  legendEl.addEventListener("focusin", (e) => {
    if (legendEl.contains(e.target)) toggleExpanded(true);
  });
  legendEl.addEventListener("focusout", (e) => {
    if (!legendEl.contains(e.relatedTarget)) toggleExpanded(false);
  });
}
export function showLoading(loadingEl, chartContainerEl, show) {
  if (show) {
    if (loadingEl) loadingEl.classList.remove("hidden");
    if (chartContainerEl) chartContainerEl.style.opacity = "0";
  } else {
    if (loadingEl) loadingEl.classList.add("hidden");
    if (chartContainerEl) {
      chartContainerEl.style.transition = "opacity 0.35s ease";
      chartContainerEl.style.opacity = "1";
    }
  }
}
export function showError(errorEl, msg) {
  if (errorEl) {
    errorEl.textContent = msg;
    errorEl.classList.remove("hidden");
  }
}
export function hideError(errorEl) {
  if (errorEl) {
    errorEl.classList.add("hidden");
  }
}
```
#EF:public/ui.js

#SF:public/vendor/d3.v7.min.js
*File skipped: size (273.2 KB) exceeds limit (100 KB)*
#EF:public/vendor/d3.v7.min.js

#SF:pyproject.toml
```toml
[project]
name = "theseus"
version = "0.1.0"
description = "A philosophical data pipeline analyzing the decay and rebirth of codebases."
authors = [
    {name = "Asif Sayyed",email = "<EMAIL>"}
]
license = {text = "AGPL-3.0 license"}
readme = "README.md"
requires-python = ">=3.12"
dependencies = [
]
[dependency-groups]
dev = [
    "pytest==9.0.2",
    "pre-commit>=4.5.1,<5.0.0",
    "isort>=8.0.1,<9.0.0",
    "black>=26.3.1,<27.0.0",
    "pylint>=4.0.5,<5.0.0"
]
[tool.pylint]
init-hook = "import sys; sys.path.insert(0, '.')"
[tool.pylint.format]
max-line-length = 120
[tool.pylint.messages_control]
disable = ["fixme"]
[tool.poetry]
package-mode = false
[build-system]
requires = ["poetry-core>=2.2.0,<3.0.0"]
build-backend = "poetry.core.masonry.api"
```
#EF:pyproject.toml

#SF:README.md
```md
<div align="center">
  <img src="public/assets/theseus_favicon.png" alt="Ship of Theseus Logo" width="120" />
  <h1>Ship of Theseus</h1>
  <p><i>Does a codebase remain the same if every line is replaced? A monthly pulse on software entropy.</i></p>
  <p>
    <img src="https://img.shields.io/badge/Python-3.12%2B-blue?style=flat&logo=python&logoColor=white" alt="Python 3.12+" />
    <img src="https://img.shields.io/badge/Vanilla_JS-ES6-F7DF1E?style=flat&logo=javascript&logoColor=black" alt="Vanilla JS" />
    <img src="https://img.shields.io/badge/Deployed-GitHub_Pages-2EA44F?style=flat&logo=github" alt="Deployed on GitHub Pages" />
    <img src="https://img.shields.io/badge/GitHub_Actions-Automated-2088FF?style=flat&logo=github-actions&logoColor=white" alt="GitHub Actions" />
    <img src="https://img.shields.io/badge/Code_Style-Black-000000?style=flat&logo=python&logoColor=white" alt="Black Style" />
  </p>
</div>
---
## The philosophy
The Ship of Theseus is a thought experiment: if you replace every wooden plank on a ship, is it still the same ship?
Software projects do this constantly. A repository can live for decades. The original developers leave, architectures shift, and eventually, the last line of the original commit is deleted. But the repo keeps its name and URL.
This project visualizes that process. It measures codebase churn by tracking when lines of code were written and how long they survive.
People use this to:
- See how quickly a codebase is turning over. A stable architecture holds onto old code, while a frantic rewrite shows a sudden drop.
- Find the "fossils" — the oldest surviving lines of code that somehow escaped refactoring.
- Look at the history of frameworks like React or Django to see exactly when major rewrites actually shipped.
## Setup
You will need `git`, `python` (3.12+), and `poetry`.
```bash
git clone https://github.com/Asifdotexe/Theseus.git
cd Theseus
poetry install
```
### Analyzing a repository
The script reads from `theseus.config.json`. To run the full analysis pipeline (snapshot generation, fossil discovery, and data cleanup):
```bash
poetry run python -m scripts.run_pipeline
```
To run it for a specific repository:
```bash
poetry run python -m scripts.run_pipeline --repo REPO-NAME
```
To update the pointers to the oldest surviving lines of code (the "fossils") without re-analyzing snapshots:
```bash
poetry run python -m scripts.add_fossils --update-survivor
```
### Viewing the chart
Serve the `public` directory with any local HTTP server (required for ES6 modules) or open `public/index.html`:
```bash
# Using Python built-in HTTP server
python -m http.server 8000 --directory public
# macOS
open public/index.html
# Windows
start public/index.html
```
## Documentation
- [Architecture & Data Pipeline](docs/ARCHITECTURE.md): How the script traverses git history and captures fossils.
- [Configuration Guide](docs/CONFIGURATION.md): How to analyze your own repositories.
- [DevOps & CI/CD](docs/DEVOPS.md): How the GitHub Actions pipeline runs updates automatically.
## License
This project is available under the terms defined in the `LICENSE` file.
```
#EF:README.md

#SF:scripts/_blame.py
```python
import concurrent.futures
import logging
import threading
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from scripts._utils import run_command
logger = logging.getLogger(__name__)
_HEX = frozenset("0123456789abcdef")
def _is_hash(s: str) -> bool:
    return len(s) in (40, 64) and not s.strip("0123456789abcdef")
def _blank_fossil() -> dict:
    return {
        "timestamp": 2_147_483_647,
        "file": "",
        "content": "",
        "year": "",
        "commit": "",
        "view_commit": "",
        "line": 0,
    }
def blame_single_file(repo_path: str | Path, file_path: str) -> str:
    try:
        return run_command(
            ["git", "blame", "--line-porcelain", file_path],
            cwd=str(repo_path),
        )
    except RuntimeError:
        return ""
def parse_blame_year_counts(raw_output: str) -> dict[str, int]:
    distribution = defaultdict(int)
    commit_to_year: dict[str, str] = {}
    current_commit: str | None = None
    for line in raw_output.splitlines():
        if line.startswith("\t"):
            if current_commit is not None:
                year = commit_to_year.get(current_commit)
                if year is not None:
                    distribution[year] += 1
        else:
            parts = line.split(" ")
            p0 = parts[0]
            if p0 == "author-time":
                try:
                    ts = int(parts[1])
                    year = str(datetime.fromtimestamp(ts, timezone.utc).year)
                    commit_to_year[current_commit] = year
                except (ValueError, IndexError):
                    pass
            elif _is_hash(p0):
                current_commit = p0
    return dict(distribution)
def find_oldest_fossil_in_blame(
    raw_output: str, file_path: str, view_commit: str = ""
) -> dict:
    fossil = _blank_fossil()
    current_commit_data: dict[str, str | int] = {}
    line_num = 0
    for line in raw_output.splitlines():
        if line.startswith("\t"):
            line_num += 1
            ts = current_commit_data.get("author-time")
            content = line.lstrip("\t").strip()
            if ts is not None and ts < fossil["timestamp"] and content:
                fossil["timestamp"] = ts
                fossil["file"] = file_path
                fossil["content"] = content
                fossil["year"] = str(datetime.fromtimestamp(ts, timezone.utc).year)
                fossil["commit"] = current_commit_data.get("commit", "")[:7]
                fossil["view_commit"] = view_commit
                fossil["line"] = line_num
        else:
            parts = line.split(" ")
            p0 = parts[0]
            if p0 == "author-time" and len(parts) >= 2:
                try:
                    current_commit_data["author-time"] = int(parts[1])
                except ValueError:
                    pass
            elif _is_hash(p0):
                current_commit_data = {"commit": p0}
    return fossil
class BlameRunner:
    def __init__(self, repo_path: str | Path, max_workers: int | None = 8):
        self.repo_path = repo_path
        self.max_workers = max_workers
    def blame_file_compositions(self, files: list[str]) -> dict[str, dict[str, int]]:
        if not files:
            return {}
        logger.info(
            "  Blaming %d changed files (%s workers)...",
            len(files),
            self.max_workers,
        )
        result: dict[str, dict[str, int]] = {}
        lock = threading.Lock()
        def _store(file_path: str, raw_output: str) -> None:
            counts = parse_blame_year_counts(raw_output)
            with lock:
                result[file_path] = counts
        self._blame_files_internal(files, _store)
        return result
    def blame_oldest_fossil(self, files: list[str], view_commit: str = "") -> dict:
        global_oldest = _blank_fossil()
        def _find(file_path: str, raw_output: str) -> None:
            nonlocal global_oldest
            fossil = find_oldest_fossil_in_blame(raw_output, file_path, view_commit)
            if fossil["timestamp"] < global_oldest["timestamp"] and fossil["file"]:
                global_oldest = fossil
        self._blame_files_internal(files, _find)
        return global_oldest
    def _blame_files_internal(
        self,
        files: list[str],
        process_result,
        total_files_hint: int | None = None,
    ) -> None:
        total = total_files_hint or len(files)
        completed = 0
        next_log_pct = 10
        with concurrent.futures.ThreadPoolExecutor(
            max_workers=self.max_workers
        ) as executor:
            future_to_file = {
                executor.submit(blame_single_file, self.repo_path, f): f for f in files
            }
            for future in concurrent.futures.as_completed(future_to_file):
                file_path = future_to_file[future]
                raw_output = future.result()
                if raw_output:
                    process_result(file_path, raw_output)
                completed += 1
                pct = completed / total * 100
                if pct >= next_log_pct:
                    logger.info(
                        "  Blame progress: %d/%d (%.0f%%)",
                        completed,
                        total,
                        pct,
                    )
                    next_log_pct += 10
```
#EF:scripts/_blame.py

#SF:scripts/_data_io.py
```python
import json
import logging
from pathlib import Path
logger = logging.getLogger(__name__)
def _ensure_parent_dir(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
def _atomic_replace(tmp_path: Path, target_path: Path) -> None:
    tmp_path.replace(target_path)
def load_history(file_path: str | Path) -> list[dict]:
    path = Path(file_path)
    if not path.exists():
        return []
    snapshots = []
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    snapshots.append(json.loads(line))
    except (json.JSONDecodeError, OSError) as e:
        logger.warning("Could not read history from %s: %s", file_path, e)
    return snapshots
def save_history(file_path: str | Path, snapshots: list[dict]) -> None:
    path = Path(file_path)
    _ensure_parent_dir(path)
    tmp_path = path.with_suffix(path.suffix + ".tmp")
    with open(tmp_path, "w", encoding="utf-8") as f:
        for snapshot in snapshots:
            f.write(json.dumps(snapshot, separators=(",", ":")) + "\n")
    _atomic_replace(tmp_path, path)
def load_fossils(file_path: str | Path) -> dict:
    path = Path(file_path)
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as e:
        logger.warning("Could not load fossils from %s: %s", file_path, e)
        return {}
def save_fossils(file_path: str | Path, fossils: dict) -> None:
    path = Path(file_path)
    _ensure_parent_dir(path)
    tmp_path = path.with_suffix(path.suffix + ".tmp")
    tmp_path.write_text(json.dumps(fossils, separators=(",", ":")), encoding="utf-8")
    _atomic_replace(tmp_path, path)
def load_latest_state(file_path: str | Path) -> tuple[str | None, dict | None]:
    path = Path(file_path)
    if not path.exists():
        return None, None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            logger.warning(
                "%s does not contain a JSON object, ignoring state.", file_path
            )
            return None, None
        return data.get("commit_hash"), data.get("file_compositions")
    except (json.JSONDecodeError, OSError, UnicodeDecodeError):
        logger.warning("%s is corrupted or unreadable, ignoring state.", file_path)
        return None, None
def save_latest_state(
    file_path: str | Path, commit_hash: str, file_compositions: dict
) -> None:
    path = Path(file_path)
    _ensure_parent_dir(path)
    tmp_path = path.with_suffix(path.suffix + ".tmp")
    data = {"commit_hash": commit_hash, "file_compositions": file_compositions}
    tmp_path.write_text(json.dumps(data, separators=(",", ":")), encoding="utf-8")
    _atomic_replace(tmp_path, path)
```
#EF:scripts/_data_io.py

#SF:scripts/_utils.py
```python
import json
import logging
import os
import shutil
import stat
import subprocess
import sys
logger = logging.getLogger(__name__)
def run_command(cmd: list[str], cwd: str | None = None) -> str:
    try:
        result = subprocess.run(
            cmd,
            cwd=str(cwd) if cwd else None,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=True,
        )
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        raise RuntimeError(
            f"Command failed: {' '.join(str(c) for c in cmd)} "
            f"(exit {e.returncode}) — {e.stderr.strip()}"
        ) from e
def load_config(config_path: str = "theseus.config.json") -> dict:
    try:
        with open(config_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        logger.error("Configuration file not found: %s", config_path)
        sys.exit(1)
    except json.JSONDecodeError as e:
        logger.error("Configuration file %s is malformed: %s", config_path, e)
        sys.exit(1)
def get_default_branch(repo_path: str | None = None) -> str:
    for strategy in [
        ["git", "symbolic-ref", "--short", "refs/remotes/origin/HEAD"],
        ["git", "rev-parse", "--abbrev-ref", "origin/HEAD"],
    ]:
        try:
            result = run_command(strategy, cwd=repo_path)
            branch = (
                result[len("origin/") :] if result.startswith("origin/") else result
            )
            if branch:
                return branch
        except RuntimeError:
            continue
    for branch in ("main", "master", "develop"):
        try:
            run_command(
                ["git", "rev-parse", "--verify", f"origin/{branch}"],
                cwd=repo_path,
            )
            return branch
        except RuntimeError:
            continue
    return "HEAD"
def get_tracked_files(repo_path: str | None = None) -> list[str]:
    files_output = run_command(["git", "ls-files"], cwd=repo_path)
    resolved = str(repo_path) if repo_path else os.getcwd()
    valid_files = []
    for f in files_output.splitlines():
        fpath = os.path.join(resolved, f)
        if not os.path.isfile(fpath) or os.path.islink(fpath):
            continue
        if os.path.getsize(fpath) == 0:
            continue
        try:
            with open(fpath, "rb") as fh:
                if b"\x00" in fh.read(1024):
                    continue
        except OSError:
            continue
        valid_files.append(f)
    return valid_files
def get_changed_files(
    repo_path: str | None,
    from_commit: str,
    to_commit: str,
) -> list[str]:
    if not from_commit or not to_commit:
        return []
    try:
        output = run_command(
            [
                "git",
                "diff-tree",
                "--no-commit-id",
                "-r",
                "--name-only",
                from_commit,
                to_commit,
            ],
            cwd=repo_path,
        )
        return output.splitlines() if output else []
    except RuntimeError:
        return []
def count_repo_lines(repo_path: str | None = None) -> int:
    try:
        files_output = run_command(["git", "ls-files"], cwd=repo_path)
    except RuntimeError:
        return 0
    files = files_output.splitlines()
    if not files:
        return 0
    resolved = str(repo_path) if repo_path else os.getcwd()
    total = 0
    for f in files:
        fpath = os.path.join(resolved, f)
        try:
            with open(fpath, "rb") as fh:
                total += fh.read().count(b"\n")
        except (OSError, IOError):
            pass
    return total
def remove_path(path: str) -> None:
    def _onexc(func, p, _exc):
        try:
            os.chmod(p, stat.S_IWRITE)
            func(p)
        except OSError:
            pass
    if os.path.exists(path):
        try:
            shutil.rmtree(path, onexc=_onexc)
        except OSError:
            shutil.rmtree(path, ignore_errors=True)
```
#EF:scripts/_utils.py

#SF:scripts/add_fossils.py
```python
import argparse
import logging
import sys
from datetime import datetime, timezone
from pathlib import Path
from scripts._blame import BlameRunner, _blank_fossil
from scripts._data_io import load_fossils, save_fossils
from scripts._utils import (get_default_branch, get_tracked_files, load_config,
                            remove_path, run_command)
logger = logging.getLogger(__name__)
def _fossil_identity(fossil: dict) -> tuple:
    return (fossil.get("file", ""), fossil.get("commit", ""))
def _get_files_added_in_commit(repo_path: str | Path, commit_hash: str) -> list[str]:
    try:
        files_output = run_command(
            [
                "git",
                "diff-tree",
                "--no-commit-id",
                "-r",
                "--root",
                "--diff-filter=A",
                "--name-only",
                commit_hash,
            ],
            cwd=str(repo_path),
        )
        return files_output.splitlines() if files_output else []
    except RuntimeError:
        return []
def get_genesis_fossil(repo_path: str | Path) -> dict:
    logger.info("Computing Genesis (Historical) fossil...")
    log_output = run_command(
        ["git", "log", "--all", "--pretty=format:%H %at"],
        cwd=str(repo_path),
    )
    commit_pairs: list[tuple[str, int]] = []
    for line in log_output.splitlines():
        parts = line.strip().split(" ", 1)
        if len(parts) == 2:
            try:
                commit_pairs.append((parts[0], int(parts[1])))
            except ValueError:
                pass
    if not commit_pairs:
        logger.warning("No commits found in repo.")
        return _blank_fossil()
    commit_pairs.sort(key=lambda x: x[1])
    for commit, author_ts in commit_pairs:
        files = _get_files_added_in_commit(repo_path, commit)
        if not files:
            continue
        files.sort()
        for file_path in files:
            try:
                content_output = run_command(
                    ["git", "show", f"{commit}:{file_path}"],
                    cwd=str(repo_path),
                )
            except RuntimeError:
                continue
            for i, line in enumerate(content_output.splitlines()):
                content = line.strip()
                if content:
                    fossil = _blank_fossil()
                    fossil["timestamp"] = author_ts
                    fossil["file"] = file_path
                    fossil["content"] = content
                    fossil["year"] = str(
                        datetime.fromtimestamp(author_ts, timezone.utc).year
                    )
                    fossil["commit"] = commit[:7]
                    fossil["view_commit"] = commit
                    fossil["line"] = i + 1
                    logger.info("  Found Genesis fossil in commit %s", commit[:7])
                    return fossil
    logger.warning("No non-empty lines found in any commit.")
    return _blank_fossil()
def get_survivor_fossil(repo_path: str | Path) -> dict:
    logger.info("Computing Survivor (Living) fossil...")
    default_branch = get_default_branch(str(repo_path))
    logger.info("  Checking out default branch: %s", default_branch)
    try:
        run_command(
            ["git", "checkout", "-B", default_branch, f"origin/{default_branch}"],
            cwd=str(repo_path),
        )
    except RuntimeError:
        run_command(
            ["git", "checkout", "--force", f"origin/{default_branch}"],
            cwd=str(repo_path),
        )
    view_commit = default_branch
    tracked_files = get_tracked_files(str(repo_path))
    if not tracked_files:
        logger.warning("No tracked files found at HEAD.")
        return _blank_fossil()
    logger.info("  Blaming %d tracked files...", len(tracked_files))
    return BlameRunner(repo_path, max_workers=20).blame_oldest_fossil(
        tracked_files, view_commit=view_commit
    )
def _process_each_repo(
    data_dir: str,
    repo_urls: dict[str, str],
    process_fn,
    log_prefix: str = "Processing",
) -> bool:
    data_path = Path(data_dir) / "raw"
    had_failures = False
    for json_file in sorted(data_path.glob("*_history.jsonl")):
        repo_name = json_file.stem.replace("_history", "")
        repo_url = repo_urls.get(repo_name)
        if not repo_url:
            logger.warning("No URL found for '%s', skipping.", repo_name)
            continue
        logger.info("━━━ %s: %s ━━━", log_prefix, repo_name)
        fossil_file = data_path / f"{repo_name}_fossils.json"
        existing_fossils = load_fossils(fossil_file)
        base_temp = Path("./temp_fossil_repos")
        base_temp.mkdir(exist_ok=True)
        local_repo = base_temp / repo_name
        if not local_repo.exists():
            logger.info("  Cloning %s...", repo_url)
            run_command(["git", "clone", repo_url, str(local_repo)])
        else:
            logger.info("  Repo already cloned — fetching latest...")
            try:
                run_command(["git", "fetch", "--all"], cwd=str(local_repo))
            except RuntimeError as e:
                logger.warning("  Fetch failed (continuing with local): %s", e)
        try:
            error = process_fn(fossil_file, existing_fossils, local_repo, repo_name)
            if error:
                logger.error("  ✗ %s", error)
                had_failures = True
            else:
                logger.info("  ✓ %s", repo_name)
        except Exception as e:
            logger.error("  ✗ Error processing %s: %s", repo_name, e)
            had_failures = True
        if local_repo.exists():
            remove_path(str(local_repo))
    return had_failures
def _backfill_one(
    fossil_file: Path, existing_fossils: dict, local_repo: Path, repo_name: str
) -> str | None:
    genesis = get_genesis_fossil(local_repo)
    survivor = get_survivor_fossil(local_repo)
    new_fossils = {"genesis": genesis, "survivor": survivor}
    if not genesis.get("file"):
        logger.warning("  ⚠ Genesis fossil is empty for %s", repo_name)
    if not survivor.get("file"):
        logger.warning("  ⚠ Survivor fossil is empty for %s", repo_name)
    if genesis.get("commit") == survivor.get("commit") and genesis.get("file"):
        logger.warning(
            "  ⚠ Genesis and Survivor share the same commit (%s) "
            "— may indicate the repo was never fully rewritten.",
            genesis["commit"],
        )
    logger.info(
        "  Genesis  → %s | %s:%s | %s",
        genesis.get("year"),
        genesis.get("file"),
        genesis.get("line"),
        genesis.get("commit"),
    )
    logger.info(
        "  Survivor → %s | %s:%s | %s",
        survivor.get("year"),
        survivor.get("file"),
        survivor.get("line"),
        survivor.get("commit"),
    )
    save_fossils(str(fossil_file), new_fossils)
def backfill_fossils(data_dir: str, repo_urls: dict[str, str]) -> bool:
    return _process_each_repo(
        data_dir, repo_urls, _backfill_one, log_prefix="Processing"
    )
def _update_survivor_one(
    fossil_file: Path, existing_fossils: dict, local_repo: Path, repo_name: str
) -> str | None:
    existing_survivor = existing_fossils.get("survivor", {})
    new_survivor = get_survivor_fossil(local_repo)
    old_identity = _fossil_identity(existing_survivor)
    new_identity = _fossil_identity(new_survivor)
    metadata_changed = existing_survivor.get("view_commit") != new_survivor.get(
        "view_commit"
    )
    if old_identity == new_identity and not metadata_changed:
        logger.info(
            "  ✓ Survivor unchanged: %s:%s (commit %s) — skipping write.",
            new_survivor.get("file"),
            new_survivor.get("line"),
            new_survivor.get("commit"),
        )
        return None
    logger.info("  ↻ Survivor updated for %s:", repo_name)
    logger.info(
        "    OLD: %s:%s @ %s",
        existing_survivor.get("file"),
        existing_survivor.get("line"),
        existing_survivor.get("commit"),
    )
    logger.info(
        "    NEW: %s:%s @ %s",
        new_survivor.get("file"),
        new_survivor.get("line"),
        new_survivor.get("commit"),
    )
    updated_fossils = {**existing_fossils, "survivor": new_survivor}
    save_fossils(str(fossil_file), updated_fossils)
    return None
def update_survivor_fossils(data_dir: str, repo_urls: dict[str, str]) -> bool:
    return _process_each_repo(
        data_dir, repo_urls, _update_survivor_one, log_prefix="Checking survivor for"
    )
def _check_genesis(data_dir: str, repo_name: str) -> str | None:
    fossil_path = Path(data_dir) / "raw" / f"{repo_name}_fossils.json"
    if not fossil_path.exists():
        return None
    try:
        fossils = load_fossils(fossil_path)
    except (FileNotFoundError, ValueError, KeyError):
        return None
    return fossils.get("genesis", {}).get("file", "")
def auto_update_fossils(data_dir: str, repo_urls: dict[str, str]) -> bool:
    had_failures = False
    for repo_name, repo_url in repo_urls.items():
        if not _check_genesis(data_dir, repo_name):
            logger.info("%s: missing genesis → full backfill", repo_name)
            if backfill_fossils(data_dir, {repo_name: repo_url}):
                had_failures = True
        else:
            logger.info("%s: genesis found → survivor incremental", repo_name)
            if update_survivor_fossils(data_dir, {repo_name: repo_url}):
                had_failures = True
    return had_failures
def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    config = load_config()
    data_dir = config.get("dataDir", "./data")
    repo_urls = {
        repo["name"]: f"https://github.com/{repo['repo']}.git"
        for repo in config.get("repositories", [])
        if "name" in repo and "repo" in repo
    }
    if not repo_urls:
        logger.error("No valid repositories found in configuration.")
        sys.exit(1)
    parser = argparse.ArgumentParser(
        description="Manage fossil data for Theseus repos."
    )
    parser.add_argument(
        "--only",
        metavar="REPO",
        help=f"Process only this repo. Choices: {', '.join(repo_urls)}",
    )
    parser.add_argument(
        "--update-survivor",
        action="store_true",
        help="Incremental mode: only refresh the Survivor fossil. Skips write "
        "if unchanged. Genesis is left untouched.",
    )
    args = parser.parse_args()
    if args.only:
        if args.only not in repo_urls:
            parser.error(
                f"Unknown repo '{args.only}'. Valid options: {', '.join(repo_urls)}"
            )
        selected = {args.only: repo_urls[args.only]}
        logger.info("Running for single repo: %s", args.only)
    else:
        selected = repo_urls
    if args.update_survivor:
        logger.info("Mode: incremental survivor update")
        had_failures = update_survivor_fossils(data_dir, selected)
    else:
        logger.info("Mode: auto-detect (genesis + survivor or survivor-only)")
        had_failures = auto_update_fossils(data_dir, selected)
    if had_failures:
        logger.error("One or more repositories failed to update. Exiting non-zero.")
        sys.exit(1)
if __name__ == "__main__":
    main()
```
#EF:scripts/add_fossils.py

#SF:scripts/analyse_repository.py
```python
import argparse
import concurrent.futures
import logging
import os
import platform
import shutil
import subprocess
import sys
import tempfile
import time
from scripts._utils import (get_default_branch, load_config, remove_path,
                            run_command)
logger = logging.getLogger(__name__)
def get_engine_binary_path() -> str:
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    binary_name = "engine.exe" if platform.system() == "Windows" else "engine"
    return os.path.join(repo_root, "engine", "target", "release", binary_name)
def is_engine_stale(binary_path: str, engine_dir: str | None = None) -> bool:
    if not os.path.isfile(binary_path):
        return True
    if engine_dir is None:
        repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        engine_dir = os.path.join(repo_root, "engine")
    if not os.path.isdir(engine_dir):
        return False
    binary_mtime = os.path.getmtime(binary_path)
    for root, dirs, files in os.walk(engine_dir):
        if "target" in dirs:
            dirs.remove("target")
        for file in files:
            if file.endswith((".rs", ".toml", ".lock")):
                try:
                    if os.path.getmtime(os.path.join(root, file)) > binary_mtime:
                        return True
                except OSError:
                    continue
    return False
def ensure_engine_ready() -> str:
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    engine_dir = os.path.join(repo_root, "engine")
    binary_path = get_engine_binary_path()
    if is_engine_stale(binary_path, engine_dir):
        if not shutil.which("cargo") and os.path.isfile(binary_path):
            logger.warning(
                "Rust engine sources may have changed, but 'cargo' is not found in PATH. Using existing binary."
            )
        else:
            logger.info("Release engine binary missing or stale. Building with cargo...")
            cargo_manifest = os.path.join(engine_dir, "Cargo.toml")
            subprocess.run(
                ["cargo", "build", "--release", "--manifest-path", cargo_manifest],
                check=True,
            )
    return binary_path
def ensure_repo_ready(repo_slug: str, repo_name: str, temp_repo_path: str) -> None:
    git_head = os.path.join(temp_repo_path, ".git", "HEAD")
    if not os.path.isfile(git_head):
        if os.path.exists(temp_repo_path):
            remove_path(temp_repo_path)
        logger.info("Cloning %s into %s...", repo_slug, temp_repo_path)
        repo_url = f"https://github.com/{repo_slug}.git"
        run_command(
            [
                "git",
                "-c",
                "filter.lfs.smudge=",
                "-c",
                "filter.lfs.process=",
                "-c",
                "filter.lfs.required=false",
                "clone",
                repo_url,
                temp_repo_path,
            ]
        )
        return
    logger.info("Repository %s already exists locally. Fetching latest...", repo_name)
    lock_file = os.path.join(temp_repo_path, ".git", "index.lock")
    if os.path.exists(lock_file):
        try:
            os.remove(lock_file)
        except OSError:
            pass
    run_command(["git", "fetch", "--all"], cwd=temp_repo_path)
    default_branch = get_default_branch(temp_repo_path)
    if default_branch == "HEAD":
        raise RuntimeError(
            f"[{repo_name}] Cannot determine default branch after fetch. "
            "Tried: main, master, develop, origin/HEAD."
        )
    run_command(
        ["git", "checkout", "-B", default_branch, f"origin/{default_branch}"],
        cwd=temp_repo_path,
    )
    run_command(["git", "pull"], cwd=temp_repo_path)
def process_repository(
    repo_slug: str, data_dir: str, reprocess: str | None = None
) -> None:
    repo_name = repo_slug.split("/")[-1]
    temp_repo_path = os.path.join(
        tempfile.gettempdir(), f"theseus_workdir_{repo_slug.replace('/', '__')}"
    )
    output_json_path = os.path.abspath(os.path.join(data_dir, "raw", f"{repo_name}_history.jsonl"))
    state_json_path = os.path.abspath(os.path.join(data_dir, "state", f"{repo_name}_state.json"))
    fossil_json_path = os.path.abspath(os.path.join(data_dir, "raw", f"{repo_name}_fossils.json"))
    try:
        ensure_repo_ready(repo_slug, repo_name, temp_repo_path)
        binary_path = ensure_engine_ready()
        cmd = [
            binary_path,
            "--repo-path",
            temp_repo_path,
            "--output",
            output_json_path,
            "--state",
            state_json_path,
            "--fossils",
            fossil_json_path,
        ]
        if reprocess:
            cmd.extend(["--reprocess", reprocess])
        logger.info("[%s] Delegating snapshot analysis to Rust engine...", repo_name)
        subprocess.run(cmd, check=True)
    finally:
        remove_path(temp_repo_path)
def main() -> None:
    parser = argparse.ArgumentParser(
        description="Analyse repository git history for the Ship of Theseus pipeline."
    )
    parser.add_argument(
        "--repo",
        metavar="NAME",
        default=None,
        help="Only process this repository (e.g. 'react'). If omitted, all repos are processed.",
    )
    parser.add_argument(
        "--reprocess",
        metavar="TARGET",
        default=None,
        help=(
            "Re-process a target. Pass 'all' to wipe and rebuild, 'last' for the latest period, "
            "or a specific period like '2023-06'."
        ),
    )
    args = parser.parse_args()
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    config = load_config()
    data_output_dir = config.get("dataDir", "./data")
    os.makedirs(data_output_dir, exist_ok=True)
    all_targets: dict[str, str] = {
        repo["name"]: repo["repo"]
        for repo in config.get("repositories", [])
        if "name" in repo and "repo" in repo
    }
    if not all_targets:
        logger.error("No valid repositories found in configuration.")
        sys.exit(1)
    if args.repo:
        if args.repo not in all_targets:
            logger.error(
                "Unknown repository '%s'. Valid options: %s",
                args.repo,
                ", ".join(all_targets),
            )
            sys.exit(1)
        selected_targets = {args.repo: all_targets[args.repo]}
        logger.info("Processing single repository: %s", args.repo)
    else:
        selected_targets = all_targets
        logger.info("Processing %d repositories", len(selected_targets))
    if args.reprocess:
        logger.info("Re-processing target: %s", args.reprocess)
    ensure_engine_ready()
    max_top_level_workers = min(
        len(selected_targets),
        int(os.getenv("MAX_TOP_LEVEL_WORKERS", os.cpu_count() or 1)),
    )
    overall_start = time.perf_counter()
    with concurrent.futures.ThreadPoolExecutor(
        max_workers=max_top_level_workers
    ) as executor:
        futures = {
            executor.submit(
                process_repository, slug, data_output_dir, args.reprocess
            ): name
            for name, slug in selected_targets.items()
        }
        for future in concurrent.futures.as_completed(futures):
            name = futures[future]
            try:
                future.result()
                logger.info("✓ %s completed successfully.", name)
            except Exception as e:
                logger.error("Failed to process %s: %s", name, e)
    overall_elapsed = time.perf_counter() - overall_start
    logger.info("TOTAL PIPELINE EXECUTION TIME: %.2f seconds", overall_elapsed)
if __name__ == "__main__":
    main()
```
#EF:scripts/analyse_repository.py

#SF:scripts/cleanup_data.py
```python
import json
import logging
import sys
from pathlib import Path
from scripts._data_io import load_fossils, load_history, save_history
from scripts._utils import load_config
logger = logging.getLogger(__name__)
GRAPH_FIELDS = frozenset({"snapshot_date", "composition"})
def _clean_snapshots(snapshots: list[dict]) -> list[dict]:
    for snapshot in snapshots:
        if "file_compositions" in snapshot:
            del snapshot["file_compositions"]
        snapshot_date = snapshot.get("snapshot_date")
        if snapshot_date:
            max_year = int(snapshot_date[:4])
            composition = snapshot.get("composition", {})
            for key in list(composition.keys()):
                if int(key) > max_year:
                    del composition[key]
    return snapshots
def cleanup_raw_history_data(data_dir: str) -> bool:
    raw_path = Path(data_dir) / "raw"
    if not raw_path.exists():
        return False
    had_failures = False
    for jsonl_file in sorted(raw_path.glob("*_history.jsonl")):
        print(f"Cleaning raw: {jsonl_file.name}...")
        try:
            snapshots = load_history(jsonl_file)
            snapshots = _clean_snapshots(snapshots)
            save_history(jsonl_file, snapshots)
        except OSError as e:
            print(f"  Error: {e}")
            had_failures = True
    return had_failures
def generate_frontend_graph_data(data_dir: str) -> bool:
    raw_path = Path(data_dir) / "raw"
    processed_path = Path(data_dir) / "processed"
    processed_path.mkdir(exist_ok=True)
    repo_root = Path(__file__).resolve().parent.parent
    public_processed_path = repo_root / "public" / "data" / "processed"
    public_processed_path.mkdir(parents=True, exist_ok=True)
    if not raw_path.exists():
        return False
    had_failures = False
    for jsonl_file in sorted(raw_path.glob("*_history.jsonl")):
        repo_name = jsonl_file.stem.replace("_history", "")
        out_name = f"{repo_name}_graph.json"
        fossil_file = raw_path / f"{repo_name}_fossils.json"
        print(f"Generating graph: {out_name}...")
        try:
            snapshots = load_history(jsonl_file)
            fossils = load_fossils(fossil_file)
            graph_snapshots = [
                {k: v for k, v in snap.items() if k in GRAPH_FIELDS}
                for snap in snapshots
                if any(k in GRAPH_FIELDS for k in snap)
            ]
            payload = {"snapshots": graph_snapshots, "fossils": fossils}
            payload_str = json.dumps(payload, separators=(",", ":"))
            for target_dir in (processed_path, public_processed_path):
                out_path = target_dir / out_name
                with open(out_path, "w", encoding="utf-8") as f:
                    f.write(payload_str)
        except OSError as e:
            print(f"  Error: {e}")
            had_failures = True
    return had_failures
def execute_full_cleanup_and_graph_generation(data_dir: str) -> bool:
    had_errors = False
    if cleanup_raw_history_data(data_dir):
        had_errors = True
    if generate_frontend_graph_data(data_dir):
        had_errors = True
    return had_errors
def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    config = load_config()
    data_dir = config.get("dataDir", "./data")
    if execute_full_cleanup_and_graph_generation(data_dir):
        print("One or more files failed to clean up. Exiting non-zero.")
        sys.exit(1)
if __name__ == "__main__":
    main()
```
#EF:scripts/cleanup_data.py

#SF:scripts/run_pipeline.py
```python
import argparse
import logging
import os
import sys
import time
from scripts._data_io import load_fossils
from scripts._utils import load_config
from scripts.analyse_repository import process_repository
from scripts.cleanup_data import (
    execute_full_cleanup_and_graph_generation as run_cleanup,
)
logger = logging.getLogger(__name__)
def run_pipeline(
    repo: str | None = None,
    reprocess: str | None = None,
    update_survivor: bool = False,
) -> bool:
    _ = update_survivor
    config = load_config()
    data_dir = config.get("dataDir", "./data")
    os.makedirs(data_dir, exist_ok=True)
    os.makedirs(os.path.join(data_dir, "raw"), exist_ok=True)
    os.makedirs(os.path.join(data_dir, "processed"), exist_ok=True)
    all_repos: list[dict] = config.get("repositories", [])
    if not all_repos:
        logger.error("No repositories found in configuration.")
        return True
    if repo:
        selected = [r for r in all_repos if r.get("name") == repo]
        if not selected:
            logger.error("Unknown repository '%s'.", repo)
            return True
        logger.info("Pipeline running for single repository: %s", repo)
    else:
        selected = all_repos
        logger.info("Pipeline running for %d repositories.", len(selected))
    had_failures = False
    logger.info("═══ STAGE 1: Snapshot and fossil analysis ═══")
    for repo_info in selected:
        repo_slug = repo_info.get("repo", "")
        repo_name = repo_info.get("name", "")
        if not repo_slug or not repo_name:
            logger.warning("Skipping repo entry with missing slug/name: %s", repo_info)
            continue
        logger.info("  Analysing %s (%s)...", repo_name, repo_slug)
        try:
            process_repository(repo_slug, data_dir, reprocess)
            logger.info("  ✓ %s: engine analysis complete.", repo_name)
        except Exception as e:
            logger.error("  ✗ %s: engine analysis failed: %s", repo_name, e)
            had_failures = True
    logger.info("═══ STAGE 2: Fossil verification ═══")
    def _is_valid_fossil(record: dict | None) -> bool:
        if not isinstance(record, dict):
            return False
        return bool(record.get("file") and record.get("content") and record.get("line", 0) > 0)
    for r in selected:
        repo_name = r.get("name", "")
        fossil_file = os.path.join(data_dir, "raw", f"{repo_name}_fossils.json")
        fossils = load_fossils(fossil_file)
        if _is_valid_fossil(fossils.get("genesis")) and _is_valid_fossil(fossils.get("survivor")):
            logger.info("  ✓ %s: fossils verified (generated by engine).", repo_name)
        else:
            logger.error("  ✗ %s: fossil verification failed (missing or incomplete).", repo_name)
            had_failures = True
    logger.info("═══ STAGE 3: Data cleanup ═══")
    try:
        cleanup_errors = run_cleanup(data_dir)
        if cleanup_errors:
            had_failures = True
        else:
            logger.info("  ✓ Cleanup complete.")
    except Exception as e:
        logger.error("  ✗ Cleanup stage failed: %s", e)
        had_failures = True
    return had_failures
def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    parser = argparse.ArgumentParser(
        description="Run the full Theseus pipeline: engine analysis and data cleanup."
    )
    parser.add_argument(
        "--repo",
        metavar="NAME",
        default=None,
        help="Only process this repository (e.g. 'react'). If omitted, all repos are processed.",
    )
    parser.add_argument(
        "--reprocess",
        metavar="TARGET",
        default=None,
        help=(
            "Re-process a target. Pass 'all' to wipe and rebuild, 'last' for the latest "
            "period, or a specific period like '2023-06'."
        ),
    )
    parser.add_argument(
        "--update-survivor",
        action="store_true",
        help="Kept for backward compatibility; fossils are now extracted in the engine pass.",
    )
    args = parser.parse_args()
    overall_start = time.perf_counter()
    had_errors = run_pipeline(
        repo=args.repo,
        reprocess=args.reprocess,
        update_survivor=args.update_survivor,
    )
    elapsed = time.perf_counter() - overall_start
    if had_errors:
        logger.error("Pipeline finished with errors (%.2f seconds).", elapsed)
        sys.exit(1)
    logger.info("Pipeline completed successfully (%.2f seconds).", elapsed)
if __name__ == "__main__":
    main()
```
#EF:scripts/run_pipeline.py

#SF:scripts/update_index_date.py
```python
import datetime
from pathlib import Path
import re
def update_date():
    index_path = Path("public/index.html") if Path("public/index.html").exists() else Path("index.html")
    if not index_path.exists():
        return
    content = index_path.read_text(encoding="utf-8")
    original_content = content
    now = datetime.datetime.now()
    iso_date = now.strftime("%Y-%m-%d")
    human_date = now.strftime("%B %d, %Y").replace(" 0", " ")
    content = re.sub(r'"dateModified": "\d{4}-\d{2}-\d{2}"', f'"dateModified": "{iso_date}"', content)
    content = re.sub(
        r'<time datetime="\d{4}-\d{2}-\d{2}">[^<]+</time>',
        f'<time datetime="{iso_date}">{human_date}</time>',
        content
    )
    if content != original_content:
        index_path.write_text(content, encoding="utf-8")
        print(f"Updated index.html date to {iso_date}")
if __name__ == "__main__":
    update_date()
```
#EF:scripts/update_index_date.py

#SF:scripts/workflow.py
```python
import json
import sys
from pathlib import Path
def build_pr_body(
    status_dir: str = "data/.status", out_file: str = "pr-body.md"
) -> None:
    status_dir_path = Path(status_dir)
    if not status_dir_path.is_dir():
        return
    statuses: dict[str, str] = {}
    for f in sorted(status_dir_path.glob("*.json")):
        with open(f, encoding="utf-8") as fh:
            s = json.load(fh)
            statuses[s["repo"]] = s["status"]
    total = len(statuses)
    passed = sum(1 for v in statuses.values() if v == "success")
    rows = "\n".join(
        f"| {repo} | {'✅' if s == 'success' else '❌'} |"
        for repo, s in sorted(statuses.items())
    )
    header = "## Automated Theseus Data Engine Run\n\n"
    table = "| Repo | Status |\n|------|--------|\n"
    total_row = f"| **Total** | **{passed}/{total} completed** |\n\n"
    footer = (
        "This pull request contains the latest pre-computed "
        "persistence data for the tracked repositories.\n\n"
        "**Trigger:** Monthly Schedule / Workflow Dispatch"
    )
    body = header + table + rows + "\n" + total_row + footer
    Path(out_file).write_text(body, encoding="utf-8")
def validate_graph_files(data_dir: str = "public/data/processed") -> None:
    processed_path = Path(data_dir)
    files = sorted(processed_path.glob("*.json")) if processed_path.is_dir() else []
    if not files:
        print(f"No processed files found to validate in {processed_path}.")
        sys.exit(1)
    errors = 0
    for f in files:
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
            if "snapshots" not in data:
                raise ValueError(f"Missing snapshots in {f}")
            if "fossils" not in data:
                raise ValueError(f"Missing fossils in {f}")
            for snap in data["snapshots"]:
                if "snapshot_date" not in snap:
                    raise ValueError(f"Missing snapshot_date in {f}")
                if "composition" not in snap:
                    raise ValueError(f"Missing composition in {f}")
            print(f"  {f.name}")
        except (json.JSONDecodeError, ValueError, KeyError) as e:
            print(f"  {f.name}: {e}")
            errors += 1
    if errors:
        print(f"Validation failed: {errors} error(s)")
        sys.exit(1)
    print("All graph files validated.")
def main() -> None:
    command = sys.argv[1] if len(sys.argv) > 1 else ""
    if command == "build-pr-body":
        build_pr_body()
    elif command == "validate-graph-files":
        validate_graph_files()
    else:
        print(f"Usage: python {sys.argv[0]} <command>", file=sys.stderr)
        print(
            "Commands: build-pr-body, validate-graph-files",
            file=sys.stderr,
        )
        sys.exit(1)
if __name__ == "__main__":
    main()
```
#EF:scripts/workflow.py

#SF:Taskfile.yml
```yml
version: '3'
tasks:
  default:
    desc: Build Theseus engine in release mode
    cmds:
      - task: build
  build:
    desc: Build Theseus Rust engine in release mode
    cmds:
      - cargo build --release --manifest-path engine/Cargo.toml
  run:
    desc: Run Theseus Rust engine with arguments
    cmds:
      - cargo run --release --manifest-path engine/Cargo.toml -- {{.CLI_ARGS}}
  test:
    desc: Run engine unit tests
    cmds:
      - cargo test --manifest-path engine/Cargo.toml
  clean:
    desc: Clean engine build artifacts
    cmds:
      - cargo clean --manifest-path engine/Cargo.toml
  pipeline:
    desc: Run the Theseus data pipeline
    cmds:
      - python -m scripts.run_pipeline {{.CLI_ARGS}}
```
#EF:Taskfile.yml

#SF:tests/test_analyse_repository.py
```python
import os
import sys
import tempfile
from datetime import datetime, timezone
from unittest.mock import patch
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scripts._blame import parse_blame_year_counts
from scripts._data_io import (load_fossils, load_history, load_latest_state,
                              save_fossils, save_history, save_latest_state)
from scripts.analyse_repository import (ensure_engine_ready,
                                        get_engine_binary_path,
                                        is_engine_stale)
class TestParseBlameYearCounts:
    def test_single_file_single_author_year(self):
        blame_output = (
            "abc123def4567890123456789012345678901234 1 1 1\n"
            "author Test Author\n"
            "author-time 1704067200\n"
            "filename test.py\n"
            "\tprint('hello world')\n"
        )
        result = parse_blame_year_counts(blame_output)
        year = datetime.fromtimestamp(1704067200, timezone.utc).strftime("%Y")
        assert result == {year: 1}
    def test_multiple_commits_different_years(self):
        blame_output = (
            "abc123def4567890123456789012345678901234 1 1 1\n"
            "author Test Author\n"
            "author-time 1609459200\n"
            "filename test.py\n"
            "\tconst x = 1;\n"
            "def4567890123456789012345678901234567890 2 2 1\n"
            "author Another Author\n"
            "author-time 1704067200\n"
            "filename test.py\n"
            "\tconst y = 2;\n"
        )
        result = parse_blame_year_counts(blame_output)
        year_2021 = datetime.fromtimestamp(1609459200, timezone.utc).strftime("%Y")
        year_2024 = datetime.fromtimestamp(1704067200, timezone.utc).strftime("%Y")
        assert result[year_2021] == 1
        assert result[year_2024] == 1
    def test_lines_attributed_to_correct_year(self):
        blame_output = (
            "abc123def4567890123456789012345678901234 1 1 1\n"
            "author Test Author\n"
            "author-time 1609459200\n"
            "filename test.py\n"
            "\tline one\n"
            "\tline two\n"
            "\tline three\n"
        )
        result = parse_blame_year_counts(blame_output)
        year = datetime.fromtimestamp(1609459200, timezone.utc).strftime("%Y")
        assert result[year] == 3
    def test_empty_output(self):
        result = parse_blame_year_counts("")
        assert result == {}
    def test_invalid_timestamp_ignored(self):
        blame_output = (
            "abc123def4567890123456789012345678901234 1 1 1\n"
            "author Test Author\n"
            "author-time not_a_number\n"
            "filename test.py\n"
            "\tprint('hello')\n"
        )
        result = parse_blame_year_counts(blame_output)
        assert result == {}
    def test_40_and_64_char_hashes(self):
        blame_output = (
            "abc123def4567890123456789012345678901234 1 1 1\n"
            "author Test Author\n"
            "author-time 1704067200\n"
            "filename test.py\n"
            "\tprint('hello')\n"
        )
        result = parse_blame_year_counts(blame_output)
        year = datetime.fromtimestamp(1704067200, timezone.utc).strftime("%Y")
        assert year in result
class TestHistoryAndStateIO:
    def test_history_io(self):
        mock_history = [
            {
                "snapshot_date": "2024-01",
                "commit_hash": "abc1234",
                "composition": {"2020": 100, "2021": 50},
            },
            {
                "snapshot_date": "2024-02",
                "commit_hash": "def5678",
                "composition": {"2020": 100, "2021": 50, "2024": 200},
            },
        ]
        with tempfile.NamedTemporaryFile(mode="w", suffix=".jsonl", delete=False) as f:
            filepath = f.name
        try:
            save_history(filepath, mock_history)
            loaded_history = load_history(filepath)
            assert len(loaded_history) == 2
            assert loaded_history[0]["snapshot_date"] == "2024-01"
            assert loaded_history[0]["composition"] == {"2020": 100, "2021": 50}
            assert loaded_history[1]["snapshot_date"] == "2024-02"
            assert loaded_history[1]["composition"] == {
                "2020": 100,
                "2021": 50,
                "2024": 200,
            }
            assert loaded_history == mock_history
        finally:
            os.unlink(filepath)
    def test_state_io(self):
        mock_commit = "abc1234567890"
        mock_file_compositions = {
            "src/main.py": {"2020": 50, "2021": 20},
            "src/utils.py": {"2019": 10, "2024": 5},
        }
        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
            filepath = f.name
        try:
            save_latest_state(filepath, mock_commit, mock_file_compositions)
            loaded_commit, loaded_compositions = load_latest_state(filepath)
            assert loaded_commit == mock_commit
            assert loaded_compositions == mock_file_compositions
            assert loaded_compositions["src/main.py"] == {"2020": 50, "2021": 20}
        finally:
            os.unlink(filepath)
    def test_file_not_exists(self):
        history = load_history("/nonexistent/path/history.jsonl")
        assert history == []
        commit, comps = load_latest_state("/nonexistent/path/state.json")
        assert commit is None
        assert comps is None
    def test_corrupted_json_returns_empty(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
            f.write("not valid json {")
            filepath = f.name
        try:
            commit, comps = load_latest_state(filepath)
            assert commit is None
            assert comps is None
        finally:
            os.unlink(filepath)
    def test_fossils_io(self):
        mock_fossils = {
            "genesis": {
                "timestamp": 1700000000,
                "file": "README.md",
                "content": "# Test Repo",
                "year": "2023",
                "commit": "abc1234",
                "view_commit": "abc1234567890abcdef",
                "line": 1,
            },
            "survivor": {
                "timestamp": 1700000001,
                "file": "src/main.rs",
                "content": "fn main() {}",
                "year": "2023",
                "commit": "def5678",
                "view_commit": "main",
                "line": 1,
            },
        }
        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
            filepath = f.name
        try:
            save_fossils(filepath, mock_fossils)
            loaded_fossils = load_fossils(filepath)
            assert loaded_fossils == mock_fossils
            assert loaded_fossils["genesis"]["file"] == "README.md"
            assert loaded_fossils["survivor"]["commit"] == "def5678"
        finally:
            os.unlink(filepath)
class TestEngineFreshness:
    def test_binary_missing_is_stale(self):
        assert is_engine_stale("/path/to/nonexistent/engine.exe") is True
    def test_binary_newer_than_sources_is_not_stale(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            engine_dir = os.path.join(temp_dir, "engine")
            os.makedirs(os.path.join(engine_dir, "src"), exist_ok=True)
            source_file = os.path.join(engine_dir, "src", "main.rs")
            with open(source_file, "w", encoding="utf-8") as f:
                f.write("fn main() {}\n")
            binary_file = os.path.join(temp_dir, "engine.exe")
            with open(binary_file, "w", encoding="utf-8") as f:
                f.write("mock binary")
            os.utime(source_file, (1000, 1000))
            os.utime(binary_file, (2000, 2000))
            assert is_engine_stale(binary_file, engine_dir) is False
    def test_source_newer_than_binary_is_stale(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            engine_dir = os.path.join(temp_dir, "engine")
            os.makedirs(os.path.join(engine_dir, "src"), exist_ok=True)
            source_file = os.path.join(engine_dir, "src", "main.rs")
            with open(source_file, "w", encoding="utf-8") as f:
                f.write("fn main() {}\n")
            binary_file = os.path.join(temp_dir, "engine.exe")
            with open(binary_file, "w", encoding="utf-8") as f:
                f.write("mock binary")
            os.utime(binary_file, (1000, 1000))
            os.utime(source_file, (2000, 2000))
            assert is_engine_stale(binary_file, engine_dir) is True
    def test_ensure_engine_ready_builds_when_stale(self):
        with patch("scripts.analyse_repository.is_engine_stale", return_value=True), \
             patch("shutil.which", return_value="/mock/cargo"), \
             patch("subprocess.run") as mock_run:
            binary_path = ensure_engine_ready()
            assert binary_path == get_engine_binary_path()
            assert mock_run.called
            args, _ = mock_run.call_args
            assert args[0][0] == "cargo"
            assert "build" in args[0]
            assert "--release" in args[0]
    def test_ensure_engine_ready_skips_when_fresh(self):
        with patch("scripts.analyse_repository.is_engine_stale", return_value=False), \
             patch("subprocess.run") as mock_run:
            binary_path = ensure_engine_ready()
            assert binary_path == get_engine_binary_path()
            assert not mock_run.called
```
#EF:tests/test_analyse_repository.py

#SF:tests/test_data_integrity.py
```python
import json
from pathlib import Path
import pytest
def test_data_integrity_optimized_schema():
    root_dir = Path(__file__).resolve().parent.parent
    data_dir = root_dir / "public" / "data" / "processed"
    if not data_dir.exists() or len(list(data_dir.glob("*.json"))) == 0:
        data_dir = root_dir / "data" / "processed"
    json_files = list(data_dir.glob("*.json"))
    json_files = [f for f in json_files if f.name != "manifest.json"]
    if len(json_files) == 0:
        pytest.skip(f"No data files found in {data_dir}")
    for json_file in json_files:
        with open(json_file, "r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, dict):
            snapshots = data.get("snapshots", [])
            fossils = data.get("fossils", {})
        else:
            snapshots = data
            fossils = {}
        for snapshot in snapshots:
            assert "total_lines" not in snapshot, (
                f"Error in {json_file.name}: 'total_lines' field should be "
                f"stripped for optimization but was found in {snapshot.get('snapshot_date')}"
            )
            snapshot_date = snapshot.get("snapshot_date")
            if not snapshot_date:
                continue
            snapshot_year = int(snapshot_date[:4])
            composition = snapshot.get("composition", {})
            for year_key in composition.keys():
                year = int(year_key)
                assert year <= snapshot_year, (
                    f"Error in {json_file.name}: Snapshot {snapshot_date} "
                    f"contains impossible future year {year} in composition."
                )
        for fossil_type, fossil_data in fossils.items():
            if not isinstance(fossil_data, dict):
                continue
            if not fossil_data:
                continue
            assert (
                "year" in fossil_data
            ), f"Error in {json_file.name}: Fossil '{fossil_type}' missing 'year' field"
            assert (
                "content" in fossil_data
            ), f"Error in {json_file.name}: Fossil '{fossil_type}' missing 'content' field"
            assert (
                "file" in fossil_data
            ), f"Error in {json_file.name}: Fossil '{fossil_type}' missing 'file' field"
            assert (
                "commit" in fossil_data
            ), f"Error in {json_file.name}: Fossil '{fossil_type}' missing 'commit' field"
            assert (
                "line" in fossil_data
            ), f"Error in {json_file.name}: Fossil '{fossil_type}' missing 'line' field"
def test_frontend_assets_modular_and_vendored():
    root_dir = Path(__file__).resolve().parent.parent
    public_dir = root_dir / "public"
    vendor_d3 = public_dir / "vendor" / "d3.v7.min.js"
    assert vendor_d3.is_file(), f"Missing vendored D3 library at {vendor_d3}"
    assert vendor_d3.stat().st_size > 100_000, "Vendored D3 file appears truncated"
    index_html = (public_dir / "index.html").read_text(encoding="utf-8")
    assert 'src="vendor/d3.v7.min.js"' in index_html, "index.html must load vendored D3 from vendor/"
    assert "https://d3js.org/d3.v7.min.js" not in index_html, "index.html must not depend on CDN D3"
    assert '<script type="module" src="app.js"></script>' in index_html, (
        "index.html must load app.js as an ES6 module"
    )
    for mod_name in ["api.js", "chart.js", "ui.js", "app.js"]:
        mod_path = public_dir / mod_name
        assert mod_path.is_file(), f"Missing ES6 module in public: {mod_name}"
        assert mod_path.stat().st_size > 0, f"Module {mod_name} is empty"
    app_js = (public_dir / "app.js").read_text(encoding="utf-8")
    ui_js = (public_dir / "ui.js").read_text(encoding="utf-8")
    assert "__WEB3FORM_ACCESS_KEY__" not in app_js, "app.js must not contain Web3Forms key placeholder"
    assert "__WEB3FORM_ACCESS_KEY__" not in ui_js, "ui.js must not contain Web3Forms key placeholder"
    assert "api.web3forms.com" not in app_js, "app.js must not reference Web3Forms"
    assert "api.web3forms.com" not in ui_js, "ui.js must not reference Web3Forms"
    assert "https://github.com/Asifdotexe/Theseus/issues/new" in ui_js, (
        "ui.js must direct repo requests to pre-filled GitHub issue template"
    )
def test_cloudflare_static_asset_isolation():
    root_dir = Path(__file__).resolve().parent.parent
    public_dir = root_dir / "public"
    wrangler_path = root_dir / "wrangler.jsonc"
    assert wrangler_path.is_file(), "Missing wrangler.jsonc configuration file"
    wrangler_text = wrangler_path.read_text(encoding="utf-8")
    wrangler_clean = "\n".join(
        line for line in wrangler_text.splitlines() if not line.strip().startswith("//")
    )
    wrangler_data = json.loads(wrangler_clean)
    assert wrangler_data.get("assets", {}).get("directory") == "public", (
        "wrangler.jsonc must point assets.directory exclusively to 'public'"
    )
    assert (public_dir / "index.html").is_file()
    assert (public_dir / "style.css").is_file()
    assert (public_dir / "manifest.json").is_file()
    assert (public_dir / "robots.txt").is_file()
    assert (public_dir / "sitemap.xml").is_file()
    assert (public_dir / "theseus.config.json").is_file()
    assert (public_dir / "vendor" / "d3.v7.min.js").is_file()
    for mod in ["api.js", "chart.js", "ui.js", "app.js"]:
        assert (public_dir / mod).is_file(), f"Missing ES6 module in public: {mod}"
    public_processed = public_dir / "data" / "processed"
    assert public_processed.is_dir()
    assert len(list(public_processed.glob("*.json"))) > 0
    internal_paths = [
        public_dir / "Cargo.toml",
        public_dir / "Cargo.lock",
        public_dir / "poetry.lock",
        public_dir / "pyproject.toml",
        public_dir / "engine",
        public_dir / "scripts",
        public_dir / "tests",
        public_dir / "data" / "raw",
        public_dir / "data" / "state",
        public_dir / "data" / ".status",
    ]
    for path in internal_paths:
        assert not path.exists(), f"Security leak: internal path found inside public directory: {path}"
if __name__ == "__main__":
    test_data_integrity_optimized_schema()
    test_frontend_assets_modular_and_vendored()
    test_cloudflare_static_asset_isolation()
    print("All data integrity, asset, and isolation checks passed!")
```
#EF:tests/test_data_integrity.py

#SF:tests/test_run_pipeline.py
```python
import json
import os
import sys
import tempfile
from unittest.mock import patch
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scripts.run_pipeline import run_pipeline
def test_run_pipeline_no_repositories():
    with patch("scripts.run_pipeline.load_config", return_value={"repositories": []}):
        failed = run_pipeline()
        assert failed is True
def test_run_pipeline_unknown_repository():
    config = {
        "repositories": [{"name": "known-repo", "repo": "owner/known-repo"}]
    }
    with patch("scripts.run_pipeline.load_config", return_value=config):
        failed = run_pipeline(repo="nonexistent-repo")
        assert failed is True
def test_run_pipeline_success_flow():
    with tempfile.TemporaryDirectory() as temp_dir:
        config = {
            "dataDir": temp_dir,
            "repositories": [{"name": "test-repo", "repo": "owner/test-repo"}],
        }
        def fake_process_repository(_slug, data_dir, _reprocess=None):
            fossils_data = {
                "genesis": {
                    "commit": "abc1234",
                    "file": "README.md",
                    "content": "# Test Repo",
                    "year": "2020",
                    "line": 1,
                },
                "survivor": {
                    "commit": "def5678",
                    "file": "main.py",
                    "content": "print('hello')",
                    "year": "2022",
                    "line": 1,
                },
            }
            raw_dir = os.path.join(data_dir, "raw")
            os.makedirs(raw_dir, exist_ok=True)
            with open(os.path.join(raw_dir, "test-repo_fossils.json"), "w", encoding="utf-8") as f:
                json.dump(fossils_data, f)
        with patch("scripts.run_pipeline.load_config", return_value=config), \
             patch("scripts.run_pipeline.process_repository", side_effect=fake_process_repository), \
             patch("scripts.run_pipeline.run_cleanup", return_value=[]):
            failed = run_pipeline(repo="test-repo")
            assert failed is False
def test_run_pipeline_missing_fossils_fails():
    with tempfile.TemporaryDirectory() as temp_dir:
        config = {
            "dataDir": temp_dir,
            "repositories": [{"name": "test-repo", "repo": "owner/test-repo"}],
        }
        with patch("scripts.run_pipeline.load_config", return_value=config), \
             patch("scripts.run_pipeline.process_repository", return_value=None), \
             patch("scripts.run_pipeline.run_cleanup", return_value=[]):
            failed = run_pipeline(repo="test-repo")
            assert failed is True
```
#EF:tests/test_run_pipeline.py

#SF:tests/test_truthset_benchmark.py
```python
import os
import platform
import sys
import tempfile
import time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import socket
import pytest
from scripts._data_io import load_fossils, load_history, load_latest_state
from scripts._utils import remove_path
from scripts.analyse_repository import ensure_engine_ready, process_repository
TRUTHSET_REPO = "Asifdotexe/SentimentScoringModel"
TRUTHSET_NAME = "SentimentScoringModel"
EXPECTED_SNAPSHOT = {
    "snapshot_date": "2024-06",
    "commit_hash": "a9842e14ad073730d88d9cdd5603e857b56be74e",
    "composition": {"2024": 258279},
}
EXPECTED_GENESIS = {
    "commit": "9c7ade5",
    "file": "README.md",
    "content": "# nlp-sentimental-analysis-on-amazon-reviews",
    "year": "2024",
    "line": 1,
}
EXPECTED_SURVIVOR = {
    "commit": "c7cc4e0",
    "file": ".gitattributes",
    "content": "Office_Products_5.json filter=lfs diff=lfs merge=lfs -text",
    "year": "2024",
    "line": 1,
}
def test_sentiment_scoring_model_truthset_and_benchmark():
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if platform.system() == "Windows":
        binary_path = os.path.join(repo_root, "engine", "target", "release", "engine.exe")
    else:
        binary_path = os.path.join(repo_root, "engine", "target", "release", "engine")
    if not os.path.isfile(binary_path):
        pytest.skip(f"Release engine binary not found at {binary_path}. Run 'cargo build --release' first.")
    try:
        with socket.create_connection(("github.com", 443), timeout=3):
            pass
    except OSError:
        pytest.skip("Network connection to github.com unavailable; skipping truthset benchmark.")
    ensure_engine_ready()
    temp_dir = tempfile.mkdtemp(prefix="theseus_benchmark_")
    try:
        start_time = time.perf_counter()
        process_repository(TRUTHSET_REPO, temp_dir)
        elapsed = time.perf_counter() - start_time
        print(f"\n[BENCHMARK] SentimentScoringModel analyzed in {elapsed:.2f}s")
        history_file = os.path.join(temp_dir, "raw", f"{TRUTHSET_NAME}_history.jsonl")
        assert os.path.exists(history_file), f"Missing history file at {history_file}"
        snapshots = load_history(history_file)
        assert len(snapshots) == 1, f"Expected 1 snapshot, got {len(snapshots)}"
        actual_snap = snapshots[0]
        assert actual_snap["snapshot_date"] == EXPECTED_SNAPSHOT["snapshot_date"]
        assert actual_snap["commit_hash"] == EXPECTED_SNAPSHOT["commit_hash"]
        assert actual_snap["composition"] == EXPECTED_SNAPSHOT["composition"]
        fossil_file = os.path.join(temp_dir, "raw", f"{TRUTHSET_NAME}_fossils.json")
        assert os.path.exists(fossil_file), f"Missing fossils file at {fossil_file}"
        fossils = load_fossils(fossil_file)
        genesis = fossils.get("genesis", {})
        assert genesis["commit"] == EXPECTED_GENESIS["commit"]
        assert genesis["file"] == EXPECTED_GENESIS["file"]
        assert genesis["content"] == EXPECTED_GENESIS["content"]
        assert genesis["year"] == EXPECTED_GENESIS["year"]
        assert genesis["line"] == EXPECTED_GENESIS["line"]
        survivor = fossils.get("survivor", {})
        assert survivor["commit"] == EXPECTED_SURVIVOR["commit"]
        assert survivor["file"] == EXPECTED_SURVIVOR["file"]
        assert survivor["content"] == EXPECTED_SURVIVOR["content"]
        assert survivor["year"] == EXPECTED_SURVIVOR["year"]
        assert survivor["line"] == EXPECTED_SURVIVOR["line"]
        state_file = os.path.join(temp_dir, "state", f"{TRUTHSET_NAME}_state.json")
        assert os.path.exists(state_file), f"Missing state file at {state_file}"
        commit_hash, file_comps = load_latest_state(state_file)
        assert commit_hash == EXPECTED_SNAPSHOT["commit_hash"]
        assert isinstance(file_comps, dict)
        assert len(file_comps) == 19
        assert elapsed < 60.0, f"Benchmark latency regression: took {elapsed:.2f}s (>60s)"
    finally:
        remove_path(temp_dir)
```
#EF:tests/test_truthset_benchmark.py

#SF:theseus.config.json
```json
{
  "dataDir": "data",
  "globalMilestones": [
    {
      "date": "2022-12",
      "title": "ChatGPT Released",
      "description": "OpenAI releases ChatGPT to the public, marking a major milestone in AI coding tools."
    }
  ],
  "repositories": [
    {
      "name": "langchain",
      "description": "Framework for developing LLM-driven applications and agents.",
      "repo": "langchain-ai/langchain",
      "milestones": [
        {
          "date": "2023-12",
          "title": "LangChain v0.1",
          "description": "First stable architecture release with standardized core components."
        },
        {
          "date": "2025-10",
          "title": "LangChain v1.0 (The Pruning)",
          "description": "Legacy code moved to langchain-classic for a leaner, faster core."
        }
      ]
    },
    {
      "name": "react",
      "description": "Component-based JavaScript library for building user interfaces.",
      "repo": "facebook/react",
      "milestones": [
        {
          "date": "2013-05",
          "title": "React open sourced",
          "description": "Public release of React at JSConf 2013."
        },
        {
          "date": "2017-09",
          "title": "React rebuilt from scratch",
          "description": "React 16 rewrite for better performance."
        },
        {
          "date": "2019-02",
          "title": "Hooks changed everything",
          "description": "Introduced Hooks for state management without classes."
        },
        {
          "date": "2024-12",
          "title": "React 19 major update",
          "description": "Added Server Components and new form handling."
        }
      ]
    },
    {
      "name": "numpy",
      "description": "The fundamental package for scientific computing in Python.",
      "repo": "numpy/numpy",
      "milestones": [
        {
          "date": "2005-09",
          "title": "NumPy is born",
          "description": "Created by merging Numeric and Numarray."
        },
        {
          "date": "2013-04",
          "title": "Python 2 & 3 unified",
          "description": "Unified support for Python 2 and 3."
        },
        {
          "date": "2024-06",
          "title": "NumPy 2.0 released",
          "description": "NumPy 2.0: Major update with new dtype system."
        }
      ]
    },
    {
      "name": "zed",
      "description": "High-performance, GPU-accelerated code editor for teamwork.",
      "repo": "zed-industries/zed",
      "milestones": [
        {
          "date": "2023-12",
          "title": "GPUI2 Transition and Open Sourced",
          "description": "Major rewrite of the UI framework for 120 FPS performance and The Zed source code is made available to the public."
        }
      ]
    },
    {
      "name": "claude-code",
      "description": "Claude's agentic CLI tool for local coding tasks.",
      "repo": "anthropics/claude-code",
      "milestones": [
        {
          "date": "2025-05",
          "title": "Official v1.0 Launch",
          "description": "General availability alongside the Claude 4 model family."
        },
        {
          "date": "2025-09",
          "title": "v2.0 Major Overhaul",
          "description": "Foundational rewrite with terminal-first architecture."
        },
        {
          "date": "2026-03",
          "title": "Source Code Leak (v2.1.88)",
          "description": "Accidental exposure of source code via npm map files."
        }
      ]
    },
    {
      "name": "fastapi",
      "repo": "fastapi/fastapi",
      "description": "FastAPI web framework",
      "milestones": []
    }
  ]
}
```
#EF:theseus.config.json
