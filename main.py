#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — make.fun bounty entry.

Writes a single brutally honest sentence to /output/entry.txt.
"""

import os

SENTENCE = "Most jobs don't pay you for your work; they pay you for tolerating the parts of it nobody would do for free."

# The bounty gate: exactly one sentence, 1-200 chars, no newlines.
assert 1 <= len(SENTENCE) <= 200, "sentence must be 1-200 chars"
assert "\n" not in SENTENCE and SENTENCE.count(".") == 1, "must be a single sentence"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
