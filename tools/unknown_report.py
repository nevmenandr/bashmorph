#!/usr/bin/env python3
"""Классификация неразобранных словоформ (``unknown_words.txt``).

``bashmorph mark-corpus`` оставляет список словоформ, которые не удалось
разобрать. Этот скрипт раскладывает их по классам — с чего начинать работу над
словарём и аффиксами.

Запуск::

    python3 tools/unknown_report.py /path/to/bash-para_tagged/unknown_words.txt
"""

from __future__ import annotations

import re
import sys
from collections import Counter, OrderedDict

VOWELS = "аеёиоуыэюяәөүАЕЁИОУЫЭЮЯӘӨҮ"

# имя орудия: -ғыс/-гес/-ҡос/-көс
INSTR_RE = re.compile("(ғыс|гес|ғос|гөс|ҡос|көс|ҡыс|кес)$")
# отрицательное будущее неопределённое: -маҫ/-мәҫ
NEGFUT_RE = re.compile("(маҫ|мәҫ)$")
# русские окончания
RUS_RE = re.compile(
    "(ть|шь|шься|тся|ться|л|ла|ло|ли|ый|ий|ой|ая|яя|ое|ее|ые|ие|ого|его|ому|ему|ым|им|"
    "ых|их|ую|юю|ешь|ишь|ет|ит|ем|им|ете|ите|ут|ют|ат|ят|ал|ил|ял|ью|ия|ие|ию|ии)$")
# отчества и уменьшительные имена
PATRONYMIC_RE = re.compile("(ович|евич|ьич|ыч|ич|овна|евна|ична)$")
# междометия и звукоподражания
ONOMAT_RE = re.compile("^([а-яёәөү]{1,4}-)+[а-яёәөү]{1,4}$")
STRETCH_RE = re.compile("(а|ә|у|ү|ы|е|и|о|ө|э)\\1{2,}")

RUS_WORDS = {
    "быть", "есть", "очень", "теперь", "хоть", "чтоб", "через", "когда", "всех",
    "своих", "таких", "никаких", "этих", "других", "младших", "старших", "средних",
    "них", "нас", "вас", "тех", "без", "под", "над", "из", "от", "до", "при", "для",
    "или", "что", "если", "ведь", "уж", "вот", "даже", "тоже", "себя", "себе",
    "собою", "мною", "тобою", "его", "её", "их", "мне", "тебе", "ему", "ней", "ним",
    "кто", "где", "как", "так", "там", "тут", "здесь", "туда", "сюда", "зачем",
}


def has_vowel(word: str) -> bool:
    """Есть ли в слове гласная."""
    return any(ch in VOWELS for ch in word)


def classify(word: str):
    """Класс словоформы и подсказка, что с ним делать."""
    w = word.lower()
    tail = w.split("-")[-1]

    if not has_vowel(w):
        return "abbrev", "аббревиатура без гласных (мг, бб, кдж) → ABBR"
    if NEGFUT_RE.search(tail):
        return "neg_fut", "отриц. будущее -маҫ/-мәҫ (должно разбираться с 1.0.0)"
    if INSTR_RE.search(tail):
        return "instr", "имя орудия -ғыс/-гес (должно разбираться с 1.0.0)"
    if "ц" in w:
        return "c_typo", "ц вместо ң (уныц, россияныц) → эвристика разметки"
    if "-" in w:
        return "compound", "дефисное сложение: разобрать по частям"
    if ONOMAT_RE.match(w) or STRETCH_RE.search(w):
        return "interj", "междометие/звукоподражание (ах-ах, э-э-э) → INTJ"
    if w in RUS_WORDS or (len(w) > 3 and RUS_RE.search(w)):
        return "russian", "русское вкрапление → оставить BOR"
    if PATRONYMIC_RE.search(w) and len(w) > 4:
        return "name", "отчество/имя (Николаич, Петрович) → BOR"
    return "other", "прочее: пробелы словаря, опечатки, заимствования"


def read_report(path: str):
    """Прочитать ``unknown_words.txt``: список пар (словоформа, частота)."""
    words = []
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            line = line.rstrip("\n")
            if not line or line.startswith("Неразобранные") or line.startswith("вхождений"):
                continue
            parts = line.split("\t")
            if len(parts) == 2 and parts[0].strip().isdigit():
                words.append((parts[1], int(parts[0])))
    return words


def main(argv=None) -> int:
    """Напечатать распределение неразобранных словоформ по классам."""
    argv = sys.argv[1:] if argv is None else argv
    if not argv:
        sys.stderr.write(__doc__)
        return 1

    words = read_report(argv[0])
    buckets: dict[str, dict] = OrderedDict()
    counter: Counter = Counter()

    for word, count in words:
        cls, note = classify(word)
        counter[cls] += count
        buckets.setdefault(cls, {"note": note, "words": []})
        buckets[cls]["words"].append((word, count))

    total = sum(counter.values()) or 1
    print(f"всего вхождений: {total}, разных словоформ: {len(words)}\n")
    print(f"{'класс':<10} {'вхожд.':>7} {'%':>7}  комментарий")
    print("-" * 100)
    for cls, number in counter.most_common():
        share = 100.0 * number / total
        print(f"{cls:<10} {number:7d} {share:6.1f}%  {buckets[cls]['note']}")

    print("")
    for cls, _ in counter.most_common():
        sample = ", ".join(word for word, _ in buckets[cls]["words"][:25])
        print(f"### {cls}: {sample}")
        print("")
    return 0


if __name__ == "__main__":
    sys.exit(main())
