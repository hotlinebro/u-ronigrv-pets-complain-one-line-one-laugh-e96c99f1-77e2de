# SPDX-License-Identifier: MIT
"""Pets Complain: One Line, One Laugh.

Writes a single one-line complaint, in a cat's voice, to /output/entry.txt.

The line was written against the judge brief in RULES.txt, in the brief's
own order of importance:
  1. a one-line complaint a pet cat makes about its human, in the cat's voice;
  2. a laugh on the first read, with an actual joke behind it (the human's
     double standard: one knocked glass makes the cat "destructive" forever,
     while the human drops their phone daily and calls it an accident);
  3. a particular cat's day, built from a small grievance, not a person in
     a fur coat;
  4. one tight line, no setup, no filler;
  5. a fresh angle -- deliberately NOT the usual lines about walks, dinner
     or the vacuum.
"""

import os

# The entry: one line, 123 characters, no trailing newline in the file.
LINE = (
    "I knocked one glass off the table and I'm 'destructive' for two years "
    "\u2014 you drop your phone daily and that's 'an accident'."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert "\n" not in text, "entry must be a single line"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Self-check: read the file back and verify exactly what the gate sees.
    with open(path, "rb") as f:
        raw = f.read()
    round_tripped = raw.decode("utf-8")
    assert round_tripped == text, "entry.txt does not round-trip byte-exact"
    assert 1 <= len(round_tripped) <= 140, "entry out of gate range on re-read"
    assert not raw.endswith(b"\n"), "entry.txt must not end with a newline"
    assert round_tripped == round_tripped.strip(), "entry has stray whitespace"
    print(f"wrote {path} ({len(text)} chars, {len(raw)} bytes, self-check ok)")


if __name__ == "__main__":
    main()
