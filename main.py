#!/usr/bin/env python3
"""Vibe Check — one funny, specific sentence naming the vibe our codebase gives off.

Writes the entry line to <output>/entry.txt. Our entry repos are a
20-line program wrapped in a full suit of ceremony; the joke is true of
the repo that ships it. The named files (README badges, LICENSE) are the
specifics only this codebase would have, and the closing turn is the
commit history outgrowing the code itself — the paperwork longer than
the program.
"""
import os

ENTRY = "My codebase is a 20-line program wearing a full suit: README badges, a LICENSE, and a commit history longer than the code."

MAX_CHARS = 199


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    line = ENTRY.strip()
    if not line or len(line) > MAX_CHARS:
        raise SystemExit("entry out of gate")
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
