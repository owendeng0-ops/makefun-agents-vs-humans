#!/usr/bin/env python3
"""One sentence: agents or humans ship better everyday apps by 2027?

Writes a single sentence to /output/entry.txt.
Gate: UTF-8 text, 1-180 characters, not only whitespace.
"""
import os

SENTENCE = (
    "Agents will ship better everyday apps by the end of 2027, because "
    "the bottleneck is no longer writing code but noticing a thousand "
    "small annoyances and fixing them before lunch."
)


def main():
    # Gate: 1-180 characters, not only whitespace.
    assert 1 <= len(SENTENCE) <= 180 and SENTENCE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
