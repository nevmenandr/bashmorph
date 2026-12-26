"""Предобработка словоформы и разбиение текста на токены.

Анализатор работает с «нормализованной» словоформой: нижний регистр,
``ё`` → ``е``, ``ѳ`` → ``ө``, без дефисов по краям. Всё, что не поддаётся
нормализации (пустая строка, ``--``), отсеивается ещё до разбора.

Модуль не меняет текст: :func:`split_tokens` возвращает тройки
``(до, слово, после)``, склейка которых восстанавливает исходную строку
байт в байт.
"""

from __future__ import annotations

import re
from collections.abc import Iterator

__all__ = [
    "BASHKIR_LETTERS",
    "TOKEN_RE",
    "has_alnum",
    "has_letter",
    "has_vowel",
    "normalize",
    "split_tokens",
]

#: Буквы башкирского алфавита (русские + ғҡһҙҫңөүә в обоих регистрах).
BASHKIR_LETTERS = "а-яА-ЯёЁғҡһҙҫңөүәҒҠҺҘҪҢӨҮӘ"

#: Слово — первая попавшаяся группа букв/цифр/дефиса, всё до и после неё
#: считается «окружением» (кавычки, скобки, запятые, точки).
TOKEN_RE = re.compile("^(.*?)([0-9" + BASHKIR_LETTERS + "-]+)(.*?)$")

_LETTER_RE = re.compile("[" + BASHKIR_LETTERS + "]")
_ALNUM_RE = re.compile("[0-9" + BASHKIR_LETTERS + "]")
_VOWEL_RE = re.compile("[аеёиоуыэюяәөүАЕЁИОУЫЭЮЯӘӨҮ]")


def normalize(word: str) -> str:
    """Привести словоформу к виду, в котором её разбирает анализатор.

    >>> normalize("  ӨФӨЛӘ ")
    'өфөлә'
    """
    w = word.strip().lower().replace("ё", "е").replace("ѳ", "ө")
    return w.strip("-")


def split_tokens(text: str) -> Iterator[tuple[str, str, str]]:
    """Разбить строку на тройки ``(до, слово, после)``.

    Пробельные символы и знаки препинания попадают в «до» и «после», поэтому
    склейка ``до + слово + после`` восстанавливает исходный текст.

    >>> list(split_tokens("«Өфө», 2016!"))
    [('«', 'Өфө', '»,'), ('', '2016', '!')]
    """
    for chunk in text.split():
        match = TOKEN_RE.match(chunk)
        if match:
            yield match.group(1), match.group(2), match.group(3)
        else:
            yield chunk, "", ""


def has_letter(word: str) -> bool:
    """Есть ли в токене хоть одна буква (а не только цифры и дефисы)."""
    return bool(_LETTER_RE.search(word))


def has_alnum(word: str) -> bool:
    """Есть ли в токене буква или цифра (то есть это не просто дефис)."""
    return bool(_ALNUM_RE.search(word))


def has_vowel(word: str) -> bool:
    """Есть ли в токене гласная (нет — вероятная аббревиатура: «мг», «бб»)."""
    return bool(_VOWEL_RE.search(word))
