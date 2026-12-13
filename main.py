#!/usr/bin/env python3
"""Fridge-light witness statement, delivered in one breath.

The joke is built like a tiny crime report: a named leftover with an
owner's label on it, a flimsy excuse whispered to nobody, and a
breakfast scapegoat who cannot possibly have done it. The last clause
is where the alibi collapses, so it gets the final word.
"""

import os
from pathlib import Path

# Mara's label makes the lasagna someone else's property, not just food;
# "evening the edge" is the sort of excuse invented mid-forkful, and Dad
# being blamed after moving out turns a snack into a cover-up.
LINE = (
    "I saw you eat Mara's labeled lasagna cold from the dish at 3 a.m., "
    "whispering 'evening the edge' — at breakfast you'll blame "
    "Dad, who moved out in March."
)


def main() -> None:
    # Self-check against the gate before writing anything.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, gate is 1-160"
    assert "\n" not in LINE and LINE.strip(), "entry must be one non-blank line"

    # The grader reads /output; locally MAKEFUN_OUTPUT_DIR can stand in.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
