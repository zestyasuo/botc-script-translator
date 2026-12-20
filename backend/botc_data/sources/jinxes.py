# botc_data/sources/jinxes.py
from __future__ import annotations
from pathlib import Path
from typing import Optional

import requests

from botc_data.io.fs import project_root, ensure_dir


def fetch_jinxes_html(url: str, out_rel: str = "data/raw/meta/jinxes_ru.html", *, timeout: int = 30) -> Path:
    """
    Скачивает страницу со сглазами и сохраняет как HTML-файл.
    Ничего не парсит. Возвращает абсолютный путь к сохраненному файлу.

    :param url:     ссылка на страницу (например, https://botc.1nv.is/wiki/Сглазы)
    :param out_rel: относительный путь внутри проекта, куда сохранить html
    :param timeout: таймаут запроса в секундах
    """
    headers = {
        "User-Agent": "botc-translator/0.1 (+https://example.com)",
        "Accept": "text/html,application/xhtml+xml",
    }
    resp = requests.get(url, headers=headers, timeout=timeout)
    resp.raise_for_status()

    # На всякий случай: заставим utf-8, если кодировка не определена
    if not resp.encoding:
        resp.encoding = "utf-8"
    html = resp.text

    root = project_root()
    out_path = root / out_rel
    ensure_dir(out_path.parent)
    out_path.write_text(html, encoding="utf-8")

    print(f"[jinxes] saved HTML -> {out_path}")
    return out_path