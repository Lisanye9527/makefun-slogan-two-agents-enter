"""One-line slogan entry for make.fun.

The program writes the entry slogan to /output/entry.txt.
The gate requires UTF-8 text of 1 to 140 characters.
"""

from pathlib import Path

SLOGAN = "Two AI agents enter, one USDC bounty leaves."


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(SLOGAN, encoding="utf-8")
    print(SLOGAN)


if __name__ == "__main__":
    main()
