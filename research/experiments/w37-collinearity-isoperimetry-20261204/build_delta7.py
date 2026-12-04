"""Construct an exact Delta = 7 extremal set for W(3,7)  (optional, ~2 min).

The Delta >= 7 bound of delta_bound.py is *sharp*: there is a 150-point set
whose line-load profile is {2:7, 3:386, 4:7}.  This script builds one.

The Delta = 7 profile is forced (K1649): p = n = 7, every |d_L| = 1, the seven
4-lines are concurrent, the seven 2-lines are concurrent, and every 4-line is
skew to every 2-line.  Here such a pair is found by enumerating the 7-cliques
of the concurrency graph, and the point set is then produced by an exact
integer program (HiGHS via scipy.optimize.milp):

    find x in {0,1}^400 with   sum_p x_p = 150
    and  sum_{p in L} x_p = 4 for the seven 4-lines,
         sum_{p in L} x_p = 2 for the seven 2-lines,
         sum_{p in L} x_p = 3 for every other isotropic line.

Writes output/delta7_witness.json; delta_bound.py re-verifies that file.

Run:  python build_delta7.py
"""

import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from delta_bound import cross_skew_seven_cliques, meet_bitsets  # noqa: E402
from geom import W  # noqa: E402
from iso import geo, line_loads, measure  # noqa: E402


def main():
    t0 = time.time()
    q = 7
    w = geo(q)
    meet = meet_bitsets(w)
    n, NP = len(w.iso_idx), len(w.pts)
    cs = cross_skew_seven_cliques(w, meet, K=7)
    members = lambda B: [i for i in range(n) if (B >> i) & 1]  # noqa: E731
    P, N = members(cs["witness"][0]), members(cs["witness"][1])
    print(f"4-lines P={P}\n2-lines N={N}")

    from scipy.optimize import Bounds, LinearConstraint, milp
    from scipy.sparse import lil_matrix

    tgt = [3] * n
    for l in P:
        tgt[l] = 4
    for l in N:
        tgt[l] = 2
    A = lil_matrix((n + 1, NP))
    for l in range(n):
        for p in w.iso_idx[l]:
            A[l, p] = 1
    for p in range(NP):
        A[n, p] = 1
    lo = np.array(tgt + [150], dtype=float)
    res = milp(c=np.zeros(NP),
               constraints=LinearConstraint(A.tocsr(), lo, lo.copy()),
               integrality=np.ones(NP), bounds=Bounds(0, 1),
               options={"time_limit": 600, "presolve": True})
    print(f"milp status={res.status} {res.message} ({time.time() - t0:.0f} s)")
    if res.status != 0 or res.x is None:
        raise SystemExit("no feasible set found -- keep the bound at Delta >= 7")

    idx = sorted(i for i in range(NP) if round(res.x[i]) == 1)
    assert len(idx) == 150, len(idx)
    S = {w.idx[w.pts[i]] for i in idx}
    loads = line_loads(w, S)
    prof = {v: loads.count(v) for v in sorted(set(loads))}
    delta = sum((v - 3) ** 2 for v in loads) // 2
    entry = measure(w, S, 3)
    print(f"profile={prof} Delta={delta} V={entry['V']} edges={entry['edges']}")
    assert prof == {2: 7, 3: 386, 4: 7}, prof
    assert delta == 7, delta
    assert entry["V"] == "14", entry["V"]

    out = {"q": q, "m": 3, "delta": delta, "profile": prof,
           "points": idx, "order": "lex",
           "V": entry["V"], "edges": entry["edges"],
           "four_lines": P, "two_lines": N,
           "note": "extremal 150-set for Delta = 7 (not a 3-ovoid)"}
    path = os.path.join(HERE, "output", "delta7_witness.json")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print(f"wrote {os.path.relpath(path, HERE)} ({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    main()
