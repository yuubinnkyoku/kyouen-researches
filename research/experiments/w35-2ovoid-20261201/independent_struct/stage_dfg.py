"""Stage D: spreads / partial spreads of W(3,5), and the 26+26 split of the 2-ovoid.
Stage F: complement of the 2-ovoid.
Stage G: intersections with non-isotropic 2-spaces (and with the isotropic lines).
Usage: python stage_dfg.py {d|f|g|all}
"""
import itertools
import json
import sys
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

from struct_core import (BOP, BOARD, LINES, NLINES, NPTS, REPS, line_counts,
                         load_ovoid, survey, write_json)
import struct_core as sc

CORE_JSON = "stage_core.json"


# ------------------------------------------------------------------ (d) spreads
def spread_search(time_cap=25.0, node_cap=3_000_000, max_solutions=3):
    """Exact: 26 pairwise skew lines covering all 156 points (= a spread)."""
    linemask = [sum(1 << p for p in L) for L in LINES]
    thru = [[bi for bi in BOP[p]] for p in range(NPTS)]
    FULL = (1 << NPTS) - 1
    chosen = []
    st = dict(count=0, nodes=0, sols=[], timeout=False, hit_cap=False)
    t0 = time.time()

    def lowbit(mask):
        return (mask & -mask).bit_length() - 1

    def dfs(cov):
        if time.time() - t0 > time_cap:
            st["timeout"] = True
            return
        st["nodes"] += 1
        if st["nodes"] > node_cap:
            st["hit_cap"] = True
            return
        if cov == FULL:
            st["count"] += 1
            if len(st["sols"]) < max_solutions:
                st["sols"].append(sorted(chosen))
            return
        p = lowbit(FULL & ~cov)
        for bi in thru[p]:
            m = linemask[bi]
            if m & cov:
                continue
            chosen.append(bi)
            dfs(cov | m)
            chosen.pop()
            if st["timeout"] or st["hit_cap"] or st["count"] >= max_solutions:
                return

    dfs(0)
    st["complete"] = not st["timeout"] and not st["hit_cap"]
    st["seconds"] = round(time.time() - t0, 2)
    return st


def max_partial_spread(time_limit=60.0):
    """Maximum number of pairwise skew lines, by 0/1 MILP (HiGHS)."""
    n = NLINES
    meet = []
    for i in range(n):
        si = set(LINES[i])
        for j in range(i + 1, n):
            if si & set(LINES[j]):
                meet.append((i, j))
    A = np.zeros((len(meet), n))
    for r, (i, j) in enumerate(meet):
        A[r, i] = 1.0
        A[r, j] = 1.0
    res = milp(c=-np.ones(n),
               constraints=LinearConstraint(A, -np.inf, np.ones(len(meet))),
               integrality=np.ones(n), bounds=Bounds(0, 1),
               options=dict(time_limit=time_limit, mip_rel_gap=0.0))
    out = dict(n_meeting_pairs=len(meet), status=int(res.status),
               message=str(res.message), optimum=(-res.fun if res.x is not None else None))
    if res.x is not None:
        sel = [i for i in range(n) if res.x[i] > 0.5]
        out["size"] = len(sel)
        out["lines"] = sel
        out["point_cover"] = len({p for i in sel for p in LINES[i]})
        out["pairwise_skew"] = all(not (set(LINES[i]) & set(LINES[j]))
                                   for i, j in itertools.combinations(sel, 2))
    return out


def split_test(S):
    """Can S be split into two 26-sets each meeting every line in <=1 point?
    Equivalent: is the 'line-pair graph' on S bipartite (every line through two
    points of S joins them; each line of W(3,5) meets S in exactly 2)."""
    S = set(S)
    edges = []
    for L in LINES:
        pr = sorted(S & L)
        if len(pr) == 2:
            edges.append((pr[0], pr[1]))
    adj = {p: [] for p in S}
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    color = {}
    comps = 0
    odd_cycle = None
    for s in S:
        if s in color:
            continue
        comps += 1
        color[s] = 0
        stack = [s]
        while stack:
            u = stack.pop()
            for v in adj[u]:
                if v not in color:
                    color[v] = 1 - color[u]
                    stack.append(v)
                elif color[v] == color[u] and odd_cycle is None:
                    odd_cycle = (u, v)
    bip = odd_cycle is None
    classes = {}
    for p, c in color.items():
        classes.setdefault(c, []).append(p)
    h = {c: line_counts([p for p, cc in color.items() if cc == c]) for c in classes}
    return dict(n_edges=len(edges), n_vertices=len(S), degrees=sorted({len(adj[p]) for p in S}),
                bipartite=bip, n_components=comps,
                odd_cycle_example=odd_cycle,
                n_proper_2colorings=(2 ** comps if bip else 0),
                class_sizes={str(c): len(v) for c, v in classes.items()},
                class_line_hist={str(c): {str(k): v2[k] for k in sorted(v2)}
                                 for c, v2 in h.items()})


def stage_d():
    O = sorted(load_ovoid())
    out = {}
    t0 = time.time()
    out["spread_search"] = spread_search()
    out["max_partial_spread"] = max_partial_spread()
    out["split_of_2ovoid"] = split_test(O)
    out["counting"] = dict(points=NPTS, lines=NLINES, points_per_line=6,
                           spread_would_need=NPTS // 6,
                           incidence_bound=NPTS * 6 // 6)
    out["seconds_total"] = round(time.time() - t0, 2)
    write_json("stage_d.json", out)
    print(json.dumps(out, indent=1))
    return out


# --------------------------------------------------------------- (f) complement
def stage_f():
    O = sorted(load_ovoid())
    comp = sorted(set(range(NPTS)) - set(O))
    out = dict(complement_size=len(comp), complement_survey=survey(comp),
               complement_is_2ovoid=(len(comp) == 52 and
                                     set(line_counts(comp)) == {2}),
               is_4ovoid=survey(comp)["is_4ovoid"],
               note="complement of a 2-ovoid is a 4-ovoid (104 points, 4 per line)")
    write_json("stage_f.json", out)
    print(json.dumps(out, indent=1))
    return out


# ------------------------------------------------- (g) non-isotropic 2-spaces
def all_2spaces():
    """All 2-dimensional subspaces of F_5^4 as point sets, split into the totally
    isotropic ones (= lines of the GQ) and the non-isotropic ones."""
    def canon(v):
        return sc.canon(v)
    idx = {r: i for i, r in enumerate(REPS)}
    spaces = {}
    for i in range(NPTS):
        u = REPS[i]
        for j in range(i + 1, NPTS):
            w = REPS[j]
            pts = frozenset(idx[canon(tuple((a * u[t] + b * w[t]) % 5
                                            for t in range(4)))]
                            for a in range(5) for b in range(5) if a or b)
            spaces[pts] = None
    line_set = {frozenset(L) for L in LINES}
    iso, noniso = [], []
    for P in spaces:
        (iso if P in line_set else noniso).append(P)
    return sorted(iso, key=sorted), sorted(noniso, key=sorted)


def stage_g():
    O = set(load_ovoid())
    iso, noniso = all_2spaces()
    h_iso, h_non = {}, {}
    for P in iso:
        k = len(O & P)
        h_iso[k] = h_iso.get(k, 0) + 1
    for P in noniso:
        k = len(O & P)
        h_non[k] = h_non.get(k, 0) + 1
    sizes = {len(P) for P in noniso}
    out = dict(n_2spaces_total=len(iso) + len(noniso),
               n_isotropic_lines=len(iso), n_nonisotropic=len(noniso),
               points_per_nonisotropic_2space=sorted(sizes),
               nonisotropic_intersection_hist={str(k): h_non[k] for k in sorted(h_non)},
               isotropic_intersection_hist={str(k): h_iso[k] for k in sorted(h_iso)},
               constant_on_nonisotropic=(len(h_non) == 1),
               note=("a non-isotropic 2-space of F_5^4 carries 5+1 = 6 points of "
                     "W(3,5), not 4; the distribution below is over those 6-point "
                     "sets (all 650 of them)."))
    write_json("stage_g.json", out)
    print(json.dumps(out, indent=1))
    return out


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("d", "all"):
        stage_d()
    if which in ("f", "all"):
        stage_f()
    if which in ("g", "all"):
        stage_g()
