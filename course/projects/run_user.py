"""Run a learner's project file and report the named values as JSON (used by uni.py)."""

import json
import math
import os
import runpy
import sys
import traceback

os.environ.setdefault("MPLBACKEND", "Agg")
path, names = sys.argv[1], sys.argv[2:]
out = {"values": {}, "error": None}


def grab(space):
    for name in names:
        if name not in space or space[name] is None:
            out["values"][name] = None
            continue
        value = space[name]
        if hasattr(value, "__len__") and not isinstance(value, str) and len(value) == 1:
            value = list(value)[0]
        try:
            number = float(value)
            out["values"][name] = number if math.isfinite(number) else "nan"
        except (TypeError, ValueError):
            out["values"][name] = "text" if isinstance(value, str) else "column"


try:
    grab(runpy.run_path(path))
except BaseException as error:  # noqa: BLE001 - the learner's file may raise anything
    if isinstance(error, SyntaxError):
        line = error.lineno
    else:
        frames = [f for f in traceback.extract_tb(error.__traceback__) if f.filename == path]
        line = frames[-1].lineno if frames else None
    out["error"] = {"type": type(error).__name__, "message": str(error)[:400], "line": line}
print("\n@@RESULT@@" + json.dumps(out))
