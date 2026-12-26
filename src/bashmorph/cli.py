"""Командная строка ``bashmorph``.

Подкоманды::

    bashmorph analyze Өфөлә башҡорттарҙа     # разбор отдельных слов
    bashmorph mark-corpus ~/corpus -o out    # разметка XML корпуса (<az lang="bak">)
    bashmorph mark-text file.txt --format conllu
    bashmorph glosses                        # справочник глосс
    bashmorph info                           # версия и размеры словарей

Если первым аргументом стоит слово, а не подкоманда, считается, что это
``analyze`` (как в версии 0.7).

Примеры вызовов — в ``docs/formats.md``.
"""

from __future__ import annotations

import argparse
import os
import sys
import time

from . import __version__
from .corpus import MarkupOptions, MarkupStats, WordAnalyzer, collect_files, markup_file
from .dictionary import summary as dictionary_summary
from .format import STYLES, format_word
from .glosses import CORPUS_GLOSSES, GLOSSES, PARTS_OF_SPEECH
from .writers import FORMATS, render_text

SUBCOMMANDS = ("analyze", "glosses", "info", "mark-corpus", "mark-text")


# ---------------------------------------------------------------------------
# Общие ключи разметки
# ---------------------------------------------------------------------------

def _add_heuristic_flags(parser: argparse.ArgumentParser) -> None:
    """Ключи, отключающие эвристики для неразобранных словоформ."""
    parser.add_argument("--no-hyphen", action="store_true",
                        help="не разбирать дефисные сложения по частям")
    parser.add_argument("--no-ts-fix", action="store_true",
                        help="не исправлять «ц» на «ң»")
    parser.add_argument("--no-interjections", action="store_true",
                        help="не распознавать междометия")
    parser.add_argument("--no-abbreviations", action="store_true",
                        help="не распознавать аббревиатуры без гласных")


def _markup_options(args: argparse.Namespace) -> MarkupOptions:
    """Собрать :class:`~bashmorph.corpus.MarkupOptions` из ключей командной строки."""
    return MarkupOptions(
        split_hyphen=not args.no_hyphen,
        fix_ts=not args.no_ts_fix,
        guess_interjections=not args.no_interjections,
        guess_abbreviations=not args.no_abbreviations,
    )


# ---------------------------------------------------------------------------
# analyze
# ---------------------------------------------------------------------------

def command_analyze(words: list[str], style: str = "short") -> int:
    """Напечатать разбор переданных слов."""
    if not words:
        sys.stderr.write("нечего разбирать: укажите слова\n")
        return 2
    for word in words:
        sys.stdout.write(f"{word}{{{format_word(word, style=style)}}}\n")
    return 0


# ---------------------------------------------------------------------------
# mark-corpus
# ---------------------------------------------------------------------------

def _build_jobs(
    paths: list[str],
    out: str | None,
    in_place: bool,
) -> tuple[list[tuple[str, str]], str | None]:
    """Куда писать результаты: список пар (источник, назначение) и корень вывода."""
    pairs = list(collect_files(paths))
    root: str | None = None

    if in_place:
        return [(src, src) for src, _ in pairs], None

    if out:
        root = os.path.abspath(out)
        return [(src, os.path.join(root, rel)) for src, rel in pairs], root

    jobs: list[tuple[str, str]] = []
    for src, _ in pairs:
        placed = False
        for path in paths:
            base = os.path.abspath(path)
            if os.path.isdir(base) and src.startswith(base + os.sep):
                out_dir = base.rstrip(os.sep) + "_tagged"
                root = root or out_dir
                jobs.append((src, os.path.join(out_dir, os.path.relpath(src, base))))
                placed = True
                break
        if not placed:
            jobs.append((src, src + ".tagged"))
    return jobs, root


def _write_report(path: str | None, stats: MarkupStats) -> None:
    """Записать список неразобранных словоформ."""
    if not path or not stats.unknown_words:
        return
    items = sorted(stats.unknown_words.items(), key=lambda kv: (-kv[1], kv[0]))
    with open(path, "w", encoding="utf-8") as handle:
        handle.write("Неразобранные словоформы (кандидаты в словарь)\n")
        handle.write(f"вхождений: {stats.unknown}, разных словоформ: {len(items)}\n\n")
        for word, count in items:
            handle.write(f"{count:6d}\t{word}\n")
    print(f"список неразобранных словоформ: {path}")


def command_mark_corpus(args: argparse.Namespace) -> int:
    """Разметить блоки ``<element lang="lang">`` в файлах корпуса."""
    stats = MarkupStats()
    analyzer = WordAnalyzer(options=_markup_options(args), stats=stats)

    jobs, out_root = _build_jobs(args.input, args.out, args.in_place)
    if not jobs:
        sys.stderr.write("файлы не найдены\n")
        return 1

    started = time.time()
    print(f"файлов к обработке: {len(jobs)}")

    for number, (src, dst) in enumerate(jobs, 1):
        if not args.quiet:
            print(f"{number}/{len(jobs)} {src}")
        try:
            markup_file(src, dst, analyzer, quiet=args.quiet,
                        element=args.element, lang=args.lang)
        except Exception as exc:
            stats.errors += 1
            sys.stderr.write(f"НЕ ОБРАБОТАН {src}: {exc}\n")

    print("")
    print(f"готово за {time.time() - started:.1f} с")
    print(f"  блоков <{args.element} lang=\"{args.lang}\"> размечено: {stats.blocks}")
    print(f"  из них уже были размечены ранее:  {stats.blocks_skipped}")
    print(f"  словоформ обработано:             {stats.tokens}")
    print(f"  разных словоформ в кэше:          {analyzer.cache_size}")
    print(f"  не разобрано (помечено BOR):      {stats.unknown}")
    print(f"  эвристики: дефис {stats.by_hyphen}, ц→ң {stats.by_ts_fix}, "
          f"междометия {stats.interjections}, аббревиатуры {stats.abbreviations}")
    print(f"  ошибок разбора:                   {stats.errors}")
    print(f"  файлов без башкирских блоков:     {stats.files_empty}")
    if out_root:
        print(f"  результаты: {out_root}")

    report = args.report
    if report is None and out_root:
        report = os.path.join(out_root, "unknown_words.txt")
    _write_report(report, stats)
    return 0


# ---------------------------------------------------------------------------
# mark-text
# ---------------------------------------------------------------------------

def command_mark_text(args: argparse.Namespace) -> int:
    """Разметить обычный текст (без XML) и вывести в выбранном формате."""
    stats = MarkupStats()
    analyzer = WordAnalyzer(options=_markup_options(args), stats=stats)

    chunks: list[str] = []
    try:
        if args.files:
            for path in args.files:
                with open(path, encoding="utf-8") as handle:
                    chunks.append(render_text(handle.read(), analyzer, args.format))
        else:
            chunks.append(render_text(sys.stdin.read(), analyzer, args.format))
    except FileNotFoundError as exc:
        sys.stderr.write(f"файл не найден: {exc.filename}\n")
        return 1

    result = "".join(chunks)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as handle:
            handle.write(result)
        print(f"записано: {args.out}")
    else:
        sys.stdout.write(result)
    return 0


# ---------------------------------------------------------------------------
# glosses / info
# ---------------------------------------------------------------------------

def command_glosses(args: argparse.Namespace) -> int:
    """Напечатать справочник частей речи и глосс."""
    print("Части речи:")
    for pos, description in PARTS_OF_SPEECH.items():
        print(f"  {pos:<5} {description}")
    print("")
    print("Глоссы (каноническая — корпус — значение):")
    for gloss, description in GLOSSES.items():
        corpus = CORPUS_GLOSSES.get(gloss, "—")
        print(f"  {gloss:<14} {corpus:<14} {description}")
    return 0


def command_info(args: argparse.Namespace) -> int:
    """Версия и размеры словарей."""
    print(f"bashmorph {__version__}")
    print("словари:")
    for name, size in dictionary_summary().items():
        print(f"  {name:<5} {size:8d}")
    print("")
    print(f"стили разбора (analyze --style): {', '.join(STYLES)}")
    print(f"форматы разметки (mark-text --format): {', '.join(FORMATS)}")
    return 0


# ---------------------------------------------------------------------------
# Разбор аргументов
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    """Собрать парсер командной строки."""
    parser = argparse.ArgumentParser(
        prog="bashmorph",
        description="Морфологический анализатор башкирского языка")
    parser.add_argument("--version", action="version", version="bashmorph " + __version__)
    subparsers = parser.add_subparsers(dest="command")

    analyze_parser = subparsers.add_parser("analyze", help="разобрать слова")
    analyze_parser.add_argument("words", nargs="*", help="слова для разбора")
    analyze_parser.add_argument("-s", "--style", choices=STYLES, default="short",
                                help="формат вывода (по умолчанию short)")
    analyze_parser.set_defaults(handler=command_analyze)

    mark_parser = subparsers.add_parser(
        "mark-corpus", help='разметить блоки <az lang="bak"> в XML корпуса')
    mark_parser.add_argument("input", nargs="+", help="каталог(и) или файл(ы) с XML")
    mark_parser.add_argument("-o", "--out", default=None,
                             help="каталог результатов (по умолчанию <вход>_tagged)")
    mark_parser.add_argument("--in-place", action="store_true",
                             help="перезаписать исходные файлы")
    mark_parser.add_argument("--report", default=None,
                             help="куда записать список неразобранных словоформ")
    mark_parser.add_argument("--element", default="az",
                             help='имя тега блока (по умолчанию "az")')
    mark_parser.add_argument("--lang", default="bak",
                             help='значение атрибута lang (по умолчанию "bak"; '
                                  'пустая строка — любой язык)')
    _add_heuristic_flags(mark_parser)
    mark_parser.add_argument("-q", "--quiet", action="store_true",
                             help="без вывода по файлам")
    mark_parser.set_defaults(handler=command_mark_corpus)

    text_parser = subparsers.add_parser(
        "mark-text", help="разметить обычный текст (или stdin) в выбранном формате")
    text_parser.add_argument("files", nargs="*", help="текстовые файлы (по умолчанию stdin)")
    text_parser.add_argument("-f", "--format", choices=FORMATS, default="xml",
                             help="выходной формат (по умолчанию xml)")
    text_parser.add_argument("-o", "--out", default=None,
                             help="файл для результата (по умолчанию stdout)")
    _add_heuristic_flags(text_parser)
    text_parser.set_defaults(handler=command_mark_text)

    glosses_parser = subparsers.add_parser("glosses", help="справочник глосс")
    glosses_parser.set_defaults(handler=command_glosses)

    info_parser = subparsers.add_parser("info", help="версия и словари")
    info_parser.set_defaults(handler=command_info)

    return parser


def main(argv: list[str] | None = None) -> int:
    """Точка входа консольного скрипта ``bashmorph``."""
    argv = list(sys.argv[1:] if argv is None else argv)

    # совместимость с 0.7: `bashmorph Өфөлә` — это analyze
    if argv and argv[0] not in SUBCOMMANDS and not argv[0].startswith("-"):
        argv = ["analyze", *argv]

    parser = build_parser()
    args = parser.parse_args(argv)

    handler = getattr(args, "handler", None)
    if handler is None:
        parser.print_help()
        return 0

    if args.command == "analyze":
        return handler(args.words, args.style)
    return handler(args)


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
