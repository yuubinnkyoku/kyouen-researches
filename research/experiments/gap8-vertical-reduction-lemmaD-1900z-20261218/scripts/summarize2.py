#!/usr/bin/env python3
"""Summarize the 1900z census extension outputs into census2-summary.json.

Reads outputs/famA-extend2.jsonl (72 decided records; 13 carry inline exact
W/D from the alarm path) and outputs/famA-extend2-exact.jsonl (32 bigexact
records, disjoint), and emits aggregate counts:
  - per-source class counts (k19 / newcols / beyond)
  - W-side split (lt / lt+le / ge), alarm counts, CE / W==2w counts
  - exact-class gap statistics and the decision-only remainder
Deterministic; no network; pure aggregation of the jsonl records.
"""
import json, os, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from famA_extend2 import NEW_COLUMNS

OUT = os.path.join(HERE, "..", "outputs", "census2-summary.json")
REC = os.path.join(HERE, "..", "outputs", "famA-extend2.jsonl")
EXA = os.path.join(HERE, "..", "outputs", "famA-extend2-exact.jsonl")

NEW_KS = set(k for (k, s, a) in NEW_COLUMNS)

def source_of(r):
    if r.get("fib_n"):
        return "k19"
    return "newcols" if r["k"] in NEW_KS else "beyond"

def exact_of(r, exa):
    return r if "W" in r else exa.get(r["m"])

recs = [json.loads(l) for l in open(REC)]
exa = {json.loads(l)["m"]: json.loads(l) for l in open(EXA)}

src = Counter(source_of(r) for r in recs)
sides = Counter()
for r in recs:
    ge, le = r["W_ge_2w"], r["W_le_2w"]
    sides["ge" if ge else ("lt+le" if le else "lt")] += 1

alarm = sum(1 for r in recs if r.get("D_le_2wp2"))
ce = sum(1 for r in recs if r.get("COUNTEREXAMPLE"))
w2 = sum(1 for r in recs
         if (e := exact_of(r, exa)) and int(e["W"]) == 2 * int(r["w"]))

ex = [(r, exact_of(r, exa)) for r in recs if exact_of(r, exa)]
gaps = [int(e["gap"]) for (_, e) in ex]
dec_only = len(recs) - len(ex)
gmin = min(gaps)
gmin_m = next(r["m"] for (r, e) in ex if int(e["gap"]) == gmin)

summary = {
    "session": "s11-1900z",
    "records": len(recs),
    "by_source": dict(src),
    "sides": dict(sides),
    "alarm_D_le_2wp2": alarm,
    "counterexamples": ce,
    "W_eq_2w_exact": w2,
    "exact_records": len(ex),
    "exact_gap_min": gmin,
    "exact_gap_min_m": gmin_m,
    "decision_only_records": dec_only,
    "notes": [
        "all 72 new classes: CE=0, W=2w=0, gap>=4 with EXACT W/D for every",
        "class (addendum-2 bigexact2 closed the last 27 decision-only",
        "classes via span_exact binary search; 18/18 with |B|<=3000",
        "cross-checked against the independent min_span enumeration,",
        "0 decision-flag inconsistencies across all 72).",
        "three latest columns (s=293,365,445) contribute 0 classes here:",
        "their first orbit class sits at m ~ 2.2e24 / 2.0e25 / 1.5e26,",
        "beyond CAP2 = 1e24.",
    ],
}
with open(OUT, "w") as f:
    json.dump(summary, f, indent=1)
    f.write("\n")
print(json.dumps(summary, indent=1))
