"""Тесты лемматизации: чередования на конце основы.

Тесты механизма не зависят от больших словарей: словари подменяются маленькими
(``monkeypatch``). Проверки на настоящем словаре пропускаются, если нужной
статьи в словаре нет, — чтобы пробел в данных не выглядел как ошибка кода.
"""

import pytest

from bashmorph import analyzer
from bashmorph.analyzer import analyze, kernel_morph
from bashmorph.dictionary import WORD_DICTS


@pytest.fixture
def fake_dict(monkeypatch):
    """Подменить словари: ``fake_dict({"аяҡ": "нога"})``."""
    def install(table, pos="S"):
        monkeypatch.setattr(analyzer, "WORD_DICTS", {pos: table})
        return table
    return install


def _find(analyses, lemma, glosses=None):
    """Найти среди разборов нужный (порядок разборов — не предмет проверки)."""
    for analysis in analyses:
        if analysis.lemma != lemma:
            continue
        if glosses is not None and analysis.glosses != glosses:
            continue
        return analysis
    return None


def _dump(analyses):
    """Компактный вывод всех разборов — для сообщения об ошибке."""
    return [(a.lemma, a.glosses, a.affixes, a.priority, a.translation) for a in analyses]


def _dictionary_has(lemma):
    """Есть ли такая основа хоть в одном словаре пакета."""
    stem = lemma.replace("-", "")
    return any(lemma in table or stem in table for table in WORD_DICTS.values())


# --- чередование ҡ/к/п → ғ/г/б перед аффиксом на гласный ---------------------

def test_alternate_helper():
    assert analyzer._alternate("тирәяғ") == "тирәяҡ"
    assert analyzer._alternate("аяғ") == "аяҡ"
    assert analyzer._alternate("китаб") == "китап"
    assert analyzer._alternate("йөрәг") == "йөрәк"
    assert analyzer._alternate("бала") is None


def test_guess_lemma_normalisation():
    """У догадок конечное «ғ» тоже приводится к «ҡ»."""
    assert analyzer._lemma_for_guess("тирәяғ") == "тирәяҡ"
    assert analyzer._lemma_for_guess("тирәяҡ") == "тирәяҡ"
    # «б», «д», «г» не трогаем: клуб, город, маг — русские заимствования
    assert analyzer._lemma_for_guess("клуб") == "клуб"
    assert analyzer._lemma_for_guess("город") == "город"


def test_lemma_is_dictionary_form(fake_dict):
    """аяҡ + ы → аяғы: лемма должна быть словарной (аяҡ), а не текстовой (аяғ)."""
    fake_dict({"аяҡ": "нога"})

    analyses = kernel_morph("аяғы")
    found = _find(analyses, "аяҡ", ("POSS.3SG/PL",))

    assert found is not None, _dump(analyses)
    assert found.pos == "S"
    assert found.affixes == ("ы",)
    assert found.translation == "нога"


def test_alternation_works_for_derived_stems(fake_dict):
    """Словообразовательный аффикс тоже должен видеть словарную основу."""
    fake_dict({"балыҡ": "рыба"})
    analyses = kernel_morph("балыҡсы")
    assert any(a.lemma == "балыҡ" for a in analyses), _dump(analyses)


# --- принадлежность 1-го лица мн. ч. (-ыбыҙ/-ебеҙ) --------------------------

def test_pl1_possessive_allomorph_is_stripped(fake_dict):
    """тирә-яҡ + ыбыҙ + ҙағы: -ыбыҙ снимается целиком, лемма — словарная."""
    fake_dict({"тирә-яҡ": "окружение"})

    analyses = kernel_morph("тирә-яғыбыҙҙағы")
    found = _find(analyses, "тирә-яҡ", ("POSS.1PL", "IPOSS"))

    assert found is not None, _dump(analyses)
    assert found.affixes == ("ыбыҙ", "ҙағы")
    assert found.priority == 1
    assert found.translation == "окружение"


def test_possessive_after_plural(fake_dict):
    """бала + лар + ыбыҙ: принадлежность после множественного числа."""
    fake_dict({"бала": "ребёнок"})

    analyses = kernel_morph("балаларыбыҙ")
    found = _find(analyses, "бала", ("PL", "POSS.1PL"))

    assert found is not None, _dump(analyses)
    assert found.affixes == ("лар", "ыбыҙ")
    assert found.priority == 1


def test_single_affixes_still_work(fake_dict):
    """Обычные разборы не пострадали."""
    fake_dict({"бала": "ребёнок"})
    analyses = kernel_morph("балалар")
    found = _find(analyses, "бала", ("PL",))
    assert found is not None, _dump(analyses)
    assert found.priority == 1


# --- дефисная и слитная запись ---------------------------------------------

def test_hyphen_fallback(fake_dict):
    """Слово в тексте через дефис, а в словаре — слитно."""
    fake_dict({"тирәяҡ": "окружение"})

    analyses = analyze("тирә-яғыбыҙҙағы")
    found = _find(analyses, "тирәяҡ", ("POSS.1PL", "IPOSS"))

    assert found is not None, _dump(analyses)
    assert found.affixes == ("ыбыҙ", "ҙағы")


def test_hyphen_is_kept_when_dictionary_knows_it(fake_dict):
    """Если словарь знает дефисную запись, она и остаётся."""
    fake_dict({"ата-әсә": "родители"})

    analyses = analyze("ата-әсә")
    found = _find(analyses, "ата-әсә")

    assert found is not None, _dump(analyses)
    assert found.glosses == ("NOM", "SG")
    assert found.priority == 1


# --- требование к лемме: литературная форма даже без словаря ---------------

def test_tiraq_lemma_has_literary_form(fake_dict):
    """тирә-яғыбыҙҙағы (и слитно, и через дефис) → лемма «тирәяҡ», не «тирәяғ»."""
    fake_dict({"бала": "ребёнок"})            # статьи «тирәяҡ» в словаре нет

    for word in ("тирәяғыбыҙҙағы", "тирә-яғыбыҙҙағы"):
        analyses = analyze(word)
        lemmas = {a.lemma for a in analyses}

        assert lemmas, f"слово {word} должно получить хотя бы догадку"
        assert all(not lemma.endswith("ғ") for lemma in lemmas), _dump(analyses)
        assert any(lemma.replace("-", "") == "тирәяҡ" for lemma in lemmas), _dump(analyses)


# --- проверка на настоящем словаре (зависит от данных) ----------------------
#
# «аяғы» сюда не входит: форма неоднозначна — это и глагол «ая» + -ғы
# («пусть пощадит», приоритет 1), и «аяҡ» + -ы («его нога», приоритет 2);
# по шкале приоритетов 0.7 побеждает глагольное чтение.

@pytest.mark.parametrize("word, lemma", [
    ("китабы", "китап"),    # книга
    ("йөрәге", "йөрәк"),    # сердце
])
def test_real_dictionary_lemmas(word, lemma):
    """Частотные существительные должны получать словарную лемму."""
    if not _dictionary_has(lemma):
        pytest.skip(f"в словаре нет статьи {lemma!r} — добавьте её в bashdict.subs")

    lemmas = {a.lemma for a in analyze(word)}
    assert lemma in lemmas, f"для {word} получены леммы: {sorted(lemmas)}"
