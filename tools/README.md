# Вспомогательные скрипты

Скрипты не входят в устанавливаемый пакет: это инструменты для работы над
словарём и корпусом.

| Скрипт | Назначение |
|---|---|
| `validate_markup.py` | проверить разметку корпуса: вне `<az lang="bak">` ничего не изменилось, все файлы — корректный XML |
| `unknown_report.py` | разложить неразобранные словоформы (`unknown_words.txt`) по классам |
| `lemma_candidates.py` | предложить леммы для словоформ (супин для глаголов) при пополнении словаря |
| `export_py2_data.py` | выгрузить словари, аффиксы, проходы и слова-исключения в JSON (`../site/bmdata.json`) для Python-2 версии сайта |

```bash
python3 tools/validate_markup.py ~/corpus/bash-para ~/corpus/bash-para_tagged
python3 tools/unknown_report.py ~/corpus/bash-para_tagged/unknown_words.txt
python3 tools/lemma_candidates.py башҡорттарға өфөлә
python3 tools/export_py2_data.py            # или: ... /tmp/bmdata.json
```
