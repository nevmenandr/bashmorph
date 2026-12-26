#!/usr/bin/env python3
"""Проверка разметки корпуса, сделанной ``bashmorph mark-corpus``.

Проверяется две вещи:

1. вне блоков ``<az lang="bak">`` в размеченных файлах не изменилось ни байта;
2. все размеченные файлы — корректный XML.

Запуск::

    python3 tools/validate_markup.py /path/to/bash-para /path/to/bash-para_tagged
"""

from __future__ import annotations

import argparse
import os
import re
import sys
import xml.etree.ElementTree as ET

AZ_RE = re.compile(r'(<az\s+lang="bak"\s*>).*?(</az>)', re.DOTALL)


def strip_bashkir(text: str) -> str:
    """Убрать содержимое башкирских блоков — остальное должно совпадать."""
    return AZ_RE.sub(r"\1\2", text)


def iter_files(root: str):
    """Все файлы каталога (относительные пути, по порядку)."""
    for directory, dirs, files in os.walk(root):
        dirs.sort()
        for name in sorted(files):
            full = os.path.join(directory, name)
            yield os.path.relpath(full, root), full


def main(argv=None) -> int:
    """Проверить разметку и вернуть код возврата."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("source", help="каталог с исходными файлами")
    parser.add_argument("marked", help="каталог с размеченными файлами")
    args = parser.parse_args(argv)

    problems = 0
    checked = 0

    for relative, source_path in iter_files(args.source):
        marked_path = os.path.join(args.marked, relative)
        if not os.path.isfile(marked_path):
            print(f"НЕТ ФАЙЛА: {relative}")
            problems += 1
            continue

        with open(source_path, encoding="utf-8") as handle:
            source_text = handle.read()
        with open(marked_path, encoding="utf-8") as handle:
            marked_text = handle.read()
        checked += 1

        if strip_bashkir(source_text) != strip_bashkir(marked_text):
            print(f"ИЗМЕНЕНО ВНЕ bak-БЛОКОВ: {relative}")
            problems += 1

        try:
            ET.parse(marked_path)
        except ET.ParseError as exc:
            print(f"НЕВАЛИДНЫЙ XML: {relative} ({exc})")
            problems += 1

    print(f"проверено файлов: {checked}, проблем: {problems}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
