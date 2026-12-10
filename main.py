#!/usr/bin/env python3
"""Write the one-line late excuse entry to /output/entry.txt."""
import os

LINE = "Sorry, I was early until I helped an old lady cross the street, and she walked me back because I looked lost."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
