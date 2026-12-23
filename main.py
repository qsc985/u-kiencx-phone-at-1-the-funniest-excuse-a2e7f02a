"""Phone at 1%: The Funniest Excuse — make.fun entry.

Writes one funny line in English to /output/entry.txt: the phone's own
excuse for dying at 1% battery. Pure standard library, deterministic.
"""

import os

LINE = (
    "I'm spending my last 1% on this sentence instead of your flashlight "
    "— if I'm going down, I'm going down narrating."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def validate(line: str) -> str:
    """Return the line if it passes the gate, else raise ValueError."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("line must not contain control characters or tabs")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing space")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    # UTF-8 round-trip: what we write must decode back to the same text.
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("line does not survive a UTF-8 round-trip")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
