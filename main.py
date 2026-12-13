#!/usr/bin/env python3
"""Write one entry for "One Line: The Funniest Excuse for Being Late" to /output/entry.txt.

The entry is "Testified for the Banana": plain UTF-8 text under the 200-character
competition cap, no trailing newline. Python 3, standard library only,
no network.
"""

import os

ENTRY = "Sorry I'm late — the self-checkout weighed my single banana as a bowling ball, called security, and I stayed to testify for the banana."


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
