"""make.fun entry: Battery at 12 Percent — the funniest one-line excuse.

Writes the single approved line to /output/entry.txt (UTF-8, no trailing
newline), creating the output directory if the harness has not yet.
"""

from pathlib import Path

ENTRY = (
    "At 12% and still texting you. "
    "That's not ignoring you, that's a crush dying slowly."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
