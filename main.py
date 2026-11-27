from pathlib import Path

LINE = "My plants are thriving because I finally started talking to them like coworkers: rarely, and only about the weather."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
