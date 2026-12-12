"""Funniest Error Message for Real Life Wins: one-line entry."""

import os

ENTRY_LINE = (
    "Error 404: Motivation not found — please restart Monday, "
    "clear your cache of excuses, and try adulting again."
)
MAX_WORDS = 25


def normalize_whitespace(text):
    return " ".join(text.split())


def validate_line(line):
    words = normalize_whitespace(line).split()
    if not words:
        raise ValueError("entry line must not be empty")
    if len(words) > MAX_WORDS:
        raise ValueError("entry line is over the word limit")
    return " ".join(words)


def entry_path():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    line = validate_line(ENTRY_LINE)
    with open(entry_path(), "w", encoding="utf-8") as stream:
        stream.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
