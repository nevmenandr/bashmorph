"""Тесты командной строки."""

import io

from bashmorph import __version__
from bashmorph.cli import main


def test_analyze_command(capsys):
    assert main(["analyze", "2016"]) == 0
    assert capsys.readouterr().out == "2016{2016=NUM}\n"


def test_bare_words_mean_analyze(capsys):
    """Совместимость с 0.7: `bashmorph СЛОВО` = analyze."""
    assert main(["2016"]) == 0
    assert capsys.readouterr().out == "2016{2016=NUM}\n"


def test_analyze_corpus_style(capsys):
    assert main(["analyze", "--style", "corpus", "2016"]) == 0
    assert capsys.readouterr().out == '2016{<ana lex="2016" gr="NUM"/>}\n'


def test_analyze_without_words(capsys):
    assert main(["analyze"]) == 2
    assert "нечего разбирать" in capsys.readouterr().err


def test_glosses_command(capsys):
    assert main(["glosses"]) == 0
    out = capsys.readouterr().out
    assert "Части речи" in out
    assert "NOM" in out and "nom" in out


def test_info_command(capsys):
    assert main(["info"]) == 0
    out = capsys.readouterr().out
    assert f"bashmorph {__version__}" in out
    assert "словари" in out
    assert "mark-text --format" in out


def test_no_arguments_prints_help(capsys):
    assert main([]) == 0
    assert "bashmorph" in capsys.readouterr().out


# --- mark-corpus ------------------------------------------------------------

def test_mark_corpus_on_missing_path(tmp_path):
    missing = tmp_path / "нет-такого-файла.xml"
    assert main(["mark-corpus", str(missing)]) == 1


def test_mark_corpus_writes_marked_file(capsys, tmp_path):
    source = tmp_path / "sample.xml"
    source.write_text(
        "<root><para><az lang=\"rus\">Привет</az>"
        "<az lang=\"bak\">2016 йыл</az></para></root>",
        encoding="utf-8",
    )
    out_dir = tmp_path / "out"

    assert main(["mark-corpus", str(source), "-o", str(out_dir), "-q"]) == 0

    marked = (out_dir / "sample.xml").read_text(encoding="utf-8")
    assert "<az lang=\"rus\">Привет</az>" in marked
    assert '<w><ana lex="2016" gr="NUM"/>2016</w>' in marked
    assert "<se>" in marked and "</se>" in marked
    assert (out_dir / "unknown_words.txt").exists() or "BOR" not in marked


def test_mark_corpus_custom_element(capsys, tmp_path):
    """Другая схема тегов: --element para."""
    source = tmp_path / "sample.xml"
    source.write_text('<root><para lang="bak">2016 йыл</para></root>', encoding="utf-8")
    out_dir = tmp_path / "out"

    assert main(["mark-corpus", str(source), "-o", str(out_dir),
                 "--element", "para", "-q"]) == 0

    marked = (out_dir / "sample.xml").read_text(encoding="utf-8")
    assert marked.startswith('<root><para lang="bak">\n<se>')
    assert '<w><ana lex="2016" gr="NUM"/>2016</w>' in marked


# --- mark-text --------------------------------------------------------------

def test_mark_text_tsv(capsys, tmp_path):
    source = tmp_path / "text.txt"
    source.write_text("2016 йыл\n", encoding="utf-8")

    assert main(["mark-text", str(source), "--format", "tsv"]) == 0
    lines = capsys.readouterr().out.splitlines()

    assert lines[0].startswith("sent_id\ttoken_id\ttoken")
    assert lines[1].split("\t")[:5] == ["1", "1", "2016", "2016", "NUM"]


def test_mark_text_xml(capsys, tmp_path):
    source = tmp_path / "text.txt"
    source.write_text("2016 йыл\n", encoding="utf-8")

    assert main(["mark-text", str(source)]) == 0
    out = capsys.readouterr().out

    assert out.startswith("<se>") and out.rstrip().endswith("</se>")
    assert '<w><ana lex="2016" gr="NUM"/>2016</w>' in out


def test_mark_text_stdin(capsys, monkeypatch):
    monkeypatch.setattr("sys.stdin", io.StringIO("2016"))
    assert main(["mark-text", "--format", "json"]) == 0
    out = capsys.readouterr().out

    assert '"form": "2016"' in out


def test_mark_text_to_file(tmp_path):
    source = tmp_path / "text.txt"
    source.write_text("2016 йыл\n", encoding="utf-8")
    target = tmp_path / "marked.conllu"

    assert main(["mark-text", str(source), "--format", "conllu", "-o", str(target)]) == 0

    content = target.read_text(encoding="utf-8")
    assert "# sent_id = 1" in content
    assert "\t2016\t2016\tNUM\tNUM\t" in content


def test_mark_text_missing_file(capsys, tmp_path):
    assert main(["mark-text", str(tmp_path / "нет.txt")]) == 1
    assert "файл не найден" in capsys.readouterr().err
