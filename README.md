# BOTC Script Translator

A community tool for translating Blood on the Clocktower scripts into Russian
and preparing player sheets for print. You can import script JSON, build a
script from character IDs, preview the result, and export JSON or print layouts.

**[Open the translator](https://botc.lordjordon.ru/)**

## How it works

- The **SvelteKit frontend** handles import, editing, printable sheets, and JSON export.
- The **Python backend** fetches upstream character data into a local cache. Its CLI compiles localized records, builds the role index, and checks entries. The Flask API uses the index to translate uploaded scripts.

## Run locally

Use Python 3 and Node.js 20 or later. From the repository root, initialize the
backend cache and install frontend dependencies.

```sh
./bootstrap_host.sh
```

In one terminal, start the API.

```sh
cd backend
.venv/bin/python -m botc_data.app
```

In a second terminal, start the frontend from the repository root.

```sh
cd frontend
BOTC_BACKEND_URL=http://127.0.0.1:5000/api npm run dev
```

Open the address printed by Vite. See the [backend CLI reference](backend/README.md)
for the individual fetch, compile, index, and translation commands.

## Game data

This repository contains the translation and layout tooling. The bootstrap step
fetches upstream data for local use. Downloaded datasets, generated output, and
local translation overlays are stored outside version control. The hosted demo
may include additional translation overrides. Blood on the Clocktower game
resources come from their respective upstream providers.
