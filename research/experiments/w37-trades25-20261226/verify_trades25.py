#!/usr/bin/env python3
"""Derive and verify the three indecomposable size-25 incidence trades.

Input: the exhaustive p5_02-invariant 872 m4 covers in the tracked round-4
census (read-only). Geometry: wplane.build(7). A cover pair with intersection
175 has equal-size difference sides P,N of 25 lines. We verify that both sides
are partial spreads on the same 200 points and that the bipartite incidence
graph is one connected 8-regular component on 25+25 vertices.
"""
from __future__ import annotations

import gzip
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane  # noqa: E402

P5 = ROOT / "research/experiments/w37-invariant-m4-census-20261226/output/p5_02_c_covers.tsv.gz"


def main():
    geom = wplane.build(7)
    lines = [tuple(sorted(L)) for L in geom["iso_lines"]]
    with gzip.open(P5, "rt") as f:
        hdr = f.readline().split("\t")
        mi = hdr.index("mask_hex")
        rows = [line.split("\t") for line in f if line.strip()]
    M = [int(r[mi], 16) for r in rows]
    assert len(M) == len(set(M)) == 872
    classes = {}
    intersection_hist = Counter()
    for i in range(len(M)):
        for j in range(i + 1, len(M)):
            s = (M[i] & M[j]).bit_count()
            intersection_hist[s] += 1
            if s == 175:
                P, N = M[i] & ~M[j], M[j] & ~M[i]
                key = (P, N) if P < N else (N, P)
                classes.setdefault(key, []).append((i, j))
    assert intersection_hist[175] == 106 and len(classes) == 3
    # Minimum positive intersection is 25 (a=175 trade), maximum is 175
    # (the smallest difference trades a=25).
    assert min(s for s in intersection_hist if s > 0) == 25
    assert max(intersection_hist) == 175
    out = []
    for ti, (key, pairs) in enumerate(classes.items()):
        Pm, Nm = key
        P = [li for li in range(400) if Pm >> li & 1]
        N = [li for li in range(400) if Nm >> li & 1]
        assert len(P) == len(N) == 25 and not (set(P) & set(N))
        incP, incN = [0] * 400, [0] * 400
        for li in P:
            for q in lines[li]:
                incP[q] += 1
        for li in N:
            for q in lines[li]:
                incN[q] += 1
        assert incP == incN and set(incP) == {0, 1}
        # Within one side no two lines meet: partial spread on support.
        for S in (P, N):
            for ai in range(len(S)):
                for bj in range(ai + 1, len(S)):
                    assert not (set(lines[S[ai]]) & set(lines[S[bj]]))
        support = [q for q in range(400) if incP[q]]
        assert len(support) == 200
        # Bipartite P-vs-N graph, one edge per covered point (8-reg, simple).
        adjP = [set() for _ in range(25)]
        adjN = [set() for _ in range(25)]
        for q in support:
            a = next(i for i, li in enumerate(P) if q in lines[li])
            b = next(j for j, li in enumerate(N) if q in lines[li])
            assert b not in adjP[a]
            adjP[a].add(b)
            adjN[b].add(a)
        assert all(len(s) == 8 for s in adjP + adjN)
        seenP, seenN = set(), set()
        comp_sizes = []
        for start in range(25):
            if start in seenP:
                continue
            stack = [("P", start)]
            cp = cn = 0
            while stack:
                side, u = stack.pop()
                if side == "P":
                    if u in seenP:
                        continue
                    seenP.add(u)
                    cp += 1
                    for v in adjP[u]:
                        if v not in seenN:
                            stack.append(("N", v))
                else:
                    if u in seenN:
                        continue
                    seenN.add(u)
                    cn += 1
                    for v in adjN[u]:
                        if v not in seenP:
                            stack.append(("P", v))
            assert cp == cn
            comp_sizes.append(cp + cn)
        assert seenP == set(range(25)) and seenN == set(range(25))
        i, j = pairs[0]
        direct = (M[i] & ~M[j]) == Pm
        repN, repP = (j, i) if direct else (i, j)
        assert (M[repN] & Nm) == Nm and (M[repN] & Pm) == 0
        assert (M[repP] & Pm) == Pm and (M[repP] & Nm) == 0
        assert ((M[repN] ^ Nm) | Pm) == M[repP]
        h = lambda S: hashlib.sha256(json.dumps(S).encode()).hexdigest()
        out.append(dict(
            trade=ti, P_lines=P, N_lines=N, support_points=support,
            P_sha256=h(P), N_sha256=h(N), pairs_count=len(pairs),
            representative_cover_containing_N_excluding_P=repN,
            representative_cover_containing_P_excluding_N=repP,
            all_pairs=pairs, P_partial_spread=True, N_partial_spread=True,
            common_point_incidence={str(k): v for k, v in sorted(Counter(incP).items())},
            bipartite_components_sizes=sorted(comp_sizes),
            bipartite_vertices_each_side=25, bipartite_edges_points=200,
            degree=8, indecomposable=len(comp_sizes) == 1,
        ))
        print(f"trade {ti}: pairs={len(pairs)}, N-endpoint={repN}, P-endpoint={repP}, "
              f"support=200 points once each, bipartite K-component sizes={sorted(comp_sizes)}")
    assert [t["pairs_count"] for t in out] == [52, 52, 2]
    assert all(t["indecomposable"] for t in out)
    (HERE / "output/trades25_verified.json").write_text(json.dumps(out, indent=1) + "\n")
    print("wrote output/trades25_verified.json")


if __name__ == "__main__":
    main()
