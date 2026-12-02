"""Adulthood, Reviewed in One Sentence — make.fun entry.

Writes one single-line store-style review of being an adult to
``entry.txt`` under ``MAKEFUN_OUTPUT_DIR`` (default ``/output``).
Standard library only.
"""

import os

LINE = (
    "One star: adulthood promised freedom, but I spend Sundays "
    "meal-prepping lunches I will forget and dreading a Monday "
    "I already survived last week."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1-160 characters, got %d" % len(text))
    if len(text.split()) > 25:
        raise ValueError("entry must be at most 25 words")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
