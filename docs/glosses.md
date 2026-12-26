# Части речи и глоссы

Справочник всегда доступен из командной строки: `bashmorph glosses`.

В анализаторе глоссы записаны в канонической нотации (`NOM`, `POSS.3SG/PL`,
`PST.INDF`), а в разметке русско-башкирского параллельного корпуса
([НКРЯ](https://ruscorpora.ru/search?search=CgkyBwgFEgNiYWs%253D), файлы вида
`1190.xml`) — иначе: `nom`, `poss 3p sg/pl`, `praetindef`. Перевод — в
`bashmorph.glosses` (`CORPUS_GLOSSES`, `corpus_gloss()`).

## Части речи

| Код | Значение |
|---|---|
| `S` | имя существительное |
| `V` | глагол |
| `ADJ` | прилагательное и наречие (один класс; в корпусе — `A`) |
| `NUM` | числительное |
| `SPRO` | местоимение |
| `POST` | послелог |
| `PART` | частица |
| `CONJ` | союз |
| `INTJ` | междометие |
| `BOR` | заимствованная или неразобранная словоформа |
| `ABBR` | аббревиатура |

## Имя

| Глосса | Корпус | Значение |
|---|---|---|
| `NOM` | `nom` | именительный падеж |
| `SG`, `PL`, `dial.PL` | `sg`, `pl`, `dial pl` | число |
| `ACC`, `DAT`, `LOC`, `ABL`, `GEN`, `ABE` | `acc`, `dat`, `loc`, `abl`, `gen`, `car` | падежи (абессив — лишительный) |
| `POSS.1SG` … `POSS.3SG/PL`, `POSS.1PL`, `POSS.2PL` | `poss 1p sg` … `poss 3p sg/pl` | принадлежность |
| `IPOSS` | `iposs` | принадлежность при субстантивате (минеке) |
| `PRED.1SG` … `PRED.2PL` | `pred 1p sg` … | сказуемость (уҡытыусымын) |
| `clit.UNCERT`, `clit.UNDEF`, `clit.INTERROG`, `clit.REQUEST` | `clit uncert` … | клитики |

## Глагол

| Глосса | Корпус | Значение |
|---|---|---|
| `PRES` | `praes` | настоящее время |
| `PST.DEF`, `PST.INDF` | `praetdef`, `praetindef` | прошедшее определённое / неопределённое |
| `FUT.INDF`, `NEG.FUT.INDF`, `FUT.DEF` | `futindef`, `neg futindef`, `futdef` | будущее |
| `IMP`, `COND`, `OPT`, `DESI` | `imper`, `cond`, `opt`, `desi` | наклонения |
| `INF`, `SUP`, `GER` | `inf`, `sup`, `ger` | инфинитив, имя действия, деепричастие |
| `PASS`, `CAUS`, `RECP`, `REFL/PASS` | `pass`, `caus`, `recp`, `refl/pass` | залоги |
| `NEG`, `ACYCL` | `neg`, `acycl` | отрицание, многократность |
| `1SG` … `3PL` | `1p sg` … `3p pl` | лицо и число |

## Числительное, прилагательное, словообразование

| Глосса | Корпус | Значение |
|---|---|---|
| `COMP` | `comp` | сравнительная степень |
| `ORD`, `DIVIS`, `COL`, `APRX` | `ord`, `divis`, `col`, `aprx` | порядковое, разделительное, собирательное, приблизительность |
| `DIST`, `ASSIM` | `dist`, `assim` | выделительное, уподобление |
| `DERIV.ABSTR` | `deriv nmlz` | отвлечённое имя (-лыҡ) |
| `DERIV.AGENS` | `deriv ag` | имя деятеля (-сы, -ыусы) |
| `DERIV.INSTR` | `deriv instr` | имя орудия (-ғыс/-гес) — новое в 1.0.0 |

## Примеры

```
Өфөлә        өфө+лә="Уфа"=S=LOC
башҡорттарҙа башҡорт+лар+ҙа="башкир"=S=PL=LOC
килмәҫ       кил+мәҫ="приходить"=V=NEG.FUT.INDF
баҫҡыс       баҫ+ҡыс="давить"=S=DERIV.INSTR
```

(Точный набор разборов зависит от словаря: `bashmorph analyze СЛОВО`.)
