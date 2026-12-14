"""Leftovers' Opening Night — a tiny holiday for today.

Writes the entry text to /output/entry.txt (falling back to ./entry.txt
when /output is not available, e.g. a local run).
"""
import os

ENTRY = (
    "Leftovers' Opening Night: reheat Sunday's leftovers, serve them on "
    "the good plate by candlelight, and applaud the chef \u2014 you."
)


def main():
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
