# Полная сборка персонажей 
# - источники: data/raw/meta/{kv_RU.json, charInfo.json, wikiInfo.json}
# - порядок ролей: OFFICIAL_ROLES
# - правило мерджа: charInfo -> kv_RU -> wikiInfo (последний перекрывает предыдущие)
# - префикс id: ROLE_PREFIX (если не стоит)
# - патчи: static_data/patches/characters/<generated_id>.json (overlay)
# - вывод: data/compiled/characters/<generated_id>.json

from __future__ import annotations

from pathlib import Path
from typing import Dict, Tuple, List, Any, Optional
from botc_data.migrations.jinxes import apply_all as apply_migrations
from botc_data.consts import ROLE_PREFIX
from botc_data.io.fs import (
    project_root,
    read_json,
    read_json_if_exists,
    write_json_canonical,
    ensure_dir,
)
from botc_data.consts import OFFICIAL_ROLES, ROLE_PREFIX
from botc_data.source.service import get_official_character


# ---------- paths ----------

def _raw_meta_dir() -> Path:
    return project_root() / "data" / "raw" / "meta"


def _patch_dir() -> Path:
    return project_root() / "static_data" / "patches" / "characters"


def _compiled_dir() -> Path:
    return project_root() / "data" / "compiled" / "characters"


# ---------- utils ----------

def _deep_merge(left: Any, right: Any) -> Any:
    """
    Глубокий merge:
    - dict: рекурсивно объединяем; правые ключи перекрывают левые
    - list/скаляры: замена целиком
    """
    if isinstance(left, dict) and isinstance(right, dict):
        out = dict(left)
        for k, v in right.items():
            if k in out:
                out[k] = _deep_merge(out[k], v)
            else:
                out[k] = v
        return out
    return right


def _get_by_id(items: Any, cid: str) -> Optional[Dict[str, Any]]:
    """
    items: ожидается список словарей с ключом 'id'.
    """
    if isinstance(items, list):
        for it in items:
            if isinstance(it, dict) and it.get("id") == cid:
                return it
    return None


def _load_meta() -> Dict[str, Any]:
    """
    Загружает meta-файлы. Если какого-то нет — возвращает пустые структуры.
    """
    meta = _raw_meta_dir()
    kv_ru = read_json_if_exists(meta / "kv_RU.json") or []
    char_info = read_json_if_exists(meta / "charInfo.json") or []
    wiki_info = read_json_if_exists(meta / "wikiInfo.json") or []
    return {
        "kv_ru": kv_ru,
        "char_info": char_info,
        "wiki_info": wiki_info,
    }


def _patch_for(id: str) -> Dict[str, Any]:
    """
    Патч ищем по СГЕНЕРИРОВАННОМУ id (с префиксом), чтобы править уже финальные ключи.
    """
    p = _patch_dir() / f"{id}.json"
    data = read_json_if_exists(p)
    return data if isinstance(data, dict) else {}


def _ensure_prefixed_id(raw_id: str) -> str:
    return raw_id if raw_id.startswith(ROLE_PREFIX) else f"{ROLE_PREFIX}{raw_id}"


def _apply_official_resource_fields(merged: Dict[str, Any], raw_id: str) -> Dict[str, Any]:
    """
    Проставляет поля из official release data, которые должны иметь приоритет
    над legacy wikiInfo:
    - image: всегда берем official resource URLs, если они есть
    - edition: заполняем из official data, если локально пусто
    - firstNight/otherNight: берем из official nightsheet, потому что в новых raw meta их нет
    - team/setup/special: подхватываем structural-поля, если они не дошли из локальных источников
    """
    official = get_official_character(raw_id)
    if not isinstance(official, dict):
        return merged

    out = dict(merged)

    official_edition = official.get("edition")
    if isinstance(official_edition, str) and official_edition and not out.get("edition"):
        out["edition"] = official_edition

    official_team = official.get("team")
    if isinstance(official_team, str) and official_team and not out.get("team"):
        out["team"] = official_team

    if "setup" not in out and isinstance(official.get("setup"), bool):
        out["setup"] = official["setup"]

    if "special" not in out and isinstance(official.get("special"), list):
        out["special"] = official["special"]

    for key in ("firstNight", "otherNight"):
        official_value = official.get(key)
        if isinstance(official_value, int):
            out[key] = official_value

    official_image = official.get("image")
    if official_image not in (None, "", []):
        out["image"] = official_image

    return out

def _overlay_patch_skip_null(base: Any, patch: Any) -> Any:
    """
    Накладывает patch поверх base, игнорируя значения None в patch.
    - dict: рекурсивно, None -> игнор, иначе перекрытие/слияние
    - list/скаляры: если patch is None -> игнор, иначе замена
    """
    if patch is None:
        return base
    if isinstance(base, dict) and isinstance(patch, dict):
        out = dict(base)
        for k, pv in patch.items():
            if pv is None:
                continue  # игнорируем пустые поля
            bv = out.get(k)
            out[k] = _overlay_patch_skip_null(bv, pv)
        return out
    # list/скаляры
    return patch
# ---------- public API ----------

def compile_one(role_id: str) -> bool:
    """
    Собрать одного персонажа:
    - если в kv_RU.json персонаж НЕ найден — возвращаем False (как раньше: пропуск);
    - иначе мержим charInfo -> kv_RU -> wikiInfo, ставим prefix на id,
      кладём патч (если есть), пишем файл.
    Возвращает True, если собрали файл.
    """
    compiled_dir = _compiled_dir()
    ensure_dir(compiled_dir)

    meta = _load_meta()

    # 1) must-have: kv_RU объект
    kv_candidate = _get_by_id(meta["kv_ru"], role_id) or {}
    # if kv_candidate is None:
        # как в твоём коде: пропускаем отсутствующие в kv_ru
        # print(f"[compile] skip '{role_id}': not found in kv_RU.json")
        # return False

    # 2) остальные источники
    ci = _get_by_id(meta["char_info"], role_id) or {}
    wi = _get_by_id(meta["wiki_info"], role_id) or {}

    # 3) правило мерджа: charInfo -> kv_RU -> wikiInfo (wiki перекрывает всё)
    merged = {}
    merged = _deep_merge(merged, ci)
    merged = _deep_merge(merged, kv_candidate)
    merged = _deep_merge(merged, wi)

    # 4) id с префиксом
    raw_id = merged.get("id", role_id)
    gen_id = _ensure_prefixed_id(raw_id)
    merged["id"] = gen_id

    # 5) патч поверх финального объекта
    patch_obj = _patch_for(raw_id)
    if patch_obj:
        merged = _overlay_patch_skip_null(merged, patch_obj)
    
    merged["id"] = gen_id

    merged = apply_migrations(merged, ROLE_PREFIX)
    merged = _apply_official_resource_fields(merged, raw_id)

    # 6) сохранить
    out_path = compiled_dir / f"{raw_id}.json"
    write_json_canonical(out_path, merged)
    print(f"[compile] wrote {out_path.relative_to(project_root())}")
    return True


def compile_all() -> Tuple[int, int]:
    """
    Собрать всех по порядку OFFICIAL_ROLES.
    Возвращает (total_requested, built_count).
    """
    total = 0
    built = 0

    for rid in OFFICIAL_ROLES:
        total += 1
        if compile_one(rid):
            built += 1

    # Дополнительно: если в wikiInfo/patches есть id, которых нет в OFFICIAL_ROLES,
    # можно добавить сюда «добор». Пока следуем исходной логике — только OFFICIAL_ROLES.
    return total, built
