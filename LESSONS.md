# What broke, and the rule that follows

These come from one person's system: one laptop, one small server, model subscriptions, late 2026. The numbers are my own logs. Take the failure modes and measure the sizes yourself. The right column is the rule I'd start with. Not all of them are fully enforced in my system yet.

During an audit, look for each of these.

## Work

| What happened | The rule |
|---|---|
| The same task was picked up 166 times in 2.3 hours. It had a goal for next week and no start date | A task that comes back unchanged gets a cooldown: 20 minutes, 2 hours, 6 hours, a day. Tasks have a start date |
| 323 passes in one evening moved nothing forward | Progress means a finished check or a changed status. Three identical failures stop the job |
| Two agents edited the same file | Agents claim work before touching shared code |
| Work died in closed windows | A regular pass over silent sessions: finish it or ask |
| Scheduled jobs looked alive and did nothing after the laptop slept | Watch the last success instead of the process |
| A data source went stale and agents kept drawing conclusions from it | Every source has a maximum age |
| Agents left 62 phone simulators behind, 111 GB, and the disk filled up | Clean up after yourself, plus an hourly cleaner |

## Cost

| What happened | The rule |
|---|---|
| 61% of everything read went to calls with more than 150,000 tokens of context | A context pack per task, with a cap |
| Agents woke up on schedule, read everything and found nothing to do | Code checks for work first |
| The quota regulator had no data and switched to full speed | No data means economy mode |

## Quality

| What happened | The rule |
|---|---|
| Twenty roles brought waiting and lost context | Six roles, and the rest moved into skills |
| 23 of 37 proposed lessons were rejected: they made another case worse, improved nothing or loosened a safety rule | No lesson goes in without a before and after |
| The same answer got a 3 and a 4 from the same judge in one night | Close calls run again, with a second judge on another model |
| Written rules about buttons and screens kept being ignored | A script checks the screen and blocks the release |
| Five agents kept five versions of my preferences | One source, the rest is rebuilt from it |

## Trust

| What happened | The rule |
|---|---|
| An agent took "ok, go" on a general question as permission to send | A yes counts only for the exact text and recipient |
| The system guessed 89% of my answers on 263 live decisions. Always guessing yes would have scored 90% | Accuracy counts only against that baseline, and noes and edits are scored separately. No autonomy yet |

## Don't start with

- a big team of agents
- a graph of agents that looks good and changes nothing
- a vector database for a hundred notes
- a sixth system next to the five you already have
- autonomy before anything measures accuracy
