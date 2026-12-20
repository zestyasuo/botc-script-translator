from __future__ import annotations
from pathlib import Path
from typing import Dict, Any, List
import requests

from botc_data.utils.paths import project_root
from botc_data.io.fs import ensure_dir, write_json_canonical, read_json_info
from botc_data.sources.wiki import get_character_data_from_wiki
from botc_data.consts import (
    KV_RU_URL,
    CHAR_INFO_URL,
    WIKI_INFO_ROLES_URL,
    RELEASE_ROLES_URL,
    RELEASE_JINXES_URL,
    RELEASE_NIGHTSHEET_URL,
)

TIMEOUT = 15  # секунд

def _meta_dir() -> Path:
    root = project_root()
    meta = root / "data" / "raw" / "meta"
    ensure_dir(meta)
    return meta

def _download_json(url: str) -> Any:
    resp = requests.get(url, timeout=TIMEOUT)
    resp.raise_for_status()
    return resp.json()

def _save_if_missing(target: Path, loader) -> bool:
    """
    Если файла нет — получить данные через loader() и сохранить.
    Возвращает True, если файл был создан.
    """
    if target.exists():
        return False
    data = loader()
    write_json_canonical(target, data)
    return True

def download_data():
    print("Start download data")
    meta = _meta_dir()
    release_dir = project_root() / "data" / "raw" / "release"
    ensure_dir(release_dir)
    targets = [
        (meta / "kv_RU.json",           lambda: _download_json(KV_RU_URL)),
        (meta / "charInfo.json",        lambda: _download_json(CHAR_INFO_URL)),
        (meta / "wikiRolesInfo.json",   lambda: _download_json(WIKI_INFO_ROLES_URL)),
        (release_dir / "roles.json",    lambda: _download_json(RELEASE_ROLES_URL)),
        (release_dir / "jinxes.json",   lambda: _download_json(RELEASE_JINXES_URL)),
        (release_dir / "nightsheet.json", lambda: _download_json(RELEASE_NIGHTSHEET_URL)),
    ]
    print("[fetch] Start download data →", meta)
    created = 0
    for path, loader in targets:
        if _save_if_missing(path, loader):
            print(f"[fetch] downloaded: {path.name}")
            created += 1
        else:
            print(f"[fetch] exists:     {path.name}")
    wiki_info_path = meta / "wikiInfo.json"
    if wiki_info_path.exists():
        print("[fetch] exists:     wikiInfo.json")
        return
    from botc_data.core.roles import OFFICIAL_ROLES
    OFFICIAL_ROLES.reload_if_stale()

    print("[fetch] building:   wikiInfo.json (from OFFICIAL_ROLES)")

    roles_map = read_json_info(meta / "wikiRolesInfo.json") or {}
    result: List[Dict[str, Any]] = []

    with requests.Session() as sess:
        for role_id in OFFICIAL_ROLES:
            try:
                data = get_character_data_from_wiki(role_id, roles_map, session=sess)
            except Exception as e:
                print(f"[fetch] WARN: wiki parse failed for '{role_id}': {e}")
                data = None
            if data is not None:
                result.append(data)

    write_json_canonical(wiki_info_path, result)
    print(f"[fetch] built:      wikiInfo.json ({len(result)} items)")


