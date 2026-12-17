"""Write the houseplant's one-line text after a week without water.

Deterministic, standard library only. Writes the fixed line to
/output/entry.txt (the harness path), creating the directory first so
nothing depends on the current working directory.
"""

from pathlib import Path

LINE = (
    "Seven days, no water: I've written my will, the cactus sent "
    "condolences, and tomorrow I start haunting your Wi-Fi router."
)


def check(line: str) -> str:
    """Fail loudly rather than emit a line outside the 1-160 gate."""
    if not 1 <= len(line) <= 160 or "\n" in line or not line.strip():
        raise ValueError("line must be 1-160 characters on one line")
    return line


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(check(LINE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
