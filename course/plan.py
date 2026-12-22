"""The eight-week plan: about 5 hours a week, finished before the arena opens."""

from __future__ import annotations

from datetime import date

GOAL = date(2027, 2, 18)

# (last day, title, what, units or lessons that must be done)
WEEKS = [
    (date(2026, 12, 28), "Reasoning and numbers", ["F1", "F2", "F3", "F4", "F5", "F6"]),
    (date(2027, 1, 4), "Accounting, interest, probability", ["F7", "F8", "F9", "F10", "F11"]),
    (date(2027, 1, 11), "Statistics, then the final", ["F12", "F13", "F14", "F15", "F16", "F17", "F18", "final"]),
    (date(2027, 1, 18), "Core of the general course", ["core"]),
    (date(2027, 1, 25), "Maths toolkit, start of pricing", ["A0", "A1.1", "A1.2", "A1.3"]),
    (date(2027, 2, 1), "Pricing and strategy", ["A1", "A2"]),
    (date(2027, 2, 8), "Auctions and causal inference", ["A3", "A4"]),
    (date(2027, 2, 15), "Finance, dynamics, advanced exam", ["A5", "A6", "exam"]),
]


def export(core: list[str]) -> dict:
    return {"goal": GOAL.isoformat(), "core": core,
            "weeks": [{"end": d.isoformat(), "title": t, "items": i} for d, t, i in WEEKS]}
