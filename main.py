"""Entry for make.fun bounty: Explain Your Job to Grandma in One Line.

Writes one sentence of at most 25 words explaining a modern job (data
analyst) so a grandmother understands it and laughs, to entry.txt in the
output directory.
"""

import os
from pathlib import Path

ADDRESS = "Grandma, I teach computers to count the shop's receipts, "
PUNCHLINE = "then I tell the boss which shelf is lying."

ENTRY_TEXT = ADDRESS + PUNCHLINE


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
