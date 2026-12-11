#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one line (139 characters, gate is 1-160) to /output/entry.txt:
three cheap ingredients plus the one small trick that makes
breakfast taste like a Paris bistro.
"""

import os

LINE = (
    "Brown butter until it smells like toasted hazelnuts, "
    "fry two eggs in it, finish with flaky salt: "
    "breakfast that tastes like a Paris bistro."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Only clear the file's own content, never the /output folder itself.
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
