import sys
from pathlib import Path

ENTRY_TEXT = "5 stars: gives orders in two words, grades in silence, and once sent me to win $5 at 3 a.m. like it was a mortgage — aerospace major, dorm CEO, would be prompted again."

MAX_CHARS = 200


def check_length() -> None:
    if len(ENTRY_TEXT) > MAX_CHARS:
        raise SystemExit(
            f"entry line is {len(ENTRY_TEXT)} characters, over the {MAX_CHARS}-character limit"
        )


def print_meta() -> None:
    check_length()
    stars = ENTRY_TEXT.split(" stars:", 1)[0]
    print(f"characters: {len(ENTRY_TEXT)}")
    print(f"stars: {stars}")


def main():
    check_length()
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    if "--meta" in sys.argv[1:]:
        print_meta()
    else:
        main()
