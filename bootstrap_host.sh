#!/usr/bin/env bash

set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BACKEND_DIR="$ROOT_DIR/backend"
FRONTEND_DIR="$ROOT_DIR/frontend"
BACKEND_VENV="$BACKEND_DIR/.venv"
BACKEND_PYTHON="$BACKEND_VENV/bin/python"
BACKEND_PIP="$BACKEND_VENV/bin/pip"
COMPILED_INDEX="$BACKEND_DIR/data/compiled/index.json"

FORCE_DATA_REBUILD=0
SKIP_FRONTEND_BUILD=0

usage() {
  cat <<'EOF'
Usage: ./bootstrap_host.sh [options]

Options:
  --rebuild-data         Force backend fetch + compile + index
  --skip-frontend-build  Install frontend deps but skip npm run build
  -h, --help             Show this help

Default behavior:
  - creates backend .venv if missing
  - installs backend requirements
  - initializes backend data only if compiled index is missing
  - installs frontend dependencies
  - builds frontend
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --rebuild-data)
      FORCE_DATA_REBUILD=1
      shift
      ;;
    --skip-frontend-build)
      SKIP_FRONTEND_BUILD=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "[bootstrap] unknown argument: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

echo "[bootstrap] repo: $ROOT_DIR"

if [[ ! -d "$BACKEND_VENV" ]]; then
  echo "[bootstrap] creating backend virtualenv"
  python3 -m venv "$BACKEND_VENV"
fi

echo "[bootstrap] installing backend requirements"
"$BACKEND_PIP" install -r "$BACKEND_DIR/requirements.txt"

if [[ $FORCE_DATA_REBUILD -eq 1 || ! -f "$COMPILED_INDEX" ]]; then
  echo "[bootstrap] building backend data cache"
  (
    cd "$BACKEND_DIR"
    "$BACKEND_PYTHON" -m botc_data.cli.main fetch
    "$BACKEND_PYTHON" -m botc_data.cli.main compile --all
    "$BACKEND_PYTHON" -m botc_data.cli.main index
  )
else
  echo "[bootstrap] backend data already present: $COMPILED_INDEX"
fi

echo "[bootstrap] installing frontend dependencies"
(cd "$FRONTEND_DIR" && npm install)

if [[ $SKIP_FRONTEND_BUILD -eq 0 ]]; then
  echo "[bootstrap] building frontend"
  (cd "$FRONTEND_DIR" && npm run build)
else
  echo "[bootstrap] skipping frontend build"
fi

echo "[bootstrap] done"
