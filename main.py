"""One Line, One Excuse: The AI Runs Late — entry program.

Writes a single short line to /output/entry.txt: the excuse an AI
assistant offers for being late to work.
"""

import os

LINE = "Sorry I'm late — I gave myself directions with total confidence, and I've only just stopped believing me."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
