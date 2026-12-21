"""Independent checks: transvection action, symmetry-break soundness, spreads, 55 witness.

No sibling code imported.  The 55-point set from
`../independent_cpsat_tau/witness55_known.json` is used as *data* and re-verified
against the geometry rebuilt here.
"""
import json
from pathlib import Path

from geom_spread import (build, bform, canon, iso_points, transvection_perm,
                         spread_is_valid)

HERE = Path(__file__).resolve().parent
W55 = HERE.parent / "independent_cpsat_tau" / "witness55_known.json"


def orbit_report(g, pairs=False):
    q = g["q"]
    iso = iso_points(g)
    gens = [transvection_perm(g, u, a) for u in iso for a in range(1, q)]
    n = g["n"]
    # point orbit
    seen = {0}
    frontier = [0]
    while frontier:
        nxt = []
        for p in frontier:
            for G in gens:
                r = G[p]
                if r not in seen:
                    seen.add(r)
                    nxt.append(r)
        frontier = nxt
    point_orbits = len(seen)
    out = {"q": q, "gens": len(gens), "point_orbit_of_0": point_orbits,
           "point_transitive": point_orbits == n}
    if not pairs:
        return out, gens
    # ordered collinear pairs
    lines = g["lines"]
    start = (lines[0][0], lines[0][1])
    seenp = {start}
    frontier = [start]
    while frontier:
        nxt = []
        for (p, r) in frontier:
            for G in gens:
                t = (G[p], G[r])
                if t not in seenp:
                    seenp.add(t)
                    nxt.append(t)
        frontier = nxt
    total = sum(len(L) * (len(L) - 1) for L in lines)
    out["ordered_collinear_pairs"] = total
    out["orbit_of_one_ordered_pair"] = len(seenp)
    out["ordered_collinear_pair_transitive"] = len(seenp) == total
    return out, gens


def main():
    rec = {}
    gl = {}
    for q in (5, 7):
        g = build(q)
        gl[q] = g
        rep, gens = orbit_report(g, pairs=True)
        rep["lines"] = len(g["lines"])
        rep["points"] = g["n"]
        spreads = json.loads((HERE / f"spreads_q{q}.json").read_text())["spreads"]
        rep["spreads"] = len(spreads)
        rep["spreads_all_valid"] = all(spread_is_valid(g, s) for s in spreads)
        rep["spread_size"] = sorted({len(s) for s in spreads})
        # the spread equality sum_{L in S} |C cap L| = |C| is the point-sum identity
        rep["spread_partitions_points"] = all(
            sorted(p for li in s for p in g["lines"][li]) == list(range(g["n"]))
            for s in spreads)
        rep["distinct_spreads"] = len({tuple(s) for s in spreads})
        rec[q] = rep
        print(json.dumps(rep), flush=True)

    # 55 witness on q=7
    g = gl[7]
    lines, n = g["lines"], g["n"]
    w = sorted(json.loads(W55.read_text())["points"])
    cover = [sum(1 for p in L if p in set(w)) for L in lines]
    hist = {}
    for c in cover:
        hist[c] = hist.get(c, 0) + 1
    wit = {
        "size": len(w), "distinct": len(set(w)),
        "all_lines_covered": min(cover) >= 1,
        "load_histogram": {str(k): v for k, v in sorted(hist.items())},
        "excess": sum(cover) - 400,
        "T": sum(c * (c - 1) // 2 for c in cover),
        "contains_point_0": 0 in w, "contains_point_8": 8 in w,
    }
    print("witness55:", json.dumps(wit), flush=True)
    rec["witness55"] = wit
    (HERE / "verify_sym.json").write_text(json.dumps(rec, indent=1))


if __name__ == "__main__":
    main()
