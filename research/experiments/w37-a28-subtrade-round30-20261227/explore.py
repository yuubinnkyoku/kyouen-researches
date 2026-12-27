#!/usr/bin/env python3
"""Exploratory exact structure of the tracked a=28 trade for subtrade testing.

Reads only tracked a28_trade.json and the tracked geometry verifier (read-only).
Writes only into scratch/a28-subtrade-round30.
"""
from __future__ import annotations
import itertools
import json
import sys
import time
from collections import Counter, deque
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import geom30

TRACKED_COMMON_DIR = ROOT / "research/experiments/w37-drat-a20-round29-20261227"
TRADE_PATH = ROOT / "research/experiments/w37-trades25-20261226/output/a28_trade.json"


def incidence_vector(line_ids, lines):
    v = [0] * 400
    for li in line_ids:
        for p in lines[li]:
            v[p] += 1
    return v


def main():
    t0 = time.time()
    geo = geom30.build()
    lines = geo["lines"]
    trade = json.loads(TRADE_PATH.read_text())
    A, R = sorted(trade["A"]), sorted(trade["R"])
    assert len(A) == len(R) == 28 and not (set(A) & set(R))
    assert all(0 <= x < 400 for x in A + R)
    incA = incidence_vector(A, lines)
    incR = incidence_vector(R, lines)
    assert incA == incR
    hist = dict(sorted(Counter(incA).items()))
    print("clean-room geometry: points", len(geo["pts"]), "lines", len(lines))
    print("A size", len(A), "R size", len(R), "hist", hist)

    # Cross-check against an unchanged copy of tracked common.py placed in
    # this scratch dir (its ROOT=HERE.parents[1] assumes that location).
    try:
        import common as tracked_common
        tp, tl, tt, _ = tracked_common.get_geom()
        eq = {
            "points": [list(p) for p in geo["pts"]] == [list(p) for p in tp],
            "lines": [list(L) for L in lines] == [list(L) for L in tl],
            "through": geo["through"] == tt,
        }
        print("tracked common equality", eq)
        assert all(eq.values())
        tv = tracked_common.verify(A, R, lines)
        print("tracked verify ok", tv["ok"], "n2", tv["n2"], "indecomposable", tv["indecomposable"],
              "components", tv["component_sizes"], "bipartite_edges", tv["bipartite_edges"])
        print("gamma_A_degrees", Counter(tv["gamma_A_degrees_sorted"]))
        print("gamma_R_degrees", Counter(tv["gamma_R_degrees_sorted"]))
    except Exception as exc:  # pragma: no cover
        print("tracked common import/verify failed:", repr(exc))
        raise

    # For each point determine the involved A and R lines.
    Apos = {li: i for i, li in enumerate(A)}
    Rpos = {li: j for j, li in enumerate(R)}
    points = []
    for p in range(400):
        al = [Apos[li] for li in geo["through"][p] if li in Apos]
        rl = [Rpos[li] for li in geo["through"][p] if li in Rpos]
        assert len(al) == incA[p] and len(rl) == incR[p]
        if al or rl:
            points.append((p, al, rl))
    singles = [(p, al, rl) for p, al, rl in points if len(al) == 1]
    doubles = [(p, al, rl) for p, al, rl in points if len(al) == 2]
    print("covered points", len(points), "single(1,1)", len(singles), "double(2,2)", len(doubles))
    assert len(singles) == 192 and len(doubles) == 16
    assert all(len(al) == len(rl) == 1 for _, al, rl in singles)
    assert all(len(al) == len(rl) == 2 for _, al, rl in doubles)

    # Single-point bipartite graph components force x_i = y_j throughout.
    parentA = list(range(28))
    parentR = list(range(28))

    def find(par, u):
        while par[u] != u:
            par[u] = par[par[u]]
            u = par[u]
        return u

    # Use a unified union-find with A indices 0..27 and R indices 28..55.
    par = list(range(56))

    def find56(u):
        while par[u] != u:
            par[u] = par[par[u]]
            u = par[u]
        return u

    def union(u, v):
        ru, rv = find56(u), find56(v)
        if ru != rv:
            par[rv] = ru

    for p, al, rl in singles:
        union(al[0], 28 + rl[0])
    groups = {}
    for v in range(56):
        groups.setdefault(find56(v), []).append(v)
    comps = []
    for root, vs in sorted(groups.items(), key=lambda kv: min(kv[1])):
        aa = sorted(v for v in vs if v < 28)
        rr = sorted(v - 28 for v in vs if v >= 28)
        comps.append({"A": aa, "R": rr})
    print("number of single-point equality components:", len(comps))
    for ci, c in enumerate(comps):
        print(f"  comp {ci}: |A|={len(c['A'])} |R|={len(c['R'])} A={c['A']} R={c['R']}")
    sizes = Counter((len(c["A"]), len(c["R"])) for c in comps)
    print("component (|A|,|R|) histogram:", dict(sizes))

    var = {}
    for ci, c in enumerate(comps):
        for a in c["A"]:
            var[a] = ci
        for r in c["R"]:
            var[28 + r] = ci
    assert len(var) == 56

    # Double point equations on component variables:
    # z[c(a1)] + z[c(a2)] = z[c(r1)] + z[c(r2)].
    eqs = []
    for p, al, rl in doubles:
        eqs.append({"point": p, "A_lines": [A[i] for i in al], "R_lines": [R[j] for j in rl],
                    "terms": sorted([var[al[0]], var[al[1]]]), "rhs": sorted([var[28 + rl[0]], var[28 + rl[1]]]),
                    "raw": [var[al[0]], var[al[1]], var[28 + rl[0]], var[28 + rl[1]]]})
    print("double point equations (component vars):")
    for e in eqs:
        print(" ", e["point"], "LHS", e["terms"], "RHS", e["rhs"], "A", e["A_lines"], "R", e["R_lines"])

    # Simplify equations: if LHS and RHS share a variable, cancel it.
    reduced = []
    for e in eqs:
        lc = Counter(e["terms"])
        rc = Counter(e["rhs"])
        net = lc - rc
        rev = rc - lc
        reduced.append((tuple(sorted(net.elements())), tuple(sorted(rev.elements()))))
    print("simplified equations (positive side vars = negative side vars):")
    for lhs, rhs in reduced:
        print("  ", lhs, "=", rhs)
    # Distribution of equation types.
    print("equation type histogram (len lhs, len rhs):", dict(Counter((len(l), len(r)) for l, r in reduced)))
    print("seconds", round(time.time() - t0, 3))

    out = {"hist": {str(k): v for k, v in hist.items()}, "components": comps,
           "component_size_hist": {f"{a},{r}": n for (a, r), n in sorted(sizes.items())},
           "double_points": [{"point": p, "A_lines": [A[i] for i in al], "R_lines": [R[j] for j in rl],
                              "A_indices": al, "R_indices": rl} for p, al, rl in doubles],
           "eqs": eqs,
           "reduced_eqs": [[list(l), list(r)] for l, r in reduced]}
    (HERE / "structure.json").write_text(json.dumps(out, indent=1))
    print("wrote structure.json")


if __name__ == "__main__":
    main()
