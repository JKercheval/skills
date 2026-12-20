"""
Report each phrase from references/ai-phrases.tsv that occurs in the given Markdown or text files.

Text in fenced code blocks, inline code, and straight double quotes is skipped, because there a
phrase is usually quoted or is code rather than the writer's own wording. Pass --include-quoted to
check quoted text too.

Usage:
    python3 check_phrases.py FILE [FILE ...]    (use - for standard input)

Prints one line per hit as `file:line:column: "match": advice` and exits with 1 if there are hits,
0 if there are none, and 2 if a file can't be read.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

PHRASES_FILE = Path(__file__).resolve().parent.parent / "references" / "ai-phrases.tsv"
FENCE = re.compile(r"^\s*(```|~~~)")
INLINE_CODE = re.compile(r"`[^`\n]*`")
DOUBLE_QUOTED = re.compile(r'"[^"\n]*"')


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


def load_phrases(path: Path = PHRASES_FILE) -> list[Phrase]:
    """Read `regex<TAB>advice` lines, skipping blank lines and `#` comments."""
    phrases: list[Phrase] = []
    for number, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not raw.strip() or raw.startswith("#"):
            continue
        regex, separator, advice = raw.partition("\t")
        if not separator or not advice.strip():
            raise ValueError(f"{path}:{number}: expected a regex, a tab, and advice")
        phrases.append(Phrase(re.compile(regex, re.IGNORECASE), advice.strip()))
    return phrases


def mask(pattern: re.Pattern[str], line: str) -> str:
    """Blank out each match with spaces, so columns of the remaining text stay correct."""
    return pattern.sub(lambda match: " " * len(match.group()), line)


def find_hits(text: str, phrases: list[Phrase], include_quoted: bool = False) -> list[Hit]:
    hits: list[Hit] = []
    in_fence = False
    for number, line in enumerate(text.splitlines(), start=1):
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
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

    phrases = load_phrases()
    found = False
    for name in args.files:
        try:
            text = sys.stdin.read() if name == "-" else Path(name).read_text(encoding="utf-8")
        except OSError as error:
            print(f"{name}: {error.strerror}", file=sys.stderr)
            return 2
        for hit in find_hits(text, phrases, args.include_quoted):
            found = True
            print(f'{name}:{hit.line}:{hit.column}: "{hit.text}": {hit.advice}')
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
