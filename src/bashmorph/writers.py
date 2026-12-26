"""Выходные форматы разметки текста.

Форматы (``--format`` у ``bashmorph mark-text``):

``xml``
    Разметка внутри текста: по одному ``<se>`` на строку исходника, слова — в
    ``<w>``, разборы — ``<ana …/>`` в корпусной номенклатуре. Тот же вид, что
    у ``bashmorph mark-corpus``.

``tsv``
    Таблица: одна строка на разбор. Колонки:
    ``sent_id, token_id, token, lemma, pos, glosses, priority, translation``.

``conllu``
    `CoNLL-U <https://universaldependencies.org/format.html>`_: десять колонок
    (ID, FORM, LEMMA, UPOS, XPOS, FEATS, HEAD, DEPREL, DEPS, MISC). Синтаксиса
    анализатор не даёт, поэтому HEAD/DEPREL/DEPS пустые (``_``). Альтернативные
    разборы выгружаются как «пустые узлы» с дробными ID (``3.1``, ``3.2`` …).

``json``
    JSON Lines: одна строка — один токен со списком всех разборов.

Форматы не зависят от типа входа: текст на входе — обычный (plain text),
по строке на предложение.

Пример::

    >>> from bashmorph.corpus import WordAnalyzer
    >>> markup_xml("Өфөлә ҡала", WordAnalyzer())          # doctest: +SKIP
    '<se><w><ana lex="өфө" gr="S = loc"/>Өфөлә</w> <w><ana lex="ҡала" gr="S = nom sg"/>ҡала</w></se>\\n'
"""

from __future__ import annotations

import json
from collections.abc import Iterator
from dataclasses import dataclass

from .analyzer import Analysis
from .corpus import WordAnalyzer, esc_text
from .format import analysis_to_dict
from .normalize import has_alnum, split_tokens

__all__ = [
    "FORMATS",
    "TSV_HEADER",
    "UPOS",
    "Token",
    "iter_sentences",
    "iter_tokens",
    "markup_conllu",
    "markup_json",
    "markup_tsv",
    "markup_xml",
    "render_text",
]

#: Доступные выходные форматы.
FORMATS = ("xml", "tsv", "conllu", "json")

#: Заголовок TSV.
TSV_HEADER = ("sent_id", "token_id", "token", "lemma", "pos", "glosses", "priority",
              "translation")

#: Часть речи анализатора → UPOS (Universal Dependencies) для CoNLL-U.
UPOS = {
    "S": "NOUN",
    "V": "VERB",
    "ADJ": "ADJ",
    "NUM": "NUM",
    "SPRO": "PRON",
    "POST": "ADP",
    "PART": "PART",
    "CONJ": "CCONJ",
    "INTJ": "INTJ",
    "BOR": "X",
    "ABBR": "X",
    "PUNCT": "PUNCT",
}

_EMPTY = "_"


@dataclass(frozen=True)
class Token:
    """Токен для табличных форматов: словоформа и её разборы.

    Не ``NamedTuple``: поле ``index`` конфликтовало бы с методом ``tuple.index``.
    """

    sentence: int
    index: int
    word: str
    analyses: tuple[Analysis, ...]


def iter_sentences(text: str) -> Iterator[tuple[int, str]]:
    """Разбить текст на предложения: одна непустая строка — одно предложение."""
    number = 0
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        number += 1
        yield number, line


def iter_tokens(text: str, analyzer: WordAnalyzer) -> Iterator[Token]:
    """Токенизировать текст: слова и отдельные знаки препинания.

    Знак препинания, примыкающий к слову (``«Өфө»,``), становится отдельным
    токеном с частью речи ``PUNCT`` — так принято в CoNLL-U и удобно для
    таблиц. В формате ``xml`` пунктуация остаётся вне ``<w>`` (как в корпусе).
    """
    for sentence_id, sentence in iter_sentences(text):
        index = 0
        for chunk in sentence.split():
            before, word, after = next(iter(split_tokens(chunk)), (chunk, "", ""))
            for fragment, is_word in ((before, False), (word, True), (after, False)):
                if not fragment:
                    continue
                index += 1
                if is_word and has_alnum(fragment):
                    analyses = analyzer.analyses(fragment)
                else:
                    analyses = (Analysis(lemma=fragment, pos="PUNCT"),)
                analyzer.stats.tokens += 1
                yield Token(sentence_id, index, fragment, analyses)


# ---------------------------------------------------------------------------
# Форматы
# ---------------------------------------------------------------------------

def markup_xml(text: str, analyzer: WordAnalyzer) -> str:
    """Разметка внутри текста: ``<se>`` на строку, ``<w>`` на слово."""
    lines: list[str] = []
    for _, sentence in iter_sentences(text):
        rendered: list[str] = []
        for chunk in sentence.split():
            before, word, after = next(iter(split_tokens(chunk)), (chunk, "", ""))
            if word and has_alnum(word):
                rendered.append(
                    f"{esc_text(before)}<w>{analyzer.anas(word)}"
                    f"{esc_text(word)}</w>{esc_text(after)}")
            else:
                rendered.append(esc_text(chunk))
        lines.append("<se>" + " ".join(rendered) + "</se>")
    return "\n".join(lines) + ("\n" if lines else "")


def markup_tsv(text: str, analyzer: WordAnalyzer) -> str:
    """Таблица «одна строка на разбор» с заголовком."""
    rows = ["\t".join(TSV_HEADER)]
    for token in iter_tokens(text, analyzer):
        for analysis in token.analyses:
            rows.append("\t".join((
                str(token.sentence),
                str(token.index),
                token.word,
                analysis.lemma,
                analysis.pos,
                ",".join(analysis.glosses) or _EMPTY,
                str(analysis.priority),
                analysis.translation or _EMPTY,
            )))
    return "\n".join(rows) + "\n"


def _conllu_features(analysis: Analysis) -> str:
    """FEATS для CoNLL-U: цепочка глосс как одно значение."""
    if not analysis.glosses:
        return _EMPTY
    return "Gloss=" + ",".join(analysis.glosses)


def _conllu_misc(analysis: Analysis) -> str:
    """MISC для CoNLL-U: перевод (если без пробелов) и приоритет догадки."""
    parts: list[str] = []
    if analysis.priority != 1:
        parts.append(f"Priority={analysis.priority}")
    if analysis.translation and " " not in analysis.translation:
        parts.append(f"Trans={analysis.translation}")
    return "|".join(parts) or _EMPTY


def markup_conllu(text: str, analyzer: WordAnalyzer) -> str:
    """CoNLL-U: 10 колонок, альтернативные разборы — узлы ``3.1``, ``3.2`` …"""
    blocks: list[str] = []
    for sentence_id, sentence in iter_sentences(text):
        lines = [f"# sent_id = {sentence_id}", f"# text = {sentence}"]
        for token in iter_tokens(sentence, analyzer):
            for position, analysis in enumerate(token.analyses):
                word_id = (str(token.index) if position == 0
                           else f"{token.index}.{position}")
                lines.append("\t".join((
                    word_id,
                    token.word,
                    analysis.lemma,
                    UPOS.get(analysis.pos, "X"),
                    analysis.pos,
                    _conllu_features(analysis),
                    _EMPTY,
                    _EMPTY,
                    _EMPTY,
                    _conllu_misc(analysis),
                )))
        blocks.append("\n".join(lines))
    return ("\n\n".join(blocks) + "\n") if blocks else ""


def markup_json(text: str, analyzer: WordAnalyzer) -> str:
    """JSON Lines: одна строка — один токен со списком разборов."""
    lines: list[str] = []
    for token in iter_tokens(text, analyzer):
        lines.append(json.dumps({
            "sent_id": token.sentence,
            "id": token.index,
            "form": token.word,
            "analyses": [analysis_to_dict(a) for a in token.analyses],
        }, ensure_ascii=False))
    return "\n".join(lines) + ("\n" if lines else "")


_RENDERERS = {
    "xml": markup_xml,
    "tsv": markup_tsv,
    "conllu": markup_conllu,
    "json": markup_json,
}


def render_text(text: str, analyzer: WordAnalyzer, fmt: str = "xml") -> str:
    """Разметить текст в выбранном формате.

    :param fmt: один из :data:`FORMATS` — ``xml``, ``tsv``, ``conllu``, ``json``
    :raises ValueError: если формат неизвестен
    """
    try:
        renderer = _RENDERERS[fmt]
    except KeyError:
        raise ValueError(f"неизвестный формат {fmt!r}, ожидается один из {FORMATS}") from None
    return renderer(text, analyzer)
