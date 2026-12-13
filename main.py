"""One number, one reason: Bitcoin next Friday, anchored on the tape."""

import os

LINE = (
    "$46,850 next Friday: spot keeps selling every push toward $50,000, "
    "so each lower high invites the next leg down."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
