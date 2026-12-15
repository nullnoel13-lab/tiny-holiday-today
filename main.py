"""Tiny holiday entry for make.fun.

Writes the one holiday to /output/entry.txt and prints it.
Set OUTPUT_DIR to write somewhere else for a local test.
"""

import os

LINE = (
    "Junk-Drawer Coronation Day: crown the strangest thing in your junk "
    "drawer with a bottle cap and leave it enthroned until bedtime."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError(len(LINE))
    if LINE.strip() != LINE or "\n" in LINE:
        raise ValueError("not one clean line")
    name, sep, celebration = LINE.partition(": ")
    if not sep or not name.strip() or not celebration.strip():
        raise ValueError("needs a holiday name and a way to celebrate it")
    target = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
