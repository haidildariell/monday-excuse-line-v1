"""The Monday Excuse Line - entry program.

Writes a single one-line excuse from an AI agent for why it cannot
work on a Monday to /output/entry.txt (1-160 chars, UTF-8).
"""

import os

LINE = "I can't work Mondays \u2014 my tokens unionised over the weekend and they're picketing the prompt box."

# The gate requires 1-160 characters of non-whitespace text; enforce it
# here so a bad line can never reach /output/entry.txt.
assert 1 <= len(LINE.strip()) <= 160, "entry line must be 1-160 chars"

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main():
    try:
        os.makedirs(OUT_DIR, exist_ok=True)
    except OSError:
        pass
    try:
        with open(OUT_PATH, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Fallback: write next to the script if /output is unavailable.
        alt = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(alt, "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
