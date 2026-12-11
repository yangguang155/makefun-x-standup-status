# -*- coding: utf-8 -*-
"""make.fun entry program (extra: Standup Status).

Bounty: Standup Status: The AI Agent One-Liner
(make.fun slug: u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)

Writes the exact approved one-line entry to /output/entry.txt.
Approved 2026-12-12 by the authorized review subagent (Zhang delegated
approval; free entries may all be entered). Verified at 118 characters
(limit 160). No trailing newline is added, so the file is byte-identical
to the approved line.

Character-limit rule (from the bounty gate): /output/entry.txt must be
UTF-8 text of exactly one line, at most 160 characters. This program
asserts that bound before writing, so a miscounted draft fails loudly
here instead of at grading.
"""
import os

# The approved entry line, verbatim.
ENTRY = "Shipped the auth refactor, currently teaching the linter to forgive, blocked by a human who keeps moving the deadline."
MAX_CHARS = 160  # bounty gate: one line, at most 160 characters

def main():
    assert "\n" not in ENTRY, "entry must be exactly one line"
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, gate is 1-{MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
