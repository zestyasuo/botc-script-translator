# Backend CLI

`backend/botc_data` is the data pipeline and API layer for the project.

It does three main jobs:

1. downloads and caches source data into `data/raw`
2. builds translated role files into `data/compiled`
3. serves/returns JSON that matches the BOTC script schema closely enough for `botc.app`

## Prerequisites

- Python 3
- virtualenv at `backend/.venv` or another Python environment with `requirements.txt` installed

Create the environment and install dependencies:

```bash
cd backend
python3 -m venv .venv
./.venv/bin/pip install -r requirements.txt
```

## Tool Initialization

If `backend/data` was deleted or you are setting up the tool from scratch, run:

```bash
cd backend
./.venv/bin/python -m botc_data.cli.main fetch
./.venv/bin/python -m botc_data.cli.main compile --all
./.venv/bin/python -m botc_data.cli.main index
```

This does the following:

- `fetch`: downloads and caches upstream data into `data/raw/meta` and `data/raw/release`
- `compile --all`: merges cached source data, local translations, and patch overlays into `data/compiled/characters`
- `index`: builds `data/compiled/index.json`

Important:

- `fetch` is the only step that needs network access
- `compile --all` and `index` should be run sequentially
- runtime API uses local cached files, not live upstream requests

From repo root you can also run the host bootstrap script:

```bash
./bootstrap_host.sh
```

It creates `backend/.venv`, installs backend requirements, initializes missing backend data, installs frontend dependencies, and builds the frontend on the host machine.

## Commands

### Fetch

```bash
./.venv/bin/python -m botc_data.cli.main fetch
```

Downloads upstream data used by the tool:

- release data: `roles.json`, `jinxes.json`, `nightsheet.json`
- legacy/meta inputs used by the translation pipeline

### Compile

Compile one role:

```bash
./.venv/bin/python -m botc_data.cli.main compile --id widow
```

Compile all roles:

```bash
./.venv/bin/python -m botc_data.cli.main compile --all
```

### Index

```bash
./.venv/bin/python -m botc_data.cli.main index
```

Builds `data/compiled/index.json` from compiled role files.

### Translate

Translate a script JSON file using compiled local data:

```bash
./.venv/bin/python -m botc_data.cli.main translate input.json
```

Or:

```bash
./.venv/bin/python -m botc_data.cli.main translate --in input.json --out output.json
```

### Patch

Create a patch template for a role:

```bash
./.venv/bin/python -m botc_data.cli.main patch --id widow
```

Patch files are stored in:

- `static_data/patches/characters/<role>.json`

Patch values set to `null` are ignored during compile.

### Lint

Check one role:

```bash
./.venv/bin/python -m botc_data.cli.main lint --id widow
```

Check all roles:

```bash
./.venv/bin/python -m botc_data.cli.main lint --all
```

Save report to CSV:

```bash
./.venv/bin/python -m botc_data.cli.main lint --all --out lint.csv
```

Add a persistent ignore for one role:

```bash
./.venv/bin/python -m botc_data.cli.main lint --id widow --ignore reminders:REM_COUNT_MISMATCH
```

Lint ignores are stored in:

- `static_data/patches/lint/lint-ignore.json`

## API

Run the backend API locally:

```bash
cd backend
./.venv/bin/python -m botc_data.app
```

Main endpoints:

- `POST /api/translate`
- `GET /api/source/characters`
- `GET /api/source/characters/<id>`
- `POST /api/source/script`
- `GET /api/ping`

## Data Directories

### Generated / cached

- `data/raw/meta`
- `data/raw/release`
- `data/compiled/characters`
- `data/compiled/index.json`

### Static / committed

- `static_data/patches/characters`
- `static_data/patches/lint/lint-ignore.json`

## Current Data Rules

- official role icons come from `https://release.botc.app/resources/characters/`
- compiled `image` may be either a single URL or an array of URLs
- `firstNight` and `otherNight` are restored from official `nightsheet`
- `team` may include `loric`
- mirrored `jinx` pairs are deduplicated only in script-specific responses, not in the compiled catalog
