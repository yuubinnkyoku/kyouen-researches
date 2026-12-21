"""q=5 calibration of the outside-concurrency handle.

W(3,5) is GQ(5,5): 156 points, 156 lines, 6 points per line, 6 lines per point.
A 3-ovoid has 3*(5^2+1) = 78 points.  Here the 3-ovoid is the Cossidente-Penttila
hemisystem case m = (q+1)/2 = 3, so one exists.

We find one exactly (HiGHS via scipy.optimize.milp, feasibility formulation
sum_{x in L} x = 3 for all 156 lines), verify it against all 156 lines, then verify
the handle: delete a point p -> 77 points with exactly 6 deficient lines, those being
the 6 lines through p, and p outside the 77-set.
"""
import itertools
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ovoid_lib import Board, build_w3, hist_of, line_counts, check_handle

HERE = os.path.dirname(os.path.abspath(__file__))


def find_3ovoid_q5(bd, verbose=True):
    from scipy.optimize import milp, LinearConstraint, Bounds
    from scipy.sparse import csr_matrix
    n, nl = bd.npts, bd.nlines
    A = np.zeros((nl, n), dtype=np.float64)
    for li, L in enumerate(bd.lines):
        A[li, list(L)] = 1.0
    cons = [LinearConstraint(csr_matrix(A), 3, 3)]
    t0 = time.time()
    res = milp(np.zeros(n), constraints=cons, integrality=np.ones(n),
               bounds=Bounds(np.zeros(n), np.ones(n)),
               options=dict(time_limit=120, disp=False, presolve=True))
    if verbose:
        print(f"  milp status={res.status} ({res.message}) t={time.time()-t0:.1f}s")
    if res.x is None:
        return None
    S = set(int(i) for i in np.flatnonzero(res.x > 0.5))
    return S


def main():
    bd = build_w3(5)
    bd.check()
    S = find_3ovoid_q5(bd)
    if S is None:
        print("q5: ILP gave no solution - calibration failed")
        return 1
    cnt = line_counts(bd, S)
    h = hist_of(cnt)
    print(f"  candidate: |S| = {len(S)}  line histogram = {h}")
    ok = (h == {3: bd.nlines}) and len(S) == 3 * 26
    print(f"  full verification against all {bd.nlines} lines: "
          f"{'*** 3-OVOID of W(3,5) CONFIRMED ***' if ok else 'FAILED'}")
    if not ok:
        return 1
    out = dict(q=5, size=len(S), hist={str(k): v for k, v in h.items()},
               points=sorted(S), verification="all 156 lines meet S in exactly 3 points")
    # ---- the handle
    print("  --- handle check: delete p from the 3-ovoid ---")
    hd = check_handle(bd, S, 3)
    assert hd["deficient_are_lines_through_p"], "HANDLE FAILS at q=5"
    assert hd["p_outside"], "p not outside"
    assert hd["every_line_through_p_has_m_minus_1"] and hd["every_other_line_has_m"]
    # converse: adding p back must give the 3-ovoid, and the 6 deficient lines are
    # concurrent at p, so no OTHER point is on all 6 of them.
    Sp = S - {hd["p"]}
    cntp = line_counts(bd, Sp)
    defi = set(int(li) for li in np.flatnonzero(cntp < 3))
    others = [x for x in range(bd.npts) if x not in Sp]
    conc = [x for x in others if defi <= set(int(t) for t in bd.plines[x])]
    print(f"  points incident with all 6 deficient lines: {conc} "
          f"(must be exactly [p={hd['p']}], i.e. the deficiency is concurrent)")
    out["handle"] = hd
    out["concurrency_points"] = conc
    out["concurrency_unique"] = (conc == [hd["p"]])
    assert out["concurrency_unique"], "deficient lines are not uniquely concurrent"
    # every one of the 78 points gives such a set
    n_ok = 0
    for p in sorted(S):
        hh = check_handle_silent(bd, S, p, 3)
        n_ok += 1 if hh else 0
    print(f"  handle verified for {n_ok}/{len(S)} choices of p in S")
    out["handle_verified_for_all_p_in_S"] = (n_ok == len(S))
    with open(os.path.join(HERE, "q5_3ovoid.json"), "w") as f:
        json.dump(out, f)
    print("  wrote q5_3ovoid.json")
    return 0


def check_handle_silent(bd, S, p, m):
    Sp = set(S) - {p}
    cnt = line_counts(bd, Sp)
    thr = set(bd.plines[p])
    defi = set(int(li) for li in np.flatnonzero(cnt < m))
    return defi == thr and all(cnt[li] == m - 1 for li in thr)


if __name__ == "__main__":
    sys.exit(main())
