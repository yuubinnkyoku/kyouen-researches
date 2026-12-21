"""W76 extra structural metrics: pairwise intersection matrix, per-empty-point
blocking counts, summary stats, never-used points."""
from __future__ import annotations
import json, math, statistics
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
EXP = ROOT / "research/experiments"
OUT = Path(__file__).resolve().parent / "output"
P, H = 2207, 1103
EDGES = EXP / "w64-c4-encoding-independence-omp-20261213/edges_2207.txt"
SOURCES = {
    7: EXP / "w74-c4-k44-sat-repro-omp-20261216/output/final-k7-d1096-cadical195-b1000000/witness_points.txt",
    8: EXP / "w74-c4-k44-sat-repro-omp-20261216/output/w74fresh-k8-d1095-cadical195-b1000000/witness_points.txt",
    9: EXP / "w65-c4-unknown-1m-complete-20261215/scratch/witness_d1094.txt",
    41: EXP / "w74-c4-k44-sat-repro-omp-20261216/output/w74fresh-k41-d1062-cadical195-b1000000/witness_points.txt",
    42: EXP / "w65-c4-unknown-1m-complete-20261215/scratch/witness_d1061.txt",
    43: EXP / "w74-c4-k44-sat-repro-omp-20261216/output/w74fresh-k43-d1060-cadical195-b1000000/witness_points.txt",
    44: EXP / "w74-c4-k44-sat-repro-omp-20261216/output/final-k44-d1059-cadical195-b1000000/witness_points.txt",
}
ks = sorted(SOURCES)
pts = {k: set(map(int, SOURCES[k].read_text().split())) for k in ks}
for k in ks:
    assert len(pts[k]) == 1102 and 0 in pts[k]

def kind_map(S):
    out = {}
    for i in range(1, H + 1):
        lo, hi = i in S, (P - i) in S
        out[i] = "B" if lo and hi else "N" if not lo and not hi else "L" if lo else "H"
    return out
kinds = {k: kind_map(pts[k]) for k in ks}

# pairwise intersection matrix and summary
inter = {}
for i, a in enumerate(ks):
    for b in ks[i + 1:]:
        inter[f"{a}-{b}"] = len(pts[a] & pts[b])
vals = list(inter.values())
same_choice = {}
for i, a in enumerate(ks):
    for b in ks[i + 1:]:
        same_choice[f"{a}-{b}"] = sum(1 for p in range(1, H + 1)
                                      if kinds[a][p] == kinds[b][p] and kinds[a][p] in ("L", "H"))
common = sorted(set.intersection(*[pts[k] for k in ks]))
union = set.union(*[pts[k] for k in ks])
never = sorted(set(range(P)) - union)

# per empty-point blocking count: number of forbidden quadruples completed by adding that point
edges = [tuple(map(int, line.split())) for line in EDGES.read_text().splitlines()]
block = {}
for k in ks:
    S = pts[k]
    N = sorted(i for i, v in kinds[k].items() if v == "N")
    rows = []
    for e in N:
        for x in (e, P - e):
            cnt = 0
            for q in edges:
                if x in q and all(y in S for y in q if y != x):
                    cnt += 1
            rows.append({"pair": e, "point": x, "side": "L" if x == e else "H", "blocking_edges": cnt})
    block[k] = rows

summary = {
    "n_pairs": len(vals),
    "intersection": {
        "mean": statistics.mean(vals), "median": statistics.median(vals),
        "stdev": statistics.pstdev(vals), "min": min(vals), "max": max(vals),
        "min_pair": min(inter, key=inter.get), "max_pair": max(inter, key=inter.get),
    },
    "same_LH_choice": {
        "mean": statistics.mean(same_choice.values()),
        "min": min(same_choice.values()), "max": max(same_choice.values()),
        "note": "same L/H label on pairs that are L/H in both witnesses",
    },
    "common_points_all_7": common,
    "common_count": len(common),
    "never_used_count": len(never),
    "never_used_points": never,
    "union_size": len(union),
    "null_reference": {
        "expected_intersection_fixed_size": 1102 * 1102 / P,
        "expected_common_nonzero": (P - 1) * (1101 / (P - 1)) ** 7,
        "expected_never_used_nonzero": (P - 1) * (1 - 1101 / (P - 1)) ** 7,
    },
}
out = {"intersection": inter, "same_LH_choice": same_choice,
       "blocking_by_empty_point": block, "summary": summary}
(OUT / "extra_analysis.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
print(json.dumps(summary, indent=2))
for k in ks:
    print("k", k, [(r["point"], r["blocking_edges"]) for r in block[k]])
