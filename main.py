"""Dinner Table Argument Line.

Writes a single sharp, funny sentence stating an unpopular food
opinion to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line attacks the sacred cow of the family secret recipe: every
table has one, everyone defends theirs, and calling it ordinary is
exactly the kind of thing that starts a real argument mid-meal.
"""

import os

LINE = (
    "Every family's secret recipe is just the same dish "
    "with one ingredient swapped and a lot of pride."
)

MAX_CHARS = 180
MAX_WORDS = 25


def validate(line):
    """Keep the entry inside the competition gate: 1-180 chars, one sentence."""
    text = line.strip()
    if not text or len(text) > MAX_CHARS:
        raise ValueError("line outside 1-180 character gate")
    if len(text.split()) > MAX_WORDS:
        raise ValueError("line over 25 words")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("line must be exactly one sentence")
    return text


def main():
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(line.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
