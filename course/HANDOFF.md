# Margin Notes: handoff for the next session

Read this first, then `course/README.md` (the user-facing guide). This file
says what exists, how it fits together, the rules to keep, and what is open.

## 0. Where things stand (22 December 2026)

- All four sections are built, tested and on the page. Nothing is half-finished.
- The page is Version 6 and matches the `arena` branch.
- The course still lives in `course/` of `warmdeath/pmds-pricing-hackathon`,
  branch `arena` (not `main`). It is a **separate project** from the hackathon
  and should move to its own repo (section 8), which doesn't exist yet.
- The learner hasn't reported passing any lesson yet. Their next step is
  Fundamentals, **Test out of F1**.

Waiting for the user:

1. Create the empty private repo `margin-notes`, then section 8.
2. A real syllabus or past papers, when they have them, so the mock papers can
   match the real exams.
3. Whether device sync and a save → `sync` → load cycle work on their devices.

## 1. What this is

A study course in economics, statistics and finance at the level of a first
university year, built for one learner (the repo owner). It comes in two front
ends over **one set of content files**:

- **Terminal trainer:** `course/run.sh`.
- **Browser app "Margin Notes":**
  - published, private to the owner:
    https://claude.ai/artifact/Fy1XmEDNyKsrTZhTrzEcKG
  - local: `course/run.sh web`, then http://localhost:8765.

Four sections:

- **Fundamentals** (done first): 18 units, 200 micro-lessons, 617 mastery
  questions, 83 practice generators. It covers probability and statistics,
  economic and business reasoning, and accounting and financial literacy,
  starting from high-school level.
- **General course** (locked until the Fundamentals final is passed): 4 modules
  (micro, game theory & auctions, accounting & finance, macro), 30 lessons,
  158 concept questions, 58 generators, a 203-term glossary, and a 22-entry
  "mechanics map".

- **Advanced** (opens with the same final): 7 modules (A0 maths toolkit, A1-A6),
  38 lessons, 196 questions, 39 generators, 34 charts. All modules open at once;
  lessons open in order inside a module. Exam: 20 questions, 90 minutes, /30.

- **University** (opens with the same final): 6 original mock papers with 4 number
  versions each (`papers.py`, answers always computed), 6 beginner Python projects
  (`projects/pN.md`, reference in `projects/solutions/`), 27 OpenStax chapters
  (`uni.BOOKS`). The user chose microeconomics, statistics, accounting and finance,
  has no real past papers yet, and is a Python beginner. If they upload real
  papers or a syllabus, match format, topics and difficulty to those.

**Target date: 18 February 2027**, when the arena opens by itself
(`arena/tools/date_lock.py`; the arena no longer depends on this course). The
user studies about 5 hours a week; `plan.py` holds the eight-week plan and
the twelve University weeks after it (to 10 May, about 4 hours a week).

### Rules both front ends enforce (keep them identical)

- **Unlock order:** Fundamentals lessons unlock in order. A lesson passes with
  a mastery check of **≥ 75 %** (`ceil(0.75·n)`; with 3 questions that means
  3 of 3).
- **Final:** it opens when all 200 lessons are passed. 30 questions, drawn
  round-robin over the units from the static questions and generator banks,
  90 minutes, graded out of 30. **≥ 18 unlocks the general course.** It can be
  retaken.
- **Test out:** `f challenge` / `#challenge`: 10 questions from the current unit,
  one attempt, no hints; 8 right passes all its lessons.
- **Numeric answers:** two attempts plus a hint in checks and practice; one
  attempt and no hint in finals and exams. "Show solution" counts as wrong.
- **Spaced repetition:** Leitner boxes with intervals of 0, 1, 3, 7 and 16 days.
  Card ids are `F1.3-2` (static Fundamentals question), `1.3-2` (general
  question) and `gen:<topic>` (generator).

## 2. File map

| path | role |
| --- | --- |
| `course/fundamentals/uNN_*.md` | Fundamentals lessons + mastery questions (format in `fundamentals.py` docstring: `@num`/`@mcq`, `=` answer `~tol` `%`, `?` hint, `x value \| trap`, `+`/`-` options, `!` solution) |
| `course/fundamentals.py` | parser, unlock logic, mastery check, final, selftest checks (incl. the "question must stand alone" regex `DEPENDENT`) |
| `course/advanced/aN_*.md` | Advanced lessons, same format plus `@meta needs=… widget=…`, `c <python formula>` (required for each `@num`, checked by the selftest) and LaTeX in bodies only |
| `course/advanced.py`, `agenerators.py`, `plan.py` | Advanced commands and LaTeX-to-text for the terminal; its generators; the plan |
| `course/web/advanced-charts.js`, `web/vendor/` | Advanced charts (`ADV_WIDGETS`, same format as `WIDGETS`); vendored KaTeX 0.16.11 (MathML output, no fonts or CSS) |
| `course/uni.py`, `papers.py`, `projects/` | University. Project format is in the `uni.py` docstring. `run_user.py` runs the learner's file in its own process with pandas and statsmodels through `uv run --with` |
| `course/my_projects/` | The user's own project code. Never edit or overwrite it |
| `course/fgenerators.py` | Fundamentals practice generators (35 re-tagged from `generators.py` + new ones) |
| `course/content/m1..m4/*.md`, `syllabus.py` | general-course lessons |
| `course/questions.py`, `generators.py`, `glossary.py`, `simmap.py` | general-course questions, generators (`Exercise.matches` = answer tolerance rules), glossary, mechanics map |
| `course/progress.py` | **shared progress format + merge rules** (see §4) |
| `course/trainer.py` | terminal UI (rich), gate, `f …` commands, `sync`, selftest |
| `course/web/app.html` | the whole browser app (vanilla JS, ~1,150 lines): router, question runner, 21 SVG chart widgets, built-in Markdown renderer, storage modes |
| `course/web/build.py` | exports everything to `course/web/dist/data.json` (git-ignored) and samples generators into a 4,800-item practice bank; `WIDGETS` maps lesson id → charts |
| `course/web/serve.py` | local server: static `dist/` + `GET/PUT /api/progress` on `course/.progress.json` |
| `course/tests/test_course.py`, `test_sync.py` | 26 tests (content, unlocking, final gate, CLI gate, merge rules, JS/Python merge parity via node, server, `sync`) |

## 3. Everyday commands

```bash
course/run.sh selftest
```

```bash
PYTHONDONTWRITEBYTECODE=1 uv run python -m unittest discover -s course/tests
```

```bash
uv run python course/web/build.py
```

```bash
course/run.sh web
```

`course/run.sh f` / `f next` / `f final` run Fundamentals in the terminal;
`course/run.sh sync` is the bridge to the published page.

**Republishing the page (from a new conversation):**
1. Read the artifact first (`Artifact` action `read` with the URL above).
2. Rebuild `dist/data.json`.
3. Publish `course/web/app.html` with `url` set to the URL above and
   `files` = `data.json`, `advanced-charts.js` and `katex.min.js`, all from
   `course/web/dist/`.

Omit `capabilities` so the stored `{db, user, downloads}` carries forward.
Republishing keeps the user's saved progress. The page has no thumbnail (pages
that use the database get no automatic screenshot); add one only if asked.

## 4. Progress and sync

| front end | stored in | in step with |
| --- | --- | --- |
| published page | claude.ai `db`, doc `data/users/<uid>/progress`, field `json` (private per user) | the user's devices, automatically |
| local page | `course/.progress.json` via `serve.py` | the terminal, live |
| terminal | `course/.progress.json` | the local page; the published page via `sync` |

Bridge to the published page:

- **Browser → terminal:** Progress → *Save progress file*, then
  `course/run.sh sync`. It finds the newest `margin-notes-progress*.json` in
  `~/Downloads` or `/mnt/c/Users/*/Downloads`.
- **Terminal → browser:** `sync` writes the merged file to Downloads; then
  *Load progress file* on the page.

Merge rules live in `progress.merge()` and `mergeStates()` in `app.html`.
**They must stay identical, and `test_sync.py` checks parity.** The rules:

- `fund` and `adv` have the same shape and the same rules;
- `uni`: `done` is a union of dates, `papers` a union of attempts (paper and version are part of the key);
- read and passed lessons: union (earliest date);
- `final_passed`: OR;
- finals and exams: union of attempts, keyed with canonical number text
  (20 and 20.0 must not double-count);
- cards: newest `t` (ms) wins;
- stats: max of right and of wrong.

## 5. Constraints you must respect

- **No strategy for the hackathon agent.** The user writes their own agent for
  the PMDS pricing hackathon (`arena/`, `src/dme_simulator/agents/my_agent`).
  Course content teaches general theory with generic examples. The mechanics
  map states only *where* a mechanic is in the simulator, never what to do
  about it. Don't add worked examples on the simulator itself.
- **Spoilers:** don't print or summarise `arena/opponents/`,
  `arena/configs/final_*.yaml`, `arena/tools/gen_opponents.py`,
  `make_finals.py` or `roster_spoiler.py` to the user.
- **Core is off limits:** don't modify the simulator core
  (`src/dme_simulator/*.py`, `config/`, `builtin_bundles/`).
- **Every question stands alone.** Checks shuffle questions, and review and the
  final reuse them singly. Never write "Same…" or "Using the table above"; the
  selftest rejects it.
- **Verify numbers.** Several content errors were caught only by recomputing.
  Check new numeric answers with code, not by eye.
- **Git:** work on branch `arena` and also push it to the session's designated
  branch if there is one (earlier sessions mirrored to
  `claude/eager-cannon-a1jhao`). End commits with the session's attribution
  lines.

## 6. The user's preferences

- Ask clarifying questions when a request is ambiguous; use the
  `AskUserQuestion` tool with concrete options.
- They think well in analogies and metaphors; use them in explanations.
- Raise the goal rather than lower it: find a way to reach it.
- Be honest about trade-offs and about what wasn't tested.

## 7. Known limits and open ideas

- **The claude.ai side of sync is untested.** Device sync and the page's *Save
  progress file* prompt couldn't be run from a cloud session. Ask the user
  whether a save → `sync` → load cycle worked.
- **Practice bank is finite:** the browser's practice is a fixed bank (the
  terminal generates new exercises without limit). It could be enlarged with
  `BANK_PER_GENERATOR` in `build.py`, or generators could be ported to JS.
- **Formulas:** Advanced lessons are typeset (LaTeX to MathML); Fundamentals and
  the general course still use plain text in code blocks.
- **Project data comes from the internet** (a fixed version of the public Rdatasets
  collection on GitHub). `COURSE_ONLINE=1` makes the tests run all six solutions on it.
- **openstax.org can't be opened from the cloud session.** Chapter titles come from
  OpenStax's own GitHub sources; the links to the books were never clicked.
- **The Advanced section hasn't been used by a learner yet.** Numeric answers are
  machine-checked, explanations and multiple-choice answers aren't.
- **Terminal missions (offered, not built):** a short track of real terminal
  tasks in the repo (navigate, run the arena, read an error, git commit/push),
  each with a checker, to build the terminal skills the hackathon needs.
- **General-course questions** were written before the stand-alone rule; the
  `DEPENDENT` check only runs on Fundamentals and Advanced. Worth extending to
  `questions.py`.
- **Content quality:** report-driven fixes so far were F1.4 (dependent
  question) and the F1.2 wording. Expect more small ones; fix them in the
  source files, run selftest and the tests, rebuild, republish, commit.

## 8. Moving the course to its own repo

Do this only once the user has created `margin-notes` (empty, private).

1. Attach the repo to the session with push access.
2. From branch `arena`: `git subtree split --prefix=course -b margin-notes-split`,
   and push that to the new repo's `main`. This keeps the history.
3. The course uses the hackathon repo's `pyproject.toml` and `uv.lock` today. Add
   its own: `rich>=13.0`, Python 3.12, `[tool.uv] package = false`, and a lock file.
4. Fix paths that assume a `course/` folder: `run.sh`, the README, this file,
   text shown to the user (search for `course/`), and `.gitignore` entries
   (`.progress.json`, `web/dist/`, `__pycache__`).
5. The mechanics map points at simulator files in the hackathon repo. Say so in
   its text, since those files won't be next to it any more.
6. In a fresh clone, run the selftest, all tests, the page build and the local
   page. The user's `.progress.json` is on their computer: tell them to copy it.
7. Only then, and after the user agrees, remove `course/` from the hackathon repo
   and update `arena/HANDOFF.md` and `arena/README.md`.
