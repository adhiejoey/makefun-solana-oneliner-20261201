"""Solana one-liner entry: copy the judged line to the output directory.

Stdlib only (os, sys, pathlib). Reads entry.txt from the repo root,
checks the 200-character gate, and writes it byte-identical to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent
ENTRY_FILE = REPO_ROOT / "entry.txt"
MAX_ENTRY_LENGTH = 200


def validate_entry(text: str) -> str | None:
    """Return a specific error message if the text fails the gate, else None."""
    if not text:
        return "entry.txt is empty"
    if not text.strip():
        return "entry.txt contains only whitespace"
    if len(text) > MAX_ENTRY_LENGTH:
        return (
            f"entry.txt is {len(text)} characters, over the "
            f"{MAX_ENTRY_LENGTH}-character cap"
        )
    return None


def main() -> int:
    text = ENTRY_FILE.read_text(encoding="utf-8")
    error = validate_entry(text)
    if error is not None:
        print(f"invalid entry: {error}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(text.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
