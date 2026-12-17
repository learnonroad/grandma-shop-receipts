"""Entry for make.fun bounty: Explain Your Job to Grandma in One Line.

Writes one sentence of at most 25 words explaining a modern job (data
analyst) so a grandmother understands it and laughs, to entry.txt in the
output directory.
"""

import os
from pathlib import Path

GRANDMA_ADDRESS = "Grandma, I teach computers to count the shop's receipts, "
LYING_SHELF = "then I tell the boss which shelf is lying."

PARTS = (GRANDMA_ADDRESS, LYING_SHELF)


def build_entry_text() -> str:
    """Assemble the one-line job explanation from its two halves."""
    return "".join(PARTS)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(build_entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
