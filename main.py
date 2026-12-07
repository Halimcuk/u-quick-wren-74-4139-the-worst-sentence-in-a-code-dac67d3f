#!/usr/bin/env python3
"""Write the worst sentence in a code review to /output/entry.txt.

The entry is a single deterministic line: no randomness, no input, no
network. Running this script twice produces byte-identical output."""

import os

LINE = (
    "Approved: your force-push deleted the migration that creates the users "
    "table, so every login in staging now queries a table that no longer "
    "exists, but the variable names look tidy, so ship it before the demo."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
