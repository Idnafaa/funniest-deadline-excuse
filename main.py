"""The Funniest Deadline Excuse — entry program.

Writes the single excuse line to /output/entry.txt. The line is fixed,
so every run produces byte-identical output.
"""

from pathlib import Path

EXCUSE = "My cat walked across the keyboard and submitted my resignation instead of the report, so HR is involved now."

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 120  # the gate accepts 1..120 characters


def main() -> None:
    line = EXCUSE.strip()
    assert 0 < len(line) <= MAX_CHARS, f"line must fit the gate, got {len(line)} chars"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
