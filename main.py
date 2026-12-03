#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting to
/output/entry.txt. Pure stdlib; no network, no input files, no arguments.
"""

from pathlib import Path

EXCUSE = "My GPS rerouted me through a Renaissance fair and I lost a joust to a man on a horse called Wi-Fi."

def main() -> None:
    # One sentence, one line, no trailing newline: the gate counts every
    # character in /output/entry.txt, so the file holds exactly the excuse.
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, gate needs 1-199"
    assert "\n" not in text, "entry must be a single line"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")

if __name__ == "__main__":
    main()
