# botc_data/migrations/jinxes.py
from __future__ import annotations
from typing import Any, Dict, List


def _prefix_jinx_ids(role: Dict[str, Any], role_prefix: str) -> Dict[str, Any]:
    """
    Для каждого jinx в role["jinxes"] добавляет префикс к полю id,
    если префикса ещё нет. Игнорирует не-словари/пустые значения.
    """
    jinxes = role.get("jinxes")
    if not isinstance(jinxes, list):
        return role

    changed = False
    out_list: List[Dict[str, Any]] = []
    for j in jinxes:
        if not isinstance(j, dict):
            continue
        jid = j.get("id")
        if not isinstance(jid, str) or not jid:
            out_list.append(j)
            continue
        if not jid.startswith(role_prefix):
            new_j = dict(j)
            new_j["id"] = f"{role_prefix}{jid}"
            out_list.append(new_j)
            changed = True
        else:
            out_list.append(j)

    if changed:
        new_role = dict(role)
        new_role["jinxes"] = out_list
        return new_role
    return role


def apply_all(role: Dict[str, Any], role_prefix: str) -> Dict[str, Any]:
    """
    Единая точка применения миграций к ОДНОМУ персонажу.
    Порядок важен, добавляй новые шаги ниже.
    """
    role = _prefix_jinx_ids(role, role_prefix)
    return role

