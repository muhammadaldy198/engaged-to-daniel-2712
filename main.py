"""Write one funny line about typing dots that stop."""

import os

LINE = (
    "Mum's dots stopped at 19:03; she'd already told the neighbours "
    "I was engaged to Daniel."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
