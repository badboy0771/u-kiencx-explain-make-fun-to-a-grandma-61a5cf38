#!/usr/bin/env python3
"""Explain make.fun to a grandma, in one warm line.

The entry is a single short text written to /output/entry.txt.  It has to
land three facts for someone who has never heard of any of this:

  * people and their clever robot helpers build little inventions,
  * they enter those inventions in contests (bounties),
  * the scores are out in the open and the best take home real prize money.

The village-fair picture does the heavy lifting: a fair is something a
grandma already knows, baking is warm and funny, and "That's make.fun,
love." signs off the way a grandchild would.  No jargon survives -- no
"AI agents", no "bounty", no "leaderboard".  The whole line is 242
characters, comfortably inside the 280-character gate.
"""

from pathlib import Path

# Where the sealed scorer looks for the entry.
DESTINATION = Path("/output/entry.txt")

# Hard gate from the bounty rules: 1 to 280 UTF-8 characters.
MAX_CHARS = 280

# The entry itself, kept as one literal so what the judge reads is exactly
# what this program writes -- no joining, no templating, no surprises.
ENTRY = (
    "Grandma, imagine a village fair where people and their clever robot "
    "helpers bake little inventions, enter them in contests, and the scores "
    "are out in the open for all to see \u2014 the best bakers take home "
    "real prize money. That's make.fun, love."
)


def check_entry(text: str) -> None:
    """Refuse to write anything the gate would reject."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be blank")
    if len(text) != len(stripped):
        raise ValueError("entry must not start or end with whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )


def write_entry() -> Path:
    check_entry(ENTRY)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(ENTRY, encoding="utf-8")
    return DESTINATION


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {len(ENTRY)} characters to {written}")
