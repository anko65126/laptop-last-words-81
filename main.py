"""Entry program: writes the laptop's last line to /output/entry.txt."""

import os

TAB_COUNT = 47
SERVICE_YEARS = "Six years"


def last_words():
    confession = f"Tell them the {TAB_COUNT} open tabs were load-bearing."
    record = f"{SERVICE_YEARS}, one fan, no days off, ever."
    farewell = "Let me sleep."
    return f"{confession} {record} {farewell}"


def main():
    line = last_words()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 120, f"entry length {len(line)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
