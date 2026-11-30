"""Stage C: does W(3,5) contain a GQ(2,4) subquadrangle?  MILP design search.

A subquadrangle of order (s,t) inside GQ(5,5) has (s+1)(st+1) points and
(t+1)(st+1) lines, each ambient line meeting it in at most s+1 points, each of
its points on t+1 of its lines, and its lines are ambient lines with s+1 of the
subquadrangle points.  These conditions are *necessary*; a solution is then
checked against the GQ axiom, which makes it a genuine subquadrangle.

Two orders are tried: (s,t) = (2,4) -> 27 points / 45 lines of 3,
                    (s,t) = (4,2) -> 45 points / 27 lines of 5.

Usage: python stage_c.py
"""
import itertools
import json
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

from struct_core import BOP, LINES, NLINES, NPTS, line_counts, load_ovoid, write_json


def design_milp(s, t, time_limit=90.0):
    npts, nl = NPTS, NLINES
    nv = npts + nl                       # x_p then y_L
    ncon = 1                            # sum x = (s+1)(st+1)
    ncon += nl                          # line cap
    ncon += 2 * nl                      # y_L iff |S cap L| = s+1
    ncon += 1                           # sum y = (t+1)(st+1)
    ncon += npts                        # point regularity
    A = np.zeros((ncon, nv))
    lo = np.full(ncon, -np.inf)
    hi = np.full(ncon, np.inf)
    r = 0
    npts_want = (s + 1) * (s * t + 1)
    nlines_want = (t + 1) * (s * t + 1)
    for p in range(npts):
        A[r, p] = 1.0
    lo[r] = hi[r] = npts_want
    r += 1
    # line cap: |S cap L| <= s+1
    for bi, L in enumerate(LINES):
        for p in L:
            A[r, p] = 1.0
        hi[r] = s + 1
        r += 1
    # y_L >= |S cap L| - s      (=> y=1 when the line is full)
    # (s+1) y_L <= |S cap L|    (=> y=0 when the line is not full)
    for bi, L in enumerate(LINES):
        A[r, npts + bi] = 1.0
        for p in L:
            A[r, p] = -1.0
        lo[r] = -s
        r += 1
        A[r, npts + bi] = s + 1
        for p in L:
            A[r, p] = -1.0
        hi[r] = 0.0
        r += 1
    # sum y = nlines_want
    for bi in range(nl):
        A[r, npts + bi] = 1.0
    lo[r] = hi[r] = nlines_want
    r += 1
    # point regularity: sum_{L ni p} y_L = (t+1) x_p
    for p in range(npts):
        for bi in BOP[p]:
            A[r, npts + bi] = 1.0
        A[r, p] = -(t + 1)
        lo[r] = hi[r] = 0.0
        r += 1
    assert r == ncon, (r, ncon)
    res = milp(c=np.zeros(nv),
               constraints=LinearConstraint(A, lo, hi),
               integrality=np.ones(nv), bounds=Bounds(0, 1),
               options=dict(time_limit=time_limit))
    out = dict(order=[s, t], status=int(res.status), message=str(res.message),
               want_points=npts_want, want_lines=nlines_want)
    if res.x is None:
        out["solution"] = None
        return out, None
    S = [p for p in range(npts) if res.x[p] > 0.5]
    sublines = [bi for bi in range(nl) if res.x[npts + bi] > 0.5]
    out["n_points"] = len(S)
    out["n_lines"] = len(sublines)
    out["points"] = S
    out["lines"] = sublines
    return out, (S, sublines)


def verify_subquadrangle(S, sublines, s, t):
    """check the GQ axiom for order (s,t) on the candidate"""
    Sset = set(S)
    sub = [LINES[bi] for bi in sublines]
    out = dict(size=len(S), n_lines=len(sub),
               line_sizes=sorted({len(Sset & set(L)) for L in sub}),
               points_per_line_hist={},
               lines_through_point=sorted({sum(1 for L in sub if p in L) for p in S}),
               ok_lines_are_ambient=True)
    # each pair of points on at most one sub-line
    paircount = {}
    for L in sub:
        for a, b in itertools.combinations(sorted(Sset & set(L)), 2):
            paircount[(a, b)] = paircount.get((a, b), 0) + 1
    out["max_pair_on_sublines"] = max(paircount.values()) if paircount else 0
    # GQ axiom: for p in S, for each sub-line L not through p, exactly one point
    # of L is collinear with p in the ambient GQ and the joining line is a sub-line
    sub_index = {frozenset(Sset & set(L)): bi for bi, L in zip(sublines, sub)}
    axiom_ok = True
    bad = 0
    for p in Sset:
        for L in sub:
            Lp = Sset & set(L)
            if p in Lp:
                continue
            cnt = 0
            for q in Lp:
                # ambient collinear iff a common line through p and q
                if any(q in LINES[bj] for bj in BOP[p]):
                    cnt += 1
                    # the joining line must itself be a sub-line
                    jl = frozenset(Sset & set(LINES[next(bj for bj in BOP[p]
                                                    if q in LINES[bj])]))
                    if jl not in sub_index:
                        bad += 1
            if cnt != 1:
                axiom_ok = False
    out["gq_axiom_ok"] = axiom_ok
    out["joining_lines_not_sublines"] = bad
    out["is_subquadrangle"] = (axiom_ok and bad == 0 and
                               out["line_sizes"] == [s + 1] and
                               out["lines_through_point"] == [t + 1])
    return out


def stage_c():
    out = {}
    O = set(load_ovoid())
    for (s, t) in ((2, 4), (4, 2)):
        key = f"order_{s}_{t}"
        t0 = time.time()
        info, sol = design_milp(s, t)
        info["seconds"] = round(time.time() - t0, 2)
        if sol is not None:
            S, sub = sol
            info["verification"] = verify_subquadrangle(S, sub, s, t)
            info["intersection_with_2ovoid"] = len(O & set(S))
            info["line_hist_of_subquadrangle_wrt_2ovoid"] = {
                str(k): v for k, v in sorted(
                    line_counts([p for L in sub for p in (set(L) & set(S))]).items())}
            info["sublines_meeting_2ovoid_hist"] = {
                str(k): v for k, v in sorted(
                    __import__("collections").Counter(
                        len(O & set(S) & set(LINES[bi])) for bi in sub).items())}
        out[key] = info
        print(key, {k: v for k, v in info.items() if k not in ("points", "lines")})
    write_json("stage_c.json", out)
    return out


if __name__ == "__main__":
    stage_c()
