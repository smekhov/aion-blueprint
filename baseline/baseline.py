#!/usr/bin/env python3
"""Does your AI predict a person better than "always give the most common answer"?

  baseline.py decisions.csv              report
  baseline.py decisions.csv --json       the same numbers as JSON
  baseline.py decisions.csv --ok approve which answer means "no objection" (default: the most common one)

The CSV needs the columns predicted and actual. confidence (0-100) is optional.
Exit code 0: it beats the baseline and passes the bar. 1: it doesn't. 2: the file or the options are wrong.
Python 3.9+, no packages, no network.
"""
import argparse
import csv
import json
import sys
from collections import Counter
from math import comb

# The bar I use before a system may decide without me. Change it to fit the cost of a mistake.
MIN_CASES, MIN_OBJECTIONS = 30, 10
MIN_ACCURACY, MIN_CAUGHT, MIN_LEAD = 0.90, 0.80, 0.10
BANDS = ((90, 100), (60, 90), (0, 60))


def load(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        names = reader.fieldnames or []
        if not {"predicted", "actual"} <= set(names):
            raise ValueError("the file needs the columns predicted and actual")
        if len(names) != len(set(names)):
            raise ValueError("a column name appears twice")
        rows = []
        for n, r in enumerate(reader, 2):
            p, a, c = ((r.get(k) or "").strip() for k in ("predicted", "actual", "confidence"))
            if not p or not a:
                raise ValueError(f"line {n}: predicted or actual is empty")
            conf = float(c) if c else None
            if conf is not None and not 0 <= conf <= 100:
                raise ValueError(f"line {n}: confidence must be between 0 and 100")
            rows.append((p, a, conf))
    if not rows:
        raise ValueError("the file has no rows")
    return rows


def sign_test(wins, losses):
    """Exact two-sided McNemar test: could this gap between two predictors be luck?"""
    n = wins + losses
    if not n:
        return 1.0
    return min(1.0, 2 * sum(comb(n, i) for i in range(min(wins, losses) + 1)) / 2 ** n)


def report(rows, ok=None):
    n = len(rows)
    counts = Counter(a for _, a, _ in rows)
    top = max(counts.values())
    tied = sorted(k for k, v in counts.items() if v == top)
    if len(tied) > 1 and ok not in tied:   # the order of rows must not decide the result
        raise ValueError(f"{' and '.join(tied)} are equally common; pass one of them with --ok")
    common = ok if ok in tied else tied[0]
    ok = ok or common
    if ok not in counts:
        raise ValueError(f'nobody answered "{ok}"; the answers are {", ".join(sorted(counts))}')
    right = sum(p == a for p, a, _ in rows)
    objections = [(p, a) for p, a, _ in rows if a != ok]
    out = {
        "cases": n,
        "right": right,
        "accuracy": right / n,
        "baseline_answer": common,
        "baseline_right": counts[common],
        "baseline_accuracy": counts[common] / n,
        # cases where exactly one of the two was right
        "only_ai_right": sum(p == a != common for p, a, _ in rows),
        "only_baseline_right": sum(a == common != p for p, a, _ in rows),
        "ok_answer": ok,
        "objections": len(objections),
        "objections_caught": sum(p == a for p, a in objections),
        "false_alarms": sum(p != ok and a == ok for p, a, _ in rows),
        "by_answer": {k: {"cases": v, "right": sum(p == a == k for p, a, _ in rows)} for k, v in counts.most_common()},
        "by_confidence": [],
    }
    out["p_value"] = sign_test(out["only_ai_right"], out["only_baseline_right"])
    for low, high in BANDS:
        band = [(p, a) for p, a, c in rows if c is not None and low <= c and (c < high or high == 100)]
        if band:
            out["by_confidence"].append({"from": low, "to": high, "cases": len(band), "right": sum(p == a for p, a in band)})
    caught = out["objections_caught"] / len(objections) if objections else 0
    out["bar"] = {
        f"at least {MIN_CASES} cases": n >= MIN_CASES,
        f"at least {MIN_OBJECTIONS} objections": len(objections) >= MIN_OBJECTIONS,
        f"{MIN_ACCURACY:.0%} right overall": out["accuracy"] >= MIN_ACCURACY,
        f"{MIN_CAUGHT:.0%} of objections caught": caught >= MIN_CAUGHT,
        f"{MIN_LEAD * 100:.0f} points above the baseline": out["accuracy"] - out["baseline_accuracy"] >= MIN_LEAD - 1e-9,
    }
    out["passed"] = all(out["bar"].values())
    return out


def show(r):
    pct = lambda a, b: f"{a} of {b} ({a / b:.0%})" if b else "none"
    print(f"Your AI:   {pct(r['right'], r['cases'])}")
    print(f"Baseline:  {pct(r['baseline_right'], r['cases'])}, always saying \"{r['baseline_answer']}\"")
    print(f"Luck?      p = {r['p_value']:.2f}. Only the AI was right {r['only_ai_right']} times, "
          f"only the baseline {r['only_baseline_right']} times.")
    print(f"\nNo objection means \"{r['ok_answer']}\". Wrong word? Pass --ok.")
    print(f"Objections caught: {pct(r['objections_caught'], r['objections'])}")
    print(f"False alarms:      {r['false_alarms']}")
    print("\nBy answer")
    for k, v in r["by_answer"].items():
        print(f"  {k:<12} {pct(v['right'], v['cases'])}")
    if r["by_confidence"]:
        print("\nBy stated confidence")
        for b in r["by_confidence"]:
            name = f"{b['from']} or more" if b["to"] == 100 else f"below {b['to']}" if not b["from"] else f"{b['from']} to {b['to'] - 1}"
            print(f"  {name:<12} {pct(b['right'], b['cases'])}")
    print("\nReady to decide without you?")
    for k, v in r["bar"].items():
        print(f"  {'yes' if v else 'NO ':<4} {k}")
    print(f"\n{'Passed.' if r['passed'] else 'Not yet. Keep the decision with the person.'}")


def main():
    ap = argparse.ArgumentParser(description="Compare an AI's predictions of a person with the most common answer.")
    ap.add_argument("file")
    ap.add_argument("--ok", help='the answer that means "no objection"')
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    try:
        r = report(load(a.file), a.ok)
    except (OSError, ValueError, csv.Error) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    if a.json:
        print(json.dumps(r, indent=2, ensure_ascii=False))
    else:
        show(r)
    return 0 if r["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
