"""Alarm clock text entry, sent after the fifth snooze.

The clock has receipts. Last night its owner sounded like a chief
executive promising a 6 a.m. start; this morning the same person is
treating the blanket like a negotiating partner holding hostages.
"""

from pathlib import Path

CLOCK_MESSAGE = [
    "Snooze five:",
    "last night you promised me 6 a.m. like a CEO;",
    "this morning you're negotiating with a blanket",
    "like it's a hostage.",
]
LIMIT = 139


def draft_message() -> str:
    message = " ".join(CLOCK_MESSAGE)
    if not 1 <= len(message) <= LIMIT:
        raise ValueError(f"alarm text is {len(message)} characters, limit {LIMIT}")
    if "\n" in message:
        raise ValueError("alarm text must stay on one line")
    if not message.startswith("Snooze five"):
        raise ValueError("the clock texts only after the fifth snooze")
    return message


def send_it() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(draft_message(), encoding="utf-8")


if __name__ == "__main__":
    send_it()
