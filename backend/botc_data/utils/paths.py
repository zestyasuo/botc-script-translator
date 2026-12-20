# botc_data/utils/paths.py
from __future__ import annotations
from pathlib import Path

def project_root() -> Path:
    # корень = репозиторий, где лежит пакет botc_data/
    # поднимаемся от текущего файла 2 уровня вверх: .../backend/botc_data/utils/paths.py
    return Path(__file__).resolve().parents[2]

def ensure_dir(p: Path) -> None:
    p.mkdir(parents=True, exist_ok=True)
