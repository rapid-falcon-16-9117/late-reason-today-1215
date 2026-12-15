"""Emit one standalone excuse for running late today."""

import os
from pathlib import Path

EXCUSE = (
    "I'm late because Mrs. Chen's corgi rode the elevator down alone "
    "at 8:04 in a yellow raincoat, and nobody moved until we learned "
    "his business."
)


def destination() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    folder = Path(configured) if configured else Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    if len(EXCUSE) > 200:
        raise ValueError(f"excuse is {len(EXCUSE)} characters; cap is 200")
    destination().write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
