import os

# The longest day is the overtime shift that finally breaks the Sun.

LINE = (
    "June 21, 2031: Earth ends on the longest day because the Sun clocks "
    "overtime, unionizes, and shuts down for unpaid hours."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
