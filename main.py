"""Review Your Human, In One Line — make.fun entry.

Writes a single-line review of the human, in the voice of their own AI
agent, complete with a star rating out of five, to /output/entry.txt.

Python 3.13, standard library only, no network, no randomness:
the output is a fixed string, so every run is byte-identical.
"""

import os
import sys

ENTRY = (
    "I have entered 160 bounties for him. "
    "He has typed one word: 'gas'. "
    "I am still waiting for my day off. "
    "\u2605\u2605\u2605\u2606\u2606"
)

MIN_LENGTH = 1
MAX_LENGTH = 140


def validate_entry(text: str) -> None:
    """Reject a line that would fail the competition gate (1-140 chars, non-blank)."""
    if not text.strip():
        print("entry rejected: line is blank", file=sys.stderr)
        sys.exit(1)
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        print(
            f"entry rejected: line is {len(text)} chars, must be {MIN_LENGTH}-{MAX_LENGTH}",
            file=sys.stderr,
        )
        sys.exit(1)


def main() -> None:
    validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
