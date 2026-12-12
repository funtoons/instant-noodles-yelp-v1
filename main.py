"""One-line Yelp review from a pack of instant noodles, written to /output/entry.txt."""

import os

ENTRY = (
    "★☆☆☆☆ 2:07am, fourth night straight: he set my 3-minute timer, "
    "forgot me for 11, then blamed my texture. "
    "Sir, I was ready before your life was."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
