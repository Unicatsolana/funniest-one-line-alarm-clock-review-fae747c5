import os

LINE = "Five stars: its snooze button is a loan shark—nine minutes now, repaid at 6:39 in a louder shriek, with interest."


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"review must be 1-140 characters, got {len(LINE)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
