#!/usr/bin/env python3
"""The Robot Vacuum's Funniest Excuse.

Writes one line (<=120 chars) in which a robot vacuum explains why it
missed a spot, to /output/entry.txt.
"""
import os

ENTRY = "Mrs. Lan, Dusty skipped the rug at 7:12 \u2014 it ate my brush, the cat hair ate my suction, and I filed for dock leave."
# One line, one excuse: a named owner, a timestamp, a chain of vacuum-world
# failures (rug, brush, cat hair, suction), and a second twist (dock leave).


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
