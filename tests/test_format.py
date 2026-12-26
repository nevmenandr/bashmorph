"""Тесты форматирования разборов."""

import json

import pytest

from bashmorph.analyzer import Analysis
from bashmorph.format import analysis_to_dict, format_analysis, format_word


def test_short_style():
    analysis = Analysis(lemma="милек", pos="S", glosses=("NOM", "SG"),
                        affixes=("Ø",), translation="имущество", priority=1)
    assert format_analysis(analysis) == 'милек+Ø="имущество"=S=NOM,SG'


def test_short_style_without_translation():
    analysis = Analysis(lemma="тыш", pos="POST", priority=1)
    assert format_analysis(analysis) == "тыш=POST"


def test_short_style_marks_guesses():
    """Догадки помечаются знаком ? — и в лемме, и вместо перевода (как в 0.7)."""
    reliable = Analysis(lemma="өфө", pos="S", glosses=("LOC",), translation="Уфа",
                        priority=1)
    guess = Analysis(lemma="тирә-яғ", pos="S", glosses=("LOC",), priority=3)
    unconfirmed = Analysis(lemma="өфө", pos="S", glosses=("LOC",), priority=2)

    assert format_analysis(reliable) == 'өфө="Уфа"=S=LOC'
    assert format_analysis(guess) == 'тирә-яғ?="?"=S=LOC'
    assert format_analysis(unconfirmed) == 'өфө?="?"=S=LOC'
    assert format_analysis(guess, mark_uncertain=False) == "тирә-яғ=S=LOC"


def test_xml_style():
    analysis = Analysis(lemma="бы", pos="SPRO", glosses=("DAT",), affixes=("нан",),
                        translation="он", priority=1)
    assert (format_analysis(analysis, "xml")
            == '<ana lex="бы" morph="нан" gr="SPRO,dat" trans="он"></ana>')


def test_xml_style_without_affixes_and_translation():
    analysis = Analysis(lemma="2016", pos="NUM", priority=1)
    assert format_analysis(analysis, "xml") == '<ana lex="2016" gr="NUM" trans=""></ana>'


def test_corpus_style():
    nominal = Analysis(lemma="милек", pos="S", glosses=("NOM", "SG"),
                       affixes=("Ø",), translation="имущество", priority=1)
    postposition = Analysis(lemma="тыш", pos="POST", priority=1)
    comparative = Analysis(lemma="күп", pos="ADJ", glosses=("COMP",), priority=1)
    several_cases = Analysis(lemma="күҙ", pos="S",
                             glosses=("DAT", "ACC", "LOC"), priority=1)

    # нулевой аффикс и перевод в корпусный формат не попадают
    assert format_analysis(nominal, "corpus") == '<ana lex="милек" gr="S = nom sg"/>'
    assert format_analysis(postposition, "corpus") == '<ana lex="тыш" gr="POST"/>'
    # класс ADJ в корпусе назван A
    assert format_analysis(comparative, "corpus") == '<ana lex="күп" gr="A = comp"/>'
    assert format_analysis(several_cases, "corpus") == '<ana lex="күҙ" gr="S = dat acc loc"/>'


def test_corpus_style_never_adds_question_marks():
    guess = Analysis(lemma="тирә-яғ", pos="S", glosses=("LOC",), priority=3)
    assert format_analysis(guess, "corpus") == '<ana lex="тирә-яғ" gr="S = loc"/>'


def test_json_style():
    analysis = Analysis(lemma="милек", pos="S", glosses=("NOM", "SG"),
                        translation="имущество", priority=1)
    data = json.loads(format_analysis(analysis, "json"))
    assert data == {
        "lemma": "милек",
        "pos": "S",
        "glosses": ["NOM", "SG"],
        "affixes": [],
        "priority": 1,
        "translation": "имущество",
    }


def test_analysis_to_dict_omits_empty_translation():
    assert "translation" not in analysis_to_dict(Analysis(lemma="тыш", pos="POST"))


def test_unknown_style():
    with pytest.raises(ValueError):
        format_analysis(Analysis(lemma="тыш", pos="POST"), "yaml")


def test_format_word():
    assert format_word("2016") == "2016=NUM"
    assert format_word("2016", style="corpus") == '<ana lex="2016" gr="NUM"/>'
    assert format_word("-") == ""
