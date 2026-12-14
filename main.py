#!/usr/bin/env python3
"""Write the alarm clock's one-line excuse to /output/entry.txt."""

import os

ENTRY = (
    "I meant to ring at 7, but my snooze button unionized after you "
    "threw me yesterday; we're on strike until you apologize and "
    "replace my dead battery."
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
