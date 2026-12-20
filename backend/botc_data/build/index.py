from __future__ import annotations
from botc_data.transform.map import getObjectById

def extractCommonInfo(engWikiData):
    return [
        getObjectById("dawn", engWikiData),
        getObjectById("demoninfo", engWikiData),
        getObjectById("minioninfo", engWikiData),
        getObjectById("dusk", engWikiData)
    ]

# botc_data/build/index.py

from pathlib import Path
from typing import Dict, Any, List

from botc_data.io.fs import (
    project_root,
    read_json_if_exists,
    write_json_canonical,
    ensure_dir,
)


def _compiled_dir() -> Path:
    return project_root() / "data" / "compiled" / "characters"


def _index_path() -> Path:
    return project_root() / "data" / "compiled" / "index.json"


def build_index() -> Dict[str, Any]:
    """
    Собрать index.json из всех файлов в compiled/characters.

    Формат:
    {
      "count": N,
      "characters": {
         "<id>": {
             "id": "...",
             "name": "...",
             "ability": "...",
             ...
         },
         ...
      }
    }
    """
    compiled_dir = _compiled_dir()
    ensure_dir(compiled_dir)

    all_chars: Dict[str, Any] = {}
    for path in sorted(compiled_dir.glob("*.json")):
        obj = read_json_if_exists(path)
        if not isinstance(obj, dict):
            continue
        cid = obj.get("id") or path.stem
        all_chars[cid] = obj

    index_obj: Dict[str, Any] = {
        "count": len(all_chars),
        "characters": all_chars,
    }

    out_path = _index_path()
    ensure_dir(out_path.parent)
    write_json_canonical(out_path, index_obj)
    return index_obj