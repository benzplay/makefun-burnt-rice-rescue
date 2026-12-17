#!/usr/bin/env python3
"""Save the Burnt Rice: A Three-Step Kitchen Rescue.

Gate: /output/entry.txt is UTF-8 text of 1 to 280 characters,
exactly three short steps in English. The rescue works in order:
stop the scorching first with a cold wet towel under the pot and
no stirring, because stirring drags char and smoke up through the
good rice. Then lift only the pale top layer into a clean bowl,
leaving every browned grain and the crust behind. Finally revive
texture with just a teaspoon of warm water and a pinch of salt,
cover and fluff, and let a slice of white bread absorb any smoke
that still lingers before discarding it. Stdlib only, deterministic.
"""

import os

ENTRY = (
    "1) Off heat now: set pot on cold wet towel 2 min; never stir/scrape bottom.\n"
    "2) Spoon only the pale top layer into clean bowl, leaving browned grains/crust behind.\n"
    "3) Fold in 1 tsp warm water + pinch salt, cover 5 min, fluff; if smoky, lay white bread slice on top 5 min, discard."
)
assert 1 <= len(ENTRY) <= 279, len(ENTRY)
assert ENTRY.strip()
assert ENTRY.count("\n") == 2
assert ENTRY.startswith("1)") and "\n2)" in ENTRY and "\n3)" in ENTRY
assert "http" not in ENTRY.lower()
for _key in ("wet towel", "pale top layer", "white bread"):
    assert _key in ENTRY, _key


def main() -> None:
    print(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
