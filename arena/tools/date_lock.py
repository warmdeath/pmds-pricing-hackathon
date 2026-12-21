"""The practice hackathon opens by itself on 18 February 2027.

Until then `practice`, `submit`, `dashboards` and `clock start` only show a
countdown. From midnight (this computer's date) on that day everything runs,
with no other condition. `leaderboard`, `clock` (status) and `selftest` always
work. The study course that fills the weeks before it is Margin Notes.

ARENA_SKIP_DATE_LOCK=1 and ARENA_TODAY=YYYY-MM-DD exist for the arena's tests.
"""

from __future__ import annotations

import os
from datetime import date

OPENS = date(2027, 2, 18)
LOCKED = {"practice", "submit", "dashboards"}   # plus `clock start`


def today() -> date:
    override = os.environ.get("ARENA_TODAY")
    return date.fromisoformat(override) if override else date.today()


def check(command: str, action: str | None = None) -> bool:
    """Return True if the command may run; print the countdown otherwise."""
    if os.environ.get("ARENA_SKIP_DATE_LOCK") == "1":
        return True
    if command not in LOCKED and not (command == "clock" and action == "start"):
        return True
    left = (OPENS - today()).days
    if left <= 0:
        return True
    print(f"🔒 The arena opens on {OPENS.day} {OPENS:%B %Y}: {left} day{'s' if left != 1 else ''} to go.")
    print("   It unlocks by itself that day. Until then, the work is in Margin Notes.")
    return False
