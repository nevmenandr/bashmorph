"""Тесты ядра анализа."""

import pytest

from bashmorph.analyzer import analyze, kernel_morph, matches_limit

# --- числа, аббревиатуры, латиница: поведение не зависит от словаря ---------

@pytest.mark.parametrize("word, lemma, glosses", [
    ("2016", "2016", ()),
    ("9-10", "9-10", ()),
    ("6-ла", "6", ("LOC",)),
    ("11-гә", "11", ("DAT",)),
    ("18-се", "18", ("clit.UNCERT",)),
    ("47-се", "47", ("clit.UNCERT",)),
])
def test_numbers(word, lemma, glosses):
    analyses = analyze(word)
    assert len(analyses) == 1
    assert analyses[0].pos == "NUM"
    assert analyses[0].lemma == lemma
    assert analyses[0].glosses == glosses


def test_latin():
    analyses = analyze("Fructus")
    assert analyses[0].pos == "BOR"
    assert analyses[0].lemma == "fructus"


def test_abbreviation():
    assert analyze("Ә")[0].pos == "ABBR"


@pytest.mark.parametrize("word", ["", "   ", "-", "--"])
def test_empty_and_dashes(word):
    assert analyze(word) == []


def test_double_hyphen_is_skipped():
    assert analyze("кеше--ләр") == []


# --- исправленный баг: отрицательное будущее неопределённое -----------------

def test_limit_matches_negated_glosses():
    """NEG.FUT.INDF должен проходить ограничение FUT.INDF (регрессия 1.0.0)."""
    assert matches_limit(("NEG.FUT.INDF",), "FUT.INDF")
    assert matches_limit(("FUT.INDF",), "FUT.INDF")
    assert not matches_limit(("PST.INDF",), "FUT.INDF")
    assert not matches_limit(("NEG.FUT.INDF",), "PST.INDF")
    assert matches_limit((), "")


@pytest.mark.parametrize("word", ["алмаҫ", "булмаҫ", "килмәҫ", "бармаҫ", "ҡалмаҫ",
                                 "күрмәҫ", "эшләмәҫ", "төшмәҫ"])
def test_negative_future_is_analysed(word):
    """Хотя бы одна из частотных отрицательных форм должна разбираться."""
    analyses = [a for a in analyze(word) if "NEG.FUT.INDF" in a.glosses]
    assert analyses, f"не разобрано: {word}"
    assert analyses[0].pos == "V"


# --- приоритеты и детерминизм ----------------------------------------------

@pytest.mark.parametrize("word", ["өфөлә", "милек", "башҡорттарҙа", "килгән", "2016"])
def test_single_priority_per_word(word):
    """Возвращаются разборы только одного (лучшего) приоритета."""
    analyses = analyze(word)
    assert len({a.priority for a in analyses}) <= 1


def test_order_is_deterministic():
    """Порядок разборов не должен зависеть от хеширования."""
    first = analyze("башҡорттарҙа")
    second = analyze("башҡорттарҙа")
    assert first == second
    keys = [(a.pos, a.lemma, a.glosses, a.affixes) for a in first]
    assert keys == sorted(keys)


def test_no_duplicates():
    analyses = analyze("өфөлә")
    keys = [(a.pos, a.lemma, a.glosses, a.affixes) for a in analyses]
    assert len(keys) == len(set(keys))


# --- интеграционные проверки на словаре ------------------------------------

def test_dictionary_based_analysis():
    """Основа из словаря: лемма совпадает со словоформой."""
    analyses = [a for a in kernel_morph("милек") if a.pos == "S"]
    assert analyses, "«милек» должно найтись в словаре"
    assert analyses[0].lemma == "милек"
    assert analyses[0].glosses == ("NOM", "SG")
    assert analyses[0].translation


@pytest.mark.parametrize("word", ["баҫҡыс", "һаҡлағыс", "һүндергес", "бушатҡыс",
                                 "йомдорғос", "тотҡос"])
def test_instrument_nouns(word):
    """Имя орудия на -ғыс/-гес (новое в 1.0.0)."""
    analyses = [a for a in analyze(word) if "DERIV.INSTR" in a.glosses]
    assert analyses, f"не разобрано: {word}"


def test_special_analyses():
    """Список исключений работает."""
    analyses = analyze("уға")
    assert analyses[0].lemma == "ул"
    assert analyses[0].pos == "SPRO"
    assert "DAT" in analyses[0].glosses


def test_case_and_yo_normalisation():
    """Регистр и ё/ѳ нормализуются до разбора."""
    assert analyze("ӨФӨЛӘ") == analyze("өфөлә")
