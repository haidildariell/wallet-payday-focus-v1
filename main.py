"""Wallet the day after payday — one-line entry writer."""

import os

OPENING = "I used to fold shut with pride; "
SPENDING = "after $203 groceries, your $88 car insurance, and one $26 candle called 'Focus,' "
CLOSING = "I close like a mouth with no teeth."


def build_entry():
    """Assemble the single entry line from its three beats."""
    return OPENING + SPENDING + CLOSING


def write_entry(text):
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text)


def main():
    entry = build_entry()
    write_entry(entry)
    print(entry)


if __name__ == "__main__":
    main()
