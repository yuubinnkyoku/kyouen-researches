#!/usr/bin/env python3
"""Export plain-text geometry and job inputs for the independent C++ checker.

Targets are the four explicit a24 sides read from tracked files. Controls are
24-subsets of tracked full spreads (round6 spread-pack witness catalogue),
chosen with the same deterministic RNG as census.py; C++ only consumes the
resulting integer base24 lists (it re-derives candidates/completions itself).
"""
from __future__ import annotations
import json, random, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRATCH = HERE.parent
ROOT = HERE.parents[2]
RESULTS = SCRATCH / "results"
T25 = ROOT / "research/experiments/w37-trades25-20261226/output"
SPREADPACK = ROOT / "research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json"
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane


def main():
    lines = [tuple(sorted(L)) for L in wplane.build(7)["iso_lines"]]
    lm = [sum(1 << p for p in L) for L in lines]
    jobs = []
    for tname, fn in (("first", "a24_normalized_hint.json"), ("second", "a24_second_trade.json")):
        d = json.loads((T25 / fn).read_text())
        for s in ("A", "R"):
            jobs.append((f"TARGET_{tname}_{s}", list(map(int, d[s]))))
    data = json.loads(SPREADPACK.read_text())
    spreads = data["spreads"]
    rng = random.Random(28)
    chosen = []
    seen = set()
    for _ in range(500):
        si = rng.randrange(len(spreads))
        sub = sorted(rng.sample(spreads[si], 24))
        Sset = set(sub)
        cand = [li for li in range(400) if li not in Sset and
                all((lm[li] & lm[s]) == 0 for s in sub)]
        if 26 <= len(cand) <= 32 and len(cand) not in seen:
            chosen.append((f"CONTROL_cand{len(cand)}_spread{si}", sub))
            seen.add(len(cand))
        if seen >= {26, 28, 30, 32}:
            break
    jobs.extend(chosen)
    with open(RESULTS / "jobs_input.txt", "w", newline="\n") as f:
        f.write(f"{400} {400} {len(jobs)}\n")
        for label, arr in jobs:
            f.write(f"{label} {len(arr)} " + " ".join(map(str, arr)) + "\n")
    print("wrote", RESULTS / "jobs_input.txt", [(l, len(a)) for l, a in jobs])


if __name__ == "__main__":
    main()
