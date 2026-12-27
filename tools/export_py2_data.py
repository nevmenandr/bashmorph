#!/usr/bin/env python3
"""Выгрузить данные bashmorph в JSON для сайта на Python 2.

Единственный источник правды — пакет ``src/bashmorph/``: словари, таблицы
аффиксов, список проходов и слова-исключения выгружаются в один файл
``../site/bmdata.json``, который читает замороженный порт ``site/bm2.py``.

Запуск из корня репозитория::

    python3 tools/export_py2_data.py              # → ../site/bmdata.json
    python3 tools/export_py2_data.py /tmp/out.json

После обновления словаря или аффиксов в пакете достаточно повторить эту
команду и перезалить bmdata.json на хостинг.
"""

from __future__ import annotations

import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))

import bashmorph  # noqa: E402
from bashmorph import affixes  # noqa: E402
from bashmorph.analyzer import PASSES, SPECIAL_ANALYSES  # noqa: E402
from bashmorph.dictionary import FUNCTION_WORDS, WORD_DICTS  # noqa: E402

#: по умолчанию — папка site рядом с репозиторием пакета
DEFAULT_TARGET = os.path.join(os.path.dirname(ROOT), "site", "bmdata.json")


def main(argv: list[str] | None = None) -> int:
    """Собрать bmdata.json и напечатать его размер."""
    argv = list(sys.argv[1:] if argv is None else argv)
    target = os.path.abspath(argv[0]) if argv else DEFAULT_TARGET

    names = {id(table): name for name, table in affixes.ALL_TABLES.items()}

    data = {
        "version": bashmorph.__version__,
        "affixes": {name: dict(table) for name, table in affixes.ALL_TABLES.items()},
        "word_dicts": {pos: dict(table) for pos, table in WORD_DICTS.items()},
        "function_words": {pos: sorted(table) for pos, table in FUNCTION_WORDS.items()},
        "passes": [[p.pos, [names[id(t)] for t in p.tables], p.limit] for p in PASSES],
        "special": {
            word: [[a.lemma, a.pos, list(a.glosses), list(a.affixes), a.translation or ""]
                   for a in analyses]
            for word, analyses in SPECIAL_ANALYSES.items()
        },
    }

    for pos, table in data["word_dicts"].items():
        print(f"  {pos:<5} {len(table):7d}")
    assert all(p[1] for p in data["passes"]), "проход без таблиц аффиксов"

    directory = os.path.dirname(target)
    if directory and not os.path.isdir(directory):
        os.makedirs(directory)
    with open(target, "w", encoding="utf-8") as handle:
        json.dump(data, handle, ensure_ascii=False)

    size = os.path.getsize(target) // 1024
    print(f"записано: {target} ({size} КБ, версия {data['version']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
