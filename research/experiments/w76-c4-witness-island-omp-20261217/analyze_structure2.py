"""Additional witness structure metrics for W76: canonical baseline diff,
complement decomposition, empty-pair blocking role, and lift-to-equality tests."""
from __future__ import annotations
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
EXP = ROOT / "research/experiments"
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
# distinct point labels on the modular parabola; identical to the W64 edge list
edges = [tuple(map(int, line.split())) for line in EDGES.read_text().splitlines()]

def classify(pts):
    kinds = {}
    for i in range(1, H + 1):
        lo, hi = i in pts, (P - i) in pts
        kinds[i] = "B" if lo and hi else "N" if not lo and not hi else "L" if lo else "H"
    return kinds

# incident edges per point, for fast lift checks
incident = [[] for _ in range(P)]
for q in edges:
    for x in q:
        incident[x].append(q)

out = {}
for k in sorted(SOURCES):
    pts = set(map(int, SOURCES[k].read_text().split()))
    kinds = classify(pts)
    d = H - k
    B = [i for i, v in kinds.items() if v == "B"]
    N = sorted(i for i, v in kinds.items() if v == "N")
    assert B == [d] and len(N) == 3
    # canonical class baseline: same d, same N, all remaining pairs L
    baseline = {0, d, P - d}
    for i in range(1, H + 1):
        if i in N or i == d:
            continue
        baseline.add(i)
    # complement relative to whole parabola Q_p (P points)
    complement = set(range(P)) - pts
    # near-forbidden quadruples: edges with exactly 3 points in witness
    near = Counter()
    for q in edges:
        cnt = sum(1 for x in q if x in pts)
        if cnt == 3:
            missing = [x for x in q if x not in pts][0]
            pair = missing if missing <= H else P - missing
            near["empty_pair" if kinds[pair] == "N" else "omitted_side"] += 1
    # lift tests: assign each of 3 empty pairs one of {none, L, H} (3^3=27)
    # safety = no edge fully contained in pts | added
    safe_assign = []
    full_lift_safe = 0
    single_fill_safe = 0
    # precompute edges incident to each empty pair's two points, dedup per test
    for code in range(27):
        assign = []
        t = code
        for e in N:
            c = t % 3; t //= 3
            if c == 1: assign.append(e)       # L
            elif c == 2: assign.append(P - e) # H
        add = set(assign)
        test = pts | add
        bad = False
        for a in add:
            for q in incident[a]:
                if all(x in test for x in q):
                    bad = True; break
            if bad: break
        if not bad:
            safe_assign.append((code, sorted(add)))
        if len(add) == 3:
            if not bad: full_lift_safe += 1
        if len(add) == 1:
            if not bad: single_fill_safe += 1
    out[k] = {
        "d": d, "complete_pair": d,
        "empty_pairs": N,
        "empty_k_coords": [H - e for e in N],
        "empty_r_coords": [P - 2 * e for e in N],
        "n_H": sum(1 for v in kinds.values() if v == "H"),
        "n_L": sum(1 for v in kinds.values() if v == "L"),
        "baseline_symdiff": len(pts ^ baseline),
        "complement_size": len(complement),
        "complement_from_empty_pairs": 2 * len(N),
        "complement_from_omitted_sides": (H - 1 - len(N)) + 0,  # h-4 pairs
        "near_forbidden": dict(near),
        "safe_assignments_of_27": len(safe_assign),
        "single_empty_pair_fill_safe_of_6": single_fill_safe,
        "full_lift_safe_of_8": full_lift_safe,
        "safe_assignments": safe_assign,
    }

(Path(__file__).resolve().parent / "output/structure2.json").write_text(json.dumps(out, indent=2) + "\n")
for k, v in out.items():
    print(f"k={k} d={v['d']} N={v['empty_pairs']} kcoord={v['empty_k_coords']} "
          f"H={v['n_H']} L={v['n_L']} base_diff={v['baseline_symdiff']} "
          f"near={v['near_forbidden']} safe27={v['safe_assignments_of_27']} "
          f"single6={v['single_empty_pair_fill_safe_of_6']} lift8={v['full_lift_safe_of_8']}")
