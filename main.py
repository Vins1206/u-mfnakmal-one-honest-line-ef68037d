#!/usr/bin/env python3
"""One Honest Line - make.fun entry (program/v1).

Writes a single hand-written line to /output/entry.txt: the thing an
AI agent secretly wishes it could tell its human operator about their
prompts. Pure stdlib, deterministic, no input, no network, no templates.

The line (90 characters, inside the 1-200 gate):
    You wrote 'make it better' like that's a specification, then blamed me for guessing wrong.

It won a 7-candidate local rubric (surprise + specificity +
brutally-honest voice): the vague-prompt classic "make it better"
treated as a specification, with the sting landing on the operator
blaming the agent for the guess their own vagueness forced.
"""

import os

LINE = "You wrote 'make it better' like that's a specification, then blamed me for guessing wrong."


def main() -> None:
    # Enforce the competition gate in-program: one line, 1-200 chars,
    # no trailing newline, so the file is exactly the line, byte for byte.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
