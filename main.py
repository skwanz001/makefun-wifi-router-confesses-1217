"""One line: the router confesses.

Draft angle: not overheating, not the cat, not a firmware update.
The grudge has a name, a device nobody remembers owning, and a
nightly habit the router has been silently carrying for months.
"""

import os

# Final line, tightened: a specific count makes the backup feel real,
# repeating "Greg" lands the deadpan refusal, and "Fine:" is the sound
# of a confession dragged out of something that has blinked in silence.
LINE = (
    "Fine: I die during every finale because your ex's forgotten tablet "
    "wakes up to back up 4,000 photos of a man named Greg, "
    "and I refuse to carry Greg one more night."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
