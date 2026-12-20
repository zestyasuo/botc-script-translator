from __future__ import annotations

from typing import Any, Dict, List, Set, Tuple


def dedupe_script_jinxes(items: List[Any]) -> List[Any]:
    """
    Убирает зеркальные дубли jinx-пар только в рамках конкретного script-ответа.

    Правила:
    - работаем только с объектами ролей, присутствующими в items;
    - пара A<->B считается одной и той же независимо от направления;
    - оставляем первую встретившуюся запись по порядку ролей в script;
    - повтор внутри одного и того же списка jinxes тоже убираем.
    """
    present_ids: Set[str] = {
        str(item.get("id"))
        for item in items
        if isinstance(item, dict) and isinstance(item.get("id"), str) and item.get("id") != "_meta"
    }
    if not present_ids:
        return items

    seen_pairs: Set[Tuple[str, str]] = set()
    result: List[Any] = []

    for item in items:
        if not isinstance(item, dict):
            result.append(item)
            continue

        role_id = item.get("id")
        jinxes = item.get("jinxes")
        if not isinstance(role_id, str) or role_id == "_meta" or not isinstance(jinxes, list):
            result.append(item)
            continue

        filtered_jinxes: List[Any] = []
        for jinx in jinxes:
            if not isinstance(jinx, dict):
                filtered_jinxes.append(jinx)
                continue

            other_id = jinx.get("id")
            if not isinstance(other_id, str) or other_id not in present_ids:
                filtered_jinxes.append(jinx)
                continue

            pair = tuple(sorted((role_id, other_id)))
            if pair in seen_pairs:
                continue

            seen_pairs.add(pair)
            filtered_jinxes.append(jinx)

        updated_item = dict(item)
        updated_item["jinxes"] = filtered_jinxes
        result.append(updated_item)

    return result
