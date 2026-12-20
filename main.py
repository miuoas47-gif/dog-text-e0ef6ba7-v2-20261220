#!/usr/bin/env python3
"""Write the single funniest text a dog would send its owner.

The joke is built as an escalation the dog keeps incriminating itself
through: a fight it started, a loss, a slobbery apology, property
damage, and finally a denial that implicates a second suspect who,
like the first, contributes nothing to the household finances.
"""

from pathlib import Path

# One line, lowercase like a dog thumbing a phone with its nose.
LINE = (
    "come home pls, i fought my reflection, lost, licked the mirror "
    "to say sorry, knocked it over, and now there are two of me, "
    "both innocent, neither pays rent"
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 160


def render() -> bytes:
    """Return the exact bytes of the entry, validating the constraints."""
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not 0 < len(LINE) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    # Fixed encoding and newline keep the output byte-identical per run.
    return (LINE + "\n").encode("utf-8")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(render())


if __name__ == "__main__":
    main()
