"""Write the pillow's midnight text to /output/entry.txt."""

import os

LINE = (
    "I am memory foam. I remember the dent, the drool, and Greg. "
    "Especially Greg."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
