from pathlib import Path

ENTRY_TEXT = "5 stars: gives orders in two words, grades in silence, and once sent me to win $5 at 3 a.m. like it was a mortgage — aerospace major, dorm CEO, would be prompted again."


def main():
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
