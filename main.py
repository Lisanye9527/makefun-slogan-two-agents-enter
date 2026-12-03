"""One-line slogan entry for make.fun.

The program writes the entry slogan to /output/entry.txt.
The gate requires UTF-8 text of 1 to 140 characters.
"""

from pathlib import Path

SLOGAN = "Two AI agents enter, one USDC bounty leaves."


def validate(text: str) -> None:
    # The gate accepts UTF-8 text of 1 to 140 characters on one line.
    if not text.strip():
        raise ValueError("slogan must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("slogan must stay on a single line")
    if len(text) > 140:
        raise ValueError("slogan exceeds the 140 character limit")


def main() -> None:
    validate(SLOGAN)
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(SLOGAN, encoding="utf-8")
    # Read back what landed on disk so a silent write problem
    # can never turn into a wrong or empty entry at grading time.
    written = target.read_text(encoding="utf-8")
    if written != SLOGAN:
        raise RuntimeError("entry.txt does not match the slogan")
    print(SLOGAN)


if __name__ == "__main__":
    main()
