"""Extra checks:
 * MILP model sanity: the (s,t)=(5,5) instance must be feasible (whole board).
 * exact setwise stabiliser (in Sp(4,5)) of the stored 2-ovoid, of a 3-ovoid and
   of a 2-ovoid from the other orbit, via the exhaustive transport search.
 * 4-point sets inside a non-isotropic 2-space (union of two orthogonal pairs).

Usage: python stage_extra.py
"""
import json
import time
from collections import Counter

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

import stage_iso as si
from struct_core import (BOP, LINES, NLINES, NPTS, load_ovoid, survey, write_json)


def design_feasible(s, t):
    """feasibility of the 'subquadrangle design' relaxation (see stage_c.py)"""
    npts, nl = NPTS, NLINES
    nv = npts + nl
    rows, lo, hi = [], [], []
    npts_want = (s + 1) * (s * t + 1)
    nlines_want = (t + 1) * (s * t + 1)

    def add(coefs, l, h):
        r = np.zeros(nv)
        for i, c in coefs:
            r[i] += c
        rows.append(r)
        lo.append(l)
        hi.append(h)
    add([(p, 1.0) for p in range(npts)], npts_want, npts_want)
    for bi, L in enumerate(LINES):
        add([(p, 1.0) for p in L], -np.inf, s + 1)
    for bi, L in enumerate(LINES):
        add([(npts + bi, 1.0)] + [(p, -1.0) for p in L], -s, np.inf)
    for bi, L in enumerate(LINES):
        add([(npts + bi, s + 1.0)] + [(p, -1.0) for p in L], -np.inf, 0.0)
    add([(npts + bi, 1.0) for bi in range(nl)], nlines_want, nlines_want)
    for p in range(npts):
        add([(npts + bi, 1.0) for bi in BOP[p]] + [(p, -(t + 1))], 0.0, 0.0)
    A = np.array(rows)
    res = milp(c=np.zeros(nv), constraints=LinearConstraint(A, lo, hi),
               integrality=np.ones(nv), bounds=Bounds(0, 1),
               options=dict(time_limit=60.0))
    return dict(order=[s, t], status=int(res.status), message=str(res.message),
                feasible=(res.x is not None))


def stabiliser(S, limit=40):
    t0 = time.time()
    f, meta = si.find_transport(S, S, limit=limit)
    return dict(n_matrices=len(f), n_projective=len(f) // 2,
                orbit_size=(9360000 // len(f) if f else None),
                meta=meta, seconds=round(time.time() - t0, 2))


def four_point_sets():
    """4-point sets inside a non-isotropic 2-space = union of two of its three
    orthogonal pairs"""
    idx = {r: i for i, r in enumerate(si.REPS)}
    seen = {}
    for i in range(NPTS):
        u = si.REPS[i]
        for j in range(i + 1, NPTS):
            w = si.REPS[j]
            pts = frozenset(idx[tuple((a * u[t] + b * w[t]) % 5 for t in range(4))]
                            for a in range(5) for b in range(5) if a or b)
            seen[pts] = None
    lineset = {frozenset(L) for L in LINES}
    quads = set()
    for P in seen:
        if P in lineset:
            continue
        pl = sorted(P)
        pairs = []
        used = set()
        for x in pl:
            if x in used:
                continue
            for y in pl:
                if y != x and y not in used and si.bf(si.REPS[x], si.REPS[y]) == 0:
                    pairs.append((x, y))
                    used.update((x, y))
                    break
        for i in range(len(pairs)):
            for j in range(i + 1, len(pairs)):
                quads.add(frozenset(pairs[i] + pairs[j]))
    return quads


def stage_extra():
    out = {}
    out["milp_model_sanity_order_5_5"] = design_feasible(5, 5)
    O = frozenset(load_ovoid())
    sb = json.load(open("stage_b.json", encoding="utf-8"))
    ov3 = frozenset(sb["three_ovoids"][0])
    sb2 = json.load(open("stage_second.json", encoding="utf-8"))
    news = [frozenset(s) for s in sb2["any_new"]]
    iso = json.load(open("stage_iso.json", encoding="utf-8"))
    same = [t["index"] for t in iso["transport_to_new_2ovoids"] if t["same_orbit"]]
    other = [t["index"] for t in iso["transport_to_new_2ovoids"] if not t["same_orbit"]]
    out["stabiliser_stored_2ovoid"] = stabiliser(O)
    out["stabiliser_3ovoid"] = stabiliser(ov3)
    if same:
        out["stabiliser_new_2ovoid_same_orbit"] = stabiliser(news[same[0]])
    if other:
        out["stabiliser_new_2ovoid_other_orbit"] = stabiliser(news[other[0]])
    # 4-point sets inside non-isotropic 2-spaces
    quads = four_point_sets()
    h = Counter(len(O & q) for q in quads)
    out["four_point_sets_in_nonisotropic_2spaces"] = dict(
        n_sets=len(quads), hist={str(k): h[k] for k in sorted(h)},
        constant=(len(h) == 1))
    out["data"] = dict(same_orbit_indices=same, other_orbit_indices=other)
    write_json("stage_extra.json", out)
    print(json.dumps(out, indent=1))
    return out


if __name__ == "__main__":
    stage_extra()
