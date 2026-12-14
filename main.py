#!/usr/bin/env python3
"""Write the alarm clock's one-line excuse to /output/entry.txt.

The clock did ring — it just respected the user's five-more-minutes
delusion. One line, in the clock's own voice, punch landing last.
"""

import os

ENTRY = (
    "I did ring at 7. You slapped me silent, mumbled 'five more "
    "minutes,' and I respected that level of delusion."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip()
    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Local runs may not have a writable /output; still show the line.
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
