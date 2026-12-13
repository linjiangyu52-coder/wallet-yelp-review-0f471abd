"""Write the wallet's one-line Yelp review to /output/entry.txt.

The review is told from the wallet's side of the pocket: it kept the
emergency bill folded away for years, and it remembers exactly what
finally counted as an emergency.
"""

import os

LINE = (
    "\u2605\u2605\u2606\u2606\u2606 He kept an emergency $20 folded behind my license "
    "for 'real trouble.' Last night, real trouble was a limited-edition "
    "keychain. He hesitated. Then he unfolded me."
)


def validate(line: str) -> None:
    """Enforce the contest gate: one English line, 1-199 characters."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 199:
        raise ValueError(f"entry is {len(line)} characters, over the 199 limit")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
