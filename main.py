"""The Printer's Defence — one line, spoken by the printer itself."""

OPENING = "I didn't jam; I staged a sit-in"
REASON = "because your 'final_FINAL_v9' deserved a moment"
PUNCHLINE = "to reconsider its life choices five minutes before the deadline."

LINE = f"{OPENING} {REASON} {PUNCHLINE}"


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
