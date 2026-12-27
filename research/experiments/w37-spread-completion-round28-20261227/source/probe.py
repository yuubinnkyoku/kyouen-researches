#!/usr/bin/env python3
"""Round28 probe: validate explicit a24 sides and inspect spread-completion candidates.
Scratch-only; reads tracked inputs read-only."""
from __future__ import annotations
import json, sys, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]  # scratch/spread-completion-round28/source -> repo root
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane
sys.path.insert(0, str(ROOT / "research/experiments/w37-quotient-exact-20261206"))
import quotient as Q

T25 = ROOT / "research/experiments/w37-trades25-20261226/output"

def main():
    t0=time.time()
    geom = wplane.build(7)
    lines = [tuple(sorted(L)) for L in geom["iso_lines"]]
    pts, raw = Q.geometry(7)
    qlines = [tuple(sorted(L)) for L in raw]
    print("wplane lines == quotient lines (order-sensitive):", lines == qlines)
    print("as sets equal:", set(lines) == set(qlines), "distinct:", len(set(lines)))
    # incidence masks
    line_mask = []
    for L in lines:
        m = 0
        for p in L: m |= 1 << p
        line_mask.append(m)
    allp = (1 << 400) - 1
    # skew matrix via disjoint masks: pairwise line intersection <=1 asserted
    inter_gt1 = 0
    for i in range(400):
        for j in range(i+1,400):
            c = (line_mask[i] & line_mask[j]).bit_count()
            if c > 1: inter_gt1 += 1
    print("line pairs with >1 common point:", inter_gt1)
    inputs = {
        "first": T25 / "a24_normalized_hint.json",
        "second": T25 / "a24_second_trade.json",
    }
    for name, path in inputs.items():
        d = json.loads(path.read_text())
        A, R = sorted(d["A"]), sorted(d["R"])
        print("=" * 70)
        print(name, "A", len(A), "R", len(R), "disjoint", not(set(A)&set(R)))
        for side, S in (("A", A), ("R", R)):
            inc = [0]*400
            for li in S:
                for p in lines[li]: inc[p] += 1
            print(f"  side {side}: incidence hist {dict(sorted(Counter(inc).items()))}")
            # pairwise skew of side lines
            bad = 0
            for i in range(len(S)):
                for j in range(i+1,len(S)):
                    if line_mask[S[i]] & line_mask[S[j]]: bad += 1
            print("    intersecting pairs inside side:", bad)
            support_mask = 0
            for p in range(400):
                if inc[p]: support_mask |= 1 << p
            rem = allp ^ support_mask
            rem_pts = [p for p in range(400) if rem >> p & 1]
            print(f"    support points {400-len(rem_pts)}, remaining {len(rem_pts)}")
            # candidate lines: disjoint from all side lines
            cand = [li for li in range(400) if li not in set(S) and all(not(line_mask[li] & line_mask[s]) for s in S)]
            print(f"    candidate lines skew to all {len(S)} side lines: {len(cand)}")
            # all candidates should lie inside rem
            assert all((line_mask[li] & ~rem) == 0 for li in cand)
            deg = Counter()
            for p in rem_pts:
                deg[sum(1 for li in cand if line_mask[li] >> p & 1)] += 1
            print("    remaining-point candidate degree histogram:", dict(sorted(deg.items())))
            # candidate pairwise intersection graph stats: each candidate has8 points, degrees etc.
            # Number of candidates through each point; also candidate-candidate intersections
            # build point-> candidates
            p2c = {p: [li for li in cand if line_mask[li] >> p & 1] for p in rem_pts}
            # simple propagation: points with degree1 force candidate
            forced=set()
            changed=True
            while changed:
                changed=False
                for p in rem_pts:
                    opts=[li for li in p2c[p] if li not in forced]  # not quite; should exclude candidates meeting forced
                # skip propagation, just report raw
                break
            # Candidate intersection counts: how many other candidates each candidate meets in rem?
            meet = {li: sum((line_mask[li] & line_mask[lj]).bit_count() for lj in cand if lj != li) for li in cand}
            print("    candidate intersects (weighted by common points) histogram:", dict(sorted(Counter(meet.values()).items())))
    print("elapsed", round(time.time()-t0,2))

if __name__ == "__main__":
    main()
