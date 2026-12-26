"""Доступ к словарям башкирского языка.

Словари лежат в сгенерированном модуле :mod:`bashmorph.bashdict` — это
отдельный файл со словарями-константами (``subs``, ``verb``, ``adj``, ``num``,
``spro``, ``post``, ``part``, ``intj``, ``conj``). Он большой (≈0,8 МБ) и
собирается отдельным процессом, поэтому в пакете вынесен в самостоятельный
модуль и импортируется один раз.

Публичный доступ — через :data:`WORD_DICTS` (словари знаменательных частей
речи «словоформа → перевод») и :data:`FUNCTION_WORDS` (служебные слова).
"""

from __future__ import annotations

from collections.abc import Mapping

__all__ = ["FUNCTION_WORDS", "WORD_DICTS", "summary"]


def _load_data_module():
    """Импортировать сгенерированный модуль со словарями."""
    try:
        from . import bashdict
    except ImportError as exc:  # pragma: no cover - защита от неполной установки
        raise ImportError(
            "Не найден модуль словарей bashmorph.bashdict. "
            "Файл bashdict.py должен лежать внутри пакета "
            "(src/bashmorph/bashdict.py); в репозитории он переносится командой "
            "`git mv bashdict.py src/bashmorph/bashdict.py`."
        ) from exc
    return bashdict


def _table(name: str) -> Mapping[str, str]:
    """Взять таблицу из сгенерированного модуля (пустая, если её нет)."""
    table = getattr(_load_data_module(), name, None)
    return table if table is not None else {}


#: Словари знаменательных частей речи: часть речи → {словоформа: перевод}.
WORD_DICTS: dict[str, Mapping[str, str]] = {
    "S": _table("subs"),
    "V": _table("verb"),
    "ADJ": _table("adj"),
    "NUM": _table("num"),
    "SPRO": _table("spro"),
}

#: Служебные слова: часть речи → множество словоформ (перевод не хранится).
FUNCTION_WORDS: dict[str, Mapping[str, str]] = {
    "POST": _table("post"),
    "PART": _table("part"),
    "INTJ": _table("intj"),
    "CONJ": _table("conj"),
}


def summary() -> dict[str, int]:
    """Размеры словарей — используется в ``bashmorph info`` и в тестах."""
    result = {pos: len(table) for pos, table in WORD_DICTS.items()}
    result.update({pos: len(table) for pos, table in FUNCTION_WORDS.items()})
    return result
