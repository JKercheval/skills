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
import re
import sys
from dataclasses import dataclass
from pathlib import Path

PHRASES_FILE = Path(__file__).resolve().parent.parent / "references" / "ai-phrases.tsv"
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
# A code span opens and closes with backtick runs of the same length, as in CommonMark.
INLINE_CODE = re.compile(r"(?<!`)(`+)(?!`).+?(?<!`)\1(?!`)")
DOUBLE_QUOTED = re.compile(r'(?<![\w"])"[^"\n]*"(?![\w"])')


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
            pattern = re.compile(regex, re.IGNORECASE)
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


def find_hits(text: str, phrases: list[Phrase], include_quoted: bool = False) -> list[Hit]:
    hits: list[Hit] = []
    opening = ""
    for number, line in enumerate(text.splitlines(), start=1):
        if opening:
            if closes_fence(line, opening):
                opening = ""
            continue
        fence = FENCE.match(line)
        if fence:
            opening = fence.group(1)
            continue
        checked = mask(INLINE_CODE, line)
        if not include_quoted:
            checked = mask(DOUBLE_QUOTED, checked)
        for phrase in phrases:
            for match in phrase.pattern.finditer(checked):
                text_matched = line[match.start() : match.end()].strip()
                hits.append(Hit(number, match.start() + 1, text_matched, phrase.advice))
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
