"""Тесты загрузки словарей."""

from bashmorph.dictionary import FUNCTION_WORDS, WORD_DICTS, summary


def test_all_dictionaries_loaded():
    """Все девять словарей на месте и не пусты (иначе имена в bashdict разошлись)."""
    loaded = summary()
    expected = {"S", "V", "ADJ", "NUM", "SPRO", "POST", "PART", "INTJ", "CONJ"}

    assert set(loaded) == expected
    empty = sorted(name for name, size in loaded.items() if size == 0)
    assert not empty, f"пустые словари: {empty}"


def test_nominal_dictionaries_have_translations():
    """Словари знаменательных частей речи хранят переводы."""
    for pos, table in WORD_DICTS.items():
        assert table, pos
        sample = next(iter(table.items()))
        assert isinstance(sample[0], str) and isinstance(sample[1], str), pos
        assert sample[1].strip(), pos


def test_function_words_are_searchable():
    for pos, table in FUNCTION_WORDS.items():
        assert table, pos
        sample = next(iter(table))
        assert sample in table, pos
