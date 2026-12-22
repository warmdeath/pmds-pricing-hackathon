"""Advanced: a maths toolkit (A0) and six modules (A1-A6), 38 dense lessons.

Lesson files are course/advanced/aN_*.md in the Fundamentals format, plus
  @meta needs=1.8,A0.5 widget=markup      prerequisites and the lesson's chart
  $...$ and $$...$$                        LaTeX in lesson bodies (not in questions)
Every numeric question carries a `c` formula that the selftest evaluates.

The section opens with the Fundamentals final. All modules are open at once;
inside a module, lessons open in order (mastery check >= 75 %). When all are
passed, the advanced exam opens: 20 questions, 90 minutes, out of 30.
"""

from __future__ import annotations

import math
import os
import random
import re
import time
from datetime import date
from pathlib import Path

import fundamentals as F
import plan as P

ADV_DIR = Path(__file__).resolve().parent / "advanced"
EXAM_QUESTIONS, EXAM_MINUTES, EXAM_PASS = 20, 90, 18
_CACHE: list | None = None


def units() -> list:
    global _CACHE
    if _CACHE is None:
        _CACHE = sorted((F.parse_unit(p) for p in ADV_DIR.glob("a*.md")), key=lambda u: int(u.id[1:]))
    return _CACHE


def lessons() -> list:
    return [x for u in units() for x in u.lessons]


def lesson(lid: str):
    return next((x for x in lessons() if x.id.lower() == lid.lower()), None)


def needs(x) -> list[str]:
    return [n for n in x.meta.get("needs", "").split(",") if n]


def core_general() -> list[str]:
    """The general lessons the Advanced section builds on: the ones to do first."""
    ids = {n for x in lessons() for n in needs(x) if n[0].isdigit()}
    return sorted(ids, key=lambda i: [int(p) for p in i.split(".")])


def astate(state: dict) -> dict:
    return state.setdefault("adv", {"passed": {}, "finals": [], "final_passed": False})


def is_unlocked(state: dict, lid: str) -> bool:
    if os.environ.get("COURSE_UNLOCK_ALL") == "1":
        return True
    if not F.general_unlocked(state):
        return False
    unit = next(u for u in units() if any(x.id == lid for x in u.lessons))
    ids = [x.id for x in unit.lessons]
    i = ids.index(lid)
    return i == 0 or lid in astate(state)["passed"] or ids[i - 1] in astate(state)["passed"]


def next_lesson(state: dict):
    return next((x for x in lessons() if x.id not in astate(state)["passed"]), None)


# ----------------------------------------------------------- LaTeX for terminals
_SYM = {"alpha": "α", "beta": "β", "gamma": "γ", "delta": "δ", "Delta": "Δ", "varepsilon": "ε", "epsilon": "ε",
        "eta": "η", "theta": "θ", "lambda": "λ", "mu": "μ", "pi": "π", "rho": "ρ", "sigma": "σ", "tau": "τ",
        "phi": "φ", "Phi": "Φ", "psi": "ψ", "cdot": "·", "cdots": "…", "dots": "…", "times": "×", "le": "≤", "ge": "≥",
        "neq": "≠", "approx": "≈", "propto": "∝", "to": "→", "infty": "∞", "partial": "∂", "nabla": "∇",
        "sum": "Σ", "int": "∫", "pm": "±", "sim": "~", "Rightarrow": "⇒", "Longleftrightarrow": "⇔", "quad": "   ",
        "qquad": "     ", "max": "max", "min": "min", "ln": "ln ", "lim": "lim ", "longrightarrow": "→", "downarrow": "↓",
        "uparrow": "↑", "in": "∈", "ell": "ℓ", "uparrow ": "↑"}
_SUP = str.maketrans("0123456789+-=()ni*tTkxαβσρ/", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿⁱ*ᵗᵀᵏˣᵅᵝ" + "σρ/")
_WRAP = {"text", "operatorname", "bar", "hat", "tilde", "mathcal", "boxed", "widehat", "underbrace", "mathbf"}


def _group(s: str, i: int) -> tuple[str, int]:
    """The argument starting at i: a {group}, a \\command or one character."""
    while i < len(s) and s[i] == " ":
        i += 1
    if i >= len(s):
        return "", i
    if s[i] == "{":
        depth, j = 1, i + 1
        while j < len(s) and depth:
            depth += {"{": 1, "}": -1}.get(s[j], 0)
            j += 1
        return s[i + 1:j - 1], j
    if s[i] == "\\":
        m = re.match(r"\\([A-Za-z]+|.)", s[i:])
        return m.group(0), i + m.end()
    return s[i], i + 1


def tex(s: str) -> str:
    """Readable plain text for the LaTeX subset used in the lessons."""
    s = re.sub(r"\\begin\{pmatrix\}(.*?)\\end\{pmatrix\}",
               lambda m: "[" + m.group(1).replace("\\\\", " ; ").replace("&", " ") + "]", s, flags=re.S)
    s = re.sub(r"\\(Bigl|Bigr|bigl|bigr|Big|big|left|right|tfrac)(?![A-Za-z])", lambda m: "\\frac" if m.group(1) == "tfrac" else "", s)
    out, i = "", 0
    while i < len(s):
        c = s[i]
        if c == "\\":
            m = re.match(r"\\([A-Za-z]+|.)", s[i:], re.S)
            name, i = m.group(1), i + m.end()
            if name in ("frac", "dfrac"):
                a, i = _group(s, i)
                b, i = _group(s, i)
                a, b = tex(a), tex(b)
                out += (a if re.fullmatch(r"[\w.∂Δ′]+", a) else f"({a})") + "/" + (b if re.fullmatch(r"[\w.∂Δ′]+", b) else f"({b})")
            elif name == "sqrt":
                a, i = _group(s, i)
                a = tex(a)
                out += "√" + (a if len(a) == 1 else f"({a})")
            elif name in _WRAP:
                a, i = _group(s, i)
                out += tex(a) + {"bar": "̄", "hat": "̂", "tilde": "̃", "widehat": "̂"}.get(name, "")
            elif name in _SYM:
                out += _SYM[name]
            elif name in (",", ";", " ", "!", "\\"):
                out += " " if name != "!" else ""
            else:
                out += name
        elif c in "^_":
            a, i = _group(s, i + 1)
            a = tex(a)
            if c == "^" and a in ("*", "′"):
                out += a
            elif c == "_" and a.isdigit():
                out += a.translate(str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉"))
            elif c == "^" and all(ch in "0123456789+-n" for ch in a):
                out += a.translate(_SUP)
            else:
                out += c + (a if len(a) == 1 else f"({a})")
        elif c in "{}":
            i += 1
        else:
            out += "′" if c == "'" else "−" if c == "-" else c
            i += 1
    return re.sub(r" {4,}", "   ", out)


def plain(body: str) -> str:
    body = re.sub(r"\$\$(.+?)\$\$", lambda m: "\n```\n" + " ".join(tex(m.group(1)).split()) + "\n```\n", body, flags=re.S)
    return re.sub(r"\$([^$\n]+?)\$", lambda m: tex(m.group(1)).strip().replace("*", "\\*").replace("_", "\\_"), body)


# -------------------------------------------------------------------- commands
def locked(ui, state: dict) -> bool:
    if F.general_unlocked(state):
        return False
    done = len(F.fstate(state)["passed"])
    ui.console.print(ui.Panel(f"🔒 Advanced opens with the Fundamentals final (≥ {F.FINAL_PASS}/30). "
                              f"You have {done}/{len(F.lessons())} lessons. Already know a unit? `f challenge`.",
                              border_style="yellow"))
    return True


def cmd_overview(ui, state: dict) -> None:
    passed = astate(state)["passed"]
    ui.console.print(ui.Panel(f"[bold]ADVANCED[/] — {len(passed)}/{len(lessons())} lessons passed", border_style="magenta"))
    table = ui.Table(show_header=True, header_style="bold")
    for col in ("lesson", "title", "builds on", "status"):
        table.add_column(col)
    for u in units():
        table.add_row(f"[bold]{u.id}[/]", f"[bold]{u.title}[/]", "", "")
        for x in u.lessons:
            table.add_row(x.id, x.title, ", ".join(needs(x)),
                          "✔" if x.id in passed else "open" if is_unlocked(state, x.id) else "🔒")
    ui.console.print(table)
    locked(ui, state)


def cmd_learn(ui, state: dict, lid: str | None, interactive: bool = True) -> None:
    x = lesson(lid) if lid else next_lesson(state)
    if x is None:
        ui.console.print("no such lesson" if lid else "all passed → `a exam`")
        return
    if not is_unlocked(state, x.id):
        if not locked(ui, state):
            ui.console.print(f"🔒 {x.id}: pass the lesson before it in the same module first.")
        return
    ui.console.print(ui.Markdown(f"# {x.id} {x.title}\n*Builds on: {', '.join(needs(x))}. "
                                 "The interactive chart is in the browser version.*"))
    ui.console.print(ui.Markdown(plain(x.body)))
    if interactive:
        ui.pause("Enter = mastery check, q = stop")
        cmd_check(ui, state, x.id)


def cmd_check(ui, state: dict, lid: str) -> bool:
    x = lesson(lid)
    if x is None or not is_unlocked(state, x.id):
        ui.console.print("lesson locked or unknown")
        return False
    rng = random.Random()
    items = list(x.exercises)
    rng.shuffle(items)
    need = math.ceil(F.PASS_SHARE * len(items))
    right = 0
    for n, fx in enumerate(items, 1):
        label = f"({n}/{len(items)}) "
        right += (ui.run_mcq(ui.shuffled(F.to_mcq(fx), rng), state, label) if fx.kind == "mcq"
                  else ui.run_exercise(F.to_exercise(fx), state, label))
    ok = right >= need
    if ok:
        astate(state)["passed"].setdefault(x.id, date.today().isoformat())
        ui.save(state)
    ui.console.print(f"{right}/{len(items)} — " + (f"[green]{x.id} passed[/]" if ok else f"[red]need {need}[/]"))
    return ok


def cmd_practice(ui, state: dict, selector: str | None) -> None:
    from agenerators import AGENERATORS
    pool = [g for g in AGENERATORS if is_unlocked(state, g.lesson)]
    if selector:
        sel = selector.upper()
        pool = [g for g in pool if sel in (g.lesson, g.lesson.split(".")[0])]
    if not pool:
        if not locked(ui, state):
            ui.console.print("nothing open for that selection yet")
        return
    rng, n = random.Random(), 0
    try:
        while True:
            n += 1
            ui.run_exercise(rng.choice(pool).make(rng), state, f"#{n}  ")
    except ui.Quit:
        pass


def exam_items(rng: random.Random, n: int = EXAM_QUESTIONS) -> list:
    from agenerators import AGENERATORS
    pools = {u.id: [("static", fx) for x in u.lessons for fx in x.exercises] +
                   [("gen", g) for g in AGENERATORS if g.lesson.split(".")[0] == u.id] for u in units()}
    ids = list(pools)
    rng.shuffle(ids)
    for pool in pools.values():
        rng.shuffle(pool)
    items = [pools[ids[i % len(ids)]].pop() for i in range(n)]        # no question twice
    rng.shuffle(items)
    return items


def cmd_exam(ui, state: dict, seed: int | None = None, minutes: float = EXAM_MINUTES) -> None:
    if next_lesson(state) is not None and os.environ.get("COURSE_UNLOCK_ALL") != "1":
        ui.console.print(f"🔒 the exam opens when every advanced lesson is passed "
                         f"({len(astate(state)['passed'])}/{len(lessons())}).")
        return
    rng = random.Random(seed)
    items = exam_items(rng)
    ui.pause(f"ADVANCED EXAM: {len(items)} questions, {minutes:.0f} minutes, one attempt, no hints. Enter = start")
    deadline, right = time.time() + minutes * 60, 0
    try:
        for k, (kind, item) in enumerate(items, 1):
            ok = F.ask_item(ui, state, rng, kind, item, f"({k}/{len(items)}) ")
            if time.time() > deadline:
                ui.console.print("[red]time is up[/]")
                break
            right += ok
    except ui.Quit:
        pass
    grade = 30 * right / len(items)
    a = astate(state)
    a["finals"].append({"date": date.today().isoformat(), "right": right, "total": len(items), "grade": round(grade, 1)})
    a["final_passed"] = a["final_passed"] or grade >= EXAM_PASS
    ui.save(state)
    label = "30 e lode" if right == len(items) else f"{grade:.0f}/30"
    ui.console.print(ui.Panel(f"{label} · {'PASSED' if grade >= EXAM_PASS else 'not passed yet'}", title="Advanced exam"))


# ------------------------------------------------------------------------ plan
def week_progress(state: dict, items: list[str]) -> tuple[int, int]:
    """(done, total) for a plan week, counted in lessons and exams."""
    from uni import known_ids, ustate
    fp, ap, up = F.fstate(state)["passed"], astate(state)["passed"], ustate(state)["done"]
    done = total = 0
    for it in items:
        if it in known_ids():
            pairs = [it in up]
        elif it == "final":
            pairs = [F.fstate(state)["final_passed"]]
        elif it == "exam":
            pairs = [astate(state)["final_passed"]]
        elif it == "core":
            pairs = [i in state["read"] for i in core_general()]
        elif it.startswith("F"):
            pairs = [x.id in fp for x in F.lessons() if x.unit == it]
        else:
            pairs = [x.id in ap for x in lessons() if it in (x.id, x.unit)]
        done, total = done + sum(map(bool, pairs)), total + len(pairs)
    return done, total


def cmd_plan(ui, state: dict, today: date | None = None) -> None:
    today = today or date.today()
    ui.console.print(ui.Panel((f"[bold]{(P.GOAL - today).days} days[/] to 18 February 2027, when the arena opens. " if today < P.GOAL
                               else "[bold]The arena is open.[/] ") +
                              "About 5 hours a week until then; after it about 4 for University, beside the arena.",
                              border_style="cyan"))
    table = ui.Table(show_header=True, header_style="bold")
    for col in ("by", "week", "covers", "done"):
        table.add_column(col)
    weeks = P.WEEKS + P.UNI_WEEKS
    current = next((d for d, _, _ in weeks if d >= today), None)
    for d, title, items in weeks:
        if d == P.UNI_WEEKS[0][0]:
            table.add_section()
        done, total = week_progress(state, items)
        mark = "✔" if done == total else "▶" if d == current else "late" if d < today else ""
        names = {"core": "general " + ", ".join(core_general()), "final": "Fundamentals final", "exam": "advanced exam"}
        table.add_row(f"{d.day} {d:%b}", title, ", ".join(names.get(i, i) for i in items), f"{done}/{total} {mark}")
    ui.console.print(table)


def selftest_problems() -> tuple[list[str], dict]:
    problems, stats = F.selftest_problems(units(), min_words=200, min_ex=5, need_check=True)
    known = {x.id for x in F.lessons()} | {x.id for x in lessons()}
    from syllabus import all_lessons
    known |= {x["id"] for x in all_lessons()}
    for x in lessons():
        if not needs(x) or any(n not in known for n in needs(x)):
            problems.append(f"{x.id} has missing or unknown prerequisites: {needs(x)}")
        if not x.meta.get("widget"):
            problems.append(f"{x.id} has no chart")
        left = re.findall(r"\\[A-Za-z]+|\$", plain(x.body))
        if left:
            problems.append(f"{x.id} has LaTeX the terminal can't show: {left[:4]}")
        for fx in x.exercises:
            if "$" in fx.question + fx.solution:
                problems.append(f"{fx.id} uses LaTeX in a question")
    return problems, stats
