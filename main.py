#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one short, warm letter (under the 700-character gate) to
/output/entry.txt. The letter names the hollow, replay-the-click feeling
after a first crypto mistake, passes on one honest lesson — never make a
second decision while the first still hurts — and ends with steady,
unflattering encouragement. Deterministic, stdlib only, no network.

Run locally: mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ENTRY = """Dear friend,

I know that hollow feeling after it happens: refreshing the screen, hoping for an undo button, replaying the one click you wish you could take back. The shame can feel bigger than the money. I have been there.

Here is the one lesson I kept: never make a second decision while the first still hurts. Wait a night. Write what happened in plain words. Then pick one small, clear-headed next step. That pause protects you better than panic ever will.

This mistake does not make you foolish, and it does not finish your story. It makes you someone who learned something real the hard way. Keep the lesson, drop the shame, and keep going slowly. I'm in your corner.

— Your friend"""


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if not 1 <= len(ENTRY) <= 700:
        raise SystemExit(f"entry violates the gate: {len(ENTRY)} chars")
    if ENTRY.strip() == "":
        raise SystemExit("entry violates the gate: blank")
    # The letter must open as a letter and close with its sign-off, so a
    # truncated edit can never ship half a letter.
    if not ENTRY.startswith("Dear friend,") or not ENTRY.endswith("— Your friend"):
        raise SystemExit("entry violates the gate: missing salutation/sign-off")
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    if target.read_text(encoding="utf-8") != ENTRY:
        raise SystemExit("entry.txt does not match the gated entry")


if __name__ == "__main__":
    main()
