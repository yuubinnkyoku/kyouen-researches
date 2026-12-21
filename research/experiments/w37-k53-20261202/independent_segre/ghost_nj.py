"""Ghost distribution of |S cap L| over the NON-isotropic lines.

For an m-ovoid S of W(3,q) put n_j = #{non-isotropic lines L : |S cap L| = j}.
The line polarity L -> L^perp is a fixed-point-free involution on the set of
non-isotropic lines (a line is fixed iff it is isotropic), hence

    (i)   n_j = n_{2m-j}                                  (PROVED, polar-pair identity)
    (ii)  sum_j n_j        = q^2 (q^2+1)
    (iii) sum_j j n_j      = m q^2 (q^2+1)                (= |S| q^2; follows from (i))
    (iv)  sum_j C(j,2) n_j = N q (m(q-1)+1)/2,  N = m(q^2+1)

(iv) is the count of non-collinear pairs of S-points.  This script exhibits an
explicit NON-NEGATIVE INTEGER solution of (i)-(iv) for every (q,m) tested,
in particular for q=7, m=3, where no 3-ovoid is known.  So even the second-order
line distribution is blind (cf. K1516 for the first-order statement).
"""
from __future__ import annotations

import itertools
import json

from sympy import Rational, nsimplify


def moment_system(q, m):
    N = m * (q * q + 1)
    return {
        "sum_n": q * q * (q * q + 1),
        "sum_jn": N * q * q,
        "sum_c2n": Rational(N * q * (m * (q - 1) + 1), 2),
    }


def ghost(q, m, bound=None):
    """Find non-negative integers n_0..n_{2m} with n_j = n_{2m-j} satisfying (ii),(iv)."""
    t = moment_system(q, m)
    if t["sum_c2n"].q != 1:
        return {"feasible": False, "reason": "moment (iv) not integral"}
    S2 = t["sum_n"]
    C2 = int(t["sum_c2n"])
    # unknowns n_0..n_m with n_j = n_{2m-j}  (free: n_0..n_m, with n_m counted once)
    # sum: 2(n_0+...+n_{m-1}) + n_m = S2
    # c2 : sum_{j} C(j,2) n_j, symmetric pairing
    cand = []
    rng = range(0, S2 + 1)
    best = None
    # brute force over the low block with a target, using the linear structure
    for n0 in rng:
        rest = S2 - 2 * n0
        if rest < 0:
            break
        for j in range(1, m + 1):
            mult = 1 if j == m else 2
            if rest % mult:
                continue
            nj = rest // mult
            full = [0] * (2 * m + 1)
            full[0] += n0
            full[2 * m] += n0
            full[j] += nj
            if 2 * m - j != j:
                full[2 * m - j] += nj
            c2 = sum(jj * (jj - 1) // 2 * full[jj] for jj in range(2 * m + 1))
            if c2 == C2:
                return {"feasible": True, "q": q, "m": m,
                        "n": {str(i): v for i, v in enumerate(full) if v},
                        "checks": {"sum_n": sum(full), "sum_jn": sum(i * full[i] for i in range(2 * m + 1)),
                                   "sum_c2n": c2, "targets": {k: str(v) for k, v in t.items()}}}
    return {"feasible": False, "reason": "no single-class solution found in this family"}


if __name__ == "__main__":
    out = []
    for (q, m) in [(3, 1), (3, 2), (5, 2), (5, 3), (7, 2), (7, 3), (7, 4), (9, 5), (11, 6), (13, 7)]:
        r = ghost(q, m)
        out.append(r)
        print(json.dumps(r))
    with open("ghost_nj.json", "w") as f:
        json.dump(out, f, indent=1)
