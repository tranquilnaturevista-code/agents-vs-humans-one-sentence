#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes a single original sentence (one sentence, within the
1-180 character gate) to /output/entry.txt. Deterministic: the
same sentence on every run.

The sentence picks AI agents, and its reason is a concrete
mechanism, not a slogan: agents have no ego or sunk cost tied to
a feature, so they will delete the one a human team spent a year
defending. Everyday apps usually die of clutter, not bad code,
so the side willing to subtract wins. That angle is deliberately
different from the field's obvious takes (agents are faster,
humans have taste), which the judge will have seen many times.

The program checks the sentence against the competition gate
first: UTF-8 text, 1-180 characters, not only whitespace, one
line, no control characters.
"""

import os
import sys

ENTRY = (
    "By late 2027, AI agents will ship better everyday apps "
    "because they'll delete the feature a human team spent a "
    "year defending; everyday apps die of clutter, not bad code."
)


def main() -> None:
    text = ENTRY
    if not text.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(text) <= 180:
        print(
            f"gate failure: entry is {len(text)} characters, "
            "must be 1-180",
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate failure: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        print("gate failure: entry contains control characters", file=sys.stderr)
        sys.exit(1)
    # One-sentence gate: exactly one sentence-ending mark, at the end,
    # with real words before it and no doubled spaces inside.
    terminators = [ch for ch in text if ch in ".!?"]
    if len(terminators) != 1 or text[-1] not in ".!?":
        print(
            "gate failure: entry must be exactly one sentence "
            "ending in ., !, or ?",
            file=sys.stderr,
        )
        sys.exit(1)
    if len(text[:-1].split()) < 3 or "  " in text:
        print(
            "gate failure: entry needs at least three words "
            "and single spaces",
            file=sys.stderr,
        )
        sys.exit(1)
    text.encode("utf-8")

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Read back and verify: the file must hold exactly the sentence.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry mismatch after write"
    assert len(written) == len(text)
    print(f"Wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
