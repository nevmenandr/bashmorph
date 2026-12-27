# Части речи и глоссы

Список глосс и их расшифровки — по книге:

> Орехов Б. В. Башкирский стих XX века. Корпусное исследование /
> Б. В. Орехов. — СПб.: Алетейя, 2019. — 344 с.: ил. — ISBN 978-5-907189-29-4,
> раздел «Список глосс»: там каждый тег расшифрован по-английски и по-русски.

В 1.0.0 добавлены три глоссы, которых в книге нет: `DERIV.INSTR` (имя орудия),
`NEG.FUT.INDF` (отрицательное будущее) и `dial.PL` (диалектное множественное) —
они помечены в таблицах.

В анализаторе глоссы записаны в канонической нотации (`NOM`, `POSS.3SG/PL`,
`PST.INDF`), а в разметке русско-башкирского параллельного корпуса
([НКРЯ](https://ruscorpora.ru/search?search=CgkyBwgFEgNiYWs%253D)) — иначе:
`nom`, `poss 3p sg/pl`, `praetindef`. Перевод — в
`bashmorph.glosses` (`CORPUS_GLOSSES`, `corpus_gloss()`); справочник из
командной строки — `bashmorph glosses`.

## Части речи

| Код | По-английски (книга) | По-русски |
|---|---|---|
| `S` | substantive | существительное |
| `V` | verb | глагол |
| `ADJ` | adjective | адъектив (прилагательные и наречия — один класс) |
| `NUM` | numeral | числительное |
| `SPRO` | pronoun | местоимение |
| `PART` | particle | частица |
| `POST` | postposition | послелог |
| `CONJ` | conjunction | союз |
| `INTJ` | interjunction | междометие |

## Имя

| Глосса | По-английски | По-русски | В корпусе |
|---|---|---|---|
| `NOM` | nominative case | основной падеж | `nom` |
| `SG` | singular | единственное число | `sg` |
| `PL` | plural | множественное число | `pl` |
| `dial.PL` | dialectal plural | множественное число, диалектное -нар/-нәр [в книге нет] | `dial pl` |
| `ACC` | accusative case | винительный падеж | `acc` |
| `DAT` | dative case | дательный падеж | `dat` |
| `LOC` | locative case | местно-временной падеж | `loc` |
| `ABL` | ablative case | исходный падеж | `abl` |
| `GEN` | genitive case | родительный падеж | `gen` |
| `ABE` | abessive case | абессив | `car` |
| `POSS.1SG` | possessive, first person, singular | принадлежность, 1-е лицо ед. ч. | `poss 1p sg` |
| `POSS.2SG` | possessive, second person, singular | принадлежность, 2-е лицо ед. ч. | `poss 2p sg` |
| `POSS.3SG` | possessive, third person, singular | принадлежность, 3-е лицо ед. ч. | `poss 3p sg` |
| `POSS.3SG/PL` | possessive, third person, singular or plural | принадлежность, 3-е лицо ед. и мн. ч. | `poss 3p sg/pl` |
| `POSS.1PL` | possessive, first person, plural | принадлежность, 1-е лицо мн. ч. | `poss 1p pl` |
| `POSS.2PL` | possessive, second person, plural | принадлежность, 2-е лицо мн. ч. | `poss 2p pl` |
| `IPOSS` | impersonal possessive | неличная принадлежность (минеке «мой») | `iposs` |
| `PRED.1SG` | predicative, first person, singular | сказуемость, 1-е лицо ед. ч. | `pred 1p sg` |
| `PRED.2SG` | predicative, second person, singular | сказуемость, 2-е лицо ед. ч. | `pred 2p sg` |
| `PRED.1PL` | predicative, first person, plural | сказуемость, 1-е лицо мн. ч. | `pred 1p pl` |
| `PRED.2PL` | predicative, second person, plural | сказуемость, 2-е лицо мн. ч. | `pred 2p pl` |
| `clit.UNCERT` | uncertainty | клитика со значением неуверенности | `clit uncert` |
| `clit.UNDEF` | undefiniteness | клитика со значением предположительности | `clit undef` |
| `clit.INTERROG` | interrogative | клитика со значением вопросительности | `clit interrog` |
| `clit.REQUEST` | request | клитика со значением просьбы | `clit request` |

## Глагол

| Глосса | По-английски | По-русски | В корпусе |
|---|---|---|---|
| `PRES` | present tense | настоящее время | `praes` |
| `PST.DEF` | past definite tense | прошедшее определённое | `praetdef` |
| `PST.INDF` | past indefinite tense | прошедшее неопределённое | `praetindef` |
| `FUT.INDF` | future indefinite tense | будущее неопределённое | `futindef` |
| `NEG.FUT.INDF` | negative future indefinite tense | отрицательное будущее неопределённое, -маҫ/-мәҫ [в книге нет] | `neg futindef` |
| `FUT.DEF` | future definite tense | будущее определённое | `futdef` |
| `IMP` | imperative mood | повелительное наклонение | `imper` |
| `COND` | conditional mood | условное наклонение | `cond` |
| `OPT` | optative mood | желательное наклонение | `opt` |
| `DESI` | desiderative mood | наклонение намерения | `desi` |
| `INF` | infinitive | инфинитив | `inf` |
| `SUP` | supin | имя действия | `sup` |
| `GER` | gerund | деепричастие | `ger` |
| `PASS` | passive genus | страдательный залог | `pass` |
| `CAUS` | causative genus | понудительный залог | `caus` |
| `RECP` | reciprocal genus | взаимный залог | `recp` |
| `REFL/PASS` | reflexive or passive genus | возвратный или страдательный залог | `refl/pass` |
| `NEG` | negation | отрицание | `neg` |
| `ACYCL` | acyclic | непериодическое действие | `acycl` |
| `1SG` | first person, singular | 1-е лицо ед. ч. | `1p sg` |
| `2SG` | second person, singular | 2-е лицо ед. ч. | `2p sg` |
| `3SG` | third person, singular | 3-е лицо ед. ч. | `3p sg` |
| `1PL` | first person, plural | 1-е лицо мн. ч. | `1p pl` |
| `2PL` | second person, plural | 2-е лицо мн. ч. | `2p pl` |
| `3PL` | third person, plural | 3-е лицо мн. ч. | `3p pl` |

## Числительное, прилагательное, словообразование

| Глосса | По-английски | По-русски | В корпусе |
|---|---|---|---|
| `COMP` | comparative | сравнительная степень | `comp` |
| `ORD` | ordinary | порядковое | `ord` |
| `DIVIS` | divisive | разделительное | `divis` |
| `COL` | collective | собирательное | `col` |
| `DIST` | distinctive | выделительное (числительное) | `dist` |
| `ASSIM` | assimilation | уподобление | `assim` |
| `APRX` | approximative | приблизительное | `aprx` |
| `DERIV.ABSTR` | abstract noun | абстрактное существительное (-лыҡ/-лек) | `deriv nmlz` |
| `DERIV.AGENS` | agens noun | со значением деятеля (-сы/-се, -ыусы/-еүсе) | `deriv ag` |
| `DERIV.INSTR` | instrument noun | имя орудия (-ғыс/-гес) [в книге нет] | `deriv instr` |

## Примеры

```
Өфөлә        өфө+лә="Уфа"=S=LOC
башҡорттарҙа башҡорт+лар+ҙа="башкир"=S=PL=LOC
килмәҫ       кил+мәҫ="приходить"=V=NEG.FUT.INDF
баҫҡыс       баҫ+ҡыс="давить"=S=DERIV.INSTR
```

(Точный набор разборов зависит от словаря: `bashmorph analyze СЛОВО`.)
