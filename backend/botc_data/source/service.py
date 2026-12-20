from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, List, Optional

from botc_data.consts import RELEASE_RESOURCES_BASE_URL, ROLE_PREFIX
from botc_data.io.fs import project_root, read_json_if_exists
from botc_data.utils.jinxes import dedupe_script_jinxes

_GOOD_TEAMS = {"townsfolk", "outsider"}
_EVIL_TEAMS = {"minion", "demon"}
_UNALIGNED_TEAMS = {"traveller", "fabled", "loric"}
_ROLE_KEYS = (
    "id",
    "name",
    "team",
    "edition",
    "ability",
    "firstNightReminder",
    "otherNightReminder",
    "flavor",
    "reminders",
    "remindersGlobal",
    "setup",
    "special",
)


def _release_dir() -> Path:
    return project_root() / "data" / "raw" / "release"


def _release_path(name: str) -> Path:
    return _release_dir() / name


def _wiki_info_path() -> Path:
    return project_root() / "data" / "raw" / "meta" / "wikiInfo.json"


def _compiled_index_path() -> Path:
    return project_root() / "data" / "compiled" / "index.json"


def _load_list(path: Path) -> List[Dict[str, Any]]:
    data = read_json_if_exists(path)
    if not isinstance(data, list):
        return []
    return [item for item in data if isinstance(item, dict)]


def _load_dict(path: Path) -> Dict[str, Any]:
    data = read_json_if_exists(path)
    return data if isinstance(data, dict) else {}


@lru_cache(maxsize=1)
def _load_roles() -> List[Dict[str, Any]]:
    return _load_list(_release_path("roles.json"))


@lru_cache(maxsize=1)
def _load_jinxes_map() -> Dict[str, List[Dict[str, str]]]:
    result: Dict[str, List[Dict[str, str]]] = {}
    for item in _load_list(_release_path("jinxes.json")):
        role_id = item.get("id")
        jinxes = item.get("jinx")
        if isinstance(role_id, str) and isinstance(jinxes, list):
            cleaned = [
                {"id": jinx["id"], "reason": jinx["reason"]}
                for jinx in jinxes
                if isinstance(jinx, dict)
                and isinstance(jinx.get("id"), str)
                and isinstance(jinx.get("reason"), str)
            ]
            if cleaned:
                result[role_id] = cleaned
    return result


@lru_cache(maxsize=1)
def _load_night_sheet() -> Dict[str, Dict[str, int]]:
    data = _load_dict(_release_path("nightsheet.json"))
    result = {"firstNight": {}, "otherNight": {}}
    for key in result:
        items = data.get(key)
        if not isinstance(items, list):
            continue
        result[key] = {
            role_id: index
            for index, role_id in enumerate(items)
            if isinstance(role_id, str)
        }
    return result


@lru_cache(maxsize=1)
def _load_legacy_image_map() -> Dict[str, str]:
    result: Dict[str, str] = {}
    for item in _load_list(_wiki_info_path()):
        role_id = item.get("id")
        image = item.get("image")
        if isinstance(role_id, str) and isinstance(image, str) and image:
            result[role_id] = image
    return result


@lru_cache(maxsize=1)
def _load_compiled_catalog() -> Dict[str, Dict[str, Any]]:
    data = read_json_if_exists(_compiled_index_path())
    if isinstance(data, dict) and isinstance(data.get("characters"), dict):
        return {
            role_id: role
            for role_id, role in data["characters"].items()
            if isinstance(role_id, str) and isinstance(role, dict)
        }
    return {}


def _build_icon_url(edition: str, role_id: str, alignment: Optional[str] = None) -> str:
    suffix = f"_{alignment}" if alignment else ""
    return f"{RELEASE_RESOURCES_BASE_URL}/characters/{edition}/{role_id}{suffix}.webp"


def _build_images(role: Dict[str, Any], legacy_images: Dict[str, str]) -> List[str] | str | None:
    role_id = role.get("id")
    edition = role.get("edition")
    team = role.get("team")

    if not isinstance(role_id, str) or not isinstance(edition, str) or not isinstance(team, str):
        return legacy_images.get(role_id) if isinstance(role_id, str) else None

    if team in _GOOD_TEAMS:
        return [
            _build_icon_url(edition, role_id, "g"),
            _build_icon_url(edition, role_id, "e"),
        ]
    if team in _EVIL_TEAMS:
        return [
            _build_icon_url(edition, role_id, "e"),
            _build_icon_url(edition, role_id, "g"),
        ]
    if team == "traveller":
        return [
            _build_icon_url(edition, role_id),
            _build_icon_url(edition, role_id, "g"),
            _build_icon_url(edition, role_id, "e"),
        ]
    if team in _UNALIGNED_TEAMS:
        return [_build_icon_url(edition, role_id)]
    return legacy_images.get(role_id)


def _normalize_role(
    role: Dict[str, Any],
    *,
    jinxes_map: Dict[str, List[Dict[str, str]]],
    night_sheet: Dict[str, Dict[str, int]],
    legacy_images: Dict[str, str],
) -> Dict[str, Any]:
    normalized: Dict[str, Any] = {}

    for key in _ROLE_KEYS:
        if key in role:
            normalized[key] = role[key]

    role_id = normalized.get("id")
    if isinstance(role_id, str):
        normalized["firstNight"] = night_sheet["firstNight"].get(role_id, 0)
        normalized["otherNight"] = night_sheet["otherNight"].get(role_id, 0)
        if role_id in jinxes_map:
            normalized["jinxes"] = jinxes_map[role_id]

    images = _build_images(role, legacy_images)
    if images:
        normalized["image"] = images

    return normalized


@lru_cache(maxsize=1)
def build_official_catalog() -> List[Dict[str, Any]]:
    roles = _load_roles()
    if not roles:
        raise RuntimeError(
            "Missing release roles data. Run the fetch command to populate data/raw/release/*.json."
        )
    jinxes_map = _load_jinxes_map()
    night_sheet = _load_night_sheet()
    legacy_images = _load_legacy_image_map()

    return [
        _normalize_role(
            role,
            jinxes_map=jinxes_map,
            night_sheet=night_sheet,
            legacy_images=legacy_images,
        )
        for role in roles
    ]


@lru_cache(maxsize=1)
def _catalog_by_id() -> Dict[str, Dict[str, Any]]:
    return {
        role["id"]: role
        for role in build_official_catalog()
        if isinstance(role.get("id"), str)
    }


def _slug_from_role_id(role_id: str) -> str:
    if role_id.startswith(ROLE_PREFIX):
        return role_id[len(ROLE_PREFIX):]
    return role_id


def _source_role_id(role_id: str) -> str:
    return role_id if role_id.startswith(ROLE_PREFIX) else f"{ROLE_PREFIX}{role_id}"


def _merge_source_role(
    compiled_role: Dict[str, Any],
    official_role: Optional[Dict[str, Any]],
    legacy_images: Dict[str, str],
) -> Dict[str, Any]:
    if official_role is None:
        role = dict(compiled_role)
        if role.get("image") in (None, ""):
            fallback_image = legacy_images.get(_slug_from_role_id(str(role.get("id", ""))))
            if fallback_image:
                role["image"] = fallback_image
        return role

    role = dict(official_role)
    role["id"] = compiled_role.get("id", role["id"])

    for key in (
        "name",
        "ability",
        "firstNightReminder",
        "otherNightReminder",
        "flavor",
        "reminders",
        "remindersGlobal",
        "jinxes",
        "special",
        "setup",
        "team",
        "edition",
    ):
        value = compiled_role.get(key)
        if value not in (None, ""):
            role[key] = value

    # Source data for botc.app must keep custom ids, but images should point to official assets.
    role["image"] = official_role.get("image") or compiled_role.get("image")
    return role


@lru_cache(maxsize=1)
def build_source_catalog() -> List[Dict[str, Any]]:
    official_by_slug = _catalog_by_id()
    compiled_by_id = _load_compiled_catalog()
    legacy_images = _load_legacy_image_map()

    if not compiled_by_id:
        raise RuntimeError(
            "Missing compiled translated data. Run compile/index before requesting source data."
        )

    result: List[Dict[str, Any]] = []
    for compiled_id, compiled_role in compiled_by_id.items():
        slug = _slug_from_role_id(compiled_id)
        official_role = official_by_slug.get(slug)
        result.append(_merge_source_role(compiled_role, official_role, legacy_images))
    return result


@lru_cache(maxsize=1)
def _source_catalog_by_id() -> Dict[str, Dict[str, Any]]:
    return {
        role["id"]: role
        for role in build_source_catalog()
        if isinstance(role.get("id"), str)
    }


def get_source_character(role_id: str) -> Optional[Dict[str, Any]]:
    if not isinstance(role_id, str):
        return None

    source_catalog = _source_catalog_by_id()
    if role_id in source_catalog:
        return source_catalog[role_id]

    prefixed_role_id = _source_role_id(role_id)
    return source_catalog.get(prefixed_role_id)


def expand_script_with_source_info(script: List[Any]) -> List[Any]:
    catalog = _source_catalog_by_id()
    result: List[Any] = []

    for item in script:
        if isinstance(item, dict) and item.get("id") == "_meta":
            result.append(item)
            continue

        if isinstance(item, str):
            source_id = item if item in catalog else _source_role_id(item)
            result.append(catalog.get(source_id, item))
            continue

        if isinstance(item, dict):
            role_id = item.get("id")
            if isinstance(role_id, str) and set(item.keys()) == {"id"}:
                source_id = role_id if role_id in catalog else _source_role_id(role_id)
                result.append(catalog.get(source_id, item))
                continue
            result.append(item)
            continue

        result.append(item)

    return dedupe_script_jinxes(result)


def get_official_character(role_id: str) -> Optional[Dict[str, Any]]:
    if not isinstance(role_id, str):
        return None
    return _catalog_by_id().get(role_id)


def expand_script_with_official_info(script: List[Any]) -> List[Any]:
    catalog = _catalog_by_id()
    result: List[Any] = []

    for item in script:
        if isinstance(item, dict) and item.get("id") == "_meta":
            result.append(item)
            continue

        if isinstance(item, str):
            result.append(catalog.get(item, item))
            continue

        if isinstance(item, dict):
            role_id = item.get("id")
            if isinstance(role_id, str) and set(item.keys()) == {"id"} and role_id in catalog:
                result.append(catalog[role_id])
                continue
            result.append(item)
            continue

        result.append(item)

    return result
