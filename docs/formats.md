# Форматы вывода и примеры вызовов

Разметка — это русско-башкирский параллельный корпус
([Национальный корпус русского языка](https://ruscorpora.ru/search?search=CgkyBwgFEgNiYWs%253D))
и любой другой башкирский текст. Ниже — сколько форматов есть, чем они
отличаются и как их вызвать.

## Два уровня форматирования

| Уровень | Что форматируется | Ключ | Сколько значений |
|---|---|---|---|
| стиль разбора | одна словоформа | `bashmorph analyze --style` | 4: `short`, `xml`, `corpus`, `json` |
| формат разметки | текст целиком | `bashmorph mark-text --format` | 4: `xml`, `tsv`, `conllu`, `json` |

Плюс `bashmorph mark-corpus` — он не выбирает формат, а вписывает разметку
**внутрь** XML корпуса (блоки `<az lang="bak">`), сохраняя остальной текст
файла. Это тот же `xml`-формат, только «на месте».

Итого: **4 стиля разбора + 4 формата текста + встроенная разметка корпуса**.

### Стили разбора (`analyze --style`)

| Стиль | Для чего | Пример для «Өфөлә» |
|---|---|---|
| `short` | читать глазами (по умолчанию) | `өфө+лә="Уфа"=S=LOC` |
| `xml` | совместимость с `bashmorph` 0.7 | `<ana lex="өфө" morph="лә" gr="S,loc" trans="Уфа"></ana>` |
| `corpus` | номенклатура корпуса (1190.xml) | `<ana lex="өфө" gr="S = loc"/>` |
| `json` | машинная обработка | `{"lemma": "өфө", "pos": "S", "glosses": ["LOC"], …}` |

### Форматы текста (`mark-text --format`)

| Формат | Что получается | Кому |
|---|---|---|
| `xml` | `<se><w><ana …/>слово</w> …</se>` — по одному `<se>` на строку | в корпус, для чтения, для XSLT |
| `tsv` | таблица, одна строка на разбор | Excel, pandas, ручная проверка |
| `conllu` | CoNLL-U, 10 колонок | UD-инструменты, treebanks, udpipe |
| `json` | JSON Lines, один токен — одна строка | пайплайны, базы, скрипты |

## Примеры вывода

Вход `Өфөлә` (одно слово, один разбор).

**`analyze` — стили разбора:**

```console
$ bashmorph analyze Өфөлә
Өфөлә{өфө+лә="Уфа"=S=LOC}

$ bashmorph analyze --style corpus Өфөлә
Өфөлә{<ana lex="өфө" gr="S = loc"/>}

$ bashmorph analyze --style xml Өфөлә
Өфөлә{<ana lex="өфө" morph="лә" gr="S,loc" trans="Уфа"></ana>}

$ bashmorph analyze --style json Өфөлә
Өфөлә{{"lemma": "өфө", "pos": "S", "glosses": ["LOC"], "affixes": ["лә"],
       "priority": 1, "translation": "Уфа"}}
```

**`mark-text` — форматы текста:**

```console
$ echo "Өфөлә ҡала" | bashmorph mark-text
<se><w><ana lex="өфө" gr="S = loc"/>Өфөлә</w> <w><ana lex="ҡала" gr="S = nom sg"/>ҡала</w></se>

$ echo "Өфөлә ҡала" | bashmorph mark-text --format tsv
sent_id	token_id	token	lemma	pos	glosses	priority	translation
1	1	Өфөлә	өфө	S	LOC	1	Уфа
1	2	ҡала	ҡала	S	NOM,SG	1	город

$ echo "Өфөлә ҡала" | bashmorph mark-text --format conllu
# sent_id = 1
# text = Өфөлә ҡала
1	Өфөлә	өфө	NOUN	S	Gloss=LOC	_	_	_	Trans=Уфа
2	ҡала	ҡала	NOUN	S	Gloss=NOM,SG	_	_	_	Trans=город

$ echo "Өфөлә ҡала" | bashmorph mark-text --format json
{"sent_id": 1, "id": 1, "form": "Өфөлә", "analyses": [{"lemma": "өфө", "pos": "S", …}]}
{"sent_id": 1, "id": 2, "form": "ҡала", "analyses": [{"lemma": "ҡала", "pos": "S", …}]}
```

Замечания к табличным форматам:

* знаки препинания становятся отдельными токенами с частью речи `PUNCT`
  (`«Өфөлә»,` → три токена: `«`, `Өфөлә`, `»,`);
* если у словоформы несколько разборов, в `tsv` это несколько строк, в `json` —
  несколько элементов `analyses`, в `conllu` — «пустые узлы» с дробными ID
  (`3`, `3.1`, `3.2` …), как принято в CoNLL-U;
* `HEAD`/`DEPREL`/`DEPS` в `conllu` пустые (`_`): синтаксиса анализатор не даёт;
* в `conllu` в `MISC` попадают перевод (`Trans=…`, если без пробелов) и
  признак догадки (`Priority=2…4`);
* `UPOS` получается из части речи анализатора: `S→NOUN`, `V→VERB`, `ADJ→ADJ`,
  `NUM→NUM`, `SPRO→PRON`, `POST→ADP`, `PART→PART`, `CONJ→CCONJ`, `INTJ→INTJ`,
  `BOR`/`ABBR`→`X`.

## Примеры вызовов

### Слова

```bash
bashmorph analyze Өфөлә башҡорттарҙа
bashmorph analyze --style corpus килмәҫ
bashmorph analyze --style json баҫҡыс
bashmorph Өфөлә                      # то же, что analyze (совместимость с 0.7)
```

### Корпус (`<az lang="bak">`)

```bash
bashmorph mark-corpus /path/to/bash-para                 # → /path/to/bash-para_tagged
bashmorph mark-corpus /path/to/bash-para -o /tmp/tagged  # свой каталог
bashmorph mark-corpus file.xml --in-place                # перезаписать исходник
bashmorph mark-corpus /path/to/bash-para -q              # без вывода по файлам
bashmorph mark-corpus /path/to/bash-para --report unknown.txt
```

### Обычный текст

```bash
bashmorph mark-text text.txt                          # xml в stdout
bashmorph mark-text text.txt -o text.xml              # xml в файл
bashmorph mark-text text.txt --format tsv             # таблица
bashmorph mark-text text.txt --format conllu -o text.conllu
bashmorph mark-text a.txt b.txt --format tsv > all.tsv
cat text.txt | bashmorph mark-text --format json      # из stdin
```

### Другой XML (не `<az lang="bak">`)

```bash
# блоки <para lang="bak">
bashmorph mark-corpus book.xml --element para -o out/

# блоки <az> любого языка (lang="")
bashmorph mark-corpus corpus.xml --lang "" -o out/

# блоки <se> без атрибута lang
bashmorph mark-corpus corpus.xml --element se --lang "" -o out/
```

### Эвристики

Эвристики включаются, только если словарь слово не разобрал; любую можно
выключить:

```bash
bashmorph mark-text text.txt --format tsv --no-ts-fix          # не менять «ц» на «ң»
bashmorph mark-corpus dir/ --no-hyphen --no-interjections      # без дефисов и междометий
bashmorph mark-text text.txt --no-abbreviations                # без ABBR для «мг»
```

### Справочники

```bash
bashmorph glosses      # части речи, глоссы, корпусные соответствия
bashmorph info         # версия, размеры словарей, список стилей и форматов
```

## Из Python

```python
from bashmorph import format_word
from bashmorph.corpus import WordAnalyzer, markup_text
from bashmorph.writers import render_text

# стиль разбора
format_word("Өфөлә", style="corpus")          # '<ana lex="өфө" gr="S = loc"/>'

# разметка текста в любом формате
analyzer = WordAnalyzer()
print(render_text("Өфөлә ҡала", analyzer, "conllu"))

# разметка XML «на месте»
with open("book.xml", encoding="utf-8") as handle:
    marked, blocks = markup_text(handle.read(), analyzer,
                                 element="para", lang="bak")
```

## Если исходник не в формате `<az lang="bak">`

Да, размечать можно — вариантов три:

1. **Обычный текст** (`.txt`, результат `pdftotext`, выгрузка из docx/html) —
   `bashmorph mark-text`. Требование одно: одна строка — одно предложение
   (по строкам режется `<se>` в `xml` и `sent_id` в таблицах).
2. **XML с другими тегами** — `bashmorph mark-corpus --element ТЕГ --lang ЗНАЧЕНИЕ`
   (пустой `--lang` = любой язык). Размечается содержимое найденных блоков,
   остальной файл не меняется.
3. **Уже размеченный файл** — блоки, внутри которых есть `<se>` или `<w>`,
   пропускаются, так что повторный запуск безопасен.

Пример: книга, где абзацы размечены тегом `<paragraph>` без атрибута `lang`:

```bash
bashmorph mark-corpus book.xml --element paragraph --lang "" -o book_tagged
```
