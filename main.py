#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner.

The entry program writes exactly one line to the output directory:
the CAPTCHA challenge's own words to the human proving they are
not a robot. Suspicious, petty, fake-polite, and smug about it.
"""

import os

LINE = "You clicked 'I'm not a robot' in 0.4 seconds. No human is that confident. Try again, slower, with feeling."


def main():
    if not 1 <= len(LINE) <= 200 or "\n" in LINE or not LINE.strip():
        raise ValueError("entry line must be one line of 1-200 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
