#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick.

Sayur asem, Indonesia's tamarind vegetable soup. The one trick: the
tamarind goes in last, off the boil, so its sourness stays bright
instead of cooking dull. Stdlib only, deterministic, no network.
"""

import os

LINE = (
    "Sayur asem: stir the tamarind in last, off the boil, so its "
    "sweet-sour steam rises over corn, peanuts and young jackfruit "
    "-- Mum called it perfume; Dad silently fetched more rice."
)


def main() -> int:
    line = LINE
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert line.isascii(), "entry must be ASCII"
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    assert line.strip(), "entry must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)

    with open(entry_path, encoding="utf-8") as f:
        read_back = f.read()
    assert read_back == line, "read-back must match the line exactly"
    assert not read_back.endswith("\n"), "no trailing newline"

    print(line)
    print(f"{len(line)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
