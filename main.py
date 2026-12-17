"""Write one funny excuse line for eating the last Christmas cookie."""

import os

LINE = (
    "Dad saved the last Christmas cookie for a special guest; "
    "at midnight I knocked, wearing his tie, as Mr. Guest."
)


def main() -> None:
    if not 1 <= len(LINE) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(LINE)}")
    if not LINE.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
