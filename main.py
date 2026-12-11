from pathlib import Path

SETUP = "At 1% my phone turns optimistic: 'Sure, open the camera, start navigation, reply to everyone.'"
PUNCHLINE = "Then it dies mid-sentence."


def build_entry() -> str:
    return " ".join((SETUP, PUNCHLINE))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
