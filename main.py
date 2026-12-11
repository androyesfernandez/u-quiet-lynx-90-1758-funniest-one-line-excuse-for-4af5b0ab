#!/usr/bin/env python3
"""Write the one-line excuse entry to /output/entry.txt."""

from pathlib import Path

ENTRY = "I practiced 'on my way' in the mirror for 18 minutes until it sounded true; the actual way took nine."
OUTPUT_PATH = Path("/output/entry.txt")


def render() -> bytes:
    """Return the entry as UTF-8 bytes with exactly one trailing newline."""
    return (ENTRY + "\n").encode("utf-8")


def write_entry(path: Path = OUTPUT_PATH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(render())


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
