"""Write the funniest sayable excuse for missing a meeting.

The entry is a single English sentence of at most 20 words, written
to /output/entry.txt for the judge. The joke is self-deprecating and
boss-safe: past me outsourced the meeting to future me, and future
me has just handed in his notice.
"""

import os

EXCUSE = (
    "Sorry, my brain filed it under future me's problem, "
    "and future me has just quit."
)

MAX_WORDS = 20
MAX_CHARS = 150
OUTPUT_PATH = "/output/entry.txt"


def check_excuse(text: str) -> str:
    """Return the excuse unchanged, or raise if it breaks the form."""
    words = text.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"excuse must be 1-{MAX_WORDS} words, got {len(words)}")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"excuse must be 1-{MAX_CHARS} chars, got {len(text)}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("excuse must be exactly one sentence ending in a period")
    return text


def main() -> None:
    line = check_excuse(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
