from pathlib import Path
from typing import Any, Dict, List, Optional, Union

from botc_data.io.fs import project_root, read_json_if_exists
from botc_data.consts import ROLE_PREFIX
from botc_data.utils.jinxes import dedupe_script_jinxes


def _compiled_dir() -> Path:
    return project_root() / "data" / "compiled" / "characters"


def _index_path() -> Path:
    return project_root() / "data" / "compiled" / "index.json"


def _load_from_index(slug: str) -> Optional[Dict[str, Any]]:
    """Пробуем достать роль из index.json (если есть)."""
    idx = read_json_if_exists(_index_path())
    if not isinstance(idx, dict):
        return None
    chars = idx.get("characters")
    if isinstance(chars, dict):
        obj = chars.get(slug)
        if isinstance(obj, dict):
            return obj
    return None


def _load_from_compiled_file(slug: str) -> Optional[Dict[str, Any]]:
    """Фолбэк: читаем напрямую compiled/characters/<slug>.json (имя БЕЗ префикса)."""
    p = _compiled_dir() / f"{slug}.json"
    obj = read_json_if_exists(p)
    return obj if isinstance(obj, dict) else None


def _normalize_input_item(item: Any) -> Optional[str]:
    """
    Возвращает slug (id без префикса) или None:
    - строка -> строка
    - объект с id != "_meta" -> id
    - иначе None
    """
    if isinstance(item, str):
        return item
    if isinstance(item, dict):
        cid = item.get("id")
        if isinstance(cid, str) and cid != "_meta":
            return cid
    return None


def getTranslatedInfo(input_data: List[Any]) -> List[Dict[str, Any]]:
    """
    Трансформирует скрипт:
    - '_meta' элементы пропускает «как есть»
    - для остальных ищет персонажей:
        1) сначала в index.json
        2) если индекса нет/нет записи — по файлу compiled/characters/<slug>.json
    - внутренняя id у найденной роли уже содержит префикс ROLE_PREFIX
    """
    result: List[Dict[str, Any]] = []
    for item in input_data:
        # _meta — без изменений
        if isinstance(item, dict) and item.get("id") == "_meta":
            result.append(item)
            continue

        slug = _normalize_input_item(item)
        if not slug:
            continue

        found = _load_from_index(slug) or _load_from_compiled_file(slug)
        if not found:
            continue

        # На всякий случай убеждаемся, что id внутри уже с префиксом
        rid = str(found.get("id", ""))
        if not rid.startswith(ROLE_PREFIX):
            found = dict(found)
            found["id"] = f"{ROLE_PREFIX}{slug}"

        result.append(found)

    return dedupe_script_jinxes(result)

def translate_file(in_path: Union[str, Path]) -> List[Dict[str, Any]]:
    data = read_json_if_exists(Path(in_path))
    if not isinstance(data, list):
        return []
    return getTranslatedInfo(data)
