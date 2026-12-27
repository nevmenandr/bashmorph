"""Морфологический анализатор башкирского языка.

Быстрый старт
-------------

>>> from bashmorph import analyze
>>> [str(a) for a in analyze("Өфөлә")]            # doctest: +SKIP
['өфө+лә="Уфа"=S=LOC']

Основные точки входа:

* :func:`bashmorph.analyzer.analyze` — разобрать слово (список разборов);
* :func:`bashmorph.analyzer.kernel_morph` — разобрать уже нормализованную
  словоформу;
* :func:`bashmorph.format.format_word` — отформатировать разборы в строку;
* :mod:`bashmorph.corpus` — разметка башкирских блоков в XML корпуса.

Устройство пакета::

    bashmorph.affixes     таблицы аффиксов
    bashmorph.analyzer    ядро: цепочки аффиксов, приоритеты, отбор
    bashmorph.dictionary  доступ к словарям (bashdict)
    bashmorph.normalize   нормализация словоформы и разбиение на токены
    bashmorph.glosses     части речи и глоссы, перевод в «формат корпуса»
    bashmorph.format     стили вывода: short, xml, corpus, json
    bashmorph.corpus      разметка параллельного корпуса
    bashmorph.cli         командная строка
"""

from .analyzer import Analysis, analyze, kernel_morph
from .format import STYLES, analysis_to_dict, format_analysis, format_word
from .glosses import CORPUS_GLOSSES, GLOSSES, PARTS_OF_SPEECH

__version__ = "1.0.1"
__all__ = [
    "CORPUS_GLOSSES",
    "GLOSSES",
    "PARTS_OF_SPEECH",
    "STYLES",
    "Analysis",
    "__version__",
    "analysis_to_dict",
    "analyze",
    "format_analysis",
    "format_word",
    "kernel_morph",
]
