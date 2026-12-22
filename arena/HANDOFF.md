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
- **The other, the course:** Margin Notes, a study course in economics,
  statistics, accounting and finance. It has its own `course/HANDOFF.md` and
  **comes first in time**: the arena opens on 18 February 2027 and the course
  fills the weeks before. For now it sits in `course/` on this branch; the plan
  is to move it to its own repo, `margin-notes`, which doesn't exist yet
  (`course/HANDOFF.md`, section 8).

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
| `arena/tools/date_lock.py` | opens the arena on 18 February 2027 (§2) |
| `arena/opponents/`, `arena/configs/final_*.yaml`, `arena/tools/gen_opponents.py`, `make_finals.py`, `roster_spoiler.py` | **spoilers** — never read out or summarise them to the user |
| `arena/tests/test_arena.py` | 19 tests (opponents on every config, portal rules, run.sh end to end, date lock) |
| `arena/EXPERIMENTS.md` | the user's lab notebook template |

## 2. The date lock

`practice`, `submit`, `dashboards` and `clock start` print a countdown and exit
with code 3 until **18 February 2027** (a date the user chose for its symbolic
feel). On that day they simply work. An earlier version required the course's
Fundamentals final; the user replaced that condition with the date.
`ARENA_SKIP_DATE_LOCK` and `ARENA_TODAY` exist only for the tests.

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
