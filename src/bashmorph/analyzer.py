"""Ядро морфологического анализа башкирского языка.

Как устроен разбор
------------------

1. :func:`analyze` — входная точка: отсеивает то, что не является башкирской
   словоформой (числа, латиница, односимвольные токены), нормализует слово и
   передаёт его в :func:`kernel_morph`.
2. :func:`kernel_morph` проверяет слово по списку исключений, по словарю
   служебных слов и по словарям основ (слово может само быть основой), а затем
   запускает :func:`_affix_forms_check`.
3. :func:`_affix_forms_check` прогоняет слово через проходы из :data:`PASSES`.
   Каждый проход — это набор таблиц аффиксов (см. :mod:`bashmorph.affixes`) и
   часть речи, для которой эти аффиксы допустимы.
4. Внутри прохода :func:`_affix_analysis` строит **цепочки** гипотез: слово
   последовательно обрезается по аффиксам, а остаток проверяется по словарю
   (:func:`_lookup`). Одна и та же словоформа может дать несколько цепочек.
5. :func:`_grade` присваивает каждой цепочке **приоритет** (1 — основа нашлась
   в словаре, 2-4 — догадки, см. :func:`_priority`), а :func:`_select` оставляет
   только лучшую группу и сортирует результат.

Порядок таблиц в проходе — это порядок снятия аффиксов справа налево: сначала
то, что стоит в конце словоформы. Поэтому словообразовательный аффикс
(``subst_derivation``, ``supin``) идёт в списке раньше залоговых: в
``һүндергес`` = ``һүн + дер + гес`` сначала снимается ``-гес``, затем ``-дер``.

Чередования на конце основы
---------------------------

Конечные ``ҡ``, ``к``, ``п`` основы озвончаются перед аффиксом на гласный:
``тирәяҡ`` → ``тирәяғы``, ``аяҡ`` → ``аяғы``, ``китап`` → ``китабы``. В словаре
слово хранится в глухом виде, поэтому остаток основы перед проверкой
возвращается к словарному виду (:func:`_alternate`), и лемма получается
словарной, а не текстовой.

Если основа в словаре не нашлась (разбор-догадка), лемма всё равно приводится
к литературной форме: конечное ``ғ`` заменяется на ``ҡ``
(:func:`_lemma_for_guess`). В башкирском слове конечного ``ғ`` не бывает, а в
русских заимствованиях (``клуб``, ``город``) его нет и подавно, поэтому для
остальных чередований (``б``/``д``/``г``) догадки не трогаем — иначе ``клубы``
дало бы лемму ``клуп``.

Приоритеты
----------

========  ==========================================================
Приоритет  Значение
========  ==========================================================
1          аффиксы сняты, основа есть в словаре
2          основа есть в словаре, но среди аффиксов есть односимвольный;
           либо догадка без односимвольных аффиксов
3          основа не найдена, снят ровно один аффикс (часть речи S или V)
4          основа не найдена и есть односимвольный аффикс (S или V)
========  ==========================================================

Шкала унаследована от версии 0.7 и сохранена намеренно: на неё настроена
разметка корпуса. В частности, она объясняет, почему ``аяғы`` разбирается как
глагол ``ая`` (``-ғы``, приоритет 1), а не как ``аяҡ + ы`` (приоритет 2).
"""

from __future__ import annotations

import re
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from typing import NamedTuple

from . import affixes as afx
from .dictionary import FUNCTION_WORDS, WORD_DICTS
from .normalize import normalize

__all__ = [
    "PASSES",
    "SPECIAL_ANALYSES",
    "Analysis",
    "Pass",
    "analyze",
    "kernel_morph",
    "matches_limit",
]


# ---------------------------------------------------------------------------
# Модель результата
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Analysis:
    """Один вариант морфологического разбора словоформы.

    :param lemma: лемма (основа в словарной форме)
    :param pos: часть речи, см. :data:`bashmorph.glosses.PARTS_OF_SPEECH`
    :param glosses: цепочка глосс от конца слова к началу, например ``("LOC", "PL")``
    :param affixes: снятые аффиксы в том же порядке, например ``("лар", "ҙа")``
    :param translation: перевод основы, если он есть в словаре
    :param priority: 1 — надёжный разбор, 2-4 — догадки (см. справку модуля)
    """

    lemma: str
    pos: str
    glosses: tuple[str, ...] = ()
    affixes: tuple[str, ...] = ()
    translation: str | None = None
    priority: int = 1

    @property
    def is_reliable(self) -> bool:
        """Разбор опирается на словарь (приоритет 1)."""
        return self.priority == 1

    def __str__(self) -> str:  # pragma: no cover - отладочное представление
        affixes = "+" + "+".join(a for a in self.affixes if a != "Ø") if self.affixes else ""
        glosses = "=" + ",".join(self.glosses) if self.glosses else ""
        return f"{self.lemma}{affixes}{self.pos}{glosses}"


# ---------------------------------------------------------------------------
# Внутренние гипотезы (цепочки «основа + снятые аффиксы»)
# ---------------------------------------------------------------------------

@dataclass
class _Hypothesis:
    """Промежуточная гипотеза разбора: остаток основы и снятые аффиксы."""

    stem: str
    pos: str
    affixes: tuple[str, ...] = ()
    glosses: tuple[str, ...] = ()
    matched: bool = False
    translation: str = ""


#: Чередования: озвончённый конец основы → глухой конец словарной формы.
_ALTERNATIONS: dict[str, str] = {"ғ": "ҡ", "г": "к", "б": "п", "д": "т"}

#: Чередования, которые применяются и к леммам догадок (когда основа в словаре
#: не нашлась). Только «ғ»: конечного «ғ» не бывает ни в башкирских словах,
#: ни в русских заимствованиях, а «б»/«д»/«г» бывают (клуб, город, маг).
_GUESS_LEMMA_ALTERNATIONS: dict[str, str] = {"ғ": "ҡ"}

#: Аффиксы, которые могут стоять сразу после числа: 6-ла, 18-се, 11-гә …
_NUMERAL_SUFFIX_TABLES: tuple[afx.AffixTable, ...] = (
    afx.clit_uncertainty,
    afx.ordinality,
    afx.casus,
    afx.assimilation,
    afx.possessive,
)

_NUMERAL_SUFFIX_RE = re.compile("^([0-9]+)-([" + "а-яА-ЯёЁғҡһҙҫңөүәҒҠҺҘҪҢӨҮӘ" + "]+)$")
_LATIN_RE = re.compile("[a-zA-Z]")
_DIGIT_RE = re.compile("[0-9]")


# ---------------------------------------------------------------------------
# Проходы анализа
# ---------------------------------------------------------------------------

class Pass(NamedTuple):
    """Проход анализа: часть речи, допустимые таблицы аффиксов и ограничение."""

    pos: str
    tables: tuple[afx.AffixTable, ...]
    limit: str
    title: str


#: Проходы в том порядке, в котором их выполняет анализатор.
#:
#: ``limit`` — глосса, которая обязана быть в разборе (иначе гипотеза
#: отбрасывается); нужна, чтобы «глагольные» проходы не давали именных разборов.
#:
#: Повторы таблиц нужны, чтобы допустить несколько аффиксов из одной таблицы
#: подряд: за один проход таблица применяется к словоформе один раз
#: (``genus, genus, genus`` — до трёх залоговых аффиксов: ``кил-дер-ел-гән``).
#: Формы вроде ``тирә-яғыбыҙҙағы`` в повторе не нуждаются: ``-ыбыҙ`` — это
#: отдельный алломорф принадлежности 1-го лица мн. ч.
PASSES: tuple[Pass, ...] = (
    Pass("S", (afx.clit_uncertainty, afx.clit_undefinit, afx.clit_interrogative,
               afx.predicative, afx.casus, afx.assimilation, afx.imp_possessive,
               afx.possessive, afx.pluralis, afx.subst_derivation),
         "", "имя"),
    Pass("SPRO", (afx.clit_uncertainty, afx.clit_undefinit, afx.clit_interrogative,
                  afx.assimilation, afx.casus, afx.imp_possessive, afx.possessive,
                  afx.pluralis),
         "", "местоимение"),
    Pass("NUM", (afx.clit_uncertainty, afx.clit_undefinit, afx.clit_interrogative,
                 afx.predicative, afx.imp_possessive, afx.casus, afx.assimilation,
                 afx.imp_possessive, afx.possessive, afx.pluralis, afx.distinctive,
                 afx.distinctive, afx.approx, afx.ordinality, afx.collective, afx.divis),
         "", "числительное"),
    Pass("ADJ", (afx.clit_uncertainty, afx.clit_undefinit, afx.clit_interrogative,
                 afx.predicative, afx.imp_possessive, afx.casus, afx.possessive,
                 afx.pluralis, afx.compar),
         "", "прилагательное и наречие"),
    # деепричастие
    Pass("V", (afx.clit_uncertainty, afx.clit_undefinit, afx.clit_interrogative,
               afx.compar, afx.gerund, afx.gerund, afx.acyclic, afx.negation,
               afx.genus, afx.genus, afx.genus),
         "GER", "деепричастие"),
    # изъявительное наклонение: настоящее и прошедшее определённое
    Pass("V", (afx.clit_uncertainty, afx.clit_undefinit, afx.clit_interrogative,
               afx.person, afx.person, afx.tense_pres, afx.negation, afx.genus,
               afx.genus, afx.genus, afx.acyclic),
         "", "настоящее и прошедшее определённое"),
    # прошедшее неопределённое
    Pass("V", (afx.clit_uncertainty, afx.clit_undefinit, afx.clit_interrogative,
               afx.assimilation, afx.pluralis, afx.imp_possessive, afx.casus,
               afx.possessive, afx.pluralis, afx.tense_pst_indf, afx.negation,
               afx.genus, afx.genus, afx.genus, afx.acyclic),
         "PST.INDF", "прошедшее неопределённое"),
    # будущее неопределённое (в том числе отрицательное: -маҫ/-мәҫ)
    Pass("V", (afx.clit_uncertainty, afx.clit_undefinit, afx.clit_interrogative,
               afx.person, afx.assimilation, afx.tense_fut_indf, afx.genus,
               afx.genus, afx.genus, afx.acyclic),
         "FUT.INDF", "будущее неопределённое"),
    # будущее определённое
    Pass("V", (afx.clit_uncertainty, afx.clit_undefinit, afx.clit_interrogative,
               afx.person, afx.tense_fut_def, afx.genus, afx.genus, afx.genus,
               afx.negation, afx.acyclic),
         "FUT.DEF", "будущее определённое"),
    # условное наклонение
    Pass("V", (afx.clit_uncertainty, afx.clit_undefinit, afx.clit_interrogative,
               afx.pluralis, afx.possessive, afx.mood, afx.negation, afx.genus,
               afx.genus, afx.genus),
         "COND", "условное наклонение"),
    # желательное наклонение и намерение
    Pass("V", (afx.clit_uncertainty, afx.clit_undefinit, afx.clit_interrogative,
               afx.person, afx.mood, afx.genus, afx.genus, afx.genus),
         "", "желательное наклонение"),
    # инфинитив
    Pass("V", (afx.clit_uncertainty, afx.clit_undefinit, afx.clit_interrogative,
               afx.infinitive, afx.acyclic),
         "INF", "инфинитив"),
    # имя действия
    Pass("V", (afx.clit_uncertainty, afx.clit_undefinit, afx.clit_interrogative,
               afx.predicative, afx.casus, afx.assimilation, afx.imp_possessive,
               afx.possessive, afx.pluralis, afx.supin, afx.genus, afx.genus,
               afx.genus, afx.acyclic),
         "SUP", "имя действия"),
    # просьба (-сы/-се)
    Pass("V", (afx.clit_request, afx.pluralis, afx.person, afx.acyclic),
         "clit.REQUEST", "просьба"),
    # имя орудия: -ғыс/-гес, в том числе от каузативной основы (һүндергес).
    # Добавлено в 1.0.0; порядок таблиц — как в проходе имени, но залоговые
    # аффиксы идут ПОСЛЕ словообразовательного (снимаются после него).
    Pass("S", (afx.clit_uncertainty, afx.clit_undefinit, afx.clit_interrogative,
               afx.predicative, afx.casus, afx.assimilation, afx.imp_possessive,
               afx.possessive, afx.pluralis, afx.subst_derivation, afx.genus,
               afx.genus, afx.genus),
         "DERIV.INSTR", "имя орудия"),
)


#: Готовые наборы длин аффиксов (считаются один раз при импорте).
_LENGTHS: dict[int, list[int]] = {
    id(table): sorted({len(affix) for affix in table}, reverse=True)
    for table in afx.ALL_TABLES.values()
}


def _affix_lengths(table: afx.AffixTable) -> list[int]:
    """Длины аффиксов таблицы, от длинных к коротким (снятие идёт от длинных)."""
    lengths = _LENGTHS.get(id(table))
    if lengths is None:                                   # таблица не из ALL_TABLES
        lengths = sorted({len(affix) for affix in table}, reverse=True)
        _LENGTHS[id(table)] = lengths
    return lengths


# ---------------------------------------------------------------------------
# Проверка основ по словарю
# ---------------------------------------------------------------------------

def _alternate(stem: str) -> str | None:
    """Вернуть основу к словарному виду: ``тирәяғ`` → ``тирәяҡ``.

    В башкирском конечные ``ҡ``, ``к``, ``п`` основы озвончаются перед аффиксом
    на гласный (``тирәяҡ`` — ``тирәяғы``, ``аяҡ`` — ``аяғы``, ``китап`` —
    ``китабы``), а в словаре слово хранится в глухом виде.

    :returns: словарный вариант основы или ``None``, если чередования нет.
    """
    last = stem[-1:]
    if last in _ALTERNATIONS:
        return stem[:-1] + _ALTERNATIONS[last]
    return None


def _lemma_for_guess(stem: str) -> str:
    """Лемма для разбора-догадки: ``тирәяғ`` → ``тирәяҡ``.

    Применяется только к ``ғ`` — см. :data:`_GUESS_LEMMA_ALTERNATIONS`.
    """
    last = stem[-1:]
    if last in _GUESS_LEMMA_ALTERNATIONS:
        return stem[:-1] + _GUESS_LEMMA_ALTERNATIONS[last]
    return stem


def _lookup_derived(stem: str, positions: Sequence[str]) -> tuple[bool, str, str]:
    """Проверить производящую основу для словообразовательного аффикса."""
    alternate = _alternate(stem)
    for pos in positions:
        table = WORD_DICTS.get(pos)
        if not table:
            continue
        if stem in table:
            return True, table[stem], stem
        if alternate is not None and alternate in table:
            return True, table[alternate], alternate
    return False, "", stem


def _lookup(stem: str, pos: str, gloss: str) -> tuple[bool, str, str]:
    """Проверить основу по словарю.

    :returns: ``(найдена, перевод, лемма)`` — лемма может отличаться от основы
        после морфонологического чередования (``тирәяғ`` → ``тирәяҡ``).
    """
    if gloss == "DERIV.ABSTR":
        return _lookup_derived(stem, ("ADJ", "S"))
    if gloss in ("DERIV.AGENS", "DERIV.INSTR"):
        return _lookup_derived(stem, ("V", "S"))

    table = WORD_DICTS.get(pos, {})

    if stem in table:
        return True, table[stem], stem

    alternate = _alternate(stem)
    if alternate is not None:
        # глухой/звонкий вариант конца основы: аяҡ — аяғы, китап — китабы
        if alternate in table:
            return True, table[alternate], alternate
        return False, "", stem

    if pos == "S":
        # русские фамилии на -ов/-ев, -ова/-ева
        if stem[-2:] in ("ов", "ев") or stem[-3:] in ("ова", "ева"):
            return True, stem.capitalize(), stem
        # мягкий знак, отброшенный при записи заимствования
        if stem + "ь" in table:
            return True, table[stem + "ь"], stem

    return False, "", stem


# ---------------------------------------------------------------------------
# Снятие аффиксов
# ---------------------------------------------------------------------------

def _extend(
    chain: list[_Hypothesis],
    item: _Hypothesis,
    num: int,
    table: afx.AffixTable,
    pos: str,
) -> None:
    """Попробовать снять аффикс длины ``num`` и добавить гипотезу в цепочку."""
    stem = item.stem
    if len(stem) <= num:
        return

    candidate = stem[-num:]
    # запрет контактного повтора одного и того же алломорфа (бара-бара)
    if item.affixes and candidate == item.affixes[0]:
        return

    gloss = table.get(candidate)
    if gloss is None:
        return

    matched, translation, lemma = _lookup(stem[:-num], pos, gloss)
    chain.append(_Hypothesis(
        stem=lemma,
        pos=pos,
        affixes=(candidate, *item.affixes),
        glosses=(gloss, *item.glosses),
        matched=matched,
        translation=translation,
    ))


def _affix_analysis(
    word: str,
    tables: Sequence[afx.AffixTable],
    pos: str,
    bucket: list[tuple[int, Analysis]],
    limit: str = "",
) -> None:
    """Один проход: снять со словоформы цепочки аффиксов из ``tables``."""
    chain: list[_Hypothesis] = [_Hypothesis(stem=word, pos=pos)]

    for table in tables:
        # снимок цепочки: аффиксы одной таблицы не могут идти подряд
        snapshot = list(chain)
        for num in _affix_lengths(table):
            for item in snapshot:
                _extend(chain, item, num, table, pos)

    _grade(chain[1:], pos, limit, bucket)


# ---------------------------------------------------------------------------
# Приоритеты и отбор
# ---------------------------------------------------------------------------

def matches_limit(glosses: Sequence[str], limit: str) -> bool:
    """Подходит ли цепочка глосс под ограничение прохода.

    Сравнение не буквальное: глосса ``NEG.FUT.INDF`` проходит ограничение
    ``FUT.INDF``. В версии 0.7 сравнение было ``limit in glosses``, из-за чего
    отрицательные формы будущего неопределённого (``бармаҫ``, ``килмәҫ`` …)
    молча терялись.
    """
    if not limit:
        return True
    return any(g == limit or g.endswith("." + limit) for g in glosses)


def _priority(hypothesis: _Hypothesis) -> int | None:
    """Приоритет гипотезы; ``None`` — гипотезу брать нельзя."""
    if hypothesis.matched:
        # односимвольные аффиксы (-ы, -е, -м, -ң, -н) слишком часто дают
        # ложные срабатывания, поэтому такие разборы чуть менее надёжны
        return 2 if any(len(a) == 1 for a in hypothesis.affixes) else 1

    if hypothesis.pos not in ("S", "V"):
        return None                               # для прочих частей речи догадки не берём

    if len(hypothesis.affixes) == 1:
        return 3
    if any(len(a) == 1 for a in hypothesis.affixes):
        return 4
    return 2


def _grade(
    hypotheses: Iterable[_Hypothesis],
    pos: str,
    limit: str,
    bucket: list[tuple[int, Analysis]],
) -> None:
    """Отобрать из гипотез прохода лучшие и положить их в общий список."""
    seen: set = set()
    graded: list[tuple[int, Analysis]] = []

    for hypothesis in hypotheses:
        if not matches_limit(hypothesis.glosses, limit):
            continue
        if hypothesis.glosses in seen:
            continue
        seen.add(hypothesis.glosses)

        priority = _priority(hypothesis)
        if priority is None:
            continue

        lemma = hypothesis.stem if hypothesis.matched else _lemma_for_guess(hypothesis.stem)
        graded.append((priority, Analysis(
            lemma=lemma,
            pos=pos,
            glosses=hypothesis.glosses,
            affixes=hypothesis.affixes,
            translation=hypothesis.translation or None,
            priority=priority,
        )))

    if not graded:
        return
    best = min(priority for priority, _ in graded)
    bucket.extend(item for item in graded if item[0] == best)


def _select(bucket: Sequence[tuple[int, Analysis]]) -> list[Analysis]:
    """Оставить разборы лучшего приоритета и упорядочить их."""
    if not bucket:
        return []

    best = min(priority for priority, _ in bucket)
    chosen = [analysis for priority, analysis in bucket if priority == best]

    if best == 2 and len(chosen) > 1:
        # из равноценных догадок оставляем те, что подтверждены переводом
        translated = [analysis for analysis in chosen if analysis.translation]
        if translated:
            chosen = translated

    unique: dict[tuple, Analysis] = {}
    for analysis in chosen:
        unique.setdefault(
            (analysis.lemma, analysis.pos, analysis.glosses, analysis.affixes,
             analysis.translation),
            analysis,
        )

    # порядок разборов детерминированный: в 0.7 список дедуплицировался
    # через set(), поэтому он менялся от запуска к запуску
    return sorted(unique.values(), key=lambda a: (a.pos, a.lemma, a.glosses, a.affixes))


def _best_priority(analyses: Iterable[Analysis]) -> int:
    """Лучший (наименьший) приоритет среди разборов; 9 — если разборов нет."""
    return min((analysis.priority for analysis in analyses), default=9)


# ---------------------------------------------------------------------------
# Разбор словоформы
# ---------------------------------------------------------------------------

#: Разборы-исключения: словоформы, у которых снятие аффиксов даёт мусор.
SPECIAL_ANALYSES: dict[str, tuple[Analysis, ...]] = {
    "уға": (Analysis(lemma="ул", pos="SPRO", glosses=("DAT",), affixes=("ға",),
                     translation="он", priority=1),),
    "инең": (Analysis(lemma="и", pos="V", glosses=("PST.DEF", "2SG"),
                      affixes=("не", "ң"), translation="случаться", priority=1),),
    "районы": (Analysis(lemma="район", pos="S", glosses=("POSS.3SG/PL",),
                        affixes=("ы",), translation="район", priority=1),),
    "ҡыҙы": (Analysis(lemma="ҡыҙ", pos="S", glosses=("POSS.3SG/PL",),
                      affixes=("ы",), translation="девушка", priority=1),),
}


def _function_word_check(word: str, bucket: list[tuple[int, Analysis]]) -> None:
    """Проверка по словарю служебных слов (послелоги, частицы, союзы)."""
    for pos, table in FUNCTION_WORDS.items():
        if word in table:
            bucket.append((1, Analysis(lemma=word, pos=pos, priority=1)))


def _whole_word_check(word: str, bucket: list[tuple[int, Analysis]]) -> None:
    """Проверка, равна ли словоформа основе (нулевой аффикс)."""
    if len(word) > 2 and word[-2:] in ("ов", "ев"):
        bucket.append((1, Analysis(lemma=word, pos="S", glosses=("NOM", "SG"),
                                   affixes=("Ø",), translation=word.capitalize(),
                                   priority=1)))
    if len(word) > 3 and word[-3:] in ("ова", "ева"):
        bucket.append((1, Analysis(lemma=word, pos="S", glosses=("NOM", "SG"),
                                   affixes=("Ø",), translation=word.capitalize(),
                                   priority=1)))

    for pos in ("S", "SPRO", "NUM", "ADJ"):
        table = WORD_DICTS.get(pos, {})
        if word in table:
            bucket.append((1, Analysis(lemma=word, pos=pos, glosses=("NOM", "SG"),
                                       affixes=("Ø",), translation=table[word],
                                       priority=1)))

    verbs = WORD_DICTS.get("V", {})
    if word in verbs:
        bucket.append((1, Analysis(lemma=word, pos="V", glosses=("IMP",),
                                   affixes=("Ø",), translation=verbs[word],
                                   priority=1)))


def _affix_forms_check(word: str, bucket: list[tuple[int, Analysis]]) -> None:
    """Все аффиксальные проходы (см. :data:`PASSES`)."""
    for pass_ in PASSES:
        _affix_analysis(word, pass_.tables, pass_.pos, bucket, pass_.limit)


def kernel_morph(word: str) -> list[Analysis]:
    """Разобрать нормализованную словоформу (нижний регистр, без дефисов по краям).

    >>> [str(a) for a in kernel_morph("өфөлә")]        # doctest: +SKIP
    ['өфө+лә=S=LOC']
    """
    if word in SPECIAL_ANALYSES:
        return list(SPECIAL_ANALYSES[word])

    bucket: list[tuple[int, Analysis]] = []
    _function_word_check(word, bucket)
    _whole_word_check(word, bucket)

    # -ых/-и — характерные окончания русских словоформ в башкирском тексте;
    # аффиксальный анализ таких слов даёт только мусор
    if (word.endswith("ых") or word.endswith("и")) and not bucket:
        bucket.append((1, Analysis(lemma=word, pos="BOR", priority=1)))
    elif not (word.endswith("ых") or word.endswith("и")):
        _affix_forms_check(word, bucket)

    return _select(bucket)


# ---------------------------------------------------------------------------
# Числа, аббревиатуры, латиница
# ---------------------------------------------------------------------------

def _numeral_suffix_gloss(suffix: str) -> str | None:
    """Глосса дефисного аффикса при числе: 6-ла → LOC, 18-се → clit.UNCERT."""
    for table in _NUMERAL_SUFFIX_TABLES:
        if suffix in table:
            return table[suffix]
    return None


def _numeral(word: str) -> list[Analysis]:
    """Разбор числительного: «2016», «9-10», «6-ла»."""
    match = _NUMERAL_SUFFIX_RE.match(word)
    if match:
        digits, suffix = match.group(1), match.group(2)
        gloss = _numeral_suffix_gloss(suffix.lower())
        return [Analysis(lemma=digits, pos="NUM",
                         glosses=(gloss,) if gloss else (), priority=1)]
    return [Analysis(lemma=word, pos="NUM", priority=1)]


def analyze(word: str) -> list[Analysis]:
    """Разобрать слово в том виде, в каком оно встречается в тексте.

    Отвечает за предобработку (регистр, ``ё``/``ѳ``, дефисы по краям) и за
    токены, которые не являются башкирскими словоформами. Если в слове есть
    внутренний дефис, а словарного разбора нет, пробуется слитная запись:
    ``тирә-яғыбыҙҙағы`` и ``тирәяғыбыҙҙағы`` — одна и та же словоформа.

    >>> analyze("2016")[0].pos
    'NUM'
    >>> analyze("Fructus")[0].pos
    'BOR'
    >>> analyze("")
    []
    """
    raw = word.strip()
    if not raw or "--" in raw:
        return []

    if _LATIN_RE.search(raw):
        return [Analysis(lemma=raw.lower(), pos="BOR", priority=1)]

    if _DIGIT_RE.search(raw):
        return _numeral(raw)

    if len(raw) == 1:
        if raw == "-":
            return []
        return [Analysis(lemma=raw.lower(), pos="ABBR", priority=1)]

    normalized = normalize(raw)
    if not normalized:
        return []

    analyses = kernel_morph(normalized)

    # дефис внутри слова: «тирә-яғыбыҙҙағы» может писаться и слитно. Если
    # словарного разбора нет, пробуем слитную запись и берём лучший вариант.
    if "-" in normalized and _best_priority(analyses) > 1:
        merged = [*analyses, *kernel_morph(normalized.replace("-", ""))]
        analyses = _select([(a.priority, a) for a in merged])

    return analyses
