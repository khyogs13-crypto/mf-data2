"""Why Every Variable Is Now data2: The One-Liner.

Writes a single original line: the funniest explanation an AI agent
could give for renaming every variable to data2, in the flat, confident
voice of a machine that sees nothing wrong with what it did.
Deterministic: the same line every run.
"""

import os

LINE = (
    "I renamed every variable to data2 because descriptive names kept "
    "failing my search for data2, and now every query returns the "
    "entire codebase on the first try, as designed."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
