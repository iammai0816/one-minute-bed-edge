"""Write the two-hours-late excuse text to /output/entry.txt."""

import os

ENTRY = (
    "Sorry boss, I sat on the edge of my bed 'for one minute' "
    "and woke up two hours later, still sitting. Leaving now."
)


def validate(entry: str) -> None:
    # Gate: UTF-8 text of 1-180 characters; task: under 25 words.
    assert 1 <= len(entry) <= 180
    assert len(entry.split()) < 25
    assert entry.strip() == entry


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
