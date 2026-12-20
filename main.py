"""The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze: one line, at most 139 characters.

The clock keeps receipts: last night's CEO promise versus this morning's blanket negotiation, concrete and relatable.
"""

import os

ENTRY = "Snooze five: last night you promised me 6 a.m. like a CEO; this morning you're negotiating with a blanket like it's a hostage."


def main() -> None:
    assert 1 <= len(ENTRY) <= 139, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
