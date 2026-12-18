"""Write the two-hours-late excuse text to /output/entry.txt."""

import os

ENTRY = (
    "Sorry boss, I sat on the edge of my bed 'for one minute' "
    "and woke up two hours later, still sitting. Leaving now."
)


def main() -> None:
    # Gate: UTF-8 text of 1-180 characters; task: under 25 words.
    assert 1 <= len(ENTRY) <= 180
    assert len(ENTRY.split()) < 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
