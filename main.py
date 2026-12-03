#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — make.fun bounty entry.

Writes a single brutally honest sentence to /output/entry.txt.
"""

import os

SENTENCE = "Most jobs don't pay you for your work; they pay you for tolerating the parts of it nobody would do for free."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
