"""Round9 prep: validate both a24 trades against wplane geometry; materialize the
2400 symplectic transvection permutations on the 400 isotropic lines as uint16
scratch data for fast random symplectic walk sweeps."""
from __future__ import annotations
import json, sys, time
from collections import Counter
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE
sys.path.insert(0, str(ROOT / "research/experiments/w37-orbit-local2cover-20261226"))
import orbit_search  # noqa: E402

TRADE1 = ROOT / "research/experiments/w37-trades25-20261226/output/a24_normalized_hint.json"
TRADE2 = ROOT / "research/experiments/w37-trades25-20261226/output/a24_second_trade.json"
GEOM = ROOT / "research/experiments/w37-m4-local-round6-20261226/geometry.json"


def verify_trade(name, A, R, lines):
    assert len(A) == len(R) == 24 and len(set(A)) == len(set(R)) == 24
    assert not (set(A) & set(R))
    inc = {}
    for side, S in (("A", A), ("R", R)):
        c = Counter()
        for li in S:
            for p in lines[li]:
                c[p] += 1
        assert max(c.values()) == 1, (name, side, max(c.values()))
        inc[side] = c
        # pairwise line-disjoint as point sets (partial spread)
    assert inc["A"] == inc["R"]
    hist = dict(sorted(Counter(inc["A"][p] for p in range(400)).items()))
    support = [p for p in range(400) if inc["A"][p]]
    # indecomposable bipartite intersection graph
    adjA = {i: set() for i in range(24)}
    adjR = {j: set() for j in range(24)}
    for q in support:
        ai = next(i for i, li in enumerate(A) if q in lines[li])
        rj = next(j for j, li in enumerate(R) if q in lines[li])
        adjA[ai].add(rj)
        adjR[rj].add(ai)
    assert all(len(v) == 8 for v in adjA.values()) and all(len(v) == 8 for v in adjR.values())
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
                stack += [("R", v) for v in adjA[u] if v not in seenR]
            else:
                if u in seenR:
                    continue
                seenR.add(u)
                cr += 1
                stack += [("A", v) for v in adjR[u] if v not in seenA]
        assert ca == cr
        comps.append([ca, cr])
    return dict(a=len(A), disjoint=True, incidence_hist={str(k): v for k, v in hist.items()},
                support_points=len(support), each_side_partial_spread=True,
                bipartite_8_regular=True, connected_components=comps, indecomposable=(len(comps) == 1))


def main():
    t0 = time.time()
    g = json.load(open(GEOM))
    geom_lines = [tuple(sorted(L)) for L in g["lines"]]
    wlines = [tuple(sorted(L)) for L in orbit_search.wplane.build(7)["iso_lines"]]
    print("geometry indexing identical to wplane iso_lines:", geom_lines == wlines)
    assert geom_lines == wlines
    d1 = json.load(open(TRADE1))
    d2 = json.load(open(TRADE2))
    reports = {}
    for name, d in (("a24_first", d1), ("a24_second", d2)):
        rep = verify_trade(name, d["A"], d["R"], wlines)
        reports[name] = rep
        print(name, rep)
    assert reports["a24_first"]["incidence_hist"] == {"0": 208, "1": 192}
    assert reports["a24_second"]["incidence_hist"] == {"0": 208, "1": 192}
    assert reports["a24_second"]["indecomposable"]
    # build transvection permutations (asserts symplectic action in orbit_search)
    print("building 2400 transvection perms...", flush=True)
    lines, perms = orbit_search.build_orbit_tools()
    print("built", len(perms), "time", round(time.time() - t0, 2), flush=True)
    P = np.array(perms, dtype=np.uint16)
    assert P.shape == (2400, 400) and P.max() == 399
    np.save(OUT / "transvections_2400x400.npy", P)
    # quick sanity: each perm is a bijection and fixes exactly q+1? transvection fixed points
    # verify first perm order? T_{v,1}^7=I, and T_{v,t} acts on lines
    assert all(np.unique(P[i]).size == 400 for i in (0, 1, 7, 2399))
    json.dump(reports, open(OUT / "trades_verified_round9.json", "w"), indent=1)
    print("saved transvections, wall", round(time.time() - t0, 2))


if __name__ == "__main__":
    main()
