# bashmorph

**Morphological analyzer for the Bashkir language** — dictionaries plus affix-chain
analysis, no external dependencies.

[![PyPI version](https://img.shields.io/pypi/v/bashmorph.svg)](https://pypi.org/project/bashmorph/)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25644583.svg)](https://doi.org/10.5281/zenodo.25644583)
[![Wheel](https://img.shields.io/pypi/wheel/bashmorph.svg)](https://pypi.org/project/bashmorph/)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](https://github.com/nevmenandr/bashmorph/blob/master/LICENSE)
[![Language: Bashkir](https://img.shields.io/badge/language-Bashkir-1f6feb.svg)](https://en.wikipedia.org/wiki/Bashkir_language)
[![ISO 639-3: bak](https://img.shields.io/badge/ISO%20639--3-bak-informational.svg)](https://iso639-3.sil.org/code/bak)
[![NLP](https://img.shields.io/badge/NLP-morphology-purple.svg)](https://github.com/nevmenandr/bashmorph)
[![Zero dependencies](https://img.shields.io/badge/dependencies-0-success.svg)](https://github.com/nevmenandr/bashmorph/blob/master/pyproject.toml)
[![Ruff](https://img.shields.io/badge/lint-ruff-orange.svg)](https://github.com/astral-sh/ruff)
[![Typed](https://img.shields.io/badge/typing-py.typed-informational.svg)](https://github.com/nevmenandr/bashmorph/blob/master/src/bashmorph/py.typed)

```console
$ bashmorph Өфөлә башҡорттарҙа
Өфөлә{өфө+лә="Уфа"=S=LOC}
башҡорттарҙа{башҡорт+лар+ҙа="башкир"=S=PL=LOC}
```

<sub>English summary: `bashmorph` is a rule- and dictionary-based morphological analyzer for
Bashkir (a Turkic language). It strips inflectional and derivational affixes from right to
left, checks the remaining stem against dictionaries and returns every analysis with a
confidence priority. The package ships a CLI (`bashmorph analyze`, `bashmorph mark-corpus`,
`bashmorph mark-text`), a small Python API and a tool to morphologically annotate the
Russian–Bashkir parallel corpus
([RNC](https://ruscorpora.ru/search?search=CgkyBwgFEgNiYWs%253D)) as well as plain text,
in XML, TSV, CoNLL-U or JSON. Author: Boris Orekhov. If you use it in academic work, please
cite the paper listed under «Цитирование». Ниже — документация на русском.</sub>

---

## Установка

```bash
pip install bashmorph            # из PyPI
pip install -e ".[dev]"          # из репозитория, вместе с тестами и линтерами
```

Пакет не тянет внешних зависимостей: только стандартная библиотека Python ≥ 3.10.

## Быстрый старт

### Командная строка

```console
$ bashmorph analyze Өфөлә
Өфөлә{өфө+лә="Уфа"=S=LOC}

$ bashmorph analyze --style corpus Өфөлә милек 2016
Өфөлә{<ana lex="өфө" gr="S = loc"/>}
милек{<ana lex="милек" gr="S = nom sg"/>}
2016{<ana lex="2016" gr="NUM"/>}

$ echo "Өфөлә ҡала" | bashmorph mark-text --format tsv
sent_id	token_id	token	lemma	pos	glosses	priority	translation
1	1	Өфөлә	өфө	S	LOC	1	Уфа
1	2	ҡала	ҡала	S	NOM,SG	1	город

$ bashmorph glosses        # справочник частей речи и глосс
$ bashmorph info           # версия, словари, стили и форматы
```

Знак `?` в выводе — признак «догадки»: основа не нашлась в словаре и
восстановлена по аффиксам (см. раздел «Приоритеты»).

### Python API

```python
from bashmorph import analyze, format_word

analyses = analyze("Өфөлә")
for a in analyses:
    print(a.lemma, a.pos, a.glosses, a.translation, a.priority)
# өфө S ('LOC',) Уфа 1

format_word("Өфөлә", style="corpus")
# '<ana lex="өфө" gr="S = loc"/>'
```

Основные точки входа: `analyze()` (слово как в тексте), `kernel_morph()`
(уже нормализованная словоформа), `format_word()` / `format_analysis()`
(стили `short`, `xml`, `corpus`, `json`), `bashmorph.writers.render_text()`
(разметка текста в формате `xml`, `tsv`, `conllu`, `json`).

## Форматы

| Что | Ключ | Значения |
|---|---|---|
| разбор слова | `analyze --style` | `short` (по умолчанию), `xml`, `corpus`, `json` |
| разметка текста | `mark-text --format` | `xml` (по умолчанию), `tsv`, `conllu`, `json` |
| разметка корпуса | `mark-corpus` | всегда XML «на месте» (блоки `<az lang="bak">`) |

Полный справочник форматов с примерами вывода и вызовов —
[docs/formats.md](https://github.com/nevmenandr/bashmorph/blob/master/docs/formats.md).

```bash
bashmorph mark-text text.txt                          # xml
bashmorph mark-text text.txt --format conllu -o out.conllu
cat text.txt | bashmorph mark-text --format json
bashmorph mark-corpus book.xml --element para -o out/ # другой тег
bashmorph mark-corpus corpus.xml --lang "" -o out/    # любой язык
```

Если исходник не в формате `<az lang="bak">` — это не проблема: обычный текст
размечает `mark-text`, XML с другими тегами — `mark-corpus --element/--lang`.
Подробнее — в
[docs/formats.md](https://github.com/nevmenandr/bashmorph/blob/master/docs/formats.md#частный-случай-mark-corpus-и-az-langbak).

## Как это устроено

```
analyze(word)
   ├─ отсев: пустое/«--», латиница → BOR, числа → NUM, один символ → ABBR
   ├─ normalize(): нижний регистр, ё→е, ѳ→ө, дефисы по краям
   └─ kernel_morph(word)
        ├─ SPECIAL_ANALYSES        список исключений (уға, инең, районы, ҡыҙы)
        ├─ FUNCTION_WORDS          послелоги, частицы, союзы, междометия
        ├─ _whole_word_check()     слово = основа (нулевой аффикс)
        └─ PASSES                  15 проходов «часть речи + таблицы аффиксов»
              └─ _affix_analysis()   цепочки: снять аффикс → проверить остаток
                    └─ _lookup()     словари: S, V, ADJ, NUM, SPRO
        └─ _select()               оставить лучший приоритет, отсортировать
```

* **Аффиксы** (`bashmorph.affixes`) — таблицы «алломорф → глосса»: падеж,
  принадлежность, число, сказуемость, клитики, времена и наклонения, залоги,
  деепричастия, инфинитив, имя действия, словообразование.
* **Цепочки** — слово обрезается справа налево; после каждого шага остаток
  проверяется по словарю, поэтому разбор сразу получает и лемму, и цепочку
  глосс: `тирә-яғыбыҙҙағы` → `тирә-яҡ + ыбыҙ + ҙағы` (`S = poss 1p pl iposs`).
* **Морфонология** — конечные `ҡ`, `к`, `п` основы озвончаются перед аффиксом
  на гласный: `тирәяҡ` → `тирәяғы`, `аяҡ` → `аяғы`, `китап` → `китабы`.
  Остаток основы возвращается к словарному виду, поэтому лемма — `тирәяҡ`,
  а не `тирәяғ`. То же правило действует и для разборов-догадок: если статьи
  в словаре нет, лемма всё равно литературная. Учитываются и русские фамилии
  на `-ов/-ев`.
* **Приоритеты** — 1: основа есть в словаре; 2: основа есть, но среди аффиксов
  односимвольный (такие разборы чаще ошибочны); 3–4: основа не найдена
  (догадка по аффиксам, только для S и V). Возвращаются только разборы лучшего
  приоритета.

Подробнее:
[docs/architecture.md](https://github.com/nevmenandr/bashmorph/blob/master/docs/architecture.md),
[docs/glosses.md](https://github.com/nevmenandr/bashmorph/blob/master/docs/glosses.md).

## Разметка корпуса

`bashmorph mark-corpus` размечает **только** блоки `<az lang="bak">` в XML
русско-башкирского параллельного корпуса
([Национальный корпус русского языка](https://ruscorpora.ru/search?search=CgkyBwgFEgNiYWs%253D)),
не трогая русский текст, теги и отступы:

```bash
bashmorph mark-corpus ~/corpus/bash-para            # → ~/corpus/bash-para_tagged
bashmorph mark-corpus ~/corpus/bash-para -o /tmp/out
bashmorph mark-corpus file.xml --in-place
bashmorph mark-corpus book.xml --element para -o out/   # другой тег
bashmorph mark-corpus corpus.xml --lang "" -o out/      # любой язык
```

Результат повторяет формат параллельных корпусов НКРЯ:

```xml
<az lang="bak">
<se><w><ana lex="күс" gr="S = poss 1p sg car"/>Күсемһеҙ</w> <w><ana lex="милек" gr="S = nom sg"/>милек</w></se>
</az>
```

Если словарь слово не разобрал, включаются эвристики (каждую можно выключить
флагом `--no-…`): разбор дефисных сложений по частям, «ц» → «ң» (дефект
текстов), междометия и звукоподражания, аббревиатуры без гласных. В конце
прогона печатается статистика и список неразобранных словоформ
(`unknown_words.txt`) — готовые кандидаты в словарь.

Формат и правила разметки:
[docs/corpus-format.md](https://github.com/nevmenandr/bashmorph/blob/master/docs/corpus-format.md).

## Что нового в 1.0.0

* Лемматизация при чередовании `ҡ`/`ғ`: `тирәяғыбыҙҙағы` даёт лемму
  `тирәяҡ` — и когда статья есть в словаре, и когда разбор получается
  догадкой (конечное `ғ` в лемме-догадке заменяется на `ҡ`).
* Слитная и дефисная запись считаются одной словоформой: если словарного
  разбора у дефисной записи нет, пробуется слитная.
* Исправлено: отрицательные формы будущего неопределённого (`бармаҫ`,
  `килмәҫ`, …) не разбирались вовсе — глосса `NEG.FUT.INDF` не проходила
  фильтр прохода `FUT.INDF`.
* Добавлены имена орудия `-ғыс/-гес/-ҡос/-көс` (`DERIV.INSTR`).
* Разметка не только `<az lang="bak">`: подкоманда `mark-text` (обычный текст,
  форматы `xml`/`tsv`/`conllu`/`json`) и ключи `--element`/`--lang` у
  `mark-corpus`.
* Порядок разборов детерминирован (раньше он зависел от `set()`).
* Пакет переписан: `src`-layout, типы, докстринги, тесты, линтеры, CLI на
  подкомандах, разборы больше не мутируются форматтерами.

Полный список изменений —
[CHANGELOG.md](https://github.com/nevmenandr/bashmorph/blob/master/CHANGELOG.md).

## Разработка

```bash
pip install -e ".[dev]"
pytest                 # тесты
ruff check .           # линтер
mypy                   # типы
```

Требуется Python ≥ 3.10. См.
[CONTRIBUTING.md](https://github.com/nevmenandr/bashmorph/blob/master/CONTRIBUTING.md).
Участвуя в проекте, вы соглашаетесь с
[кодексом поведения](https://github.com/nevmenandr/bashmorph/blob/master/CODE_OF_CONDUCT.md).

## Автор

Борис Орехов (Boris Orekhov) — автор и сопровождающий.

## Благодарности

За помощь, обсуждение и данные автор благодарит **Азамата Галлямова**,
**Елену Выналек** и **Дениса Кирьянова**.

## Цитирование

Если вы используете `bashmorph` в академической работе, пожалуйста, ссылайтесь
на публикацию (см. также
[CITATION.cff](https://github.com/nevmenandr/bashmorph/blob/master/CITATION.cff)):

> Орехов Б. В. Проблемы морфологической разметки башкирских текстов // Труды
> Казанской школы по компьютерной и когнитивной лингвистике TEL-2014. — Казань:
> Изд-во «Фэн» Академии наук РТ, 2014. — С. 135–140.

```bibtex
@inproceedings{orekhov2014bashmorph,
  author    = {Орехов, Б. В.},
  title     = {Проблемы морфологической разметки башкирских текстов},
  booktitle = {Труды Казанской школы по компьютерной и когнитивной лингвистике
               TEL-2014},
  address   = {Казань},
  publisher = {Изд-во «Фэн» Академии наук РТ},
  year      = {2014},
  pages     = {135--140}
}
```

Сам пакет (версия 1.0.0) заархивирован на Zenodo и имеет собственный DOI —
[10.5281/zenodo.25644583](https://doi.org/10.5281/zenodo.25644583); он же указан
в `CITATION.cff`.

## Лицензия

MIT — см.
[LICENSE](https://github.com/nevmenandr/bashmorph/blob/master/LICENSE). Проект
открыт для сообщества: используйте, пожалуйста, свободно, в том числе в
научных и коммерческих задачах.
