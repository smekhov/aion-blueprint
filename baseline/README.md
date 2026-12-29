# Does your AI know you, or is it guessing "yes"?

People show off AI twins with an accuracy figure. If you approve 9 pieces of work out of 10, a rule that always says "he will approve" is 90% accurate and knows nothing.

This script compares your AI's predictions with that rule.

I built it because mine failed. AION predicted 274 of my decisions before I made them and got 91% right. Always guessing "approve" would have scored 92%. The full story: [“Always approve” beat my AI clone](https://alexsmekhov.com/writing/always-approve-beat-my-ai-clone/).

## Use it

Paste this into Claude Code or Codex:

```
Read baseline/README.md in https://github.com/smekhov/aion-blueprint.
Find where my agents wait for my decision. Log a prediction before each one, without showing it to me.
When there are 30 decisions, run baseline.py and show me the report.
```

Or by hand, on my data:

```
python3 baseline.py my-decisions.csv
```

```
Your AI:   249 of 274 (91%)
Baseline:  253 of 274 (92%), always saying "approve"
Luck?      p = 0.54. Only the AI was right 10 times, only the baseline 14 times.

No objection means "approve". Wrong word? Pass --ok.
Objections caught: 10 of 21 (48%)
False alarms:      14
```

It needs Python 3.9+ and nothing else. It makes no network calls.

## Your file

A CSV with a header. `confidence` is optional.

```
predicted,actual,confidence
approve,approve,92
approve,revise,71
```

Save the prediction **before** you decide and don't look at it. A prediction you've seen changes your answer.

## What to look at

- **Baseline.** Your most common answer, repeated every time. If your AI isn't ahead of it, the accuracy figure means nothing.
- **Objections caught.** This is the hard part, and the reason to have a clone. The script takes your most common answer as "no objection". If you mostly send work back, add `--ok approve`.
- **Confidence.** Mine was right 62 times out of 62 when it was at least 90% sure, and 9 times out of 23 below 60%. All 62 were approvals, so it still can't tell you what I'd reject. It may be enough to sort a queue.
- **The bar.** At least 30 cases with 10 objections, 90% right, 80% of objections caught, 10 points above the baseline. If you agree with nearly everything, no AI can clear that last line. That is on purpose: there is too little evidence to hand the decision over. The numbers are my choice, at the top of the script.

Exit code `0` means it passed, `1` means it didn't, `2` means the file or the options are wrong.

## The data

`my-decisions.csv` has my 274 decisions from December 6 to 29, 2026: the prediction, my answer and the confidence. I left out dates, titles and text, so you can recheck the arithmetic but not when each prediction was made. The rows are sorted, so their order says nothing. The model and its instructions changed during that time. It's one person's record and not a controlled study.
