"""Your Alarm Clock Writes Your Excuse Note"""

from pathlib import Path

ENTRY = 'I woke him up. He eloped with the pillow.'
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
