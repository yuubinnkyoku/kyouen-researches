"""Explicit 3-ovoids of Q(4,7) from disjoint spreads of W(3,7).

A spread of W(3,7) is 50 pairwise disjoint isotropic lines covering all 400
points once, i.e. a line 1-cover.  If three spreads are pairwise disjoint as
line sets, their union is 150 lines covering every point exactly three times,
which is exactly a 3-ovoid of the dual quadrangle Q(4,7) (points of Q are
lines of W, lines of Q are stars at points of W).

So a 3-ovoid of Q(4,7) can be *constructed* whenever three disjoint spreads
exist, with no search over 150-subsets at all.  BLT 2009 Example 5 gives such
an object by a different route (point orbits 6+24+24+48+48), so this is an
independent construction and a check of the literature claim.

The analogous construction on the W side would need three disjoint *ovoids*
of W(3,7) -- 50-point sets meeting every line once -- and W(3,q) has no ovoid
for odd q.  That is the structural asymmetry this experiment is about.
"""

import json
import random
import sys

import geom

sys.setrecursionlimit(100000)


def _available(g, forbidden):
    """point -> list of line ids usable under `forbidden`."""
    pl = [[] for _ in range(g["n"])]
    for li, L in enumerate(g["line_points"]):
        if li in forbidden:
            continue
        for p in L:
            pl[p].append(li)
    return pl


def find_spread(g, forbidden=frozenset(), rng=None, node_cap=2_000_000):
    """Exact cover: 50 pairwise disjoint lines covering every point once.

    Branching picks an uncovered point with the fewest disjoint usable lines
    through it.  Returns (line ids, nodes used) or (None, nodes).
    """
    n = g["n"]
    full = (1 << n) - 1
    masks = g["line_masks"]
    pl = _available(g, forbidden)
    nodes = 0

    def rec(cover, chosen):
        nonlocal nodes
        nodes += 1
        if nodes > node_cap:
            raise RuntimeError("node cap")
        if cover == full:
            return list(chosen)
        un = ~cover & full
        best_cand, best_cnt = None, None
        while un:
            low = un & -un
            p = low.bit_length() - 1
            un ^= low
            cand = [li for li in pl[p] if masks[li] & cover == 0]
            if not cand:
                return None
            if best_cnt is None or len(cand) < best_cnt:
                best_cand, best_cnt = cand, len(cand)
                if best_cnt == 1:
                    break
        if rng is not None:
            rng.shuffle(best_cand)
        for li in best_cand:
            chosen.append(li)
            got = rec(cover | masks[li], chosen)
            if got is not None:
                return got
            chosen.pop()
        return None

    try:
        return rec(0, []), nodes
    except RuntimeError:
        return None, nodes


def disjoint_spreads(g, k=3, tries=40, seed=0):
    """Greedily stack k spreads with disjoint line sets, restarting on failure."""
    rng = random.Random(seed)
    best = []
    log = []
    for t in range(tries):
        forbidden = set()
        spreads = []
        nodes_total = 0
        ok = True
        for _ in range(k):
            got, nodes = find_spread(g, forbidden, rng=rng)
            nodes_total += nodes
            if got is None:
                ok = False
                break
            spreads.append(sorted(got))
            forbidden |= set(got)
        log.append({"try": t, "spreads": len(spreads), "nodes": nodes_total, "ok": ok})
        if len(spreads) > len(best):
            best = spreads
        if ok:
            return spreads, log, t + 1
    return best, log, tries


def verify_spreads(g, spreads):
    """Every spread is a partition of the points by disjoint lines, and the
    spreads share no line."""
    n, nl = g["n"], g["nlines"]
    out = {"n_spreads": len(spreads), "sizes": [len(s) for s in spreads]}
    ok = True
    for s in spreads:
        cover = 0
        for li in s:
            if cover & g["line_masks"][li]:
                ok = False
            cover |= g["line_masks"][li]
        if cover != (1 << n) - 1:
            ok = False
    out["each_spread_partitions_points"] = ok
    all_lines = [li for s in spreads for li in s]
    out["total_lines"] = len(all_lines)
    out["distinct_lines"] = len(set(all_lines))
    out["line_disjointness_ok"] = len(set(all_lines)) == len(all_lines)

    # loads: points of Q = lines of W; a line of Q is the star at a point of W
    loads = [0] * n
    for li in all_lines:
        for p in g["line_points"][li]:
            loads[p] += 1
    out["point_loads"] = sorted(set(loads))
    out["is_3_cover"] = all(v == 3 for v in loads) and len(all_lines) == 150
    return out


def main():
    g = geom.build(7)
    res = geom.verify(g, verbose=False)
    assert all(v for k, v in res.items() if k.endswith("_ok")), "geometry failed"

    spreads, log, tries = disjoint_spreads(g, k=3, tries=40, seed=0)
    print(f"spreads found: {len(spreads)} after {tries} tries")
    for entry in log[:6]:
        print("   ", entry)

    out = {"geometry": res, "search_log": log[:8], "tries": tries}
    if len(spreads) == 3:
        v = verify_spreads(g, spreads)
        print("verification:", json.dumps(v, sort_keys=True))
        out["spreads"] = [list(s) for s in spreads]
        out["verification"] = v
        assert v["is_3_cover"], "not a 3-cover"
    else:
        out["spreads"] = [list(s) for s in spreads]
        out["verification"] = verify_spreads(g, spreads)

    with open("output/spreads_q7.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("wrote output/spreads_q7.json")


if __name__ == "__main__":
    main()
