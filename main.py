#!/usr/bin/env python3
"""Make.fun entry: "Your Cat's Name and Why It's Called That: One Line".

One cat, one file: write a single line of plain text to
/output/entry.txt and nothing else — no trailing newline, no second
line, no explainer. Before writing, the line is checked against the
competition's own gate (1-280 characters, one line, valid UTF-8);
an entry that would fail the gate is never written.

The line, in the voice of someone who found a kitten where no
kitten should be:

    Pickles — because he was found curled up asleep in a pickle
    jar at the farmers' market.

The name is the story: a kitten asleep inside a pickle jar is a
picture you see in one stroke, and the name follows from the place
he was found, not from a pun. Short, honest, one vivid accident
of fate — exactly what the judge's brief asks for.

Drafting notes and the full rubric scoring of the rejected
candidates live in NOTES.md.

Second editing pass: the gate is now one table of named checks run
in order, and the entry is one constant assembled from its two
named parts, instead of a builder function plus four separate
validator functions. Same line, same output, clearer shape.
"""

import sys
from pathlib import Path

# Competition gate, from the bounty page and kit RULES.txt.
MAX_CHARS = 280
OUTPUT_PATH = Path("/output/entry.txt")

# The entry, in its two named parts: the name, then the reason.
CAT_NAME = "Pickles"
NAMING_STORY = "he was found curled up asleep in a pickle jar at the farmers' market."

ENTRY = f"{CAT_NAME} \u2014 because {NAMING_STORY}"


class GateError(ValueError):
    """Raised when the entry fails the competition's gate."""


def _check_not_blank(text: str) -> str | None:
    if not text or text != text.strip():
        return "entry must be non-empty with no surrounding whitespace"
    return None


def _check_length(text: str) -> str | None:
    if len(text) > MAX_CHARS:
        return f"entry is {len(text)} chars, over the {MAX_CHARS}-char gate"
    return None


def _check_single_line(text: str) -> str | None:
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    return None


def _check_encoding(text: str) -> str | None:
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "entry must be valid UTF-8 text"
    return None


# Every gate check, in the order it runs; the first failure stops the run.
GATE_CHECKS = (_check_not_blank, _check_length, _check_single_line, _check_encoding)


def validate_entry(text: str) -> None:
    """Run every gate check; refuse (exit non-zero) on the first failure."""
    for check in GATE_CHECKS:
        if (problem := check(text)) is not None:
            sys.exit(problem)


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
