from pathlib import Path

# One pitch, delivered exactly as written.

LINE = "Hummingbird, for $4 this energy drink is for when 1,200 heartbeats a minute and 80 wingbeats a second feel like a nap."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
