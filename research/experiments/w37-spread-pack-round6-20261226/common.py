"""Shared geometry / profile helpers for the round-6 spread-packing lane.

Geometry is wplane.build(7) from the tracked experiment
research/experiments/w37-3ovoid-plane-20261205/wplane.py (400 points, 400
isotropic lines, 8 points per line, 8 lines per point).  A JSON cache of just
the line list and point->lines table is kept in this scratch directory.
"""
import sys
sys.dont_write_bytecode = True

import hashlib
import json
import os
import time

SCR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(SCR, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "research", "experiments",
                               "w37-3ovoid-plane-20261205"))

P = 400          # points
NL = 400         # isotropic lines
LSIZE = 8

KNOWN_2COVER_PROFILES = {
    "H_A": {0: 2356, 1: 1664, 2: 456, 3: 72, 4: 2},
    "H_B": {0: 2296, 1: 1744, 2: 476, 3: 32, 4: 2},
    "Y0_type": {0: 2422, 1: 1592, 2: 416, 3: 104, 4: 16},
}


def load_geometry(verbose=False, rebuild=False):
    cache = os.path.join(SCR, "geom.json")
    if os.path.exists(cache) and not rebuild:
        d = json.load(open(cache))
    else:
        import wplane
        t = time.time()
        geo = wplane.build(7)
        d = {"lines": [list(L) for L in geo["iso_lines"]],
             "through": [list(t) for t in geo["lines_through"]],
             "built_seconds": round(time.time() - t, 3)}
        json.dump(d, open(cache, "w"))
    lines = [tuple(L) for L in d["lines"]]
    through = [list(t) for t in d["through"]]
    assert len(lines) == NL and len(through) == P
    assert all(len(L) == LSIZE and len(set(L)) == LSIZE for L in lines)
    assert all(len(t) == 8 and len(set(t)) == 8 for t in through)
    # incidence agrees both ways
    for li, L in enumerate(lines):
        for p in L:
            assert li in through[p]
    for p, ts in enumerate(through):
        for li in ts:
            assert p in lines[li]
    if verbose:
        print("geometry ready: 400 lines, 400 points",
              ("built_seconds=" + str(d["built_seconds"])) if "built_seconds" in d else "(cache)")
    return lines, through


def line_masks(lines):
    return [sum(1 << p for p in L) for L in lines]


def build_adjacency(lines, through):
    """adj[u] = bitmask of v != u meeting line u in a point (56 bits)."""
    adj = [0] * NL
    for u, L in enumerate(lines):
        m = 0
        for p in L:
            for v in through[p]:
                if v != u:
                    m |= 1 << v
        adj[u] = m
    for u in range(NL):
        assert adj[u].bit_count() == 56
        for v in range(u + 1, NL):
            assert ((adj[u] >> v) & 1) == ((adj[v] >> u) & 1)
    return adj


def load_adj():
    lines, through = load_geometry()
    return lines, through, build_adjacency(lines, through)


def loads(S, lines):
    out = [0] * P
    for li in S:
        for p in lines[li]:
            out[p] += 1
    return out


def profile2(S, adj):
    """Exact nonadjacent common-neighbour histogram of a 100-line 2-cover.

    Same definition as scratch/new2covers-round6/validate.py: graph on the
    100 chosen lines with adjacency = sharing a point (8-regular simple);
    for every unordered pair of vertices count common neighbours in the
    induced graph, and histogram the counts over NON-adjacent pairs only.
    """
    S = sorted(S)
    m = 0
    for li in S:
        m |= 1 << li
    h_non = {}
    h_adj = {}
    degs = {}
    for i, u in enumerate(S):
        nu = adj[u] & m
        degs[nu.bit_count()] = degs.get(nu.bit_count(), 0) + 1
        for v in S[i + 1:]:
            c = (nu & adj[v] & m).bit_count()
            if (nu >> v) & 1:
                h_adj[c] = h_adj.get(c, 0) + 1
            else:
                h_non[c] = h_non.get(c, 0) + 1
    return {
        "nonadjacent_common_neighbor_hist": {str(k): h_non[k] for k in sorted(h_non)},
        "adjacent_common_neighbor_hist": {str(k): h_adj[k] for k in sorted(h_adj)},
        "degree_histogram": {str(k): degs[k] for k in sorted(degs)},
        "profile_label": next((k for k, v in KNOWN_2COVER_PROFILES.items()
                               if {int(a): b for a, b in h_non.items()} == v), "NEW_profile"),
    }


def bipartition(S, adj):
    """Return (is_bipartite, components with their two color-class sizes).

    On a valid 2-cover the two classes of a connected bipartite component are
    the only independent-set split of that component (up to swapping).
    """
    S = sorted(S)
    m = 0
    for li in S:
        m |= 1 << li
    color = {}
    comps = []
    ok = True
    for s in S:
        if s in color:
            continue
        color[s] = 0
        stack = [s]
        c0 = c1 = 0
        while stack:
            u = stack.pop()
            if color[u] == 0:
                c0 += 1
            else:
                c1 += 1
            nb = adj[u] & m
            while nb:
                lb = nb & -nb
                v = lb.bit_length() - 1
                nb ^= lb
                if v not in color:
                    color[v] = 1 - color[u]
                    stack.append(v)
                elif color[v] == color[u]:
                    ok = False
        comps.append((c0, c1))
    return ok, comps


def subset_sum_balance(comps, target=50):
    """Can components be swapped so one color class has exactly target lines?"""
    base = sum(a for a, b in comps)
    # choose for each component either a or b; want sum == target
    reachable = {0}
    for a, b in comps:
        reachable = {x + a for x in reachable} | {x + b for x in reachable}
    return target in reachable


def sha256_lines(S):
    return hashlib.sha256(",".join(map(str, sorted(S))).encode()).hexdigest()


def Y0_seed():
    d = json.load(open(os.path.join(ROOT, "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json")))
    return sorted(d["solution"])


def catalog():
    return json.load(open(os.path.join(SCR, "..", "new2covers-round6", "catalog.json")))


def iter_catalog_sets(cat):
    """Yield (group, key, 100-list) for every known 2-cover seed in catalog."""
    for g in ("Y0",):
        yield g, g, sorted(cat[g])
    for g in ("p5", "p5_02", "p3_00", "p3_01", "B_pseudo", "C_outer"):
        for i, v in enumerate(cat[g]):
            yield g, str(i), sorted(v)
    for k, v in cat["round5"].items():
        yield "round5", k, sorted(v)
