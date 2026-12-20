
import json
import argparse
import os
import sys
import click
from pathlib import Path
from botc_data.transform.service import getTranslatedInfo
from botc_data.io.fs import ensure_dir
from botc_data.sources.fetch import download_data
from botc_data.build.compile import compile_one, compile_all
from botc_data.build.index import build_index
from botc_data.consts import OFFICIAL_ROLES

@click.group(context_settings=dict(help_option_names=["-h", "--help"]))
def cli():
    """Инструменты для работы с данными персонажей (fetch/compile/index/validate/translate)."""
    pass

def main():
    cli()


@cli.command("fetch")
def fetch_cmd():
    download_data()

    click.echo(f"[fetch] OK. ")


@cli.command("compile")
@click.option("--id", "char_id", default=None, help="Собрать одного персонажа по id.")
@click.option("--all", "all_chars", is_flag=True, help="Собрать всех персонажей.")
def compile_cmd(char_id: str, all_chars: bool):
    """Собрать персонажей (из raw + patches → compiled)."""
    if char_id:
        compile_one(char_id)
        click.echo(f"[compile] OK → {char_id}")
    elif all_chars:
        total, _ = compile_all()
        click.echo(f"[compile] OK → {total} персонажей")
    else:
        click.echo("Нужно указать --id <id> или --all", err=True)


@cli.command("index")
def index_cmd():
    """Построить compiled/index.json по собранным персонажам."""
    result = build_index()
    click.echo(f"[index] OK, всего {result['count']} персонажей")

# @cli.command("patch")
# @click.option("--id", "role_id", required=True, help="ID роли без префикса (как в OFFICIAL_ROLES).")
# def patch_cmd(role_id: str):
#     """Создать пустой патч для роли: static_data/patches/characters/<id>.json (без префикса в имени файла)."""
#     from pathlib import Path
#     from botc_data.io.fs import project_root, ensure_dir, write_json_canonical

#     p = project_root() / "data" / "patches" / "characters" / f"{role_id}.json"
#     ensure_dir(p.parent)

#     if p.exists():
#         click.echo(f"[patch] уже существует: {p}")
#         return

#     # Пустой патч: без полей (None/null не пишем вообще)
#     write_json_canonical(p, {})
#     click.echo(f"[patch] создан пустой патч: {p}")

@cli.command("patch")
@click.option("--id", "role_id", required=True, help="ID роли БЕЗ префикса (как в OFFICIAL_ROLES).")
def patch_cmd(role_id: str):
    """
    Создать шаблон патча для роли:
      - файл: static_data/patches/characters/<role_id>.json  (имя файла БЕЗ префикса)
      - содержимое: объект с ВСЕМИ ключами роли, значения = null (None)
      - пустые поля (null) при применении игнорируются (см. overlay в compile)
    """
    from pathlib import Path
    from botc_data.io.fs import project_root, ensure_dir, write_json_canonical, read_json_if_exists
    if (role_id not in OFFICIAL_ROLES):
        click.echo(f"[patch] no role id {role_id}")
        return

    root = project_root()
    patch_path = root / "static_data" / "patches" / "characters" / f"{role_id}.json"
    ensure_dir(patch_path.parent)

    if patch_path.exists():
        click.echo(f"[patch] уже существует: {patch_path}")
        return

    # 1) Пытаемся взять ключи из уже собранного файла compiled/characters/<role_id>.json
    compiled_path = root / "data" / "compiled" / "characters" / f"{role_id}.json"
    compiled_obj = read_json_if_exists(compiled_path)

    keys = None
    if isinstance(compiled_obj, dict):
        # исключим служебные поля
        keys = [k for k in compiled_obj.keys() if k not in ("_build_fingerprint", )]

    # 2) Если compiled ещё нет — соберём ключи из raw meta (charInfo + kv_RU + wikiInfo)
    if keys is None:
        meta_dir = root / "data" / "raw" / "meta"
        kv = read_json_if_exists(meta_dir / "kv_RU.json") or []
        ci = read_json_if_exists(meta_dir / "charInfo.json") or []
        wi = read_json_if_exists(meta_dir / "wikiInfo.json") or []

        def get_by_id(arr, _id):
            if isinstance(arr, list):
                for it in arr:
                    if isinstance(it, dict) and it.get("id") == _id:
                        return it
            return {}

        base = {}
        base.update(get_by_id(ci, role_id))
        base.update(get_by_id(kv, role_id))
        base.update(get_by_id(wi, role_id))

        if not base:
            # если ничего не нашли — создаём минимальный шаблон
            base = {"id": role_id, "name": None, "ability": None}

        keys = [k for k in base.keys() if k not in ("_build_fingerprint", )]

    # 3) Формируем шаблон: все ключи = null, НО id НЕ кладём (чтобы его нельзя было перезаписать патчем)
    template = {k: None for k in keys if k != "id"}

    write_json_canonical(patch_path, template)
    click.echo(f"[patch] создан шаблон: {patch_path}")

@cli.command("translate")
@click.argument("infile", required=False, type=click.Path(exists=True))
@click.option("--in", "in_opt", required=False, type=click.Path(exists=True), help="Входной JSON-скрипт.")
@click.option("--out", "out_file", required=False, type=click.Path(), help="Выходной JSON. Если не указан — создастся автоматически.")
def translate_cmd(infile, in_opt, out_file):
    """
    Перевести скрипт:
    - режим 1: translate <file.json>        -> создаст файл translated<file.json> рядом
    - режим 2: translate --in A.json --out B.json
    """
    import json
    from pathlib import Path
    from botc_data.io.fs import read_json_if_exists, write_json_canonical
    from botc_data.transform.service import getTranslatedInfo

    # Определяем входной путь: приоритет у --in, затем позиционный аргумент
    in_path_str = in_opt or infile
    if not in_path_str:
        click.echo("Укажи файл: translate <file.json> или translate --in <file.json>", err=True)
        raise SystemExit(2)

    in_path = Path(in_path_str)
    input_data = read_json_if_exists(in_path)
    if not isinstance(input_data, list):
        click.echo("[translate] входной файл должен содержать JSON-массив", err=True)
        raise SystemExit(2)

    output = getTranslatedInfo(input_data)

    # Определяем выходной путь:
    # - если задан --out, пишем туда
    # - иначе пишем рядом с входным: translated<filename>.json
    if out_file:
        out_path = Path(out_file)
    else:
        out_path = in_path.with_name(f"translated_{in_path.name}")

    write_json_canonical(out_path, output)
    click.echo(f"[translate] OK -> {out_path}")

@cli.command("lint")
@click.option("--id", "role_slug", default=None,
              help="Проверить одного персонажа (slug без префикса).")
@click.option("--all", "all_chars", is_flag=True,
              help="Проверить всех персонажей.")
@click.option("--from-files/--from-index", "from_files", default=False,
              help="Читать напрямую из compiled/characters вместо index.json.")
@click.option("--out", "out_csv", type=click.Path(), default=None,
              help="Сохранить отчёт в CSV.")
@click.option("--ignore", "ignores", multiple=True,
              help="Добавить игнор и сразу сохранить: формат поле:REASON (можно указывать несколько раз). "
                   "Пример: --ignore flavor:ENG_IN_TEXT")
def lint_cmd(role_slug, all_chars, from_files, out_csv, ignores):
    """
    Проверка качества перевода/данных.
    Поддерживает точечные игноры по роли/полю/причине (reason), сохраняет их в static_data/patches/lint/lint-ignore.json.
    """
    import csv
    from pathlib import Path

    from botc_data.lint.checks import (
        lint_all,
        lint_character,
        load_role,
    )
    from botc_data.io.fs import (
        project_root,
        read_json_if_exists,
        ensure_dir,
        write_json_canonical,
    )

    # Путь к файлу игноров (под патчами)
    root = project_root()
    ignore_path = root / "static_data" / "patches" / "lint" / "lint-ignore.json"

    # Загрузка текущих игноров (структура: { role_id: { field: [REASON, ...] } })
    ignore_map = read_json_if_exists(ignore_path)
    if not isinstance(ignore_map, dict):
        ignore_map = {}

    # Разбор CLI-игноров: список "field:REASON"
    cli_ignore_fields: dict[str, list[str]] = {}
    for spec in ignores:
        if ":" not in spec:
            click.echo(f"[lint] invalid --ignore '{spec}', use field:REASON", err=True)
            raise SystemExit(2)
        field, reason = spec.split(":", 1)
        field = field.strip()
        reason = reason.strip()
        if not field or not reason:
            click.echo(f"[lint] invalid --ignore '{spec}', use field:REASON", err=True)
            raise SystemExit(2)
        cli_ignore_fields.setdefault(field, []).append(reason)

    issues = []

    # Один персонаж
    if role_slug:
        role = load_role(role_slug)
        if not isinstance(role, dict):
            click.echo(f"[lint] not found: {role_slug}", err=True)
            raise SystemExit(2)

        # Если переданы --ignore, добавим их к игнорам ровно для ЭТОЙ роли и сохраним файл
        if cli_ignore_fields:
            rid = role.get("id") or ""  # ожидаем id с префиксом (например, translated_xxx)
            if not rid:
                click.echo(f"[lint] role has no internal id; cannot attach ignore", err=True)
                raise SystemExit(2)

            role_entry = ignore_map.setdefault(rid, {})
            for fld, reasons in cli_ignore_fields.items():
                lst = role_entry.setdefault(fld, [])
                # добавим только новые reason'ы
                for r in reasons:
                    if r not in lst:
                        lst.append(r)

            ensure_dir(ignore_path.parent)
            write_json_canonical(ignore_path, ignore_map)
            click.echo(f"[lint] ignore rules saved -> {ignore_path}")

        # Прогон линтера с учётом (обновлённых) игноров
        issues = lint_character(role, ignore=ignore_map)

    # Все персонажи
    elif all_chars:
        if cli_ignore_fields:
            click.echo("[lint] --ignore можно использовать только вместе с --id (для одной роли).", err=True)
            raise SystemExit(2)
        issues = lint_all(from_index=not from_files, ignore=ignore_map)

    else:
        click.echo("Укажи --id <slug> или --all (доп. опции: --from-files, --out, --ignore).", err=True)
        raise SystemExit(2)

    # Вывод результатов
    if out_csv:
        with open(out_csv, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["id", "field", "reason", "severity", "message"])
            w.writeheader()
            w.writerows(issues)
        click.echo(f"[lint] issues: {len(issues)} -> {out_csv}")
    else:
        limit = 100
        for it in issues[:limit]:
            reason = it.get("reason", "")
            click.echo(f"[{it['severity']}] {it['id']}.{it['field']} ({reason}): {it['message']}")
        if len(issues) > limit:
            click.echo(f"... and {len(issues)-limit} more. Use --out to save CSV.")

if __name__ == "__main__":
    main()
