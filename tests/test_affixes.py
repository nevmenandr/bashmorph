"""Тесты таблиц аффиксов."""

from bashmorph import affixes, analyzer


def test_all_tables_registered():
    """Каждая таблица из __all__ должна быть в ALL_TABLES."""
    for name in affixes.__all__:
        if name in ("AffixTable", "ALL_TABLES"):
            continue
        assert name in affixes.ALL_TABLES, name


def test_tables_are_well_formed():
    for name, table in affixes.ALL_TABLES.items():
        assert table, f"пустая таблица {name}"
        for affix, gloss in table.items():
            assert affix, name
            assert gloss, (name, affix)
            assert affix == affix.lower(), (name, affix)
            assert affix == affix.strip(), (name, affix)
            # самый длинный аффикс — деепричастный -майынса/-мәйенсә (7 букв)
            assert len(affix) <= 8, (name, affix)


def test_passes_use_registered_tables():
    """Проходы могут ссылаться только на зарегистрированные таблицы."""
    known = {id(table) for table in affixes.ALL_TABLES.values()}
    for pass_ in analyzer.PASSES:
        for table in pass_.tables:
            assert id(table) in known, (pass_.title, sorted(table)[:5])


def test_all_affix_glosses_documented():
    """Каждая глосса из таблиц описана в glosses.py (и в корпусной номенклатуре)."""
    from bashmorph import glosses

    used = {gloss for table in affixes.ALL_TABLES.values() for gloss in table.values()}
    used |= {"NOM", "SG", "IMP"}          # эти глоссы ставит _whole_word_check

    assert not sorted(used - set(glosses.GLOSSES)), "глоссы без описания"
    assert not sorted(used - set(glosses.CORPUS_GLOSSES)), "глоссы без корпусного имени"


def test_gerund_does_not_conflict_with_cases():
    """-а/-ә — это дательный падеж, а не деепричастие (регрессия)."""
    assert "а" not in affixes.gerund
    assert "ә" not in affixes.gerund


def test_negated_future_is_in_table():
    """-маҫ/-мәҫ есть в таблице будущего неопределённого (регрессия 1.0.0)."""
    assert affixes.tense_fut_indf["маҫ"] == "NEG.FUT.INDF"
    assert affixes.tense_fut_indf["мәҫ"] == "NEG.FUT.INDF"


def test_instrument_nouns_are_in_table():
    """-ғыс/-гес добавлены в 1.0.0."""
    for affix in ("ғыс", "гес", "ҡос", "көс"):
        assert affixes.subst_derivation[affix] == "DERIV.INSTR"


def test_pl1_possessive_allomorphs():
    """-ыбыҙ/-ебеҙ — отдельные алломорфы принадлежности 1-го лица мн. ч."""
    assert affixes.possessive["ыбыҙ"] == "POSS.1PL"
    assert affixes.possessive["ебеҙ"] == "POSS.1PL"
