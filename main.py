#!/usr/bin/env python3
"""Write the single-sentence Best Excuse Wins entry to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "I had it done by six, then spent three hours making "
    "the apology email sound less like an apology."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
