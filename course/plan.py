"""The plan. Phase 1: eight weeks at about 5 hours, done when the arena opens on
18 February. Phase 2 (University): twelve weeks at about 4 hours, beside the arena."""

from __future__ import annotations

from datetime import date

GOAL = date(2027, 2, 18)

# (last day, title, what, units or lessons that must be done)
WEEKS = [
    (date(2026, 12, 28), "Reasoning and numbers", ["F1", "F2", "F3", "F4", "F5", "F6"]),
    (date(2027, 1, 4), "Accounting, interest, probability", ["F7", "F8", "F9", "F10", "F11"]),
    (date(2027, 1, 11), "Statistics, then the final", ["F12", "F13", "F14", "F15", "F16", "F17", "F18", "final"]),
    (date(2027, 1, 18), "Core of the general course, first mock exam", ["core", "ST-1"]),
    (date(2027, 1, 25), "Maths toolkit, start of pricing", ["A0", "A1.1", "A1.2", "A1.3"]),
    (date(2027, 2, 1), "Pricing and strategy", ["A1", "A2"]),
    (date(2027, 2, 8), "Auctions and causal inference", ["A3", "A4"]),
    (date(2027, 2, 15), "Finance, dynamics, first data project", ["A5", "A6", "exam", "P1"]),
]

# Phase 2: textbook sets (mi3 = Microeconomics chapter 3, see uni.BOOKS), projects P1-P6, mock papers.
UNI_WEEKS = [
    (date(2027, 2, 22), "Markets and a real demand curve", ["mi3", "mi5", "P2"]),
    (date(2027, 3, 1), "Probability", ["st3", "st4"]),
    (date(2027, 3, 8), "Consumers, costs and missing variables", ["mi6", "mi7", "P3"]),
    (date(2027, 3, 15), "Distributions, first micro paper", ["st6", "st7", "MI-1"]),
    (date(2027, 3, 22), "Bookkeeping and adjustments", ["ac3", "ac4"]),
    (date(2027, 3, 29), "Competition, monopoly and risk", ["mi8", "mi9", "P4"]),
    (date(2027, 4, 5), "Intervals and tests", ["st8", "st9"]),
    (date(2027, 4, 12), "Oligopoly, externalities, information", ["mi10", "mi12", "mi16"]),
    (date(2027, 4, 19), "Assets and cash flow, first accounting paper", ["ac10", "ac11", "ac16", "AF-1"]),
    (date(2027, 4, 26), "Time value, bonds and house prices", ["fi7", "fi8", "fi10", "P5"]),
    (date(2027, 5, 3), "Regression, second papers", ["st10", "st13", "ST-2", "MI-2"]),
    (date(2027, 5, 10), "Valuation, last project and paper", ["fi11", "fi16", "P6", "AF-2"]),
]


def export(core: list[str]) -> dict:
    def pack(weeks):
        return [{"end": d.isoformat(), "title": t, "items": i} for d, t, i in weeks]
    return {"goal": GOAL.isoformat(), "core": core, "weeks": pack(WEEKS), "uni": pack(UNI_WEEKS)}
