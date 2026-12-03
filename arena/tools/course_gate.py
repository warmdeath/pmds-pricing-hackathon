"""Prerequisite check: the Margin Notes Fundamentals final must be passed first.

Margin Notes (repo warmdeath/margin-notes) is the separate study course that
comes before the hackathon. The arena unlocks when any of these progress files
shows the Fundamentals final as passed (`fund.final_passed`):

1. the file named by $MARGIN_NOTES_PROGRESS;
2. ../margin-notes/.progress.json next to this repo (both repos cloned side by side);
3. the newest margin-notes-progress*.json in a Downloads folder (written by the
   published page's "Save progress file"; ~/Downloads or, under WSL,
   /mnt/c/Users/<you>/Downloads).

ARENA_SKIP_COURSE_GATE=1 skips the check; it exists for the arena's own tests.
"""

from __future__ import annotations

import glob
import json
import os
from pathlib import Path

from common import ROOT

GATED = {"practice", "submit", "dashboards"}   # plus `clock start`


def candidates() -> list[tuple[str, Path]]:
    found: list[tuple[str, Path]] = []
    if os.environ.get("MARGIN_NOTES_PROGRESS"):
        found.append(("$MARGIN_NOTES_PROGRESS", Path(os.environ["MARGIN_NOTES_PROGRESS"]).expanduser()))
    found.append(("course repo next to this one", ROOT.parent / "margin-notes" / ".progress.json"))
    downloads = [Path.home() / "Downloads"] + [Path(p) for p in glob.glob("/mnt/c/Users/*/Downloads")]
    files = []
    for d in downloads:
        files += [Path(p) for p in glob.glob(str(d / "margin-notes-progress*.json"))]
    if files:
        found.append(("file saved from the published page", max(files, key=lambda p: p.stat().st_mtime)))
    return found


def status() -> tuple[bool, list[str]]:
    """(passed, one line per place checked)."""
    lines, passed = [], False
    for label, path in candidates():
        if not path.exists():
            lines.append(f"  - {label}: {path} (not found)")
            continue
        try:
            fund = json.loads(path.read_text()).get("fund") or {}
        except (OSError, ValueError):
            lines.append(f"  - {label}: {path} (unreadable)")
            continue
        ok = bool(fund.get("final_passed"))
        passed = passed or ok
        n = len(fund.get("passed") or {})
        lines.append(f"  - {label}: {path} — {n}/200 lessons, final {'PASSED' if ok else 'not passed'}")
    return passed, lines


def check(command: str, action: str | None = None) -> bool:
    """Return True if the command may run; print why not otherwise."""
    if os.environ.get("ARENA_SKIP_COURSE_GATE") == "1":
        return True
    if command not in GATED and not (command == "clock" and action == "start"):
        return True
    passed, lines = status()
    if passed:
        return True
    print("🔒 The arena unlocks after the Margin Notes Fundamentals final (≥ 18/30).")
    print("   Margin Notes is the separate study course that comes before the hackathon.")
    print("   Checked:")
    print("\n".join(lines))
    print("   Passed it on the published page? Press Progress → Save progress file there,")
    print("   or run ./run.sh sync in your margin-notes folder, then try again.")
    return False
