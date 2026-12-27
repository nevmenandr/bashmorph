"""Части речи и глоссы: состав, справка и перевод в «формат корпуса».

Номенклатура глосс и их расшифровки — по книге: Орехов Б. В. Башкирский стих
XX века. Корпусное исследование. — СПб.: Алетейя, 2019 — раздел «Список
глосс» (там каждый тег расшифрован по-английски и по-русски). В 1.0.0
добавлены три глоссы, которых в книге нет: ``DERIV.INSTR`` (имя орудия,
новое в 1.0.0), ``NEG.FUT.INDF`` (отрицательное будущее) и ``dial.PL``
(диалектное множественное) — они помечены в :data:`GLOSSES`.

В анализаторе глоссы записаны в канонической нотации (``NOM``, ``SG``,
``POSS.3SG/PL``, ``PST.INDF``, ``DERIV.ABSTR`` …). В формате параллельных
корпусов НКРЯ принята другая запись: ``nom``, ``sg``, ``poss 3p sg/pl``,
``praetindef``, ``deriv nmlz``, а класс ``ADJ`` назван ``A``.

>>> corpus_gloss("POSS.3SG/PL")
'poss 3p sg/pl'
>>> corpus_pos("ADJ")
'A'
"""

from __future__ import annotations

__all__ = [
    "CORPUS_GLOSSES",
    "CORPUS_POS",
    "GLOSSES",
    "GLOSSES_EN",
    "PARTS_OF_SPEECH",
    "corpus_gloss",
    "corpus_pos",
    "known_glosses",
]


#: Части речи, которые выдаёт анализатор (значение — расшифровка по книге).
PARTS_OF_SPEECH: dict[str, str] = {
    "S": "существительное (substantive)",
    "V": "глагол (verb)",
    "ADJ": "адъектив (adjective); класс объединяет прилагательные и наречия",
    "NUM": "числительное (numeral)",
    "SPRO": "местоимение (pronoun)",
    "PART": "частица (particle)",
    "POST": "послелог (postposition)",
    "CONJ": "союз (conjunction)",
    "INTJ": "междометие (interjunction)",
    "BOR": "заимствованная или неразобранная словоформа",
    "ABBR": "аббревиатура",
}

#: Канонические глоссы анализатора и их значения (по «Списку глосс» книги).
GLOSSES: dict[str, str] = {
    # имя: число и падеж
    "NOM": "основной падеж (nominative case)",
    "SG": "единственное число (singular)",
    "PL": "множественное число (plural)",
    "dial.PL": "множественное число, диалектное -нар/-нәр [в книге нет]",
    "ACC": "винительный падеж (accusative case)",
    "DAT": "дательный падеж (dative case)",
    "LOC": "местно-временной падеж (locative case)",
    "ABL": "исходный падеж (ablative case)",
    "GEN": "родительный падеж (genitive case)",
    "ABE": "абессив (abessive case)",
    # принадлежность
    "POSS.1SG": "принадлежность, 1-е лицо ед. ч. (possessive)",
    "POSS.2SG": "принадлежность, 2-е лицо ед. ч. (possessive)",
    "POSS.3SG": "принадлежность, 3-е лицо ед. ч. (possessive)",
    "POSS.3SG/PL": "принадлежность, 3-е лицо ед. и мн. ч. (possessive)",
    "POSS.1PL": "принадлежность, 1-е лицо мн. ч. (possessive)",
    "POSS.2PL": "принадлежность, 2-е лицо мн. ч. (possessive)",
    "IPOSS": "неличная принадлежность (impersonal possessive), минеке «мой»",
    # сказуемость
    "PRED.1SG": "сказуемость, 1-е лицо ед. ч. (predicative)",
    "PRED.2SG": "сказуемость, 2-е лицо ед. ч. (predicative)",
    "PRED.1PL": "сказуемость, 1-е лицо мн. ч. (predicative)",
    "PRED.2PL": "сказуемость, 2-е лицо мн. ч. (predicative)",
    # клитики
    "clit.UNCERT": "клитика со значением неуверенности (uncertainty)",
    "clit.UNDEF": "клитика со значением предположительности (undefiniteness)",
    "clit.INTERROG": "клитика со значением вопросительности (interrogative)",
    "clit.REQUEST": "клитика со значением просьбы (request)",
    # глагол: времена и наклонения
    "PRES": "настоящее время (present tense)",
    "PST.DEF": "прошедшее определённое (past definite tense)",
    "PST.INDF": "прошедшее неопределённое (past indefinite tense)",
    "FUT.INDF": "будущее неопределённое (future indefinite tense)",
    "NEG.FUT.INDF": "отрицательное будущее неопределённое, -маҫ/-мәҫ [в книге нет]",
    "FUT.DEF": "будущее определённое (future definite tense)",
    "IMP": "повелительное наклонение (imperative mood)",
    "COND": "условное наклонение (conditional mood)",
    "OPT": "желательное наклонение (optative mood)",
    "DESI": "наклонение намерения (desiderative mood)",
    "INF": "инфинитив (infinitive)",
    "SUP": "имя действия (supin)",
    "GER": "деепричастие (gerund)",
    # глагол: залог и отрицание
    "PASS": "страдательный залог (passive genus)",
    "CAUS": "понудительный залог (causative genus)",
    "RECP": "взаимный залог (reciprocal genus)",
    "REFL/PASS": "возвратный или страдательный залог (reflexive or passive genus)",
    "NEG": "отрицание (negation)",
    "ACYCL": "непериодическое действие (acyclic)",
    # лицо и число
    "1SG": "1-е лицо ед. ч. (first person, singular)",
    "2SG": "2-е лицо ед. ч. (second person, singular)",
    "3SG": "3-е лицо ед. ч. (third person, singular)",
    "1PL": "1-е лицо мн. ч. (first person, plural)",
    "2PL": "2-е лицо мн. ч. (second person, plural)",
    "3PL": "3-е лицо мн. ч. (third person, plural)",
    # прочее
    "COMP": "сравнительная степень (comparative)",
    "ORD": "порядковое (ordinary)",
    "DIVIS": "разделительное (divisive)",
    "COL": "собирательное (collective)",
    "DIST": "выделительное, числительное (distinctive)",
    "ASSIM": "уподобление (assimilation)",
    "APRX": "приблизительное (approximative)",
    # словообразование
    "DERIV.ABSTR": "абстрактное существительное (abstract noun), -лыҡ/-лек",
    "DERIV.AGENS": "со значением деятеля (agens noun), -сы/-се, -ыусы/-еүсе",
    "DERIV.INSTR": "имя орудия (instrument noun), -ғыс/-гес [в книге нет]",
}

#: Английские названия глосс — как в «Списке глосс» книги.
GLOSSES_EN: dict[str, str] = {
    "NOM": "nominative case",
    "SG": "singular",
    "PL": "plural",
    "dial.PL": "dialectal plural",
    "ACC": "accusative case",
    "DAT": "dative case",
    "LOC": "locative case",
    "ABL": "ablative case",
    "GEN": "genitive case",
    "ABE": "abessive case",
    "POSS.1SG": "possessive, first person, singular",
    "POSS.2SG": "possessive, second person, singular",
    "POSS.3SG": "possessive, third person, singular",
    "POSS.3SG/PL": "possessive, third person, singular or plural",
    "POSS.1PL": "possessive, first person, plural",
    "POSS.2PL": "possessive, second person, plural",
    "IPOSS": "impersonal possessive",
    "PRED.1SG": "predicative, first person, singular",
    "PRED.2SG": "predicative, second person, singular",
    "PRED.1PL": "predicative, first person, plural",
    "PRED.2PL": "predicative, second person, plural",
    "clit.UNCERT": "uncertainty",
    "clit.UNDEF": "undefiniteness",
    "clit.INTERROG": "interrogative",
    "clit.REQUEST": "request",
    "PRES": "present tense",
    "PST.DEF": "past definite tense",
    "PST.INDF": "past indefinite tense",
    "FUT.INDF": "future indefinite tense",
    "NEG.FUT.INDF": "negative future indefinite tense",
    "FUT.DEF": "future definite tense",
    "IMP": "imperative mood",
    "COND": "conditional mood",
    "OPT": "optative mood",
    "DESI": "desiderative mood",
    "INF": "infinitive",
    "SUP": "supin",
    "GER": "gerund",
    "PASS": "passive genus",
    "CAUS": "causative genus",
    "RECP": "reciprocal genus",
    "REFL/PASS": "reflexive or passive genus",
    "NEG": "negation",
    "ACYCL": "acyclic",
    "1SG": "first person, singular",
    "2SG": "second person, singular",
    "3SG": "third person, singular",
    "1PL": "first person, plural",
    "2PL": "second person, plural",
    "3PL": "third person, plural",
    "COMP": "comparative",
    "ORD": "ordinary",
    "DIVIS": "divisive",
    "COL": "collective",
    "DIST": "distinctive",
    "ASSIM": "assimilation",
    "APRX": "approximative",
    "DERIV.ABSTR": "abstract noun",
    "DERIV.AGENS": "agens noun",
    "DERIV.INSTR": "instrument noun",
}

#: Каноническая глосса → запись в формате параллельных корпусов НКРЯ.
CORPUS_GLOSSES: dict[str, str] = {
    "NOM": "nom",
    "SG": "sg",
    "PL": "pl",
    "dial.PL": "dial pl",
    "ACC": "acc",
    "DAT": "dat",
    "LOC": "loc",
    "ABL": "abl",
    "GEN": "gen",
    "ABE": "car",
    "POSS.1SG": "poss 1p sg",
    "POSS.2SG": "poss 2p sg",
    "POSS.3SG": "poss 3p sg",
    "POSS.3SG/PL": "poss 3p sg/pl",
    "POSS.1PL": "poss 1p pl",
    "POSS.2PL": "poss 2p pl",
    "PRED.1SG": "pred 1p sg",
    "PRED.2SG": "pred 2p sg",
    "PRED.1PL": "pred 1p pl",
    "PRED.2PL": "pred 2p pl",
    "clit.UNCERT": "clit uncert",
    "clit.UNDEF": "clit undef",
    "clit.INTERROG": "clit interrog",
    "clit.REQUEST": "clit request",
    "PRES": "praes",
    "PST.DEF": "praetdef",
    "PST.INDF": "praetindef",
    "FUT.INDF": "futindef",
    "NEG.FUT.INDF": "neg futindef",
    "FUT.DEF": "futdef",
    "IMP": "imper",
    "COND": "cond",
    "OPT": "opt",
    "DESI": "desi",
    "INF": "inf",
    "SUP": "sup",
    "GER": "ger",
    "PASS": "pass",
    "CAUS": "caus",
    "RECP": "recp",
    "REFL/PASS": "refl/pass",
    "NEG": "neg",
    "ACYCL": "acycl",
    "1SG": "1p sg",
    "2SG": "2p sg",
    "3SG": "3p sg",
    "1PL": "1p pl",
    "2PL": "2p pl",
    "3PL": "3p pl",
    "COMP": "comp",
    "ORD": "ord",
    "DIVIS": "divis",
    "COL": "col",
    "DIST": "dist",
    "ASSIM": "assim",
    "APRX": "aprx",
    "IPOSS": "iposs",
    "DERIV.ABSTR": "deriv nmlz",
    "DERIV.AGENS": "deriv ag",
    "DERIV.INSTR": "deriv instr",
}

#: Часть речи → запись, принятая в корпусе (прилагательное там названо A).
CORPUS_POS: dict[str, str] = {
    "ADJ": "A",
}


def corpus_gloss(gloss: str) -> str:
    """Перевести каноническую глоссу в запись корпуса.

    Неизвестные глоссы переводятся в нижний регистр (чтобы разметка не ломалась
    при добавлении новых аффиксов).
    """
    return CORPUS_GLOSSES.get(gloss, gloss.lower())


def corpus_pos(pos: str) -> str:
    """Перевести часть речи в запись корпуса."""
    return CORPUS_POS.get(pos, pos)


def known_glosses() -> dict[str, str]:
    """Канонические глоссы с расшифровками (для справки и документации)."""
    return dict(GLOSSES)
