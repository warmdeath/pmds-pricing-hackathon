# PMDS hackathon arena: handoff for the next session

Read this first, then `arena/README.md` (user guide) and `ARENA.md` (decision
log). This repo is **one of two separate projects**:

- **This one, the hackathon:** `warmdeath/pmds-pricing-hackathon`, branch
  `arena`. It is a fork of the PMDS dynamic-pricing hackathon (an agent bids
  for raw materials in a sealed pay-your-bid auction, assembles products and
  prices them; score = final cash, overall = mean rank). The user writes
  **their own agent** and practises in `arena/`, a re-creation of the event:
  39 rival teams, held-out scenarios, the upload portal's validation, a
  leaderboard and a 5-hour clock.
- **The other, the course:** Margin Notes (`warmdeath/margin-notes`), a study
  course in statistics, economic reasoning, accounting and finance. It has its
  own repo and its own `HANDOFF.md`, and **it comes first**: the arena is
  locked until its Fundamentals final is passed.

## 1. What exists here

| path | role |
| --- | --- |
| `src/dme_simulator/` | the original simulator. **Core is off limits:** don't modify `src/dme_simulator/*.py`, `config/` or `builtin_bundles/` |
| `src/dme_simulator/agents/my_agent/` | the user's agent, starting as the README starter. **The user writes it; don't write, improve or hint at its strategy** |
| `arena/run.sh` → `arena/tools/arena.py` | commands: `practice`, `submit`, `leaderboard`, `clock [start\|reset]`, `dashboards`, `selftest` |
| `arena/tools/portal.py` | upload validation (README §1.5 rules: files, compile, 3 default turns, 100 ms, 10 s) |
| `arena/tools/practice.py`, `report.py` | one match with a pass-through wrapper that logs sealed bids; facts-only feedback report |
| `arena/tools/evaluate.py` | 4 held-out scenarios × 8 seeds = 32 matches, mean-rank scoring, leaderboard, cash plot |
| `arena/tools/clock.py` | 5-hour clock (virtual 14:00–19:00); late submissions don't count |
| `arena/tools/course_gate.py` | the prerequisite lock (§2) |
| `arena/opponents/`, `arena/configs/final_*.yaml`, `arena/tools/gen_opponents.py`, `make_finals.py`, `roster_spoiler.py` | **spoilers** — never read out or summarise them to the user |
| `arena/tests/test_arena.py` | 20 tests (opponents on every config, portal rules, run.sh end to end, course gate) |
| `arena/EXPERIMENTS.md` | the user's lab notebook template |

## 2. The course gate

`practice`, `submit`, `dashboards` and `clock start` refuse to run (exit
code 3) until a Margin Notes progress file shows `fund.final_passed: true`.
The files checked are:

1. `$MARGIN_NOTES_PROGRESS`;
2. `../margin-notes/.progress.json`;
3. the newest `margin-notes-progress*.json` in `~/Downloads` or
   `/mnt/c/Users/*/Downloads`.

`ARENA_SKIP_COURSE_GATE=1` exists only for the arena's own tests. Don't
suggest it to the user as a way around the lock.

## 3. Everyday commands

```bash
arena/run.sh selftest
```

```bash
arena/run.sh practice
```

## 4. Constraints

- **No strategy hints for the user's agent.** The practice report states facts
  only.
- **No spoilers** about opponents or the final scenarios.
- **Simulator core untouched.**
- **Git:** work on `arena`; also push to the session's designated branch if
  there is one (earlier sessions mirrored to `claude/eager-cannon-a1jhao`). End
  commits with the session's attribution lines.

## 5. The user's preferences

- Ask clarifying questions when a request is ambiguous; use the
  `AskUserQuestion` tool with concrete options.
- They think well in analogies; use them.
- Raise the goal rather than lower it.
- Be honest about what wasn't tested.

## 6. Open ideas

- **Terminal missions (offered, not built):** a short track of real terminal
  tasks in this repo (navigate folders, run the arena, read a Python error, git
  commit/push), each with a checker, to build the terminal skills the
  hackathon needs.
- **Arena faithfulness:** the approximations are listed in `arena/README.md`
  §5.
