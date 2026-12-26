"""Форматирование разборов в строки.

Поддерживаются четыре стиля:

``short``
    Компактная запись для человека (как в CLI версии 0.7)::

        бы+нан="он"=SPRO=DAT

    Ненадёжные разборы помечаются знаком ``?``.

``xml``
    Запись для разметки, как в ``bashmorph`` 0.7 (режим ``-x``)::

        <ana lex="бы" morph="нан" gr="SPRO,dat" trans="он"></ana>

``corpus``
    Запись, принятая в Башкирском корпусе (файлы вида ``1190.xml``)::

        <ana lex="бы" gr="SPRO = abl"/>

    Глоссы — в корпусной номенклатуре (см. :mod:`bashmorph.glosses`),
    без атрибутов ``morph``/``trans``.

``json``
    Машиночитаемое представление (по объекту на разбор).
"""

from __future__ import annotations

import json
from collections.abc import Iterable

from .analyzer import Analysis, analyze
from .glosses import corpus_gloss, corpus_pos

__all__ = ["STYLES", "analysis_to_dict", "format_analysis", "format_word"]

STYLES = ("short", "xml", "corpus", "json")

_ZERO_AFFIX = "Ø"


def analysis_to_dict(analysis: Analysis) -> dict[str, object]:
    """Разбор → словарь (для JSON и внешних потребителей)."""
    result: dict[str, object] = {
        "lemma": analysis.lemma,
        "pos": analysis.pos,
        "glosses": list(analysis.glosses),
        "affixes": list(analysis.affixes),
        "priority": analysis.priority,
    }
    if analysis.translation:
        result["translation"] = analysis.translation
    return result


def _short(analysis: Analysis, mark_uncertain: bool) -> str:
    """Стиль ``short``: лемма+аффиксы="перевод"=часть_речи=глоссы."""
    lemma = analysis.lemma
    glosses = ",".join(analysis.glosses)
    translation: str | None = analysis.translation

    # ненадёжный разбор (приоритет 3-4) или догадка без перевода — с «?»
    uncertain = analysis.priority not in (1, 2) or (
        analysis.priority == 2 and not translation)
    if mark_uncertain and uncertain:
        lemma += "?"
        translation = "?"

    text = lemma
    if analysis.affixes:
        text += "+" + "+".join(analysis.affixes)
    text += f'="{translation}"=' if translation else "="
    text += analysis.pos
    if glosses:
        text += "=" + glosses
    return text


def _xml(analysis: Analysis) -> str:
    """Стиль ``xml`` версии 0.7 (с атрибутами ``morph`` и ``trans``)."""
    affixes = ",".join(analysis.affixes)
    glosses = ",".join(analysis.glosses).lower()
    translation = (analysis.translation or "").replace("║", ",")

    text = f'<ana lex="{analysis.lemma}" '
    if affixes:
        text += f'morph="{affixes}" '
    text += f'gr="{analysis.pos}'
    if glosses:
        text += f",{glosses}"
    text += '" '
    text += f'trans="{translation}"'
    return text + "></ana>"


def _corpus(analysis: Analysis) -> str:
    """Стиль ``corpus``: ``<ana lex="…" gr="POS = глоссы"/>``."""
    pos = corpus_pos(analysis.pos)
    glosses: list[str] = []
    for gloss in analysis.glosses:
        if gloss == _ZERO_AFFIX:
            continue
        mapped = corpus_gloss(gloss)
        if mapped and mapped not in glosses:
            glosses.append(mapped)

    gr = f"{pos} = {' '.join(glosses)}" if glosses else pos
    return f'<ana lex="{analysis.lemma}" gr="{gr}"/>'


def format_analysis(
    analysis: Analysis,
    style: str = "short",
    mark_uncertain: bool | None = None,
) -> str:
    """Отформатировать один разбор.

    :param style: ``short``, ``xml``, ``corpus`` или ``json``
    :param mark_uncertain: помечать ли ненадёжные разборы знаком ``?``
        (по умолчанию — только для стиля ``short``)
    """
    if style == "short":
        return _short(analysis, True if mark_uncertain is None else mark_uncertain)
    if style == "xml":
        return _xml(analysis)
    if style == "corpus":
        return _corpus(analysis)
    if style == "json":
        return json.dumps(analysis_to_dict(analysis), ensure_ascii=False)
    raise ValueError(f"неизвестный стиль {style!r}, ожидается один из {STYLES}")


def format_word(
    word: str,
    style: str = "short",
    analyses: Iterable[Analysis] | None = None,
) -> str:
    """Отформатировать все разборы словоформы.

    >>> format_word("2016")
    '2016=NUM'
    >>> format_word("2016", style="corpus")
    '<ana lex="2016" gr="NUM"/>'
    """
    items = list(analyses) if analyses is not None else analyze(word)
    separator = "|" if style == "short" else ("\n" if style == "json" else "")
    return separator.join(format_analysis(a, style=style) for a in items)
