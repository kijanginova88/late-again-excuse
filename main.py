#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes one short line — the funniest excuse for turning up late to work —
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
The gate allows a single line under 160 characters; this line is 104 characters.
"""

import os

ENTRY = "My bed held me hostage and negotiated in snooze buttons. I escaped, but the blanket is pressing charges."


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) < 160, f"entry must be under 160 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
