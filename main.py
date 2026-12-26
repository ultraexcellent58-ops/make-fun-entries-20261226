"""Santa's Backup Reindeer"""

from pathlib import Path

ENTRY = 'Dashley, the heartthrob reindeer. Even Santa blushes.'
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
