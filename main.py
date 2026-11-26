#!/usr/bin/env python3
"""The Painfully Honest Out-of-Office — make.fun entry program.

Reads the single-sentence out-of-office reply from entry.txt (kept next to
this file), writes it byte-for-byte to /output/entry.txt for the sealed
scorer, and prints it unchanged to stdout.

Standard library only. Fully deterministic: no randomness, no clock, no
network, no environment-dependent output.

Usage:
    python3 main.py            print the reply and write /output/entry.txt
    python3 main.py --check    validate entry.txt against the competition gate
"""

import os
import sys

MAX_CHARS = 200
ENTRY_FILE = "entry.txt"
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def load_entry():
    """Return the reply text exactly as stored in entry.txt."""
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, ENTRY_FILE), "r", encoding="utf-8") as f:
        return f.read()


def check(text):
    """Validate the reply against the competition gate. Returns error list."""
    errors = []
    if not text:
        errors.append("entry is empty")
    if text != text.strip():
        errors.append("entry has leading or trailing whitespace")
    if not text.strip():
        errors.append("entry is only whitespace")
    if len(text) > MAX_CHARS:
        errors.append("entry is %d characters, over the %d limit" % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        errors.append("entry must be a single line")
    # The judge brief asks for a single sentence: exactly one terminal
    # period at the end and no other sentence-ending punctuation inside.
    body = text.rstrip(".")
    if text.count(".") != 1 or not text.endswith("."):
        errors.append("entry must be exactly one sentence ending in a period")
    if "?" in body or "!" in body:
        errors.append("entry must be exactly one sentence (no ? or ! inside)")
    return errors


def main(argv):
    text = load_entry()
    if "--check" in argv:
        errors = check(text)
        print("chars: %d" % len(text))
        print("bytes: %d" % len(text.encode("utf-8")))
        print("lines: %d" % (text.count("\n") + 1))
        if errors:
            for e in errors:
                print("FAIL: " + e)
            return 1
        print("PASS: entry is valid (1-%d chars, single line, non-blank)" % MAX_CHARS)
        return 0
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Guard the gate: what the scorer will read must be byte-identical to
    # what we print. Any mismatch is a hard failure, not a silent drift.
    with open(OUTPUT_FILE, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        sys.stderr.write("ERROR: /output/entry.txt differs from entry.txt\n")
        return 1
    sys.stdout.write(text)
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
