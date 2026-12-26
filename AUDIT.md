# Audit: 28 checks

Read-only. The score shows where to look. It does not measure how good the business is.

## 1. Inventory

List every system that uses a model or feeds one: agents, bots, scheduled jobs, skills, hooks, tool servers, memory files, evals, dashboards. For each one write what it does, whether it works and how you know, where its tasks come from, where the result goes, what it costs, who checks it, and what it remembers. Group small items by system and keep the table under 20 rows. "Unknown" is a valid answer.

Places to look:

- agent rules and settings: `CLAUDE.md`, `AGENTS.md`, `.claude/`, `.codex/`, skills, hooks, permission rules, MCP config
- schedulers: cron, launchd, systemd timers, CI schedules, cloud jobs
- session logs, run logs, databases, queues
- how a human says yes today: a button, a pull request, a chat message or nothing

Stay inside the folders and accounts the owner pointed you to. The live scheduler and settings in the home folder are outside unless the owner named them. List them as not checked and ask.

## 2. Score

Answer each check with one of these:

- **yes** (1 point): works today, and you saw the evidence. A log line or a record from the last seven days counts, or from the last run if the job is rarer
- **no** (0): missing, or it exists only as text in a prompt where the check asks for code
- **not checked** (0): something is there, but proving that it works needs a run or access you don't have. Say what you need
- **n/a** (0, take it out of the total): can't apply here. Say why. A system that never sends anything still needs a gate before it starts, but has no sending to test today

An agent here is any process where a model picks the actions, including sessions the owner starts by hand. If a check says "every", one counterexample from the last seven days makes it a no.

"Partly" is a no with a note. A document that describes a feature is not evidence that the feature works.

### Brain

| # | Check | Evidence |
|---|---|---|
| 1 | Goals are written down with a number and a date, and agents read them | The file and where it is loaded |
| 2 | Every task lives in one log, whatever channel it came from | Take one request from yesterday and find it |
| 3 | Every task has a definition of done and a limit before work starts | Five recent tasks |
| 4 | Something picks the next move from goals and current numbers, on a schedule or an event | The last decision and the data behind it |

### Memory

| # | Check | Evidence |
|---|---|---|
| 5 | Each kind of fact has one source of truth. Everything else is rebuilt from it | Look for the same fact in two places |
| 6 | An agent gets context picked for the task, with a size cap | The code that builds it. Average context per call |
| 7 | Private, work and public data are separated by storage or access, not by a request in a prompt | Ask for a closed record from the wrong side. Expect nothing |
| 8 | Agents search past work before starting new research, and save what they find | One recent search and one saved result |

### Team

| # | Check | Evidence |
|---|---|---|
| 9 | Know-how lives in versioned skills that runs actually load | The skill history and one run that used it |
| 10 | The model and the depth of reasoning are chosen per kind of job | The routing table and who last tested it |
| 11 | Two agents can't take the same task or edit the same files unnoticed | The lock, the worktree or the claim |
| 12 | When a model hits its limit or goes down, work continues on another one | The last switch in the log |

### Proof

| # | Check | Evidence |
|---|---|---|
| 13 | The author of the work can't mark it done | Tasks where author and accepter match. Expect zero |
| 14 | Whatever code can check is checked by code, and a failure blocks the task | The last blocked result |
| 15 | A reviewer gets the task, the definition of done and the result, without the author's notes. A different model family if you have one | The reviewer's input |
| 16 | A finished result is linked to what happened next: sales, conversion, open rate, hours saved | One task in the log with its number |

### Approval

| # | Check | Evidence |
|---|---|---|
| 17 | Sending, publishing, paying and deleting go through a gate in code | The hook or server rule |
| 18 | No credential the agent can read can approve anything | The test, or the rule in code |
| 19 | A yes is tied to the exact content. If the content changes, the yes is void | The stored hash and the comparison |
| 20 | Repeating a run can't send or pay twice | The key checked before the action |

### Learning

| # | Check | Evidence |
|---|---|---|
| 21 | Every correction from the owner is saved with what it was about | The last five |
| 22 | A new rule is tested on past cases before it goes live | One accepted and one rejected rule |
| 23 | When a written rule fails twice, it becomes a check in code | One example |
| 24 | Rules that don't help get removed | The last removal |

### Watchdogs

| # | Check | Evidence |
|---|---|---|
| 25 | Every run has a cap on time, attempts or cost, enforced by the launcher | The setting, and one run it stopped |
| 26 | The same failure three times in a row stops the job and reaches the owner | The counter and the last alert |
| 27 | Jobs and data sources are watched by the time of last success | The freshness table |
| 28 | Yesterday's spend is known by project and by kind of work | The report |

**Don't trigger a real send, payment, deletion or deploy to test a check.** Read the code and the logs, or use a test the project already has. If neither exists, answer "not checked" and put the test in the plan.

## 3. Report

Write `os/AUDIT.md`: the score, a table of all 28 with evidence, then the inventory. Before you show it, reopen the evidence for every "yes" and drop the ones that rest on a description. If you can start a second agent, let it try to disprove the yeses.

How to read the total:

| Score | What you have |
|---|---|
| 0 to 7 | A chat with tools. Keep the order of the plan and aim it at closing one loop |
| 8 to 14 | A harness that depends on you watching it |
| 15 to 21 | A working harness. Usually Proof or Learning is what holds it back |
| 22 to 28 | An operating system. Go to `NEXT.md` |

The bands are my rule of thumb. A low score in Approval matters more than the total if agents can already act outside.
