from __future__ import annotations
from typing import Dict, Any, List, Iterable, Optional, Tuple
from pathlib import Path
import re
from urllib.parse import urlparse

from botc_data.io.fs import (
    project_root,
    read_json_if_exists,
)
from botc_data.transform.service import _load_from_index, _load_from_compiled_file  # уже есть

_ENG_WORD = re.compile(r"[A-Za-z]{3,}")
# Разрешим базовую пунктуацию, пробелы, цифры, длинные тире/многоточие
_ALLOWED = (
    r"A-Za-zА-Яа-яЁё"      # латиница + кириллица
    r"0-9"                 # цифры
    r"\s"                  # пробелы/переводы строк (после _norm останутся обычные)
    r"\.\,\!\?\;\:\-\"\'"  # базовая пунктуация
    r"\(\)\[\]\{\}"        # скобки
    r"\/\\\|\@\#\$\%\^\&\*\+\=\<\>\~\`"  # спецсимволы, включая '*'
    r"–—…"                 # длинные тире и многоточие
    r"✳•"                  # дополнительные маркеры, встречающиеся в текстах
    r"«»„“”"  
    r"_"
)
_WEIRD_CHAR = re.compile(fr"[^{_ALLOWED}]")

_REQUIRED = ("id", "name", "team", "ability")
_TEXT_KEYS = ("name", "ability", "firstNightReminder", "otherNightReminder", "flavor")
_LIST_TEXT_KEYS = ("reminders", "remindersGlobal")
_MAX_LEN = 500
_ALLOWED_TEAMS = {"townsfolk", "outsider", "minion", "demon", "traveller", "fabled", "loric"}

# reason-коды (стабильные, короткие)
R_MISSING_REQ   = "MISSING_REQUIRED"
R_IMG_INVALID   = "IMAGE_INVALID"
R_TEAM_INVALID  = "TEAM_INVALID"
R_NIGHT_INVALID = "NIGHT_ORDER_INVALID"
R_JINX_INVALID  = "JINXES_INVALID"
R_ENG_IN_TEXT   = "ENG_IN_TEXT"
R_WEIRD_CHAR    = "WEIRD_CHAR"
R_TOO_LONG      = "TOO_LONG"

# дефолтная серьёзность по reason-коду
REASON_SEVERITY = {
    R_MISSING_REQ: "error",
    R_IMG_INVALID: "warn",
    R_TEAM_INVALID: "error",
    R_NIGHT_INVALID: "warn",
    R_JINX_INVALID: "warn",
    R_ENG_IN_TEXT: "warn",
    R_WEIRD_CHAR:  "warn",
    R_TOO_LONG:    "warn",
}

R_REM_COUNT_MISMATCH = "REM_COUNT_MISMATCH"

REASON_SEVERITY[R_REM_COUNT_MISMATCH] = "warn"

# --- charInfo cache (id -> obj) ---
_CHARINFO_BY_ID: Dict[str, Dict[str, Any]] | None = None

def _load_charinfo_map() -> Dict[str, Dict[str, Any]]:
    """Лениво загрузить data/raw/meta/charInfo.json и построить map {id -> obj}."""
    from botc_data.io.fs import project_root, read_json_if_exists
    global _CHARINFO_BY_ID
    if _CHARINFO_BY_ID is not None:
        return _CHARINFO_BY_ID
    p = project_root() / "data" / "raw" / "meta" / "charInfo.json"
    data = read_json_if_exists(p)
    m: Dict[str, Dict[str, Any]] = {}
    if isinstance(data, list):
        for it in data:
            if isinstance(it, dict) and isinstance(it.get("id"), str):
                m[it["id"]] = it
    _CHARINFO_BY_ID = m
    return m

def _role_slug_from_id(rid: str) -> str:
    """Снять префикс (например, translated_) и вернуть slug. Префикс берём из consts. Если нет — вернуть rid как есть."""
    try:
        from botc_data.consts import ROLE_PREFIX  # безопасный импорт
        if isinstance(ROLE_PREFIX, str) and rid.startswith(ROLE_PREFIX):
            return rid[len(ROLE_PREFIX):]
    except Exception:
        pass
    return rid

def load_lint_ignore() -> Dict[str, Dict[str, list]]:
    """
    Формат static_data/patches/lint/lint-ignore.json:
    {
      "translated_madhatter": {
        "flavor": ["ENG_IN_TEXT", "WEIRD_CHAR"]
      }
    }
    """
    from botc_data.io.fs import project_root, read_json_if_exists
    path = project_root() / "static_data" / "patches" / "lint" / "lint-ignore.json"
    data = read_json_if_exists(path)
    return data if isinstance(data, dict) else {}

def _norm(s: str) -> str:
    # заменяем неразрывные пробелы на обычные и схлопываем пробелы
    return " ".join((s or "").replace("\u00A0", " ").replace("\u202F", " ").split())

def _yield_texts(role: Dict[str, Any]) -> Iterable[Tuple[str, str]]:
    for k in _TEXT_KEYS:
        v = role.get(k)
        if isinstance(v, str):
            yield (k, v)
    for lk in _LIST_TEXT_KEYS:
        vv = role.get(lk)
        if isinstance(vv, list):
            for i, it in enumerate(vv):
                if isinstance(it, str):
                    yield (f"{lk}[{i}]", it)


def _is_http_url(value: str) -> bool:
    if not isinstance(value, str) or not value:
        return False
    parsed = urlparse(value)
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def _validate_image_field(image: Any) -> Optional[str]:
    if isinstance(image, str):
        return None if _is_http_url(image) else "image must be a valid http(s) URL"

    if isinstance(image, list):
        if not (1 <= len(image) <= 3):
            return "image array must contain 1 to 3 URLs"
        if not all(isinstance(item, str) and _is_http_url(item) for item in image):
            return "image array must contain only valid http(s) URLs"
        return None

    return "image must be a URL string or an array of 1 to 3 URLs"


def _validate_jinxes_field(jinxes: Any) -> Optional[str]:
    if jinxes is None:
        return None
    if not isinstance(jinxes, list):
        return "jinxes must be an array"

    for index, jinx in enumerate(jinxes):
        if not isinstance(jinx, dict):
            return f"jinxes[{index}] must be an object"
        other_id = jinx.get("id")
        if not isinstance(other_id, str) or not other_id.strip():
            return f"jinxes[{index}].id must be a non-empty string"
        if "reason" in jinx and jinx["reason"] is not None and not isinstance(jinx["reason"], str):
            return f"jinxes[{index}].reason must be a string"
        if "text" in jinx and jinx["text"] is not None and not isinstance(jinx["text"], str):
            return f"jinxes[{index}].text must be a string"
        if "note" in jinx and jinx["note"] is not None and not isinstance(jinx["note"], str):
            return f"jinxes[{index}].note must be a string"

    return None


def lint_character(
        role: Dict[str, Any],
        *,
        ignore: Optional[Dict[str, Dict[str, list]]] = None
        ) -> List[Dict[str, str]]:
    """
    Проверяет один объект персонажа.
    Возвращает список issues: {id, field, severity, message}
    """
    issues: List[Dict[str, str]] = []
    rid = (role.get("id") or "").strip() or "<unknown>"
    ignore = ignore or {}

    def is_ignored(field: str, reason: str) -> bool:
        """
        Игнор точечно: по роли rid, по полю, по reason-коду.
        """
        by_role = ignore.get(rid)
        if not isinstance(by_role, dict):
            return False
        reasons = by_role.get(field)
        return isinstance(reasons, list) and reason in reasons


    def add(field: str, reason: str, message: str, severity: Optional[str] = None):
        if is_ignored(field, reason):
            return
        sev = severity or REASON_SEVERITY.get(reason, "warn")
        issues.append({
            "id": rid,
            "field": field,
            "reason": reason,
            "severity": sev,
            "message": message
        })

    # 1) обязательные поля
    for req in _REQUIRED:
        v = role.get(req)
        if v is None or (isinstance(v, str) and not v.strip()):
            add(req, R_MISSING_REQ, "missing required field", "error")

    # 2) наличие и валидность image
    img = role.get("image")
    image_error = _validate_image_field(img)
    if image_error:
        add("image", R_IMG_INVALID, image_error, "warn")

    # 2.1) team из актуального набора
    team = role.get("team")
    if isinstance(team, str) and team not in _ALLOWED_TEAMS:
        add("team", R_TEAM_INVALID, f"invalid team '{team}'", "error")

    # 2.2) firstNight/otherNight должны быть неотрицательными числами
    for field in ("firstNight", "otherNight"):
        if field not in role:
            continue
        value = role.get(field)
        if not isinstance(value, int) or value < 0:
            add(field, R_NIGHT_INVALID, f"{field} must be a non-negative integer", "warn")

    # 2.3) jinxes должны быть schema-compatible
    jinx_error = _validate_jinxes_field(role.get("jinxes"))
    if jinx_error:
        add("jinxes", R_JINX_INVALID, jinx_error, "warn")

    # 3) английский в ability / reminders / night reminders
    for field, text in _yield_texts(role):
        t = _norm(text)
        if _ENG_WORD.search(t):
            add(field, R_ENG_IN_TEXT, "contains English words (suspicious)", "warn")

    # 4) «странные» символы
    for field, text in _yield_texts(role):
        t = _norm(text)
        if _WEIRD_CHAR.search(t):
            add(field, R_WEIRD_CHAR, "contains unusual characters", "warn")

    # 5) слишком длинные поля
    for field, text in _yield_texts(role):
        t = _norm(text)
        if len(t) > _MAX_LEN:
            add(field, R_TOO_LONG, f"too long (> {_MAX_LEN} chars)", "warn")
        
    try:
        slug = _role_slug_from_id(rid)
        ci_map = _load_charinfo_map()
        ci = ci_map.get(slug)
        if isinstance(ci, dict):
            for fld in ("reminders", "remindersGlobal"):
                ci_val = ci.get(fld)
                rl_val = role.get(fld)
                ci_len = len(ci_val) if isinstance(ci_val, list) else 0
                rl_len = len(rl_val) if isinstance(rl_val, list) else 0
                # важно: сравниваем именно количество элементов (тексты в ci на англ. не сравниваем)
                if ci_len != rl_len:
                    add(
                        fld,
                        R_REM_COUNT_MISMATCH,
                        f"reminders count mismatch vs charInfo: compiled={rl_len} charInfo={ci_len}"
                    )
    except Exception as e:
        # не валим линт из-за ошибок загрузки — просто предупреждение в общий лог при необходимости
        pass

    return issues


def _iter_all_roles(from_index: bool = True) -> Iterable[Dict[str, Any]]:
    """
    Итерирует все собранные роли:
      - при from_index=True — через index.json
      - иначе — по файлам compiled/characters/*.json
    """
    if from_index:
        idx = read_json_if_exists(project_root() / "data" / "compiled" / "index.json")
        if isinstance(idx, dict) and isinstance(idx.get("characters"), dict):
            for obj in idx["characters"].values():
                if isinstance(obj, dict):
                    yield obj
            return

    cdir = project_root() / "data" / "compiled" / "characters"
    for p in sorted(cdir.glob("*.json")):
        obj = read_json_if_exists(p)
        if isinstance(obj, dict):
            yield obj


def lint_all(from_index: bool = True,
             *,
        ignore: Optional[Dict[str, Dict[str, list]]] = None
    ) -> List[Dict[str, str]]:
    out: List[Dict[str, str]] = []
    for role in _iter_all_roles(from_index=from_index):
        out.extend(lint_character(role, ignore=ignore))
    return out


def load_role(slug: str) -> Optional[Dict[str, Any]]:
    """
    Загружает одного персонажа (по slug без префикса).
    Пробует index, затем файл в compiled.
    """
    return _load_from_index(slug) or _load_from_compiled_file(slug)
