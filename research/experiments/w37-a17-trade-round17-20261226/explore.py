#!/usr/bin/env python3
"""Exploration of a=17 nonpartial trade structure in W(3,7) (scratch only)."""
from __future__ import annotations
import itertools, json, sys, time
from collections import Counter, defaultdict
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import get_geom
OUT = HERE / "output"

REPS = [(2, 3), (2, 4), (2, 6), (2, 7), (4, 6)]


def analyze(rep, lines, through, meet):
    lsets = [set(L) for L in lines]
    r1, r2 = rep
    # sanity fixed config
    assert 0 in lsets[0] and 0 in lsets[1] and 0 in lsets[r1] and 0 in lsets[r2]
    assert {0, 1, r1, r2} <= set(through[0])
    PZ = set(through[0]) - {0, 1}  # lines through p0 forbidden for P
    NZ = set(through[0]) - {r1, r2}
    PZ |= {r1, r2}
    NZ |= {0, 1}
    Pc = [l for l in range(400) if l not in PZ]
    Nc = [m for m in range(400) if m not in NZ]
    # candidates other than fixed lines
    Pc_other = [l for l in Pc if l not in (0, 1)]
    Nc_other = [m for m in Nc if m not in (r1, r2)]
    assert len(Pc) == 394 and len(Nc) == 394
    # classification of A candidates by meeting fixed lines
    clsA = Counter()
    for l in Pc_other:
        tags = []
        if (l, 0) in meet: tags.append("a0")
        if (l, 1) in meet: tags.append("a1")
        if (l, r1) in meet: tags.append("r1")
        if (l, r2) in meet: tags.append("r2")
        assert len([t for t in tags if t[0] == "a"]) <= 1
        assert len([t for t in tags if t[0] == "r"]) <= 1
        clsA["+".join(tags) if tags else "none"] += 1
    clsR = Counter()
    for m in Nc_other:
        tags = []
        if (m, r1) in meet: tags.append("r1")
        if (m, r2) in meet: tags.append("r2")
        if (m, 0) in meet: tags.append("a0")
        if (m, 1) in meet: tags.append("a1")
        assert len([t for t in tags if t[0] == "r"]) <= 1
        assert len([t for t in tags if t[0] == "a"]) <= 1
        clsR["+".join(tags) if tags else "none"] += 1
    return dict(rep=rep, Pc_other=len(Pc_other), Nc_other=len(Nc_other),
                clsA=dict(clsA), clsR=dict(clsR))


def main():
    OUT.mkdir(exist_ok=True)
    pts, lines, through, pop = get_geom()
    lsets = [set(L) for L in lines]
    meet = {}
    for l in range(400):
        for m in range(l + 1, 400):
            s = lsets[l] & lsets[m]
            if s:
                assert len(s) == 1
                q = next(iter(s))
                meet[(l, m)] = meet[(m, l)] = q
    for rep in REPS:
        a = analyze(rep, lines, through, meet)
        print(rep, "Pc_other", a["Pc_other"], "Nc_other", a["Nc_other"])
        print("  A classes:", a["clsA"])
        print("  R classes:", a["clsR"])
    # H orbit sizes from tracked round16 output
    orb = json.loads((HERE.parents[1] / "research/experiments/w37-trade-small-round16-20261226/output/symmetry_orbits.json").read_text())
    print("tracked H orbit sizes:", orb["orbit_sizes"])
    print("fiber reps:", [(r["Rpair"], r["covered_fiber_pairs"]) for r in orb["reps"]])


if __name__ == "__main__":
    main()
