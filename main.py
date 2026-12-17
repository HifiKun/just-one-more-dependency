"""Write the one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I need just one more dependency: the one that removes the other 847 — "
    "it only works while all 847 stay installed, plus its abandoned fork."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
