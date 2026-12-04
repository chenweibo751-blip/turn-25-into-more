#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line.

Writes one concrete, executable one-line plan to /output/entry.txt.
"""
import os

LINE = (
    "Buy 25 phone chargers for $1 each at a dollar store, sell them for $5 each "
    "at a busy subway exit all weekend, and turn $25 into $125 by day 7 \u2014 "
    "then use the profit to buy the next batch."
)


def main():
    # Gate: the entry must be UTF-8 text of 1 to 240 characters.
    assert 1 <= len(LINE) <= 240, f"entry is {len(LINE)} chars, must be 1-240"
    assert LINE.strip(), "entry must not be only whitespace"
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # The file must be world-readable for the grader; never chmod the
    # output directory itself (it is a root-owned mount in the sandbox).
    os.chmod(entry_path, 0o644)
    print(f"wrote {len(LINE)} chars to {entry_path} (input dir: {input_dir})")


if __name__ == "__main__":
    main()
