#!/usr/bin/env python3
"""Write the one-sentence office joke to /output/entry.txt for make.fun.

Bounty: The One-Sentence Office Joke-Off
Slug: u-pucuys-the-one-sentence-office-joke-off-58c79c87
"""
import os

ENTRY = "My manager says we're a family, so I asked HR whether I inherit the corner office when he retires."

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)} chars to {path}")

if __name__ == "__main__":
    main()
