#!/usr/bin/env python3
"""Apakah semua air sama? — one-line answer, make.fun bounty.

Competition: u-coral-stork-91-apakah-semua-air-sama-09b3382a
Task: answer in ONE line (Bahasa Indonesia) whether all water is the same,
and why. The line contrasts rainwater (free, falls from the sky) with
bottled gallon water (bought per litre): same H2O, different dignity —
"beda harga diri". The joke lands on the economic twist: water is not the
same because what we pay for it changes what it means. It answers the
question directly ("Tidak"), gives the reason (price / source), and stays
crisp at 91 characters — no filler, one read, one laugh.
"""

import os

ENTRY = "Tidak: air hujan jatuh gratis, air galon dibeli per liter \u2014 sama-sama H2O, beda harga diri."


def main():
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    # Gate (kit RULES.txt): UTF-8, 1-140 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check: what was written is exactly the entry, byte for byte.
    with open(output_path, encoding="utf-8") as f:
        assert f.read() == ENTRY, "round-trip read-back mismatch"


if __name__ == "__main__":
    main()
