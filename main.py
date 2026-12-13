#!/usr/bin/env python3
"""Entry: a game character's Yelp review of the player controlling them."""

import os

LINE = (
    "One star: he skipped my death cutscene, looted my corpse for a hat, "
    "then went AFK in lava while I screamed respawn tips at nobody."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
