#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — one-line entry for make.fun.

Writes a single horoscope line (at most 20 words) for a crypto wallet
to /output/entry.txt.
"""

import os

LINE = (
    "Next week: Tuesday the coin you sold moons without you; "
    "Thursday your wallet buys it back higher, calling it conviction."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Return the text to write, enforcing the entry gate.

    The written text must be a single line, at most 20 words, and
    1-140 characters including the trailing newline, not only
    whitespace.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    words = line.split()
    if len(words) > 20:
        raise ValueError(f"entry has {len(words)} words, limit is 20")
    text = line + "\n"
    if not 1 <= len(text) <= 140:
        raise ValueError(
            f"entry is {len(text)} characters including newline, "
            "limit is 140"
        )
    return text


def main() -> None:
    text = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
