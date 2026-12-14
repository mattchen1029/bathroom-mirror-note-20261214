"""Bathroom mirror note: write one short line for the make.fun judges.

The whole entry is the single line below: warm, specific, and meant to
land at a glance, the way a note stuck to a bathroom mirror should.
The program checks the 1-140 character, one-line gate before writing
it out, so a bad edit fails loudly instead of silently shipping a
note that breaks the rules of the brief.
"""

import os

NOTE = "Morning, gorgeous — I checked: still the best-looking person in this bathroom, and the competition was fierce. Coffee's on."
MAX_CHARS = 140


def check(line):
    """Validate the one-line gate: non-empty, single line, within limits."""
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) < 1:
        raise ValueError("entry must be at least 1 character")
    if len(line) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d limit" % (len(line), MAX_CHARS))


def main():
    check(NOTE)
    # A mirror note has to land before the kettle boils: keep it glanceable,
    # and keep the coffee promise that makes the compliment feel lived-in.
    assert 90 <= len(NOTE) <= MAX_CHARS
    assert NOTE.endswith("Coffee's on.")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(NOTE)


if __name__ == "__main__":
    main()
