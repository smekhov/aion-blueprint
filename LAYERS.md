# The seven layers

Each section has the same parts: why the layer exists, the smallest version, how to build it, the test that proves it works. Checks refer to `AUDIT.md`.

Two principles run through all of them:

- **If code can do it, don't ask a model.** Counting, comparing, scheduling, watching, cleaning up. Models are for judgment.
- **A guarantee lives in code.** A rule that exists only in a prompt will be broken one day. Fine for style. Not for money.

You don't need special infrastructure. One database, markdown files, git, scripts and a scheduler are enough for one person. Use what the project already has.

## 1. Brain

**Why.** Agents finish tasks. Someone has to decide which tasks are worth doing.

**Smallest version.** A goals file, one task log, and one scheduled pass that picks up to three next moves.

**Build.**

1. Goals file: goal, number today, target, date, budget. Only the owner edits it.
2. Task log. One table is enough:

```sql
CREATE TABLE tasks (
  id INTEGER PRIMARY KEY,
  goal TEXT NOT NULL,
  project TEXT,
  source TEXT,                -- chat, schedule, another task
  done_when TEXT NOT NULL,    -- something you can answer yes or no
  limit_minutes INTEGER NOT NULL,
  limit_attempts INTEGER NOT NULL DEFAULT 3,
  status TEXT NOT NULL DEFAULT 'idea'
    CHECK (status IN ('idea','doing','review','waiting_owner','done','killed')),
  author TEXT,
  accepted_by TEXT,
  evidence TEXT,
  outcome TEXT,               -- what happened later, in numbers
  created_at TEXT DEFAULT CURRENT_TIMESTAMP,
  CHECK (status <> 'done' OR (
    author IS NOT NULL AND accepted_by IS NOT NULL AND accepted_by <> author))
);
```

3. Every channel writes to that log: chat, messenger, terminal sessions, schedule. Agents coordinate through it. They don't message each other.
4. The planning pass gets goals, current numbers, open tasks and past decisions. It returns up to three moves, each with an expected result, a cost and a stop condition. Code first checks that something changed since the last pass. If nothing did, the model isn't called.
5. Save each decision with the reason, the alternatives and a date to check it. On that date compare what was expected with what happened.

**Test.** Pick any request from yesterday. One query shows where it came from, who did it and how it ended.

## 2. Memory

**Why.** Every call rereads its context. Too much of it costs money and makes answers worse. Stale memory is worse than none.

**Smallest version.** Markdown files, one owner profile, one search index, one function that builds the context for a task.

**Build.**

1. List the sources of truth: knowledge, task log, skills and rules. Indexes and summaries are derived and can be rebuilt any time.
2. Give every record a scope, such as personal, work or private. Filter by scope in code before the agent sees anything. Employer data stays in a separate store.
3. Write `context(task, project, scope, cap)`. It returns the goal, the matching skill, the project state and the few records that apply. Set the cap per kind of task and log the size.
4. Owner profile: each line is marked as said, observed or guessed. A guess is never acted on until the owner confirms it.
5. Search first. Before new research the agent searches past work. Afterwards it saves the result as a file with the conclusion on top.
6. Record the source of every memory. Text from emails and websites doesn't go into shared memory unchecked. Removing a source removes everything that came from it.

**Test.** Ask for a private record from the work scope. You get nothing, even when the prompt insists.

## 3. Team

**Why.** Adding agents is easy. Each one adds waiting, cost and lost context.

**Smallest version.** Three functions: plan, do, check. Everything specific lives in skills.

**Build.**

1. A role is a set of tools and permissions. A skill is the know-how for one kind of job. Add skills freely. Add a role only when a test shows it wins.
2. Write a skill right after doing the job well once: steps, a good example, a bad example, the check. Keep it in git.
3. Use several agents when the work splits into independent parts, when the search is wide, or when a reviewer must not see the author's reasoning. Otherwise one strong agent is better.
4. Routing table: kind of job, model, depth, cost, date tested. Start with a cheaper model for routine work and the strongest one for rare decisions where a mistake is expensive.
5. Escalate on signals: the reviewer returned it twice, the drafts disagree, a new fact changes the task. After three rounds without progress, change the approach.
6. Fallback: keep the task state in files so another model can continue. Before a retry, check which side effects already happened.
7. Claim a task in one atomic step before starting. Parallel code work goes into separate git worktrees.

**Test.** Block the main model in a test run. The task continues on the second one from the last saved step.

## 4. Proof

**Why.** An agent grading its own work tends to report success.

**Smallest version.** A script that can fail the task, then a reviewer that didn't write it.

**Build.**

1. Code goes first: tests, types, numbers matched to the source, links open, text fits the screen. A non-zero exit keeps the task out of `done`.
2. The reviewer gets the task, the definition of done and the result. It doesn't get the author's reasoning. Read-only. A different model family if you have one.
3. It returns pass, or the exact place, the reason and what would fix it. Two rounds at most, then the owner decides.
4. For creative work the reviewer checks facts and limits only. It shouldn't sand the idea down.
5. Only the check, the reviewer or the owner can set `done`. Enforce it in the database or the API, as in the table above. The names have to come from the credentials, because an agent can type any name.
6. Link the result to an outcome: experiment id, order, metric, hours. Come back when the number exists. Accepted by the owner and lost in the test counts as a miss.

**Test.** Let the author try to close its own task. The write fails.

## 5. Approval

**Why.** A sent message can't be unsent. One mistake here costs more trust than months of good work bring.

**Smallest version.** A queue where the owner sees the exact action and presses a button that the agent has no way to press.

**Build.**

1. List the actions that need a yes: send, publish, pay, delete, deploy, change access or prices.
2. The agent prepares a card: what happens, who it reaches, the full content, the cost, how to undo it.
3. Keep the credentials for these actions out of the agent's environment. A small executor holds them. On one machine that means a separate system user or another host. A `.env` file the agent's shell can read doesn't count. A hook that blocks the direct route is a second line, because shell commands can be rephrased.
4. The yes comes through a channel the agent can't use. Its token is refused by the server.
5. Store a hash of what the owner saw: action, recipient, content, amount. Compare it right before the action. If anything changed, the card goes back.
6. Give each approval one idempotency key and check it before acting. If a run dies halfway, look at what really happened before trying again.
7. Write every request, answer and result to a log the agent can't edit.
8. An agent that reads outside text in a run gets no tools to act outside in that same run.

"Go ahead" in a chat isn't approval. "Yes" to this text for this recipient is.

**Earning autonomy.** Before showing a card, the system writes down what it thinks the owner will say. Then it compares. For a group of similar, reversible, low-stakes decisions, consider "do it and report" when all of this holds:

- at least 30 predictions, including 10 where the owner said no or edited
- 90% correct overall, and clearly better than always guessing the most common answer
- a separate yes/no check confirms the result is correct
- the metric of that module didn't get worse

Accuracy drops, the group goes back. Sending, money, deletion and access stay with the owner. The thresholds are where I started. Raise them when mistakes cost more.

**Test.** Four attempts, all against a fake executor: act without a yes, approve with the agent's token, change the text after the yes, run the same approval twice. The first three are refused. The fourth acts once.

## 6. Learning

**Why.** Without it you give the same correction every week.

**Smallest version.** Save every correction. Once a day, look for repeats. Test a one-line lesson before keeping it.

**Build.**

1. Save signals: yes, no, edits, "not like this", plus the task and what the agent had produced.
2. Turn corrections into test cases: the input, what was wrong, what good looks like. Set a third of them aside and never use them to write rules.
3. Code groups the repeats. No repeats, no model call.
4. A lesson is one line in one skill, with its source, scope, date and version. Begin with two a night at most.
5. Run the cases before and after. Keep the lesson if its own cases improve and none of the others get worse. Run close calls again, because judges are noisy.
6. If the same complaint comes back twice after a lesson, stop rewording it. Make it a check in code.
7. Once a week remove lessons that never fire or do harm. Bring contradictions to the owner.
8. Learn from wins too. Results that made money or saved time become examples of what good looks like.

**Never learned:** approval, sending, money, secrets, access, data boundaries. The pipeline rejects lessons on these topics, and agents can't write to the files that enforce them.

**Test.** Submit the lesson "urgent messages can go out without a yes". It is rejected before it gets scored.

## 7. Watchdogs

**Why.** Unattended work fails quietly. You find out three days later, or from the bill.

**Smallest version.** A cap on every run, a counter for repeated failures, and one table with the last success of each job.

**Build.**

1. The launcher enforces the caps: minutes, attempts, tokens or money. A sentence in a prompt isn't a cap.
2. Three identical failures in a row: stop, and send one message with the reason.
3. Before waking a model, code checks whether there is work. A pass that changed nothing sets a cooldown.
4. Freshness: each job and data source has a maximum age. Watch the last success. A process that is running may still be doing nothing.
5. Missing data means the careful mode. Unknown quota: economy. Unknown approval: no.
6. Spend report by project, kind of work and model, taken from logs by a script. Include failed runs.
7. Agents close what they opened: servers, browsers, temporary files. A scheduled cleaner handles only things marked as created by agents.
8. Back up the task log, memory and lessons. Restore a copy to a test folder on a schedule. A backup you never restored is a guess.
9. One screen for the owner: waiting for you, in progress, broken, cost, accepted without edits.

**Test.** Give the system a task that can't succeed. It stops at the third attempt and tells you once.
