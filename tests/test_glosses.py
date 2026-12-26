"""Тесты справочника глосс и перевода в корпусную номенклатуру."""

from bashmorph import glosses


def test_dictionaries_cover_the_same_glosses():
    assert set(glosses.GLOSSES) == set(glosses.CORPUS_GLOSSES)


def test_corpus_conversion():
    assert glosses.corpus_gloss("NOM") == "nom"
    assert glosses.corpus_gloss("POSS.3SG/PL") == "poss 3p sg/pl"
    assert glosses.corpus_gloss("PST.INDF") == "praetindef"
    assert glosses.corpus_gloss("DERIV.ABSTR") == "deriv nmlz"
    assert glosses.corpus_gloss("DERIV.INSTR") == "deriv instr"
    assert glosses.corpus_gloss("ABE") == "car"


def test_unknown_gloss_is_lowercased():
    """Новая глосса не должна ломать разметку, даже если её забыли описать."""
    assert glosses.corpus_gloss("SOMETHING.NEW") == "something.new"


def test_pos_conversion():
    assert glosses.corpus_pos("ADJ") == "A"
    assert glosses.corpus_pos("S") == "S"


def test_parts_of_speech_documented():
    for pos in ("S", "V", "ADJ", "NUM", "SPRO", "POST", "PART", "CONJ", "INTJ", "BOR",
                "ABBR"):
        assert glosses.PARTS_OF_SPEECH[pos]
