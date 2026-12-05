from pathlib import Path

TEXT = "June 21, 2031: Earth ends on the longest day because the Sun clocks overtime, unionizes, and shuts down for unpaid hours."
# A solstice shift that finally ran past what daylight was willing to cover.


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
