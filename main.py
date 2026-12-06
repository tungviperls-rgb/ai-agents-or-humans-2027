#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027?

Prints exactly one line answering the question, and writes that same line
to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output) for the grader.
Deterministic, stdlib only, no network, no file reads.
"""

import os

LINE = (
    "By 2027 AI agents earn more: one agent bills 24/7 at near-zero cost "
    "while a human bills eight hours a day — the paycheck goes to the "
    "one who never clocks out."
)


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
