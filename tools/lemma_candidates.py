#!/usr/bin/env python3
"""Кандидаты в леммы для пополнения словаря (бывший ``dict_form.py``).

Печатает для каждой словоформы возможные леммы: для глаголов — форму имени
действия (супин), для остальных — саму лемму. Помогает при массовом пополнении
словаря по списку неразобранных словоформ.

Запуск (из корня репозитория)::

    python3 tools/lemma_candidates.py башҡорттарға өфөлә килгән
"""

from __future__ import annotations

import argparse
import os
import re
import string
import sys

sys.path.insert(0, os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))

from bashmorph.analyzer import analyze

VOWELS = "аоуыәөүэеи"
FRONT = "әөүэеи"
BACK = "аоуы"
PUNCT = string.punctuation


def sonorise(base: str) -> str:
    """Озвончить глухой конец основы: ҡ → ғ, п → б."""
    if len(base) > 1 and base[-1] == "ҡ" and base[-2] in VOWELS:
        return base[:-1] + "ғ"
    if len(base) > 1 and base[-1] == "п" and base[-2] in VOWELS:
        return base[:-1] + "б"
    return base


def supin(base: str) -> str:
    """Образовать имя действия от основы глагола: кил → килеү."""
    if not base:
        return base
    if base[-1] in VOWELS:
        return base + ("ү" if base[-1] in FRONT else "у")
    stem = sonorise(base)
    if re.search("[{}]".format(BACK.replace("о", "")), stem):
        return stem + "ыу"
    if "о" in stem:
        return stem + "оу"
    if "ө" in stem:
        return stem + "өү"
    if re.search(f"[{FRONT}]", stem):
        return stem + "еү"
    return base


def lemma_candidates(word: str):
    """Список лемм-кандидатов для словоформы."""
    word = word.strip(PUNCT)
    result = set()
    for analysis in analyze(word):
        if analysis.priority > 2:
            continue
        lemma = analysis.lemma
        if analysis.pos == "V":
            lemma = supin(lemma)
        result.add(lemma)
    return sorted(result)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("words", nargs="*", help="словоформы")
    args = parser.parse_args(argv)

    for word in args.words:
        print("{}\t{}".format(word, "|".join(lemma_candidates(word))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
