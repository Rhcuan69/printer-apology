"""The Printer Apology — a one-line apology from an office printer.

Writes a single line (1-120 characters) to $OUTPUT_DIR/entry.txt
(default /output when OUTPUT_DIR is unset). Pure standard library,
no network, no randomness: two runs produce byte-identical output.
"""

import os

LINE = (
    "Sorry I jammed on your big report \u2014 you fed me paper so cheap "
    "it tears, a staple, then kicked me in front of everyone."
)


def main():
    # The gate allows 1-120 characters, one line, non-whitespace.
    if not 1 <= len(LINE) <= 120 or "\n" in LINE or not LINE.strip():
        raise SystemExit("entry line violates the 1-120 character gate")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
