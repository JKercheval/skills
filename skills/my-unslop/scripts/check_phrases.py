"""
Report each phrase from references/ai-phrases.tsv that occurs in the given Markdown or text files.

Text in fenced code blocks, inline code, and straight double quotes is skipped, because there a
phrase is usually quoted or is code rather than the writer's own wording. Pass --include-quoted to
check quoted text too. A quote counts as opening or closing only if no letter or digit touches it
on the outside, so an inch mark such as 5" is not a quote. An unpaired quote after a space can
still pair with a later quote and hide the text between them.

Usage:
    python3 check_phrases.py FILE [FILE ...]    (use - for standard input)

Prints one line per hit as `file:line:column: "match": advice`. Every readable file is checked.
Exits with 2 if a file can't be read or decoded as UTF-8, or the phrase list can't be loaded;
otherwise 1 if there are hits and 0 if there are none.
"""

from __future__ import annotations

import argparse
import bisect
import re
import sys
from dataclasses import dataclass
from pathlib import Path

PHRASES_FILE = Path(__file__).resolve().parent.parent / "references" / "ai-phrases.tsv"
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
# A code span opens and closes with backtick runs of the same length, as in CommonMark.
INLINE_CODE = re.compile(r"(?<!`)(`+)(?!`).+?(?<!`)\1(?!`)")
DOUBLE_QUOTED = re.compile(r'(?<![\w"])"[^"\n]*"(?![\w"])')
BLOCK_START = re.compile(r"^ {0,3}(?:[-*+]\s|\d+[.)]\s|>)")
STANDALONE_LINE = re.compile(r"^ {0,3}(?:#|\|)")
# Matched against a joined paragraph, so `^` is the start of a paragraph or list item and a line
# break inside a paragraph doesn't count as the start of a sentence.
SENTENCE_START = r"(?:^\s*(?:(?:[-*+]|\d+[.)]|>|\#{1,6})\s+)?|(?<=[.!?])\s+)"


@dataclass(frozen=True)
class Phrase:
    pattern: re.Pattern[str]
    advice: str


@dataclass(frozen=True)
class Hit:
    line: int
    column: int
    text: str
    advice: str


def load_phrases(path: Path | None = None) -> list[Phrase]:
    """Read `regex<TAB>advice` lines, skipping blank lines and `#` comments."""
    path = path or PHRASES_FILE
    phrases: list[Phrase] = []
    for number, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not raw.strip() or raw.startswith("#"):
            continue
        regex, separator, advice = raw.partition("\t")
        if not separator or not advice.strip():
            raise ValueError(f"{path}:{number}: expected a regex, a tab, and advice")
        try:
            pattern = re.compile(regex.replace("{START}", SENTENCE_START), re.IGNORECASE)
        except re.error as error:
            raise ValueError(f"{path}:{number}: invalid regex: {error}") from error
        phrases.append(Phrase(pattern, advice.strip()))
    return phrases


def mask(pattern: re.Pattern[str], line: str) -> str:
    """Blank out each match with spaces, so columns of the remaining text stay correct."""
    return pattern.sub(lambda match: " " * len(match.group()), line)


def closes_fence(line: str, opening: str) -> bool:
    """A fence closes only on a line of the opening character, at least as long, and nothing else."""
    stripped = line.strip()
    return len(stripped) >= len(opening) and stripped == opening[0] * len(stripped)


@dataclass(frozen=True)
class Segment:
    """One source line of a paragraph: its number, where it starts in the joined text, and the
    indentation stripped from it."""

    line: int
    offset: int
    indent: int


@dataclass(frozen=True)
class Paragraph:
    text: str
    segments: list[Segment]

    def position(self, offset: int) -> tuple[int, int]:
        """Return the 1-based line and column of an offset in the joined text."""
        segment = self.segments[bisect.bisect_right([s.offset for s in self.segments], offset) - 1]
        return segment.line, offset - segment.offset + segment.indent + 1


def paragraphs(text: str) -> list[Paragraph]:
    """
    Group the prose outside code fences into paragraphs, joining soft line breaks with a space, so a
    phrase split across two lines of a wrapped paragraph still matches. A list item or blockquote
    starts a new paragraph, and a heading or table row is a paragraph by itself, so a pattern can't
    match across separate items.
    """
    result: list[Paragraph] = []
    lines: list[tuple[int, str]] = []

    def flush() -> None:
        if not lines:
            return
        parts: list[str] = []
        segments: list[Segment] = []
        offset = 0
        for index, (number, line) in enumerate(lines):
            part = line.rstrip() if index == 0 else line.strip()
            indent = 0 if index == 0 else len(line) - len(line.lstrip())
            segments.append(Segment(number, offset, indent))
            parts.append(part)
            offset += len(part) + 1
        result.append(Paragraph(" ".join(parts), segments))
        lines.clear()

    opening = ""
    for number, line in enumerate(text.splitlines(), start=1):
        if opening:
            if closes_fence(line, opening):
                opening = ""
            continue
        fence = FENCE.match(line)
        if fence:
            flush()
            opening = fence.group(1)
            continue
        if not line.strip():
            flush()
        elif STANDALONE_LINE.match(line):
            flush()
            lines.append((number, line))
            flush()
        else:
            if BLOCK_START.match(line):
                flush()
            lines.append((number, line))
    flush()
    return result


def find_hits(text: str, phrases: list[Phrase], include_quoted: bool = False) -> list[Hit]:
    hits: list[Hit] = []
    for paragraph in paragraphs(text):
        checked = mask(INLINE_CODE, paragraph.text)
        if not include_quoted:
            checked = mask(DOUBLE_QUOTED, checked)
        for phrase in phrases:
            for match in phrase.pattern.finditer(checked):
                # A pattern that must follow a sentence start names the phrase itself `phrase`,
                # so the column points at the phrase, not at the list marker or spaces before it.
                group = "phrase" if "phrase" in phrase.pattern.groupindex else 0
                start, end = match.span(group)
                line, column = paragraph.position(start)
                hits.append(Hit(line, column, paragraph.text[start:end].strip(), phrase.advice))
    return sorted(hits, key=lambda hit: (hit.line, hit.column))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("files", nargs="+", help="files to check, or - for standard input")
    parser.add_argument("--include-quoted", action="store_true", help="also check text in double quotes")
    args = parser.parse_args(argv)

    try:
        phrases = load_phrases()
    except (OSError, ValueError) as error:
        print(f"cannot load the phrase list: {error}", file=sys.stderr)
        return 2
    found = False
    failed = False
    for name in args.files:
        try:
            text = sys.stdin.read() if name == "-" else Path(name).read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as error:
            print(f"{name}: {error}", file=sys.stderr)
            failed = True
            continue
        for hit in find_hits(text, phrases, args.include_quoted):
            found = True
            print(f'{name}:{hit.line}:{hit.column}: "{hit.text}": {hit.advice}')
    if failed:
        return 2
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
