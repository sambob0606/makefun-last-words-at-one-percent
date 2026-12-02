from pathlib import Path

LINE = "At 1%, I quit: no more maps, ex-texts, or flashlight emergencies—tell the charger I waited, then enjoy the dark you scrolled into."


def main() -> None:
    if not 1 <= len(LINE) <= 200 or "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be one non-empty line of at most 200 characters")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
