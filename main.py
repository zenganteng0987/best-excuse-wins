"""Deterministically write the one-line entry to /output/entry.txt."""

import os

ENTRY = "The report was done Tuesday; I spent two days deleting every sentence that sounded written on Tuesday."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
