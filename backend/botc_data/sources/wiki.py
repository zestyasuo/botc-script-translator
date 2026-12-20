from __future__ import annotations
from pathlib import Path
from typing import Any, Dict, Optional, Union, List
import requests
from bs4 import BeautifulSoup
from botc_data.io.fs import read_json
from botc_data.consts import RU_WIKI_BASE_URL, WIKI_LINKS  # WIKI_LINKS: Optional[Dict[str, str]]

# Сетевые параметры по умолчанию
DEFAULT_TIMEOUT = 15


def _load_roles(ru_wiki_roles: Union[Dict[str, Any], Path]) -> Dict[str, Any]:
    """
    Приводим вход (dict или Path) к dict.
    """
    if isinstance(ru_wiki_roles, dict):
        return ru_wiki_roles
    if isinstance(ru_wiki_roles, Path):
        return read_json(ru_wiki_roles) or {}
    raise TypeError("ru_wiki_roles должен быть dict или pathlib.Path")


def _resolve_page_name(role_id: str) -> str:
    """
    Определяем, как называется страница на wiki:
    - если есть явная мапа в WIKI_LINKS — используем её;
    - иначе берем role_id как есть.
    """
    try:
        if isinstance(WIKI_LINKS, dict) and role_id in WIKI_LINKS:
            return str(WIKI_LINKS[role_id])
    except Exception:
        # если константа неожиданно не dict — молча игнорируем
        pass
    return role_id


def _fetch_html(
    page_name: str,
    session: Optional[requests.Session] = None,
    timeout: int = DEFAULT_TIMEOUT,
) -> Optional[str]:
    """
    Загружает HTML страницы персонажа. Возвращает текст или None, если код ответа != 200.
    """
    url = f"{RU_WIKI_BASE_URL}{page_name}"
    sess = session or requests
    try:
        resp = sess.get(url, timeout=timeout)
        if resp.status_code != 200:
            # Нормальная ситуация: страницы может не быть
            print(f"[wiki] HTTP {resp.status_code} for {url}")
            return None
        return resp.text
    except requests.RequestException as e:
        print(f"[wiki] Request failed for {url}: {e}")
        return None


def _parse_character_html(html: str) -> Optional[Dict[str, Any]]:
    """
    Извлекает из HTML:
      - name       (h1.title)
      - flavor     (p.flavour)
      - image URL  (img внутри #character-details)
    Возвращает None, если не нашли #character-details — страница некорректна/пустая.
    """
    soup = BeautifulSoup(html, "html.parser")

    details = soup.find("div", {"id": "character-details"})
    if not details:
        print("[wiki] character-details block not found")
        return None

    # name
    name_tag = soup.find("h1", {"class": "title"})
    name = name_tag.get_text(strip=True) if name_tag else None

    # flavor
    flavor_tag = details.find("p", {"class": "flavour"}) or soup.find("p", {"class": "flavour"})
    flavor = flavor_tag.get_text(strip=True) if flavor_tag else None

    # image
    img_tag = details.find("img")
    img_url = None
    if img_tag and img_tag.get("src"):
        # RU-вики отдает относительные пути — нормализуем к домену
        src = img_tag["src"]
        if src.startswith("http://") or src.startswith("https://"):
            img_url = src
        else:
            img_url = f"https://botc.1nv.is{src}"

    return {
        "name": name,
        "flavor": flavor,
        "image": img_url,
    }

def _parse_jinxes_from_html(html: str, self_id: str) -> List[Dict[str, str]]:
    """
    Парсит блок <div id="jinxes"> на странице роли self_id и возвращает:
      [{"id": "<другая_роль>", "reason": "<текст сглаза>"}]
    - partner id берём из первого <p> (span[data-role]), отличный от self_id
    - текст reason берём из второго <p> (курсив), приводим к plain text
    - дубликаты (id+reason) устраняем
    """
    soup = BeautifulSoup(html, "html.parser")
    block = soup.find("div", id="jinxes")
    if not block:
        return []

    out: List[Dict[str, str]] = []
    # каждая строка таблицы = один сглаз
    for tr in block.find_all("tr"):
        tds = tr.find_all("td")
        if len(tds) < 2:
            continue
        right = tds[1]

        # обычно внутри два <p>: 0-й — «шапка» с именем партнёра, 1-й — курсив с описанием
        ps = right.find_all("p", recursive=False) or right.find_all("p")
        if not ps:
            continue

        # найти партнёра в первом p: первый span[data-role], не равный self_id
        partner_id: Optional[str] = None
        for sp in ps[0].select("span[data-role]"):
            pid = (sp.get("data-role") or "").strip()
            if pid and pid != self_id:
                partner_id = pid
                break
        if not partner_id:
            # иногда data-role только во втором p — пробуем там
            for sp in ps[-1].select("span[data-role]"):
                pid = (sp.get("data-role") or "").strip()
                if pid and pid != self_id:
                    partner_id = pid
                    break
        if not partner_id:
            continue

        # текст сглаза: берём последний <p>, to-plain-text, нормализуем пробелы
        reason_raw = ps[-1].get_text(" ", strip=True)
        reason = " ".join(reason_raw.replace("\xa0", " ").split())
        if not reason:
            continue

        out.append({"id": partner_id, "reason": reason})

    # дедуп по (id, reason)
    seen = set()
    uniq: List[Dict[str, str]] = []
    for item in out:
        key = (item["id"], item["reason"])
        if key in seen:
            continue
        seen.add(key)
        uniq.append(item)

    # стабильный порядок по id партнёра
    uniq.sort(key=lambda x: x["id"])
    return uniq

def get_character_data_from_wiki(
    role_id: str,
    ru_wiki_roles: Union[Dict[str, Any], Path],
    *,
    session: Optional[requests.Session] = None,
    timeout: int = DEFAULT_TIMEOUT,
) -> Optional[Dict[str, Any]]:
    """
    Унифицированная точка входа.

    :param role_id:   стабильный id персонажа (slug)
    :param ru_wiki_roles: dict или Path до wikiRolesInfo.json (id -> ability)
    :param session:  опционально, внешний requests.Session (для батчей)
    :param timeout:  таймаут сети, сек
    :return: dict с полями {id, name, image, ability, flavor} или None, если страница недоступна/битая
    """
    print(f"[wiki] fetching role '{role_id}'")
    roles_map = _load_roles(ru_wiki_roles)

    page_name = _resolve_page_name(role_id)
    html = _fetch_html(page_name, session=session, timeout=timeout)
    if not html:
        return None

    parsed = _parse_character_html(html)
    if not parsed:
        return None

    ability = roles_map.get(role_id, "no ability")
    try:
        jinxes = _parse_jinxes_from_html(html, role_id)
    except Exception as e:
        print(f"[wiki] jinxes parse failed for '{role_id}': {e}")
        jinxes = []

    result = {
        "id": role_id,
        "name": parsed.get("name"),
        "image": parsed.get("image"),
        "ability": ability,
        "flavor": parsed.get("flavor"),
    }

    if jinxes:
        result["jinxes"] = jinxes
    return result