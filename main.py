#!/usr/bin/env python3
"""Competition entry: write the 'adulthood' one-liner to /output/entry.txt."""

import os

ENTRY_LINE = (
    "You know you're an adult when the fridge is full and there's still "
    "'nothing to eat' — and you're the one who bought it all."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if len(ENTRY_LINE) > 199:
        raise SystemExit(
            f"Entry line is {len(ENTRY_LINE)} characters; limit is 199."
        )
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
