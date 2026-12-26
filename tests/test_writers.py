"""Тесты выходных форматов разметки текста."""

import json

import pytest

from bashmorph.analyzer import Analysis
from bashmorph.corpus import MarkupStats
from bashmorph.format import format_analysis
from bashmorph.writers import (
    FORMATS,
    TSV_HEADER,
    iter_sentences,
    iter_tokens,
    markup_conllu,
    markup_json,
    markup_tsv,
    markup_xml,
    render_text,
)


class FakeAnalyzer:
    """Заглушка без словаря: предсказуемые разборы для тестов форматов."""

    def __init__(self):
        self.stats = MarkupStats()

    def analyses(self, word):
        if word == "Өфөлә":
            return (Analysis(lemma="өфө", pos="S", glosses=("LOC",), affixes=("лә",),
                             translation="Уфа", priority=1),)
        return (Analysis(lemma=word.lower(), pos="S", glosses=("NOM", "SG"),
                         affixes=("Ø",), translation="слово", priority=1),)

    def anas(self, word):
        return "".join(format_analysis(a, style="corpus") for a in self.analyses(word))


class AmbiguousAnalyzer(FakeAnalyzer):
    """Два разбора одной словоформы — для проверки «пустых узлов» CoNLL-U."""

    def analyses(self, word):
        return (
            Analysis(lemma="кил", pos="V", glosses=("PRES",), affixes=("ә",), priority=1),
            Analysis(lemma="кил", pos="S", glosses=("NOM", "SG"), priority=2,
                     translation="сила"),
        )


# --- токенизация ------------------------------------------------------------

def test_iter_sentences():
    sentences = list(iter_sentences("Беренсе.\n\n  Икенсе.  \n"))
    assert sentences == [(1, "Беренсе."), (2, "Икенсе.")]


def test_iter_tokens_splits_punctuation():
    analyzer = FakeAnalyzer()
    tokens = list(iter_tokens("«Өфөлә», 2016", analyzer))

    assert [t.word for t in tokens] == ["«", "Өфөлә", "»,", "2016"]
    assert [t.index for t in tokens] == [1, 2, 3, 4]
    assert tokens[0].analyses[0].pos == "PUNCT"
    assert tokens[1].analyses[0].lemma == "өфө"


# --- xml --------------------------------------------------------------------

def test_markup_xml():
    analyzer = FakeAnalyzer()
    result = markup_xml("Өфөлә ҡала.\nИкенсе һөйләм.\n", analyzer)

    lines = result.splitlines()
    assert len(lines) == 2
    assert lines[0].startswith("<se>") and lines[0].endswith("</se>")
    assert '<w><ana lex="өфө" gr="S = loc"/>Өфөлә</w>' in lines[0]
    # точка остаётся вне <w>
    assert "</w>." in lines[0]


# --- tsv --------------------------------------------------------------------

def test_markup_tsv():
    analyzer = FakeAnalyzer()
    rows = markup_tsv("Өфөлә", analyzer).splitlines()

    assert rows[0].split("\t") == list(TSV_HEADER)
    assert len(rows) == 2
    assert rows[1].split("\t") == ["1", "1", "Өфөлә", "өфө", "S", "LOC", "1", "Уфа"]


def test_markup_tsv_all_analyses():
    rows = markup_tsv("килә", AmbiguousAnalyzer()).splitlines()
    # заголовок + два разбора одной словоформы
    assert len(rows) == 3
    assert rows[1].split("\t")[3:6] == ["кил", "V", "PRES"]
    assert rows[2].split("\t")[3:6] == ["кил", "S", "NOM,SG"]


def test_markup_tsv_without_translation():
    class NoTranslation(FakeAnalyzer):
        def analyses(self, word):
            return (Analysis(lemma="тыш", pos="POST", priority=1),)

    rows = markup_tsv("тыш", NoTranslation()).splitlines()
    assert rows[1].split("\t") == ["1", "1", "тыш", "тыш", "POST", "_", "1", "_"]


# --- conllu -----------------------------------------------------------------

def test_markup_conllu():
    analyzer = FakeAnalyzer()
    lines = markup_conllu("Өфөлә", analyzer).splitlines()

    assert lines[0] == "# sent_id = 1"
    assert lines[1] == "# text = Өфөлә"
    columns = lines[2].split("\t")
    assert len(columns) == 10
    assert columns[:6] == ["1", "Өфөлә", "өфө", "NOUN", "S", "Gloss=LOC"]
    assert columns[6:9] == ["_", "_", "_"]
    assert columns[9] == "Trans=Уфа"


def test_markup_conllu_alternative_analysis():
    lines = markup_conllu("килә", AmbiguousAnalyzer()).splitlines()
    ids = [line.split("\t")[0] for line in lines[2:]]
    assert ids == ["1", "1.1"]
    # у менее надёжного разбора в MISC есть приоритет
    assert "Priority=2" in lines[3].split("\t")[9]


def test_markup_conllu_punctuation():
    lines = markup_conllu("Өфөлә.", FakeAnalyzer()).splitlines()
    rows = [line.split("\t") for line in lines[2:]]
    assert rows[-1][2:5] == [".", "PUNCT", "PUNCT"]


# --- json -------------------------------------------------------------------

def test_markup_json():
    lines = markup_json("Өфөлә", FakeAnalyzer()).splitlines()
    assert len(lines) == 1
    data = json.loads(lines[0])
    assert data["form"] == "Өфөлә"
    assert data["analyses"][0]["lemma"] == "өфө"
    assert data["analyses"][0]["pos"] == "S"
    assert data["analyses"][0]["glosses"] == ["LOC"]


# --- диспетчер --------------------------------------------------------------

def test_formats_are_all_renderable():
    analyzer = FakeAnalyzer()
    for fmt in FORMATS:
        assert render_text("Өфөлә", analyzer, fmt)


def test_unknown_format():
    with pytest.raises(ValueError):
        render_text("Өфөлә", FakeAnalyzer(), "yaml")


def test_empty_text():
    analyzer = FakeAnalyzer()
    assert markup_xml("", analyzer) == ""
    assert markup_conllu("", analyzer) == ""
    assert markup_json("", analyzer) == ""
    assert markup_tsv("", analyzer).splitlines() == ["\t".join(TSV_HEADER)]
