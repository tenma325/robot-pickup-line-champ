#!/usr/bin/env python3
"""Entry for make.fun: The Robot Pickup Line Championship.

The entry is the funniest one-line pickup line a robot could
use, 200 characters or fewer. The line is built on the most
romantic gesture in all of computing: the restart. A software
update is the thing every device avoids all day, postponing,
snoozing, rescheduling. So when the robot says it has avoided
commitment all day but would restart everything for the one
it is addressing, it is offering the largest sacrifice its
operating system permits, and it knows it, and it says so,
in the progress bar, slowly, at ninety-nine percent.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Are you a software update? Because I've been avoiding "
    "commitment all day, but for you I'd restart everything."
)

# The update includes security patches and one (1) feeling.
# Installation time: the rest of the robot's operational life.
UPTIME_OFFERED = "all of it"


def render_entry() -> str:
    """Return the pickup line exactly as it will be delivered."""
    return ENTRY_TEXT


def one_pickup_line(text: str) -> bool:
    """Confirm the line is one line of at most 200 characters."""
    return "\n" not in text and len(text) <= 200


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert one_pickup_line(text), "one line, at most 200 characters"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
