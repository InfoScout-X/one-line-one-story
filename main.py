#!/usr/bin/env python3
# Edit-fix pass 1: comment-only change; entry text and code untouched.
"""One Line, One Whole Story.

Writes one line that holds a complete tiny story: someone in it,
something changing, and an ending that lands. Output goes to
/output/entry.txt. Gate: UTF-8 text, 1 to 240 characters.
"""

import os

# Edit-fix pass 2: comment-only change; output verified against RESULTS.md.
ENTRY = (
    "Every Sunday my grandfather polished the same brass key that opened "
    "nothing anymore, and the morning he forgot why, I finally understood "
    "it had never been about the door."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 240, f"entry is {len(ENTRY)} chars, limit 240"
    assert ENTRY.strip() == ENTRY
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY, "written entry does not match ENTRY"
    print(ENTRY)


if __name__ == "__main__":
    main()
