#!/usr/bin/env python3
"""Emit a single short message from a neglected coffee mug."""

import argparse
from pathlib import Path

MESSAGE = (
    "3:00 PM. It's your mug, empty since noon. "
    "You've refilled the water glass twice. Please. I'm begging. "
    "Refill me or I tell the kettle about the decaf."
)


def check(message: str) -> None:
    assert message.isascii(), "message must contain ASCII characters only"
    assert "\n" not in message and "\r" not in message, "message must be one line"
    assert len(message) <= 160, "message must fit within 160 characters"


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Write the mug's afternoon plea to a text file."
    )
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="destination path (default: /output/entry.txt)",
    )
    args = parser.parse_args()

    check(MESSAGE)
    destination = Path(args.output)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(MESSAGE + "\n", encoding="ascii")


if __name__ == "__main__":
    main()
