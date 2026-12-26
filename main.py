"""One Sentence: The Lie You Tell Yourself Every Morning"""

from pathlib import Path

ENTRY = "Tomorrow I'll be my ideal self. Today I'm getting back with my blanket."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
