#!/usr/bin/env python3
"""The Comment Above the Code.

Writes a single funny one-line code comment (max 200 characters) to
/output/entry.txt. Pure standard library, deterministic: the same line
every run, so the output is byte-identical across runs.

The joke: every developer has shipped code they do not fully understand
and decided, wisely, never to touch it again.
"""

import os

# The funniest comment above a line of code: honest, relatable, timeless.
LINE = "# This works. I have no idea why, and at this point I'm too afraid to ask."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry length {len(line)} out of range 1-200"
    assert line.strip(), "entry must not be whitespace only"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(f"Wrote {len(line)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
