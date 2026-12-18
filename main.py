#!/usr/bin/env python3
"""Entry for the make.fun bounty 'One-Sentence Crypto Trader Cope of the Year'.

Gate (program/v1): write one UTF-8 text to /output/entry.txt, 1-160 chars.
"""

import os

# Final line (82 chars; 83 with trailing newline). Kritik Gemini memotong
# beat pengisi lambat dari draf awal agar punchline relasionalnya langsung kena.
ENTRY = "I put the rent in at the top; now I'm paying my landlord in character development."

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 160


def check_gate(text):
    """Fail loudly if the entry would break the bounty gate."""
    payload = text + "\n"
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}")
    if len(payload) > MAX_CHARS:
        raise ValueError(f"entry + newline length {len(payload)} exceeds {MAX_CHARS}")
    payload.encode("utf-8")  # raises if not encodable
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return payload


def main():
    payload = check_gate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(payload)


if __name__ == "__main__":
    main()
