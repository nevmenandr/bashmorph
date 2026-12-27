"""Разметка башкирского текста в XML-файлах параллельного корпуса.

Речь о русско-башкирском параллельном корпусе, доступном в
`Национальном корпусе русского языка
<https://ruscorpora.ru/search?search=CgkyBwgFEgNiYWs%253D>`_.

В файлах ``bash-para`` на одну русскую фразу приходится один башкирский блок::

    <para id="1">
      <az lang="rus">По количеству зарегистрированных прав …</az>
      <az lang="bak">Күсемһеҙ милек объекттарына теркәлгән хоҡуҡтар һаны …</az>
    </para>

Размечается только блок ``<az lang="bak">``; остальной текст файла (русские
блоки, теги, отступы) остаётся байт в байт. Результат повторяет формат
параллельных корпусов НКРЯ::

    <az lang="bak">
    <se><w><ana lex="күс" gr="S = poss 1p sg car"/>Күсемһеҙ</w> <w><ana lex="милек" gr="S = nom sg"/>милек</w></se>
    </az>

Если разметка нужна для текста без XML или для другой схемы тегов, есть
:mod:`bashmorph.writers` (форматы ``xml``/``tsv``/``conllu``/``json``) и
подкоманда ``bashmorph mark-text``, а также параметры ``element`` и ``lang``
(см. :func:`block_regex`).

Если анализатор словоформу не разобрал, включаются эвристики
(:class:`MarkupOptions`). Они появились после разметки корпуса объёмом
2,3 млн словоформ и покрывают самые частые классы остатка: дефисные сложения,
«ц» вместо «ң», междометия, аббревиатуры без гласных.
"""

from __future__ import annotations

import os
import re
from collections.abc import Iterable, Iterator
from dataclasses import dataclass, field

from .analyzer import Analysis, analyze
from .format import format_analysis
from .normalize import has_alnum, has_vowel, split_tokens

__all__ = [
    "AZ_RE",
    "MarkupOptions",
    "MarkupStats",
    "WordAnalyzer",
    "block_regex",
    "collect_files",
    "markup_block",
    "markup_file",
    "markup_text",
]

#: Блок башкирского текста — частный случай :func:`block_regex`.
AZ_RE = re.compile(r'(<az\s+lang="bak"\s*>)(.*?)(</az>)', re.DOTALL)

_BOM = "\ufeff"

#: междометия и звукоподражания: короткие слоги через дефис или растянутый гласный
_ONOMATOPOEIA_RE = re.compile("^([а-яёәөү]{1,4}-)+[а-яёәөү]{1,4}$")
_STRETCHED_VOWEL_RE = re.compile("(а|ә|у|ү|ы|е|и|о|ө|э)\\1{2,}")

_LATIN_RE = re.compile("[a-zA-Z]")


def block_regex(element: str = "az", lang: str = "bak") -> re.Pattern:
    """Регулярное выражение для блоков вида ``<element lang="lang">…</element>``.

    :param element: имя тега (по умолчанию ``az`` — как в корпусе)
    :param lang: значение атрибута ``lang``; пустая строка — любой язык
        (то есть размечать будем все блоки этого тега)

    >>> block_regex().pattern
    '(<az\\\\s+lang="bak"\\\\s*>)(.*?)(</az>)'
    """
    if lang:
        return re.compile(
            rf'(<{element}\s+lang="{lang}"\s*>)(.*?)(</{element}>)',
            re.DOTALL,
        )
    return re.compile(rf"(<{element}\b[^>]*>)(.*?)(</{element}>)", re.DOTALL)


def esc_text(text: str) -> str:
    """Экранировать текст для XML."""
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def esc_attr(text: str) -> str:
    """Экранировать значение атрибута."""
    return esc_text(text).replace('"', "&quot;")


@dataclass
class MarkupOptions:
    """Какие эвристики включать, когда анализатор слово не разобрал."""

    #: дефисные сложения и редупликации: пробовать части (күҙмә-күҙ, фабрика-завод)
    split_hyphen: bool = True
    #: «ц» вместо «ң» — дефект текстов (уныц, россияныц)
    fix_ts: bool = True
    #: междометия и звукоподражания (ах-ах, э-э-э, тс-с-с) → INTJ
    guess_interjections: bool = True
    #: слова без гласных (мг, бб, кдж) → ABBR
    guess_abbreviations: bool = True
    #: часть речи для окончательно неразобранных словоформ
    unknown_pos: str = "BOR"


@dataclass
class MarkupStats:
    """Счётчики обработки — печатаются в конце ``bashmorph mark-corpus``."""

    files: int = 0
    files_empty: int = 0
    blocks: int = 0
    blocks_skipped: int = 0
    tokens: int = 0
    unknown: int = 0
    by_hyphen: int = 0
    by_ts_fix: int = 0
    interjections: int = 0
    abbreviations: int = 0
    errors: int = 0
    unknown_words: dict[str, int] = field(default_factory=dict)


class WordAnalyzer:
    """Разбор словоформы для разметки: кэш и эвристики.

    Один экземпляр живёт на весь прогон: словарный разбор считается один раз
    на словоформу (в корпусе 2,3 млн вхождений и 153 тыс. разных словоформ).

    :meth:`analyses` отдаёт разборы как объекты :class:`~bashmorph.analyzer.Analysis`
    (ими пользуются выходные форматы), :meth:`anas` — готовую строку
    ``<ana …/>`` в корпусном стиле.
    """

    def __init__(self, options: MarkupOptions | None = None,
                 stats: MarkupStats | None = None) -> None:
        self.options = options or MarkupOptions()
        self.stats = stats if stats is not None else MarkupStats()
        self._cache: dict[str, tuple[Analysis, ...]] = {}

    # -- публичный интерфейс -------------------------------------------------

    def analyses(self, word: str) -> tuple[Analysis, ...]:
        """Разборы словоформы (с эвристиками, если словарь не помог)."""
        key = word.lower()
        cached = self._cache.get(key)
        if cached is None:
            cached = tuple(self._resolve(word))
            self._cache[key] = cached
        return cached

    def anas(self, word: str) -> str:
        """Строка ``<ana …/>`` (или несколько) для словоформы."""
        return "".join(format_analysis(a, style="corpus") for a in self.analyses(word))

    @property
    def cache_size(self) -> int:
        """Сколько разных словоформ уже разобрано."""
        return len(self._cache)

    # -- внутреннее ----------------------------------------------------------

    def _resolve(self, word: str) -> list[Analysis]:
        """Словарный разбор, затем эвристики, в конце — «не знаю»."""
        analyses = _reliable(analyze(word))
        if analyses:
            return analyses

        for heuristic in (self._hyphen_parts, self._ts_fix):
            found = heuristic(word)
            if found:
                return found

        if self._abbreviation(word):
            return [Analysis(lemma=word.lower(), pos="ABBR", priority=2)]
        if self._interjection(word):
            return [Analysis(lemma=word.lower(), pos="INTJ", priority=2)]

        if not _LATIN_RE.search(word):
            self.stats.unknown += 1
            key = word.lower()
            self.stats.unknown_words[key] = self.stats.unknown_words.get(key, 0) + 1

        return [Analysis(lemma=word.lower(), pos=self.options.unknown_pos, priority=4)]

    def _hyphen_parts(self, word: str) -> list[Analysis]:
        """Дефисное сложение: разобрать по частям и взять первую разобранную."""
        if not self.options.split_hyphen or "-" not in word:
            return []
        for part in word.split("-"):
            if not part:
                continue
            analyses = _reliable(analyze(part))
            if analyses:
                self.stats.by_hyphen += 1
                return analyses
        return []

    def _ts_fix(self, word: str) -> list[Analysis]:
        """«ц» вместо «ң»: уныц → уның."""
        if not self.options.fix_ts or "ц" not in word.lower():
            return []
        fixed = word.replace("ц", "ң").replace("Ц", "Ң")
        analyses = _reliable(analyze(fixed))
        if analyses:
            self.stats.by_ts_fix += 1
            return analyses
        return []

    def _abbreviation(self, word: str) -> bool:
        """Слово без гласных: мг, бб, кдж."""
        if not self.options.guess_abbreviations:
            return False
        if len(word) <= 5 and not has_vowel(word):
            self.stats.abbreviations += 1
            return True
        return False

    def _interjection(self, word: str) -> bool:
        """Междометие или звукоподражание: ах-ах, э-э-э, тс-с-с, уф-ф."""
        if not self.options.guess_interjections:
            return False
        low = word.lower()
        if _ONOMATOPOEIA_RE.match(low) or _STRETCHED_VOWEL_RE.search(low):
            self.stats.interjections += 1
            return True
        return False


def _reliable(analyses: Iterable[Analysis]) -> list[Analysis]:
    """Оставить разборы, которые что-то говорят о слове (кроме «не знаю»)."""
    return [a for a in analyses if a.pos != "BOR"]


def _render_analyses(analyses: Iterable[Analysis]) -> str:
    """Разборы → строка ``<ana …/><ana …/>`` в корпусном стиле."""
    return "".join(format_analysis(a, style="corpus") for a in analyses)


# ---------------------------------------------------------------------------
# Разметка блоков
# ---------------------------------------------------------------------------

def markup_block(inner: str, analyzer: WordAnalyzer) -> str | None:
    """Содержимое ``<az lang="bak">…</az>`` → строка ``<se>…</se>``.

    Возвращает ``None``, если в блоке нет текста.
    """
    tokens = inner.lstrip(_BOM).split()
    if not tokens:
        return None

    rendered: list[str] = []
    for token in tokens:
        before, word, after = next(iter(split_tokens(token)), (token, "", ""))
        if word and has_alnum(word):
            rendered.append(
                f"{esc_text(before)}<w>{analyzer.anas(word)}"
                f"{esc_text(word)}</w>{esc_text(after)}")
        else:
            rendered.append(esc_text(token))

    analyzer.stats.blocks += 1
    analyzer.stats.tokens += len(tokens)
    return "<se>" + " ".join(rendered) + "</se>"


def markup_text(
    text: str,
    analyzer: WordAnalyzer,
    element: str = "az",
    lang: str = "bak",
) -> tuple[str, int]:
    """Разметить блоки ``<element lang="lang">`` в тексте файла.

    :param element: имя тега блока (по умолчанию ``az``)
    :param lang: значение атрибута ``lang``; пустая строка — любой язык
    :returns: ``(новый текст, сколько блоков найдено)``
    """
    found = [0]
    pattern = block_regex(element, lang)

    def replace(match: re.Match) -> str:
        found[0] += 1
        open_tag, inner, close_tag = match.group(1), match.group(2), match.group(3)

        if "<se>" in inner or "<w>" in inner:          # уже размечено
            analyzer.stats.blocks_skipped += 1
            return match.group(0)

        block = markup_block(inner, analyzer)
        if block is None:
            return match.group(0)

        # сохраняем отступ закрывающего тега
        trailing = inner[len(inner.rstrip()):]
        indent = trailing.lstrip("\n") if "\n" in trailing else ""
        return open_tag + "\n" + block + "\n" + indent + close_tag

    return pattern.sub(replace, text), found[0]


def markup_file(
    src: str,
    dst: str,
    analyzer: WordAnalyzer,
    quiet: bool = False,
    element: str = "az",
    lang: str = "bak",
) -> int:
    """Разметить один файл: ``src`` → ``dst``. Возвращает число блоков."""
    with open(src, encoding="utf-8") as handle:
        text = handle.read()

    new_text, blocks = markup_text(text, analyzer, element=element, lang=lang)

    directory = os.path.dirname(dst)
    if directory and not os.path.isdir(directory):
        os.makedirs(directory)

    with open(dst, "w", encoding="utf-8") as handle:
        handle.write(new_text)

    if blocks:
        analyzer.stats.files += 1
    else:
        analyzer.stats.files_empty += 1

    if not quiet:
        print(f"    башкирских блоков: {blocks:3d}")
    return blocks


def collect_files(paths: Iterable[str]) -> Iterator[tuple[str, str]]:
    """Пройти по каталогам и вернуть пары ``(полный путь, путь внутри каталога)``."""
    for path in paths:
        path = os.path.abspath(path)
        if os.path.isfile(path):
            yield path, os.path.basename(path)
            continue
        for root, dirs, files in os.walk(path):
            dirs.sort()
            for name in sorted(files):
                if name.startswith("."):
                    continue
                full = os.path.join(root, name)
                yield full, os.path.relpath(full, path)
