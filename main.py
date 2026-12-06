from pathlib import Path

ENTRY = (
    "They said 'don't throw that away,' then shut the lid on me: "
    "a funeral with full honours, in a cardboard coffin."
)


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1 to 140 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")


def main() -> None:
    validate(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    if output.read_text(encoding="utf-8") != ENTRY:
        raise RuntimeError("written entry does not match ENTRY")


if __name__ == "__main__":
    main()
