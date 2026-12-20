import os
from botc_data.utils.paths import ensure_dir, project_root
from botc_data.consts import DATA_DIR
from pathlib import Path
import json
import tempfile
from typing import Any

def loadExternalJson(url):
    from botc_data.io.fetch import fetch_json

    data = fetch_json(url)
    file_name = os.path.basename(url)

    file_path = os.path.join(DATA_DIR, file_name)
    with open(file_path, "w", encoding="utf-8") as outfile:
        json.dump(data, outfile, ensure_ascii=False, indent=4)
    return data

def loadExternalJsonWithName(url, name):
    from botc_data.io.fetch import fetch_json

    data = fetch_json(url)

    file_path = os.path.join(DATA_DIR, name)
    with open(file_path, "w", encoding="utf-8") as outfile:
        json.dump(data, outfile, ensure_ascii=False, indent=4)
    return data

def read_json(p: Path) -> Any:
    with p.open("r", encoding="utf-8") as f:
        return json.load(f)

def read_json_if_exists(p: Path):
    return read_json(p) if p.exists() else None


def read_json_info(file_path):
    """Читает JSON-файл и возвращает его содержимое как объект Python."""
    if not os.path.exists(file_path):
        print(f"Ошибка: файл {file_path} не найден.")
        return None

    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return json.load(file)
    except json.JSONDecodeError:
        print(f"Ошибка: файл {file_path} содержит некорректный JSON.")
    except Exception as e:
        print(f"Неизвестная ошибка при чтении {file_path}: {e}")

    return None  # Если что-то пошло не так


def write_json_canonical(p: Path, obj: Any) -> None:
    """
    Детерминированная запись JSON:
    - sort_keys=True
    - indent=2
    - завершающий перевод строки
    - атомарная запись через temp файл + replace
    """
    ensure_dir(p.parent)
    payload = json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    tmp_dir = p.parent
    with tempfile.NamedTemporaryFile("w", delete=False, dir=tmp_dir, encoding="utf-8") as tmp:
        tmp.write(payload)
        tmp.flush()
        os.fsync(tmp.fileno())
        tmp_path = Path(tmp.name)
    os.replace(tmp_path, p)


def convert_image_url(url):
    """
    Преобразует ссылку из вида GitHub file tree в raw-ссылку.
    Пример:
    https://github.com/Skateside/pocket-grimoire/tree/8538516d7d282ccbe5d93da8cd42c2dfa7556e5f/assets/img/icons/townsfolk/alsaahir.webp
    ->
    https://raw.githubusercontent.com/Skateside/pocket-grimoire/8538516d7d282ccbe5d93da8cd42c2dfa7556e5f/assets/img/icons/townsfolk/alsaahir.webp
    """
    if not url:
        return url
    if "github.com" in url and "/tree/" in url:
        url = url.replace("https://github.com/", "https://raw.githubusercontent.com/")
        url = url.replace("/tree/", "/")
    return url
