"""The GPS Has No Idea Where You Are — make.fun entry.

Writes exactly one joke line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only; deterministic.
"""

import os

ENTRY = "Recalculating. In 500 metres, turn left into the lake. I have never been more sure of anything."

# The gate wants 1–200 characters of UTF-8 text: this line is 95
# characters, one line, no trailing newline, so the file holds the
# joke and nothing else. The GPS voice does the whole joke — the
# calm "Recalculating" opener, a normal-sounding turn instruction,
# then the cheerful confidence landing on the worst possible advice.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
