#!/usr/bin/env python3
"""Respawn, review, repeat.

The character's grievances, in order of betrayal:
  1. my death cutscene, skipped;
  2. my corpse, looted for a hat;
  3. the lava, where I was left AFK while shouting advice.
One star. Would not be controlled again.
"""

from pathlib import Path

VERDICT = (
    "One star: he skipped my death cutscene, looted my corpse for a hat, "
    "then went AFK in lava while I screamed respawn tips at nobody."
)


def save_entry(text: str) -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_file = out_dir / "entry.txt"
    entry_file.write_text(text + "\n", encoding="utf-8")
    entry_file.chmod(0o644)


def run() -> None:
    # The gate: a single line of at most 199 characters.
    assert 1 <= len(VERDICT) <= 199, "gate allows at most 199 characters"
    try:
        save_entry(VERDICT)
    except OSError:
        pass
    print(VERDICT)


if __name__ == "__main__":
    run()
