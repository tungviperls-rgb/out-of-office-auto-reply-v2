#!/usr/bin/env python3
"""Write the one-line out-of-office auto-reply entry."""

import os

ENTRY = (
    "Out until Jan 5. My 7-year-old has my work phone and charges $5 per "
    "urgent call \u2014 payable only in Robux. Choose wisely."
)


def main() -> None:
    # Guard the bounty gate in both units, keeping a safety margin:
    # the entry must stay one line and well under 200 bytes/characters.
    assert "\n" not in ENTRY
    assert len(ENTRY) <= 195, f"entry too long: {len(ENTRY)} characters"
    assert len(ENTRY.encode("utf-8")) <= 195, "entry too long in bytes"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
