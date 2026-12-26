"""Тесты разметки параллельного корпуса."""

from bashmorph.analyzer import analyze
from bashmorph.corpus import (
    MarkupOptions,
    MarkupStats,
    WordAnalyzer,
    block_regex,
    markup_block,
    markup_text,
)

SAMPLE = """<?xml version='1.0' encoding='utf-8'?>
<root>
  <body>
    <p>
      <para id="1">
        <az lang="rus">Привет, мир!</az>
        <az lang="bak">Өфөлә 2016 йылда (4,4 процентҡа) — күп.
        Икенсе һөйләм.
        </az>
      </para>
    </p>
  </body>
</root>
"""


class FakeAnalyzer:
    """Заглушка: не требует словаря, возвращает один и тот же разбор."""

    def __init__(self):
        self.stats = MarkupStats()
        self.words = []

    def anas(self, word):
        self.words.append(word)
        return f'<ana lex="{word.lower()}" gr="S = nom sg"/>'


def test_only_bashkir_block_is_touched():
    analyzer = FakeAnalyzer()
    result, count = markup_text(SAMPLE, analyzer)

    assert count == 1
    # русский блок, теги и отступы не изменились
    assert result.split('<az lang="bak">')[0] == SAMPLE.split('<az lang="bak">')[0]
    assert '<az lang="rus">Привет, мир!</az>' in result
    assert result.rstrip().endswith("</root>")


def test_block_is_wrapped_into_sentence():
    analyzer = FakeAnalyzer()
    result, _ = markup_text(SAMPLE, analyzer)

    assert '<az lang="bak">\n<se>' in result
    # отступ закрывающего тега сохраняется, переводы строк внутри блока схлопнуты
    assert "</se>\n        </az>" in result
    assert result.count("<se>") == 1


def test_tokens_and_punctuation():
    analyzer = FakeAnalyzer()
    block = markup_block("Өфөлә 2016 йылда (4,4 процентҡа) — күп.", analyzer)

    assert block.startswith("<se>") and block.endswith("</se>")
    assert '<w><ana lex="өфөлә" gr="S = nom sg"/>Өфөлә</w>' in block
    # число заворачивается в <w>
    assert '<w><ana lex="2016" gr="S = nom sg"/>2016</w>' in block
    # скобка и «хвост» числа остаются вне <w>
    assert "(<w>" in block
    assert "</w>,4" in block
    # тире остаётся как есть
    assert " — " in block
    assert analyzer.words == ["Өфөлә", "2016", "йылда", "4", "процентҡа", "күп"]


def test_second_run_skips_marked_blocks():
    analyzer = FakeAnalyzer()
    first, _ = markup_text(SAMPLE, analyzer)
    second, _ = markup_text(first, analyzer)

    assert second == first
    assert analyzer.stats.blocks_skipped == 1


def test_empty_block_is_kept():
    analyzer = FakeAnalyzer()
    text = '<az lang="bak">   </az>'
    result, count = markup_text(text, analyzer)
    assert result == text
    assert count == 1


def test_bom_is_stripped():
    analyzer = FakeAnalyzer()
    block = markup_block("\ufeffАнтон Чехов", analyzer)
    assert block == ('<se><w><ana lex="антон" gr="S = nom sg"/>Антон</w> '
                     '<w><ana lex="чехов" gr="S = nom sg"/>Чехов</w></se>')


# --- другой тег и другой язык ----------------------------------------------

def test_block_regex_default():
    pattern = block_regex()
    assert pattern.search('<az lang="bak">текст</az>')
    assert not pattern.search('<az lang="rus">текст</az>')


def test_block_regex_other_element():
    pattern = block_regex("para", "bak")
    assert pattern.search('<para lang="bak">текст</para>')


def test_block_regex_any_language():
    pattern = block_regex("az", "")
    assert pattern.search('<az lang="rus">текст</az>')
    assert pattern.search('<az>текст</az>')


def test_markup_text_other_element():
    analyzer = FakeAnalyzer()
    text = '<root><para lang="bak">2016 йыл</para></root>'
    result, count = markup_text(text, analyzer, element="para", lang="bak")

    assert count == 1
    assert "<se>" in result and "<w>" in result
    assert result.startswith('<root><para lang="bak">\n<se>')


# --- эвристики (не зависят от словаря) -------------------------------------

def test_abbreviation_heuristic():
    analyzer = WordAnalyzer()
    assert analyzer._abbreviation("мг") is True
    assert analyzer._abbreviation("кдж") is True
    assert analyzer._abbreviation("ауыл") is False


def test_interjection_heuristic():
    analyzer = WordAnalyzer()
    assert analyzer._interjection("ах-ах") is True
    assert analyzer._interjection("э-э-э") is True
    assert analyzer._interjection("ҡала") is False


def test_ts_fix_heuristic():
    analyzer = WordAnalyzer()
    assert analyzer._ts_fix("ҡала") == []             # «ц» нет
    if analyze("уның"):                               # слово есть в словаре
        assert analyzer._ts_fix("уныц")


def test_hyphen_heuristic():
    analyzer = WordAnalyzer()
    assert analyzer._hyphen_parts("ҡала") == []       # дефиса нет
    if analyze("күҙ"):
        assert analyzer._hyphen_parts("күҙмә-күҙ")


def test_options_disable_heuristics():
    analyzer = WordAnalyzer(options=MarkupOptions(guess_abbreviations=False,
                                                  guess_interjections=False))
    assert analyzer._abbreviation("мг") is False
    assert analyzer._interjection("ах-ах") is False


def test_cache_is_shared_between_forms():
    """Кэш: одна и та же словоформа (в любом регистре) разбирается один раз."""
    analyzer = WordAnalyzer()
    first = analyzer.analyses("Ҡала")
    second = analyzer.analyses("ҡала")
    assert first == second
    assert analyzer.cache_size == 1


def test_unknown_word_gets_bor():
    """Неразобранное слово помечается BOR и попадает в список кандидатов.

    Слово выбрано так, чтобы не сработала ни одна эвристика: есть гласная
    (значит не ABBR), нет дефиса (не гипотеза по частям), нет «ц» (не ц→ң),
    и ни один аффикс не подходит к концу слова.
    """
    analyzer = WordAnalyzer()

    analyses = analyzer.analyses("фыф")

    assert [a.pos for a in analyses] == ["BOR"]
    assert analyzer.anas("фыф") == '<ana lex="фыф" gr="BOR"/>'
    assert "фыф" in analyzer.stats.unknown_words
