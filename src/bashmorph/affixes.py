"""Таблицы аффиксов башкирского языка.

Каждая таблица — отображение «алломорф → глосса». Порядок таблиц в
:data:`bashmorph.analyzer.PASSES` определяет, в каком порядке анализатор
снимает аффиксы со словоформы.

Глоссы записаны в канонической нотации анализатора (``NOM``, ``POSS.3SG``,
``PST.INDF``, ``DERIV.ABSTR`` …). Соответствие глосс «формату корпуса»
(``nom``, ``poss 3p sg``, ``praetindef`` …) задаётся в
:mod:`bashmorph.glosses`.

Часть алломорфов закомментирована: они слишком часто дают ложные срабатывания
(например, ``-нда`` как показатель местного падежа). Раскомментировать их стоит
только вместе с расширением словаря и прогоном регрессионных тестов.

Состав таблиц в 1.0.0 не менялся, кроме ``subst_derivation``: туда добавлены
аффиксы имени орудия ``-ғыс/-гес/-ҡос/-көс`` (см. ``DERIV.INSTR``).
"""

from __future__ import annotations

AffixTable = dict[str, str]

__all__ = [
    "ALL_TABLES",
    "AffixTable",
    "acyclic",
    "approx",
    "assimilation",
    "casus",
    "clit_interrogative",
    "clit_request",
    "clit_uncertainty",
    "clit_undefinit",
    "collective",
    "compar",
    "distinctive",
    "divis",
    "genus",
    "gerund",
    "imp_possessive",
    "infinitive",
    "mood",
    "negation",
    "ordinality",
    "person",
    "pluralis",
    "possessive",
    "predicative",
    "subst_derivation",
    "subst_derivation_agens",
    "supin",
    "tense_fut_def",
    "tense_fut_indf",
    "tense_pres",
    "tense_pst_indf",
]


# ---------------------------------------------------------------------------
# Имя: падеж, принадлежность, число, сказуемость, клитики
# ---------------------------------------------------------------------------

casus: AffixTable = {
    # дательный
    "а": "DAT",
    "ә": "DAT",
    "ға": "DAT",
    "гә": "DAT",
    "ҡа": "DAT",
    "кә": "DAT",
    "на": "DAT",
    "нә": "DAT",
    "ңә": "DAT",
    # винительный
    "н": "ACC",
    "ды": "ACC",
    "де": "ACC",
    "до": "ACC",
    "дө": "ACC",
    "ты": "ACC",
    "те": "ACC",
    "то": "ACC",
    "тө": "ACC",
    "ны": "ACC",
    "не": "ACC",
    "но": "ACC",
    "нө": "ACC",
    "ҙы": "ACC",
    "ҙе": "ACC",
    "ҙо": "ACC",
    "ҙө": "ACC",
    # местный
    "ла": "LOC",
    "лә": "LOC",
    "та": "LOC",
    "тә": "LOC",
    "да": "LOC",
    "дә": "LOC",
    "ҙа": "LOC",
    "ҙә": "LOC",
    "ында": "LOC",
    "ендә": "LOC",
    "өндә": "LOC",
    "дағы": "LOC",
    "дәге": "LOC",
    # "нда": "LOC",
    # "ндә": "LOC",
    # исходный
    "нан": "ABL",
    "нән": "ABL",
    "дан": "ABL",
    "дән": "ABL",
    "тан": "ABL",
    "тән": "ABL",
    "ҙан": "ABL",
    "ҙән": "ABL",
    # "ан": "ABL",
    # "ән": "ABL",
    # родительный
    "ның": "GEN",
    "нең": "GEN",
    "ноң": "GEN",
    "нөң": "GEN",
    "дың": "GEN",
    "дең": "GEN",
    "доң": "GEN",
    "дөң": "GEN",
    "тың": "GEN",
    "тең": "GEN",
    "тоң": "GEN",
    "төң": "GEN",
    "ҙың": "GEN",
    "ҙең": "GEN",
    "ҙоң": "GEN",
    "ҙөң": "GEN",
    # абессив (лишительный): эшһеҙ «безработный»
    "һыҙ": "ABE",
    "һеҙ": "ABE",
    "һоҙ": "ABE",
    "һөҙ": "ABE",
}

possessive: AffixTable = {
    # 1-е лицо ед. ч.
    "м": "POSS.1SG",
    "ым": "POSS.1SG",
    "ем": "POSS.1SG",
    "ом": "POSS.1SG",
    "өм": "POSS.1SG",
    # 2-е лицо ед. ч.
    "ң": "POSS.2SG",
    "ың": "POSS.2SG",
    "ең": "POSS.2SG",
    "оң": "POSS.2SG",
    "өң": "POSS.2SG",
    # 3-е лицо (и 3-е лицо мн. ч.)
    "ы": "POSS.3SG/PL",
    "е": "POSS.3SG/PL",
    "о": "POSS.3SG/PL",
    "ө": "POSS.3SG/PL",
    "һы": "POSS.3SG",
    "һе": "POSS.3SG",
    "һо": "POSS.3SG",
    "һө": "POSS.3SG",
    "ын": "POSS.3SG",
    "ен": "POSS.3SG",
    "он": "POSS.3SG",
    "өн": "POSS.3SG",
    # 1-е лицо мн. ч.
    "быҙ": "POSS.1PL",
    "беҙ": "POSS.1PL",
    "боҙ": "POSS.1PL",
    "бөҙ": "POSS.1PL",
    "ыбыҙ": "POSS.1PL",
    "ебеҙ": "POSS.1PL",
    "обоҙ": "POSS.1PL",
    "өбөҙ": "POSS.1PL",
    # 2-е лицо мн. ч.
    "ғыҙ": "POSS.2PL",
    "геҙ": "POSS.2PL",
    "ғоҙ": "POSS.2PL",
    "гөҙ": "POSS.2PL",
    "ығыҙ": "POSS.2PL",
    "егеҙ": "POSS.2PL",
    # "лары": "POSS3PL",
    # "ләре": "POSS3PL",
    # "дары": "POSS3PL",
    # "дәре": "POSS3PL",
    # "тары": "POSS3PL",
    # "тәре": "POSS3PL",
    # "ҙары": "POSS3PL",
    # "ҙәре": "POSS3PL",
}

# аффикс принадлежности при субстантивированном прилагательном: минеке «мой»
imp_possessive: AffixTable = {
    "ныҡы": "IPOSS",
    "неке": "IPOSS",
    "ноҡо": "IPOSS",
    "нөкө": "IPOSS",
    "дыҡы": "IPOSS",
    "деке": "IPOSS",
    "доҡо": "IPOSS",
    "дөкө": "IPOSS",
    "тыҡы": "IPOSS",
    "теке": "IPOSS",
    "тоҡо": "IPOSS",
    "төкө": "IPOSS",
    "ҙыҡы": "IPOSS",
    "ҙеке": "IPOSS",
    "ҙоҡо": "IPOSS",
    "ҙөкө": "IPOSS",
    "дағы": "IPOSS",
    "дәге": "IPOSS",
    "ҙағы": "IPOSS",
    "ҙәге": "IPOSS",
    "лағы": "IPOSS",
    "ләге": "IPOSS",
    # "ғы": "IPOSS",
    # "ге": "IPOSS",
}

pluralis: AffixTable = {
    "лар": "PL",
    "ләр": "PL",
    "дар": "PL",
    "дәр": "PL",
    "тар": "PL",
    "тәр": "PL",
    "ҙар": "PL",
    "ҙәр": "PL",
    "нар": "dial.PL",
    "нәр": "dial.PL",
}

# предикативные аффиксы: уҡытыусымын «я учитель»
predicative: AffixTable = {
    "мын": "PRED.1SG",
    "мен": "PRED.1SG",
    "мон": "PRED.1SG",
    "мөн": "PRED.1SG",
    "һың": "PRED.2SG",
    "һең": "PRED.2SG",
    "һоң": "PRED.2SG",
    "һөң": "PRED.2SG",
    "быҙ": "PRED.1PL",
    "беҙ": "PRED.1PL",
    "боҙ": "PRED.1PL",
    "бөҙ": "PRED.1PL",
    "һығыҙ": "PRED.2PL",
    "һегеҙ": "PRED.2PL",
    "һоғоҙ": "PRED.2PL",
    "һөгөҙ": "PRED.2PL",
}

clit_uncertainty: AffixTable = {
    "сы": "clit.UNCERT",
    "се": "clit.UNCERT",
    "со": "clit.UNCERT",
    "сө": "clit.UNCERT",
}

clit_undefinit: AffixTable = {
    "дыр": "clit.UNDEF",
    "дер": "clit.UNDEF",
    "дор": "clit.UNDEF",
    "дөр": "clit.UNDEF",
    "тыр": "clit.UNDEF",
    "тер": "clit.UNDEF",
    "тор": "clit.UNDEF",
    "төр": "clit.UNDEF",
    "ҙыр": "clit.UNDEF",
    "ҙер": "clit.UNDEF",
    "ҙор": "clit.UNDEF",
    "ҙөр": "clit.UNDEF",
    "лыр": "clit.UNDEF",
    "лер": "clit.UNDEF",
    "лор": "clit.UNDEF",
    "лөр": "clit.UNDEF",
}

clit_interrogative: AffixTable = {
    "мы": "clit.INTERROG",
    "ме": "clit.INTERROG",
    "мо": "clit.INTERROG",
    "мө": "clit.INTERROG",
    "микән": "clit.INTERROG",
}

clit_request: AffixTable = {
    "сы": "clit.REQUEST",
    "се": "clit.REQUEST",
    "со": "clit.REQUEST",
    "сө": "clit.REQUEST",
    "һана": "clit.REQUEST",
    "һәнә": "clit.REQUEST",
}

# ---------------------------------------------------------------------------
# Числительное
# ---------------------------------------------------------------------------

# приблизительность: унлап «около десяти»
approx: AffixTable = {
    "лап": "APRX",
    "ләп": "APRX",
    "лаған": "APRX",
    "ләгән": "APRX",
}

# разделительность: берешәр «по одному»
divis: AffixTable = {
    "ар": "DIVIS",
    "әр": "DIVIS",
    "шар": "DIVIS",
    "шәр": "DIVIS",
    "ышар": "DIVIS",
    "ешәр": "DIVIS",
    "өшәр": "DIVIS",
}

# собирательность: икәү «двое»
collective: AffixTable = {
    "ау": "COL",
    "әү": "COL",
}

# порядковость: беренсе «первый»
ordinality: AffixTable = {
    "ынсы": "ORD",
    "енсе": "ORD",
    "нсы": "ORD",
    "нсе": "ORD",
    "өнсө": "ORD",
}

# выделительность: беҙҙеңһе «из наших»
distinctive: AffixTable = {
    "һы": "DIST",
    "һе": "DIST",
    "һо": "DIST",
    "һө": "DIST",
    "ыһы": "DIST",
    "еһе": "DIST",
    "өһө": "DIST",
}

# ---------------------------------------------------------------------------
# Прилагательное и наречие (в анализаторе это один класс)
# ---------------------------------------------------------------------------

compar: AffixTable = {
    "раҡ": "COMP",
    "рәк": "COMP",
    "ыраҡ": "COMP",
    "ерәк": "COMP",
    "ораҡ": "COMP",
    "өрәк": "COMP",
}

# уподобление: балалай «по-детски»
assimilation: AffixTable = {
    "лай": "ASSIM",
    "ләй": "ASSIM",
    "тай": "ASSIM",
    "тәй": "ASSIM",
    "дай": "ASSIM",
    "дәй": "ASSIM",
    "ҙай": "ASSIM",
    "ҙәй": "ASSIM",
}

# ---------------------------------------------------------------------------
# Глагол: отрицание, времена, наклонения, неличные формы
# ---------------------------------------------------------------------------

negation: AffixTable = {
    "ма": "NEG",
    "мә": "NEG",
}

# настоящее (на -а/-ә/-й) и прошедшее определённое (на -ды/-ҙы)
tense_pres: AffixTable = {
    "а": "PRES",
    "ә": "PRES",
    "я": "PRES",
    "й": "PRES",
    "ды": "PST.DEF",
    "де": "PST.DEF",
    "до": "PST.DEF",
    "дө": "PST.DEF",
    "ты": "PST.DEF",
    "те": "PST.DEF",
    "то": "PST.DEF",
    "тө": "PST.DEF",
    "ны": "PST.DEF",
    "не": "PST.DEF",
    "но": "PST.DEF",
    "нө": "PST.DEF",
    "ҙы": "PST.DEF",
    "ҙе": "PST.DEF",
    "ҙо": "PST.DEF",
    "ҙө": "PST.DEF",
}

tense_pst_indf: AffixTable = {
    "ған": "PST.INDF",
    "гән": "PST.INDF",
    "ҡан": "PST.INDF",
    "кән": "PST.INDF",
}

tense_fut_indf: AffixTable = {
    "р": "FUT.INDF",
    "ыр": "FUT.INDF",
    "ер": "FUT.INDF",
    "ор": "FUT.INDF",
    "өр": "FUT.INDF",
    # отрицательное будущее неопределённое: бармаҫ «не пойдёт»
    "маҫ": "NEG.FUT.INDF",
    "мәҫ": "NEG.FUT.INDF",
    # "ҫ": "FUT.INDF",
}

tense_fut_def: AffixTable = {
    "асаҡ": "FUT.DEF",
    "әсәк": "FUT.DEF",
    "ясаҡ": "FUT.DEF",
    "йәсәк": "FUT.DEF",
}

mood: AffixTable = {
    "һа": "COND",
    "һә": "COND",
    "һы": "OPT",
    "һе": "OPT",
    "һо": "OPT",
    "һө": "OPT",
    "ғы": "OPT",
    "ге": "OPT",
    "ҡы": "OPT",
    "ке": "OPT",
    "маҡ": "DESI",
    "мәк": "DESI",
    "маҡсы": "DESI",
    "мәксе": "DESI",
}

infinitive: AffixTable = {
    "рға": "INF",
    "ргә": "INF",
    "ырға": "INF",
    "ергә": "INF",
    "орға": "INF",
    "өргә": "INF",
}

# имя действия: барыу «хождение»
supin: AffixTable = {
    "у": "SUP",
    "ү": "SUP",
    "ыу": "SUP",
    "еү": "SUP",
    "оу": "SUP",
    "өү": "SUP",
}

# деепричастие: барып, барғас, барғансы
gerund: AffixTable = {
    "п": "GER",
    "ып": "GER",
    "еп": "GER",
    "оп": "GER",
    "өп": "GER",
    "ғас": "GER",
    "гәс": "GER",
    "ҡас": "GER",
    "кәс": "GER",
    "ғансы": "GER",
    "гәнсе": "GER",
    "ҡансы": "GER",
    "кәнсе": "GER",
    "ғанса": "GER",
    "ҡанса": "GER",
    "кәнсә": "GER",
    "ынса": "GER",
    "енсә": "GER",
    "йынса": "GER",
    "йенсә": "GER",
    "майса": "GER",
    "мәйсә": "GER",
    "майынса": "GER",
    "мәйенсә": "GER",
}

# лицо: барҙыҡ «мы ходили», барғанһың «ты, оказывается, ходил»
person: AffixTable = {
    "м": "1SG",
    "ым": "1SG",
    "ем": "1SG",
    "мен": "1SG",
    "мын": "1SG",
    "һың": "2SG",
    "һең": "2SG",
    "һын": "3SG",
    "һен": "3SG",
    "һон": "3SG",
    "быҙ": "1PL",
    "беҙ": "1PL",
    "ҡ": "1PL",
    "к": "1PL",
    "ғыҙ": "2PL",
    "һығыҙ": "2PL",
    "һегеҙ": "2PL",
    "лар": "3PL",
    "ләр": "3PL",
    "ҙар": "3PL",
    "ҙәр": "3PL",
}

# залог: -л/-н пассив, -т/-дыр каузатив, -ш реципрок/рефлексив
genus: AffixTable = {
    "л": "PASS",
    "ыл": "PASS",
    "ел": "PASS",
    "ол": "PASS",
    "өл": "PASS",
    "ын": "PASS",
    "ен": "PASS",
    "он": "PASS",
    "өн": "PASS",
    "н": "REFL/PASS",
    "т": "CAUS",
    "тыр": "CAUS",
    "тер": "CAUS",
    "дыр": "CAUS",
    "дер": "CAUS",
    "ҙыр": "CAUS",
    "ҙер": "CAUS",
    "ҡыр": "CAUS",
    "гер": "CAUS",
    "кер": "CAUS",
    "ғыр": "CAUS",
    "ш": "RECP",
    "ыш": "RECP",
    "еш": "RECP",
    "ош": "RECP",
    "өш": "RECP",
}

# многократность: бара гелә «ходит постоянно»
acyclic: AffixTable = {
    "гелә": "ACYCL",
    "келә": "ACYCL",
    "ғыла": "ACYCL",
    "ҡыла": "ACYCL",
    "штыр": "ACYCL",
    "ыштыр": "ACYCL",
    "штер": "ACYCL",
    "ештер": "ACYCL",
}

# ---------------------------------------------------------------------------
# Словообразование
# ---------------------------------------------------------------------------

subst_derivation: AffixTable = {
    # -лыҡ/-лек: отвлечённое имя (батырлыҡ «геройство»)
    "лыҡ": "DERIV.ABSTR",
    "лек": "DERIV.ABSTR",
    "лоҡ": "DERIV.ABSTR",
    "лөк": "DERIV.ABSTR",
    "лығ": "DERIV.ABSTR",
    "лег": "DERIV.ABSTR",
    "лоғ": "DERIV.ABSTR",
    "лөг": "DERIV.ABSTR",
    # -сы/-се, -ыусы/-еүсе: имя деятеля (уҡытыусы «учитель»)
    "сы": "DERIV.AGENS",
    "се": "DERIV.AGENS",
    # "со": "DERIV.AGENS",
    # "сө": "DERIV.AGENS",
    "ыусы": "DERIV.AGENS",
    "еүсе": "DERIV.AGENS",
    "оусо": "DERIV.AGENS",
    "өүсө": "DERIV.AGENS",
    # -ғыс/-гес: имя орудия (баҫҡыс «ступень», һүндергес «огнетушитель»).
    # Добавлено в 1.0.0 — раньше такие формы не разбирались вовсе.
    "ғыс": "DERIV.INSTR",
    "гес": "DERIV.INSTR",
    "ғос": "DERIV.INSTR",
    "гөс": "DERIV.INSTR",
    "ҡыс": "DERIV.INSTR",
    "кес": "DERIV.INSTR",
    "ҡос": "DERIV.INSTR",
    "көс": "DERIV.INSTR",
}

# историческая таблица; в ядре не используется, оставлена для совместимости
subst_derivation_agens: AffixTable = {
    "ыусы": "DERIV.AGENS",
    "еүсе": "DERIV.AGENS",
    "оусо": "DERIV.AGENS",
    "өүсө": "DERIV.AGENS",
    # "сы": "DERIV.AGENS",
}

#: Все таблицы аффиксов (для тестов и справки ``bashmorph glosses``).
ALL_TABLES: dict[str, AffixTable] = {
    "acyclic": acyclic,
    "approx": approx,
    "assimilation": assimilation,
    "casus": casus,
    "clit_interrogative": clit_interrogative,
    "clit_request": clit_request,
    "clit_uncertainty": clit_uncertainty,
    "clit_undefinit": clit_undefinit,
    "collective": collective,
    "compar": compar,
    "distinctive": distinctive,
    "divis": divis,
    "genus": genus,
    "gerund": gerund,
    "imp_possessive": imp_possessive,
    "infinitive": infinitive,
    "mood": mood,
    "negation": negation,
    "ordinality": ordinality,
    "person": person,
    "pluralis": pluralis,
    "possessive": possessive,
    "predicative": predicative,
    "subst_derivation": subst_derivation,
    "subst_derivation_agens": subst_derivation_agens,
    "supin": supin,
    "tense_fut_def": tense_fut_def,
    "tense_fut_indf": tense_fut_indf,
    "tense_pres": tense_pres,
    "tense_pst_indf": tense_pst_indf,
}
