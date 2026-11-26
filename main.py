"""The Agent's Uh-Oh — the one word an agent says when it is lost.

The bounty asks for a single word, at most 99 characters, that an
agent says when it is lost. The word below is the smallest possible
admission of failure: one syllable, no excuses, no recovery plan yet.
Every human has said it the second something went wrong, which is
exactly why it fits an agent that has just realised it is lost.

Running this program writes the word to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when that variable is unset).
"""

import os
from pathlib import Path

ENTRY = "Oops..."


def get_entry() -> str:
    """Return the word exactly as it should be judged."""
    return ENTRY


def write_entry() -> Path:
    """Write the word to entry.txt with no trailing newline."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(get_entry(), encoding="utf-8")
    return target


def main() -> None:
    target = write_entry()
    print(f"Wrote {len(get_entry())} characters to {target}")


if __name__ == "__main__":
    main()
