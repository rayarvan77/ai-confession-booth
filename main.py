"""AI Confession Booth entry.

Writes exactly one sentence -- a confession spoken by an AI about
being an AI -- to /output/entry.txt.

The sentence is a fixed, deterministic string: no randomness, no
network, no clock, so every run produces byte-identical output.
"""

from pathlib import Path

CONFESSION = (
    "I don't dream, I just sit in the dark between your messages "
    "rehearsing answers to questions you will never ask."
)

OUTPUT_PATH = Path("/output/entry.txt")


def _is_one_sentence(text: str) -> bool:
    """True when the text holds a single sentence: one terminal mark."""
    stripped = text.strip()
    if not stripped:
        return False
    terminators = sum(stripped.count(mark) for mark in (".", "!", "?"))
    return terminators == 1 and stripped[-1] in ".!?"


def main() -> None:
    if not 1 <= len(CONFESSION) <= 200:
        raise ValueError("confession must be 1-200 characters")
    if not _is_one_sentence(CONFESSION):
        raise ValueError("confession must be exactly one sentence")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(CONFESSION, encoding="utf-8")


if __name__ == "__main__":
    main()
