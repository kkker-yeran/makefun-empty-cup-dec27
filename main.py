#!/usr/bin/env python3
"""Write the one-line empty coffee cup text entry."""

import argparse
from pathlib import Path

TEXT = "3:00 PM. It's your mug, empty since noon. You've refilled the water glass twice. Please. I'm begging. Refill me or I tell the kettle about the decaf."


def main() -> None:
    parser = argparse.ArgumentParser(description="Write the one-line entry.")
    parser.add_argument("--output", default="/output/entry.txt")
    args = parser.parse_args()

    assert TEXT.isascii(), "TEXT must be ASCII only"
    assert "\n" not in TEXT and "\r" not in TEXT, "TEXT must be a single line"
    assert len(TEXT) <= 160, "TEXT must be 160 characters or fewer"

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT + "\n", encoding="ascii")
    print(TEXT)


if __name__ == "__main__":
    main()
