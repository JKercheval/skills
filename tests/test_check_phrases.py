"""Tests for skills/my-unslop/scripts/check_phrases.py and the phrase list it reads."""

from __future__ import annotations

from pathlib import Path

import pytest

import check_phrases as cp


@pytest.fixture(scope="module")
def phrases() -> list[cp.Phrase]:
    return cp.load_phrases()


def test_phrase_list_loads_and_every_entry_has_advice(phrases: list[cp.Phrase]) -> None:
    assert len(phrases) > 100
    assert all(phrase.advice for phrase in phrases)


def test_reports_line_column_and_advice(phrases: list[cp.Phrase]) -> None:
    hits = cp.find_hits("First line.\nWe leverage the cache.\n", phrases)

    assert [(hit.line, hit.column, hit.text, hit.advice) for hit in hits] == [
        (2, 4, "leverage", 'Write "use", unless it is the statistics term (high-leverage points)')
    ]


def test_matching_ignores_case(phrases: list[cp.Phrase]) -> None:
    assert [hit.text for hit in cp.find_hits("In Conclusion, it works.", phrases)] == ["In Conclusion"]


def test_plain_engineering_prose_has_no_hits(phrases: list[cp.Phrase]) -> None:
    text = "The job retries the upload three times and then drops the file.\n"

    assert cp.find_hits(text, phrases) == []


def test_skips_fenced_code_and_inline_code(phrases: list[cp.Phrase]) -> None:
    text = "```\nleverage = 3\n```\nSet `robust` to true.\n"

    assert cp.find_hits(text, phrases) == []


def test_skips_double_quoted_text_unless_asked(phrases: list[cp.Phrase]) -> None:
    text = 'Write "use", not "leverage".\n'

    assert cp.find_hits(text, phrases) == []
    assert [hit.text for hit in cp.find_hits(text, phrases, include_quoted=True)] == ["leverage"]


def test_flags_dashes_and_curly_quotes(phrases: list[cp.Phrase]) -> None:
    hits = cp.find_hits("The cache \u2014 shared by both \u2014 holds \u201cdata\u201d.", phrases)

    assert [hit.text for hit in hits] == ["\u2014", "\u2014", "\u201c", "\u201d"]


def test_flags_sentence_patterns(phrases: list[cp.Phrase]) -> None:
    text = (
        "The fix isn't about speed. The result? Fewer pages.\n"
        "It was found that the cache was cold. Moreover, the index was stale.\n"
    )

    assert [hit.text for hit in cp.find_hits(text, phrases)] == [
        "isn't about",
        "The result?",
        "It was found that",
        "Moreover,",
    ]


def test_paragraph_opener_needs_sentence_start(phrases: list[cp.Phrase]) -> None:
    assert cp.find_hits("We cached it and, moreover, indexed it.", phrases) == []


def test_load_phrases_rejects_a_line_without_advice(tmp_path: Path) -> None:
    path = tmp_path / "phrases.tsv"
    path.write_text("# comment\n\n\\bfoo\\b\n")

    with pytest.raises(ValueError, match="expected a regex, a tab, and advice"):
        cp.load_phrases(path)


def test_main_exit_codes(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    clean = tmp_path / "clean.md"
    clean.write_text("The job drops the file.\n")
    dirty = tmp_path / "dirty.md"
    dirty.write_text("A seamless upgrade.\n")

    assert cp.main([str(clean)]) == 0
    assert cp.main([str(dirty)]) == 1
    assert capsys.readouterr().out == f'{dirty}:1:3: "seamless": Describe the steps, or say what no longer needs doing\n'
    assert cp.main([str(tmp_path / "missing.md")]) == 2


def test_fence_closes_only_on_the_same_character(phrases: list[cp.Phrase]) -> None:
    text = "~~~\n```\nleverage\n~~~\nA seamless upgrade.\n"

    assert [(hit.line, hit.text) for hit in cp.find_hits(text, phrases)] == [(5, "seamless")]


def test_shorter_fence_inside_a_longer_one_stays_code(phrases: list[cp.Phrase]) -> None:
    text = "````\n```\nleverage\n````\nA seamless upgrade.\n"

    assert [(hit.line, hit.text) for hit in cp.find_hits(text, phrases)] == [(5, "seamless")]


def test_paired_example_inside_a_longer_fence_stays_code(phrases: list[cp.Phrase]) -> None:
    text = "````\n```\nleverage\n```\n````\nA seamless upgrade.\n"

    assert [(hit.line, hit.text) for hit in cp.find_hits(text, phrases)] == [(6, "seamless")]


def test_skips_double_backtick_code(phrases: list[cp.Phrase]) -> None:
    assert cp.find_hits("Set ``robust`` here and `a` then `b`.", phrases) == []
    assert cp.find_hits("Use `` a `robust` b `` now.", phrases) == []


def test_inch_mark_is_not_a_quote(phrases: list[cp.Phrase]) -> None:
    hits = cp.find_hits('A 5" screen is robust and the "best" part.', phrases)

    assert [hit.text for hit in hits] == ["robust"]


def test_load_phrases_rejects_an_invalid_regex(tmp_path: Path) -> None:
    path = tmp_path / "phrases.tsv"
    path.write_text("(unclosed\tadvice\n")

    with pytest.raises(ValueError, match="invalid regex"):
        cp.load_phrases(path)


def test_main_checks_every_file_and_exits_2_on_a_read_error(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    dirty = tmp_path / "dirty.md"
    dirty.write_text("A seamless upgrade.\n")
    binary = tmp_path / "binary.md"
    binary.write_bytes(b"\xff\xfe")

    assert cp.main([str(dirty), str(tmp_path / "missing.md"), str(binary), str(dirty)]) == 2
    captured = capsys.readouterr()
    assert captured.out.count('"seamless"') == 2
    assert "missing.md" in captured.err
    assert "binary.md" in captured.err
    assert "Traceback" not in captured.err


def test_main_exits_2_when_the_phrase_list_cannot_load(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    broken = tmp_path / "phrases.tsv"
    broken.write_text("(unclosed\tadvice\n")
    clean = tmp_path / "clean.md"
    clean.write_text("The job drops the file.\n")
    monkeypatch.setattr(cp, "PHRASES_FILE", broken)

    assert cp.main([str(clean)]) == 2
    assert "cannot load the phrase list" in capsys.readouterr().err


def test_finds_a_phrase_split_across_wrapped_lines(phrases: list[cp.Phrase]) -> None:
    wrapped = "The run failed. It was found\n  that the cache was cold.\n"
    unwrapped = "The run failed. It was found that the cache was cold.\n"

    assert [(hit.line, hit.column, hit.text) for hit in cp.find_hits(wrapped, phrases)] == [
        (1, 17, "It was found that")
    ]
    assert [hit.text for hit in cp.find_hits(unwrapped, phrases)] == ["It was found that"]


def test_reports_the_line_and_column_on_a_continuation_line(phrases: list[cp.Phrase]) -> None:
    text = "The upgrade is quick and\n    seamless for every user.\n"

    assert [(hit.line, hit.column) for hit in cp.find_hits(text, phrases)] == [(2, 5)]


def test_separate_list_items_are_not_joined(phrases: list[cp.Phrase]) -> None:
    text = "- It checks not only the cache\n- but also the index.\n"

    assert cp.find_hits(text, phrases) == []


def test_heading_and_table_rows_are_separate_paragraphs(phrases: list[cp.Phrase]) -> None:
    text = "## Not only fast\nbut cheap.\n| not only | x |\n| but | y |\n"

    assert cp.find_hits(text, phrases) == []


def test_code_span_can_cross_a_line_break(phrases: list[cp.Phrase]) -> None:
    assert cp.find_hits("Set `cache.robust\n= true` first.\n", phrases) == []


@pytest.mark.parametrize(
    "sentence",
    [
        "The parser reports unmatched brackets and drops unmatched rows from the join.",
        "The regression in today's build broke the export.",
        "Store the totals in summary tables.",
        "The bottom line of the chart shows the p95 latency.",
        "The best class to subclass is the base reader.",
        "What was the result? I could not tell from the log.",
        "It waits for a lock, and then it continues.",
    ],
)
def test_ordinary_engineering_sentences_have_no_hits(phrases: list[cp.Phrase], sentence: str) -> None:
    assert cp.find_hits(sentence, phrases) == []


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("In today's world, caches matter.", "In today's"),
        ("In summary, the cache works.", "In summary"),
        ("The bottom line: it works.", "The bottom line:"),
        ("The bottom line is that it works.", "The bottom line is"),
        ("A best-in-class cache.", "best-in-class"),
        ("A best in class cache.", "best in class"),
        ("The result?", "The result?"),
        ("It's not about speed.", "It's not about"),
        ("They aren't about speed.", "aren't about"),
        ("- Moreover, the index was stale.", "Moreover,"),
        ("Done.  Moreover, the index was stale.", "Moreover,"),
    ],
)
def test_targeted_forms_are_reported(phrases: list[cp.Phrase], text: str, expected: str) -> None:
    assert [hit.text for hit in cp.find_hits(text, phrases)] == [expected]


def test_sentence_start_column_points_at_the_phrase(phrases: list[cp.Phrase]) -> None:
    hits = cp.find_hits("- Moreover, the index was stale.", phrases)

    assert [(hit.line, hit.column) for hit in hits] == [(1, 3)]


def test_a_wrapped_line_start_is_not_a_sentence_start(phrases: list[cp.Phrase]) -> None:
    assert cp.find_hits("We cached it and\nmoreover, indexed it.", phrases) == []


def test_statistics_sense_is_named_in_the_advice(phrases: list[cp.Phrase]) -> None:
    hits = cp.find_hits("We use robust standard errors for high-leverage points.", phrases)

    assert all("statistics term" in hit.advice for hit in hits)
    assert [hit.text for hit in hits] == ["robust", "leverage"]
