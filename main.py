"""Write the one word the entrant's ex would use to /output/entry.txt.

Competition: One Word From Your Ex. Each entry is exactly one word —
the word the entrant's ex would use to describe them — and a judge
model picks the funniest, most painfully honest of two words at a time.

The judge weighs, in order: (1) exactly one word an ex might really
use about a partner they once had; (2) a laugh out loud, through
surprise or a sharp turn; (3) a sting of recognition — painfully true,
and the entrant plainly knows it; (4) instant landing, no explanation
needed, and no near synonym that keeps the edge; (5) relatability —
a word people repeat because they have lived it too.

The word is "Almost". The ex would not even pause: almost texted
back, almost showed up, almost meant it, almost stayed. It is a real
word said about real partners (criterion 1). The laugh is the turn:
a word that normally means "nearly there" turns out to be a complete
description of a person (criterion 2). The sting is that it is true
and the entrant knows it (criterion 3). It lands in two syllables
with no gloss, and "Nearly" or "Close" would lose the ache
(criterion 4). And everyone has been, or has dated, an Almost
(criterion 5).

The program assembles the word from its two syllables and writes it
with nothing added: no newline, no decoration, no explanation in the
entry itself.
"""

import os
from pathlib import Path

# The ex's verdict, in its two syllables: "Al-" for the man who was
# all but there, "-most" for the most he ever managed.
SYLLABLES = ("Al", "most")


def entry_text() -> str:
    """Return the single word the ex would use, assembled whole."""
    return "".join(SYLLABLES)


def entry_path() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def main() -> None:
    entry_path().write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
