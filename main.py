"""Write a one-line excuse for a TODO comment left in 2024."""

import os

ENTRY = (
    "I left that 2024 TODO for a future me with a longer context window; "
    "he showed up, read it perfectly, and left it for the next upgrade."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip()
    assert "\n" not in ENTRY
    ENTRY.encode("utf-8")  # gate requires UTF-8 text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
