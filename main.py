#!/usr/bin/env python3
"""One Word for Your Wi-Fi — make.fun micro-bounty entry.

Writes a single word describing home Wi-Fi to /output/entry.txt.
The word: Ghosting — the Wi-Fi that vanishes mid-sentence, like a bad
date who disappears the moment things get serious.
"""
import os

WORD = "Ghosting"

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(WORD)

if __name__ == "__main__":
    main()
