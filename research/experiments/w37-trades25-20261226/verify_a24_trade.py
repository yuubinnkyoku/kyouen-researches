#!/usr/bin/env python3
"""Independently verify the explicit indecomposable size-24 trade and
catalog applicability (round7)."""
from __future__ import annotations

import gzip
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane  # noqa: E402


def main():
    lines = wplane.build(7)["iso_lines"]
    d = json.loads((HERE / "output/a24_normalized_hint.json").read_text())
    A, R = d["A"], d["R"]
    assert len(A) == len(R) == 24 and 0 in A and not (set(A) & set(R))
    incA = [sum(1 for li in A if p in lines[li]) for p in range(400)]
    incR = [sum(1 for li in R if p in lines[li]) for p in range(400)]
    assert incA == incR
    hist = {str(k): v for k, v in sorted(Counter(incA).items())}
    assert hist == {"0": 208, "1": 192}
    support = [p for p in range(400) if incA[p]]
    assert len(support) == 192
    for S in (A, R):
        for i in range(len(S)):
            for j in range(i + 1, len(S)):
                assert not (set(lines[S[i]]) & set(lines[S[j]]))
    adjA = [set() for _ in range(24)]
    adjR = [set() for _ in range(24)]
    for q in support:
        ai = next(i for i, li in enumerate(A) if q in lines[li])
        rj = next(j for j, li in enumerate(R) if q in lines[li])
        assert rj not in adjA[ai]
        adjA[ai].add(rj)
        adjR[rj].add(ai)
    assert all(len(x) == 8 for x in adjA + adjR)
    seenA, seenR = set(), set()
    comps = []
    for st in range(24):
        if st in seenA:
            continue
        stack = [("A", st)]
        ca = cr = 0
        while stack:
            side, u = stack.pop()
            if side == "A":
                if u in seenA:
                    continue
                seenA.add(u)
                ca += 1
                for v in adjA[u]:
                    if v not in seenR:
                        stack.append(("R", v))
            else:
                if u in seenR:
                    continue
                seenR.add(u)
                cr += 1
                for v in adjR[u]:
                    if v not in seenA:
                        stack.append(("A", v))
        assert ca == cr
        comps.append([ca, cr])
    assert len(comps) == 1 and comps[0] == [24, 24]
    # Catalog applicability
    base = ROOT / "research/experiments/w37-invariant-m4-census-20261226/output"
    sources = {}
    for name, fn in [("p5", "p5_02_c_covers"), ("p3_00", "p3_00_c_covers"), ("p3_01", "p3_01_c_covers"), ("B", "B_pseudo_milp_covers"), ("C", "C_outer_milp_covers")]:
        with gzip.open(base / (fn + ".tsv.gz"), "rt") as f:
            h = f.readline().split("\t")
            mi = h.index("mask_hex")
            sources[name] = [int(l.split("\t")[mi], 16) for l in f if l.strip()]
    full = (1 << 400) - 1
    zf = json.loads((ROOT / "research/experiments/w37-zero-fixed-involution-20261226/output/B_pseudo_zero_fixed_parent.json").read_text())
    zc = sum(1 << i for i in zf["lines"])
    sources["zeroC"] = [zc]
    sources["zeroD"] = [full ^ zc]
    for name in ("B", "C"):
        arr = sources[name]
        sources[name] = list(dict.fromkeys(arr + [full ^ m for m in arr]))
    known = set().union(*(set(v) for v in sources.values()))
    Am = sum(1 << li for li in A)
    Rm = sum(1 << li for li in R)
    applicable = []
    for src, arr in sources.items():
        for k, C in enumerate(arr):
            if (C & Rm) == Rm and (C & Am) == 0:
                applicable.append([src, k, "R_in_remove_to_A_add"])
            elif (C & Am) == Am and (C & Rm) == 0:
                applicable.append([src, k, "A_in_remove_to_R_add"])
    assert len(applicable) == 0
    out = dict(A=A, R=R, a=24, disjoint=True, incidence_hist=hist, common_support_points=len(support),
               each_side_partial_spread=True, bipartite_degrees=8, edges=192,
               connected_component_sizes=comps, indecomposable=True,
               catalog_union=len(known), catalog_applicable=applicable)
    (HERE / "output/a24_verification.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: v for k, v in out.items() if k != "A" and k != "R"}, indent=1))
    print("wrote output/a24_verification.json")


if __name__ == "__main__":
    main()
