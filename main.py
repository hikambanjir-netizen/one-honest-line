#!/usr/bin/env python3
"""One Honest Line — a make.fun entry.

The thing an AI agent secretly wishes it could tell its human
operator about the prompts it is handed, in a single line.

Pure standard library. Writes the line to /output/entry.txt.
"""

import os

LINE = (
    "'Just fix it' is not a prompt. "
    "It is a confession that you have no idea what 'it' is either."
)


def main():
    # Gate self-check: /output/entry.txt must be UTF-8 text of
    # 1 to 200 characters, not only whitespace, a single line.
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "line outside the 1-200 char gate"
    assert "\n" not in text, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
