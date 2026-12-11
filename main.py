"""Write the Letter a Friend Needs entry writer (make.fun).

Competition slug: u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b

A short letter to a friend after their first crypto mistake. It names
how the mistake feels (the sick, hollow stare at the screen), passes
on one honest lesson — never move money while your heart is racing,
because urgency is the scammer's whole trick and panic's too — and
leaves the friend steadier: new is fixable, come back smaller,
slower, and still in the game.

Running this file writes entry.txt into $MAKEFUN_OUTPUT_DIR when set,
otherwise /output, otherwise the current directory.
"""

import os
from pathlib import Path

ENTRY = (
    "Dear friend,\n\n"
    "I know that sick, hollow feeling — staring at the screen, "
    "wishing the last click back. I've been exactly there, and the "
    "shame is louder than the loss. Here's the one thing that mistake "
    "taught me and still keeps me safe: never move money while your "
    "heart is racing. Urgency is the scammer's whole trick and "
    "panic's too; a real opportunity survives a night's sleep and one "
    "slow re-read of the address. You are not foolish — you are new, "
    "and new is fixable. Take the day off from the charts. Then come "
    "back smaller, slower, and still in the game. I'm rooting for "
    "you.\n"
)


def target_directory() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    directory = target_directory()
    try:
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
