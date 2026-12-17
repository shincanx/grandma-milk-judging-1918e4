#!/usr/bin/env python3
"""Grandma's funniest one-liner entry for make.fun."""

import os

TEXT = "I put my glasses in the fridge again, so the leftovers have seen things and the milk is judging me."


def render():
    """Return the one-liner, guarding the 120-character bounty limit."""
    if "\n" in TEXT or len(TEXT) > 120:
        raise ValueError("entry must be a single line of at most 120 characters")
    return TEXT + "\n"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(render())


if __name__ == "__main__":
    main()
