"""W76 extra: maximality of each witness against single-point addition, plus
blocking-edge counts and file provenance hashes."""
from __future__ import annotations
import hashlib, json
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
edges = [tuple(map(int, line.split())) for line in EDGES.read_text().splitlines()]
# point -> indices of edges containing it (for counting multiplicities correctly)
inc = [list() for _ in range(P)]
for idx, q in enumerate(edges):
    for x in q:
        inc[x].append(idx)

def classify(pts):
    out = {}
    for i in range(1, H + 1):
        lo, hi = i in pts, (P - i) in pts
        out[i] = "B" if lo and hi else "N" if not lo and not hi else "L" if lo else "H"
    return out

res = {}
for k in sorted(SOURCES):
    path = SOURCES[k]
    raw = path.read_bytes()
    pts = set(map(int, raw.split()))
    kinds = classify(pts)
    complement = sorted(set(range(P)) - pts)
    # missing point counts: edges with exactly 3 points in witness
    missing_count = Counter()
    exact_counts = Counter()
    for q in edges:
        c = sum(1 for x in q if x in pts)
        exact_counts[c] += 1
        if c == 3:
            m = [x for x in q if x not in pts][0]
            missing_count[m] += 1
    blocked = set(missing_count)
    unblocked = sorted(set(complement) - blocked)
    # also count blocked complement points that are omitted sides vs empty pair points
    empty_pts = {x for i, v in kinds.items() if v == "N" for x in (i, P - i)}
    blocked_empty = len(blocked & empty_pts)
    unblocked_empty = sorted(empty_pts - blocked)
    res[k] = {
        "source": str(path.relative_to(ROOT)),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "size": len(pts),
        "edges_exact_in_witness": exact_counts.get(4, 0),
        "edges_with_3_in_witness": exact_counts.get(3, 0),
        "edges_with_2_in_witness": exact_counts.get(2, 0),
        "complement_size": len(complement),
        "blocked_complement_points": len(blocked),
        "unblocked_complement_points": len(unblocked),
        "unblocked_list": unblocked[:20],
        "blocked_empty_pair_points_of_6": blocked_empty,
        "unblocked_empty_pair_points": unblocked_empty,
        "max_blocking_multiplicity": max(missing_count.values()),
        "median_blocking_multiplicity": sorted(missing_count.values())[len(missing_count)//2],
        "min_blocking_multiplicity": min(missing_count.values()),
    }
(OUT / "more_analysis.json").write_text(json.dumps(res, indent=2) + "\n")
for k, v in res.items():
    print(k, "in", v["edges_exact_in_witness"], "3in", v["edges_with_3_in_witness"],
          "blocked", v["blocked_complement_points"], "/", v["complement_size"],
          "unblocked", v["unblocked_complement_points"],
          "blocked_empty", v["blocked_empty_pair_points_of_6"],
          "mult med/min/max", v["median_blocking_multiplicity"], v["min_blocking_multiplicity"], v["max_blocking_multiplicity"])
