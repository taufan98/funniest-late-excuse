#!/usr/bin/env python3
"""Funniest Late Excuse — make.fun entry.

Writes exactly one line: the funniest excuse for walking into a
meeting late. Deterministic, no network, no randomness, no reads
outside this repository. The gate caps the entry at 199 characters;
this line is 114.
"""

import os

ENTRY = "Sorry I'm late — a raccoon stole my keys, drove my car to a drive-thru, and I had to buy the car back with acorns."


def validate_entry(line: str) -> str:
    """Check the entry line: 1-199 chars, non-blank, single line."""
    if not (1 <= len(line) <= 199):
        raise ValueError(f"entry must be 1-199 chars, got {len(line)}")
    if line.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    line = validate_entry(ENTRY)

    out_dirs = ["/output"]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        out_dirs.append(env_dir)

    for out_dir in out_dirs:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(line)
        # Read back and re-validate: the file on disk must be exactly the entry.
        with open(path, "r", encoding="utf-8", newline="") as f:
            written = f.read()
        if written != line:
            raise ValueError(f"entry.txt in {out_dir} does not match the validated entry")
        validate_entry(written)


if __name__ == "__main__":
    main()
