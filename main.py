"""Missing-meeting excuse: writes one line to /output/entry.txt."""

import os

LINE = ("I was so prepared I rehearsed in the shower, then my brain "
        "marked the meeting as already attended.")


def main():
    line = LINE.strip()
    assert "\n" not in line, "the entry must be exactly one line"
    assert len(line.split()) <= 20, "the excuse must stay within 20 words"
    assert 1 <= len(line) <= 150, "the entry must fit the 150-character cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
