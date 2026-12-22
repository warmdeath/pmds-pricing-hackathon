"""University: mock exam papers, data projects in Python, textbook problem sets.

Opens with the Fundamentals final, like the general course and Advanced.
Papers are in papers.py, projects in projects/pN.md (format below), the reading
list is BOOKS. Progress is state["uni"]: {"done": {id: date}, "papers": [attempts]}.

Project files:  `# P1 | title`, `@meta minutes= needs= data=`, `## step`, then text.
```python given   goes into the learner's starter file;  ```python  is an example only.
@check name | value | question | hint     the variable the learner must create.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import time
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

import fundamentals as F
import papers as X

HERE = Path(__file__).resolve().parent
PROJECT_DIR = HERE / "projects"
WORK_DIR = Path(os.environ.get("COURSE_WORK", HERE / "my_projects"))
# A fixed version of the public dataset collection, so the answers can't change.
DATA = "https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/1dcc2bf5f955cc1224a3e1307256e1fe86b68dae/csv/"
PACKAGES = ["pandas>=2.2", "statsmodels>=0.14.4", "matplotlib>=3.9"]


# ------------------------------------------------------------------- textbooks
# Free books by OpenStax. Chapter numbers and titles are from the publisher's own source files.
BOOKS = [
    {"key": "mi", "course": "Microeconomics", "title": "Principles of Microeconomics 3e", "slug": "principles-microeconomics-3e",
     "do": "All self-check questions (answers in the book), then every numeric problem.",
     "chapters": [(3, "Demand and Supply", "1.2"), (5, "Elasticity", "1.3"), (6, "Consumer Choices", "1.5"),
                  (7, "Production, Costs, and Industry Structure", "1.6"), (8, "Perfect Competition", "1.7"),
                  (9, "Monopoly", "1.8"), (10, "Monopolistic Competition and Oligopoly", "2.3"),
                  (12, "Environmental Protection and Negative Externalities", "1.10"),
                  (16, "Information, Risk, and Insurance", "1.10")]},
    {"key": "st", "course": "Statistics", "title": "Introductory Business Statistics 2e", "slug": "introductory-business-statistics-2e",
     "do": "Ten practice questions that have a solution in the book, then five free-response questions.",
     "chapters": [(3, "Probability Topics", "F9.8"), (4, "Discrete Random Variables", "F12.5"),
                  (6, "The Normal Distribution", "F12.10"), (7, "The Central Limit Theorem", "F12.12"),
                  (8, "Confidence Intervals", "F15.6"), (9, "Hypothesis Testing with One Sample", "F15.8"),
                  (10, "Hypothesis Testing with Two Samples", "F15.11"), (13, "Linear Regression and Correlation", "F16.9")]},
    {"key": "ac", "course": "Accounting and finance", "title": "Principles of Accounting, Volume 1: Financial Accounting", "slug": "principles-financial-accounting",
     "do": "The multiple-choice questions, five exercises from Set A, and one full problem from Problem Set A.",
     "chapters": [(3, "Analyzing and Recording Transactions", "3.1"), (4, "The Adjustment Process", "F10.4"),
                  (10, "Inventory", "F10.6"), (11, "Long-Term Assets", "F10.5"), (16, "Statement of Cash Flows", "F10.9")]},
    {"key": "fi", "course": "Accounting and finance", "title": "Principles of Finance 2e", "slug": "principles-finance-2e",
     "do": "The multiple-choice questions, then every numeric problem you can do without a financial calculator.",
     "chapters": [(7, "Time Value of Money I: Single Payment Value", "3.5"), (8, "Time Value of Money II: Equal Multiple Payments", "3.5"),
                  (10, "Bonds and Bond Valuation", "3.7"), (11, "Stocks and Stock Valuation", "3.7"),
                  (16, "How Companies Think about Investing", "3.5")]},
]


def sets() -> list[dict]:
    return [{"id": f"{b['key']}{ch}", "chapter": ch, "title": title, "lesson": lesson, "book": b["title"], "course": b["course"]}
            for b in BOOKS for ch, title, lesson in b["chapters"]]


def book_url(b: dict) -> str:
    return f"https://openstax.org/books/{b['slug']}/pages/preface"


# -------------------------------------------------------------------- projects
@dataclass
class Check:
    name: str
    value: float
    question: str
    hint: str

    def ok(self, v: float) -> bool:
        return abs(v - self.value) <= max(0.005 * abs(self.value), 1e-9)


@dataclass
class Step:
    title: str
    body: str                                   # markdown without the check lines
    given: str = ""
    checks: list[Check] = field(default_factory=list)


@dataclass
class Project:
    id: str
    title: str
    minutes: int
    needs: list[str]
    intro: str
    steps: list[Step]

    @property
    def checks(self) -> list[Check]:
        return [c for s in self.steps for c in s.checks]


_CACHE: list[Project] | None = None


def projects() -> list[Project]:
    global _CACHE
    if _CACHE is None:
        _CACHE = [parse(p) for p in sorted(PROJECT_DIR.glob("p*.md"))]
    return _CACHE


def project(pid: str) -> Project | None:
    return next((p for p in projects() if p.id.lower() == pid.lower()), None)


def parse(path: Path) -> Project:
    text = path.read_text(encoding="utf-8").replace("{DATA}", DATA)
    head, *parts = re.split(r"^## ", text, flags=re.M)
    lines = head.strip().split("\n")
    pid, title = [x.strip() for x in lines[0][2:].split("|", 1)]
    meta = dict(kv.split("=", 1) for kv in lines[1].split()[1:])
    steps = []
    for part in parts:
        name, body = part.split("\n", 1)
        checks = []
        for m in re.finditer(r"^@check (.+)$", body, flags=re.M):
            n, v, q, h = [x.strip() for x in m.group(1).split(" | ")]
            checks.append(Check(n, float(v), q, h))
        given = "\n".join(re.findall(r"^```python given\n(.*?)^```", body, flags=re.M | re.S))
        body = re.sub(r"^@check .+$\n?", "", body, flags=re.M).replace("```python given", "```python")
        steps.append(Step(name.strip(), body.strip(), given.strip(), checks))
    return Project(pid, title, int(meta["minutes"]), meta["needs"].split(","), "\n".join(lines[2:]).strip(), steps)


def starter(p: Project) -> str:
    out = [f"# {p.id}: {p.title}", "# Replace each None with your own line. Extra lines and prints are welcome.", ""]
    for i, s in enumerate(p.steps, 1):
        out.append(f"# ---- Step {i}: {s.title} ----")
        if s.given:
            out += [s.given, ""]
        for c in s.checks:
            out += [f"# {c.question}", f"{c.name} = None"]
        out.append("")
    names = ", ".join(f'"{c.name}"' for c in p.checks)
    out += ["# ---- Show all answers (leave this at the end) ----", f"for name in [{names}]:", "    print(name, \"=\", globals()[name])", ""]
    return "\n".join(out)


def work_file(p: Project) -> Path:
    return WORK_DIR / f"{p.id.lower()}.py"


def run_file(path: Path, names: list[str], timeout: int = 240) -> tuple[str, dict]:
    """Run a project file in its own process, with pandas and friends available."""
    cmd = [sys.executable]
    if shutil.which("uv"):
        cmd = ["uv", "run", "--quiet", *[x for p in PACKAGES for x in ("--with", p)], "python"]
    try:
        done = subprocess.run([*cmd, str(PROJECT_DIR / "run_user.py"), str(path), *names], cwd=path.parent,
                              capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return "", {"values": {}, "error": {"type": "Timeout", "message": f"still running after {timeout} seconds", "line": None}}
    shown, _, result = done.stdout.rpartition("@@RESULT@@")
    if not result.strip().startswith("{"):
        return done.stdout, {"values": {}, "error": {"type": "Setup", "message": done.stderr.strip()[-600:], "line": None}}
    return shown.strip(), json.loads(result)


HELP = {
    "NameError": "You used a name that doesn't exist yet. Check the spelling, and that the line creating it comes earlier.",
    "KeyError": "There is no column with this name. Column names must match exactly; print(df.columns) lists them.",
    "SyntaxError": "Python couldn't read this line. Look for a missing bracket or quote, here or on the line above.",
    "IndentationError": "The spaces at the start of this line don't fit. Only lines inside a loop or function are indented.",
    "TypeError": "Something has the wrong type, for example text or None where a number is needed. An answer above may still be None.",
    "AttributeError": "This object has no such command. Check the spelling after the dot, or whether the thing before it is still None.",
    "PatsyError": "The regression formula names a column that doesn't exist. Create the column first and check the spelling.",
    "ModuleNotFoundError": "This package isn't installed. The projects use pandas, numpy, matplotlib and statsmodels.",
    "URLError": "The data couldn't be downloaded. Check your internet connection and try again.",
    "HTTPError": "The data couldn't be downloaded. Check that the DATA line is unchanged.",
    "Setup": "Python itself couldn't start. The message above says why; it often means there was no internet to fetch the packages.",
}


def judge(p: Project, result: dict) -> list[tuple[Check, str, str]]:
    """(check, status, message) with status ok | todo | wrong."""
    rows = []
    for c in p.checks:
        v = result["values"].get(c.name)
        if v is None:
            rows.append((c, "todo", "not done yet"))
        elif v == "column":
            rows.append((c, "wrong", "this is a whole column or table, and one number is needed. Is .mean(), .median() or ['...'] missing?"))
        elif v in ("text", "nan"):
            rows.append((c, "wrong", "this is text" if v == "text" else "this is not a number (nan): a calculation had missing data or 0/0"))
        elif c.ok(v):
            rows.append((c, "ok", f"{v:,.6g}"))
        else:
            hint = "right size, wrong sign: check the order of the subtraction. " if c.ok(-v) else \
                   "off by a factor of 100: percent or fraction? " if c.ok(v * 100) or c.ok(v / 100) else ""
            rows.append((c, "wrong", f"you have {v:,.6g}. {hint}Hint: {c.hint}"))
    return rows


# ----------------------------------------------------------------------- state
def ustate(state: dict) -> dict:
    return state.setdefault("uni", {"done": {}, "papers": []})


def mark_done(ui, state: dict, item: str) -> None:
    ustate(state)["done"].setdefault(item, date.today().isoformat())
    ui.save(state)


def next_version(state: dict, pid: str) -> int:
    return sum(a.get("paper") == pid for a in ustate(state)["papers"]) % X.VERSIONS


def add_attempt(state: dict, pid: str, points: float, version: int = 0) -> dict:
    a = {"date": date.today().isoformat(), "paper": pid, "v": version, "right": points, "total": X.TOTAL, "grade": points}
    ustate(state)["papers"].append(a)
    if points >= X.PASS:
        ustate(state)["done"].setdefault(pid, a["date"])
    return a


def locked(ui, state: dict) -> bool:
    if F.general_unlocked(state) or os.environ.get("COURSE_UNLOCK_ALL") == "1":
        return False
    ui.console.print(ui.Panel(f"🔒 University opens with the Fundamentals final (≥ {F.FINAL_PASS}/30).", border_style="yellow"))
    return True


# -------------------------------------------------------------------- commands
def cmd_overview(ui, state: dict) -> None:
    u = ustate(state)
    ui.console.print(ui.Panel("[bold]UNIVERSITY[/]: exams, real data, real problem sets", border_style="blue"))
    table = ui.Table(show_header=True, header_style="bold")
    for col in ("id", "what", "covers", "status"):
        table.add_column(col)
    table.add_row("", "[bold]Mock papers[/]  `u paper ST-1`", "", "")
    for pid, course, title, _, topics in X.PAPERS:
        best = max((a["grade"] for a in u["papers"] if a.get("paper") == pid), default=None)
        table.add_row(pid, f"{course}: {title}", topics, "" if best is None else f"best {best:g}/30")
    table.add_row("", "[bold]Data projects[/]  `u project P1`", "", "")
    for p in projects():
        table.add_row(p.id, p.title, f"about {p.minutes / 60:g} h", "✔" if p.id in u["done"] else "")
    table.add_row("", "[bold]Textbook sets[/]  `u books`", "", f"{sum(s['id'] in u['done'] for s in sets())}/{len(sets())}")
    ui.console.print(table)
    locked(ui, state)


def cmd_books(ui, state: dict) -> None:
    done = ustate(state)["done"]
    ui.console.print("Free textbooks from OpenStax. Work on paper, check with the book, then tick the set: `u done mi3`.")
    for b in BOOKS:
        table = ui.Table(show_header=False, title=f"{b['title']} · {book_url(b)}", title_justify="left", caption=b["do"], caption_justify="left")
        for ch, title, lesson in b["chapters"]:
            sid = f"{b['key']}{ch}"
            table.add_row(sid, f"Chapter {ch}: {title}", f"after {lesson}", "✔" if sid in done else "")
        ui.console.print(table)


def cmd_done(ui, state: dict, sid: str | None) -> None:
    if (sid or "").lower() not in {s["id"] for s in sets()}:
        ui.console.print("which set? `u books` lists the ids, for example: u done mi3")
        return
    mark_done(ui, state, sid.lower())
    ui.console.print(f"[green]✔[/] {sid.lower()} done")


def cmd_paper(ui, state: dict, pid: str | None, version: int | None = None, minutes: float = X.MINUTES) -> None:
    if locked(ui, state):
        return
    info = X.paper(pid or "")
    if info is None:
        ui.console.print("which paper? " + ", ".join(p[0] for p in X.PAPERS))
        return
    pid = info[0]
    version = next_version(state, pid) if version is None else version
    probs = X.problems(pid, version)
    ui.console.print(ui.Panel(f"[bold]{pid} · {info[1]}: {info[2]}[/]\n{minutes:.0f} minutes, {X.TOTAL} points, pass at {X.PASS}. "
                              "An original mock paper, not a past exam. Work on paper; a calculator is allowed.\n"
                              "Type each number, and write the explanations on paper: you mark them at the end.", border_style="blue"))
    ui.pause("Enter = start the clock")
    deadline = time.time() + minutes * 60
    answers, late = {}, False
    try:
        for i, pr in enumerate(probs):
            ui.console.print(ui.Panel(pr.text, title=f"Problem {i + 1} · {pr.title}", border_style="magenta"))
            for j, part in enumerate(pr.parts):
                left = max(0, deadline - time.time())
                label = f"{i + 1}{'abcdefgh'[j]}) [{part.points} pt] {part.text}"
                ui.console.print(label, markup=False)
                if part.answer is None:
                    ui.ask(f"write it on paper, then Enter ({left / 60:.0f} min left)")
                    continue
                while True:
                    reply = ui.ask(f"number, or Enter to skip ({left / 60:.0f} min left):")
                    value = ui.parse(reply) if reply else None
                    if not reply or value is not None:
                        break
                    ui.console.print("type a number (e.g. 12.5, -0.8, 25%)")
                if time.time() > deadline:
                    late = True
                    raise ui.Quit
                answers[i, j] = value
    except ui.Quit:
        ui.console.print("[red]Time is up.[/]" if late else "Paper handed in.")
    grade_paper(ui, state, pid, probs, answers, version)


def part_ok(part, value: float | None) -> bool:
    ex = F.Exercise(lesson="", topic="", prompt="", answer=part.answer, solution="", hint="", rel_tol=part.rel,
                    abs_tol=part.abs, percent_ok=part.pct)
    return value is not None and ex.matches(value)


def grade_paper(ui, state: dict, pid: str, probs: list, answers: dict, version: int = 0) -> None:
    ui.console.print(ui.Panel("Now mark it. Be as strict as a stranger would be.", border_style="green"))
    points = 0.0
    try:
        for i, pr in enumerate(probs):
            ui.console.print(f"\n[bold]Problem {i + 1} · {pr.title}[/]")
            for j, part in enumerate(pr.parts):
                tag = f"{i + 1}{'abcdefgh'[j]}) "
                if part.answer is not None:
                    value = answers.get((i, j))
                    if part_ok(part, value):
                        points += part.points
                        ui.console.print(f"[green]✔[/] {tag}{part.points}/{part.points}")
                        continue
                    ui.console.print(f"[red]✘[/] {tag}{'no answer' if value is None else f'you wrote {value:g}'}.")
                    ui.console.print(part.sol, markup=False)
                    if value is not None and any(q.answer is not None for q in pr.parts[:j]) and ui.ask("right method, wrong only because of an earlier number? y/n:").lower().startswith("y"):
                        points += part.points / 2
                        ui.console.print(f"half marks: {part.points / 2:g}/{part.points}")
                else:
                    ui.console.print(f"{tag}{part.text}\nModel answer: {part.sol}", markup=False)
                    for m in part.marks:
                        ui.console.print(f"  • {m}", markup=False)
                        points += ui.ask("did you write this? y/n:").lower().startswith("y")
    except ui.Quit:
        ui.console.print("Marking stopped, so this attempt isn't saved.")
        return
    add_attempt(state, pid, points, version)
    ui.save(state)
    ui.console.print(ui.Panel(f"{points:g}/30 · {'PASSED' if points >= X.PASS else 'not passed yet'}. "
                              "The next attempt has new numbers.", title=pid))


def cmd_project(ui, state: dict, pid: str | None, action: str = "show") -> bool:
    if locked(ui, state):
        return False
    p = project(pid or "")
    if p is None:
        ui.console.print("which project? " + ", ".join(f"{x.id} ({x.title})" for x in projects()))
        return False
    path = work_file(p)
    shown = path.relative_to(Path.cwd()) if path.is_relative_to(Path.cwd()) else path
    if action == "solution":
        if p.id not in ustate(state)["done"] and not ui.ask("Not finished yet. Really show the solution? y/n:").lower().startswith("y"):
            return False
        ui.console.print((PROJECT_DIR / "solutions" / f"{p.id.lower()}.py").read_text(), markup=False)
        return True
    if action == "check":
        if not path.exists():
            ui.console.print(f"no file yet. First: `u project {p.id}`")
            return False
        ui.console.print("running your file (the first time also downloads pandas) …")
        out, result = run_file(path, [c.name for c in p.checks])
        if out:
            ui.console.print(ui.Panel(out[-3000:].replace("[", "\\["), title="what your file printed", border_style="blue"))
        err = result["error"]
        if err:
            where = f" on line {err['line']}" if err["line"] else ""
            ui.console.print(f"✘ Your file stopped{where}: {err['type']}: {err['message']}", markup=False)
            ui.console.print(HELP.get(err["type"], "Read the last line of the message first: it usually names the problem."), markup=False)
            return False
        rows = judge(p, result)
        for c, status, msg in rows:
            ui.console.print(f"{ {'ok': '✔', 'todo': '·', 'wrong': '✘'}[status]} {c.name}: {msg}", markup=False)
        good = sum(s == "ok" for _, s, _ in rows)
        ui.console.print(f"{good}/{len(rows)} right")
        if good == len(rows):
            mark_done(ui, state, p.id)
            ui.console.print(f"[green]{p.id} complete.[/] Compare with the reference: `u project {p.id} solution`")
        return good == len(rows)
    ui.console.print(ui.Markdown(f"# {p.id} {p.title}\n*About {p.minutes / 60:g} hours. Builds on {', '.join(p.needs)}.*\n\n{p.intro}"))
    for i, s in enumerate(p.steps, 1):
        ui.console.print(ui.Markdown(f"## Step {i}: {s.title}\n{s.body}\n\n" + "\n".join(f"- `{c.name}`: {c.question}" for c in s.checks)))
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(starter(p), encoding="utf-8")
        ui.console.print(f"\nCreated your file: {shown}", markup=False)
    else:
        ui.console.print(f"\nYour file: {shown}", markup=False)
    ui.console.print(f"Open it in an editor, fill in the answers, then run: course/run.sh u project {p.id} check", markup=False)
    return True


# --------------------------------------------------------------- export, checks
def export() -> dict:
    return {
        "papers": X.export(), "minutes": X.MINUTES, "total": X.TOTAL, "pass": X.PASS,
        "projects": [{"id": p.id, "title": p.title, "minutes": p.minutes, "needs": p.needs, "intro": p.intro, "starter": starter(p),
                      "solution": (PROJECT_DIR / "solutions" / f"{p.id.lower()}.py").read_text(encoding="utf-8"),
                      "steps": [{"title": s.title, "body": s.body,
                                 "checks": [{"name": c.name, "value": c.value, "q": c.question, "hint": c.hint} for c in s.checks]}
                                for s in p.steps]} for p in projects()],
        "books": [{"key": b["key"], "course": b["course"], "title": b["title"], "do": b["do"], "url": book_url(b),
                   "sets": [{"id": f"{b['key']}{ch}", "chapter": ch, "title": t, "lesson": lid} for ch, t, lid in b["chapters"]]}
                  for b in BOOKS],
    }


def known_ids() -> set[str]:
    return {p[0] for p in X.PAPERS} | {p.id for p in projects()} | {s["id"] for s in sets()}


def selftest_problems() -> tuple[list[str], dict]:
    import ast

    import advanced as A
    from syllabus import all_lessons
    bad = X.selftest_problems()
    known = {x.id for x in F.lessons()} | {x.id for x in A.lessons()} | {x["id"] for x in all_lessons()}
    for p in projects():
        bad += [f"{p.id} needs unknown lesson {n}" for n in p.needs if n not in known]
        names = [c.name for c in p.checks]
        if len(set(names)) != len(names) or len(names) < 7:
            bad.append(f"{p.id} has repeated or too few checks")
        solution = PROJECT_DIR / "solutions" / f"{p.id.lower()}.py"
        for label, code in (("starter", starter(p)), ("solution", solution.read_text())):
            try:
                tree = ast.parse(code)
            except SyntaxError as error:
                bad.append(f"{p.id} {label}: {error}")
                continue
            if DATA not in code:
                bad.append(f"{p.id} {label} doesn't use the pinned data")
            assigned = {t.id for node in ast.walk(tree) if isinstance(node, ast.Assign) for t in node.targets if isinstance(t, ast.Name)}
            bad += [f"{p.id} {label} never sets {n}" for n in names if n not in assigned]
    bad += [f"set {s['id']} has unknown lesson {s['lesson']}" for s in sets() if s["lesson"] not in known]
    return bad, {"papers": len(X.PAPERS), "projects": len(projects()), "checks": sum(len(p.checks) for p in projects()), "sets": len(sets())}
