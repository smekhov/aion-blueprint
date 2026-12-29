# AION Blueprint

The architecture I'm building AION on, the AI system I use to launch and run my own projects. Written for your agent, so it can build the same thing with you or find what your current setup is missing.

## Use it

Open Claude Code, Codex or any coding agent in the folder where your agents live. An empty folder works too. Paste this:

```
Read AION.md in https://github.com/smekhov/aion-blueprint and follow it.
Start read-only. Score my setup, show me the gaps, then wait for my yes.
```

No setup yet? It starts with a few questions and builds the smallest version that works.
Already have one? It scores it out of 28 and starts with the gap that matters most. It extends what you have. No rewrite.

## What's inside

| File | What it does |
|---|---|
| [AION.md](AION.md) | Entry point. Two modes, the phases and the points where the agent stops and asks you |
| [AUDIT.md](AUDIT.md) | 28 yes/no checks across 7 layers. Each one needs evidence |
| [LAYERS.md](LAYERS.md) | How to build each layer: smallest version, data, build steps, test |
| [LESSONS.md](LESSONS.md) | What broke in my system and the rule that follows from it |
| [NEXT.md](NEXT.md) | For systems that already score well: how it improves itself |
| [clone/](clone) | A clone of you that reviews what your agents send you. Runs on your own logs |
| [baseline/](baseline) | Checks whether an AI that predicts you beats always guessing your most common answer. My own 274 decisions included |
| [images/](images) | The seven layers as pictures |

## The seven layers

1. **Brain.** Goals, one task log, and what to do next.
2. **Memory.** The right context for this task and nothing else.
3. **Team.** Few roles, many skills, a model picked per job.
4. **Proof.** The agent that did the work can't call it done.
5. **Approval.** Nothing gets sent or paid without your yes.
6. **Learning.** Your corrections become rules that were tested first.
7. **Watchdogs.** Limits, stuck jobs, stale data, cost.

This is the target design. My own system runs on parts of it and doesn't pass all 28 checks yet.

There's no AION code here. My system is wired to my accounts and my machine, so copying it wouldn't help you. The design, the checks and the mistakes do transfer. The numbers come from one person's system and nobody has verified them independently.

Alexander Smekhov, [@alexsmekhov](https://x.com/alexsmekhov)
