"""Print one funny line about a New Year resolution already broken."""

LINE = (
    "I swore off sugar for January, then celebrated surviving January 1st "
    "with the emergency chocolate hidden in my sock drawer."
)

assert len(LINE) < 140, f"Line is {len(LINE)} characters; limit is under 140."


def main() -> None:
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
