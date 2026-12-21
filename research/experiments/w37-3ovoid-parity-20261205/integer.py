"""Exhibit an explicit INTEGER solution of A x = m*1 -- no 0/1 constraint.

If the system is solvable modulo every prime then it is solvable over Z (the
quotient Z^n / L is finite).  At q=7 the only prime dividing q+1 is 2, and the
constant vector covers every odd prime, so an integer solution must exist for
every m.  We confirm by solving and then re-checking every line by hand.
"""
import json

import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix

from geom import make


def integer_solution(q, m, bound=40):
    pts, idx, lines, _ = make(q)
    n = len(pts)
    rows, cols = [], []
    for i, L in enumerate(lines):
        for p in L:
            rows.append(i)
            cols.append(idx[p])
    A = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(len(lines), n))
    cons = LinearConstraint(A, np.full(len(lines), m), np.full(len(lines), m))
    res = milp(c=np.zeros(n), constraints=cons,
               integrality=np.ones(n), bounds=Bounds(-bound, bound))
    x = None if res.x is None else [int(round(v)) for v in res.x]
    ok = None
    if x is not None:
        ok = all(sum(x[idx[p]] for p in L) == m for L in lines)
    return {
        "q": q, "m": m, "status": int(res.status), "message": res.message[:80],
        "success": bool(res.success), "verified_all_lines": ok,
        "sum_x": None if x is None else sum(x),
        "min_x": None if x is None else min(x),
        "max_x": None if x is None else max(x),
        "abs_sum": None if x is None else sum(abs(v) for v in x),
        "n_nonzero": None if x is None else sum(1 for v in x if v),
        "x_first20": None if x is None else x[:20],
    }


if __name__ == "__main__":
    out = [integer_solution(7, m) for m in (1, 2, 3, 4)]
    out += [integer_solution(5, 3), integer_solution(3, 2)]
    for r in out:
        print(f"q={r['q']} m={r['m']}: status={r['status']} verified={r['verified_all_lines']} "
              f"sum_x={r['sum_x']} range=[{r['min_x']},{r['max_x']}] L1={r['abs_sum']} nnz={r['n_nonzero']}")
        print(f"   {r['message']}")
    with open("output/integer.json", "w") as f:
        json.dump(out, f, indent=1)
    print("written output/integer.json")
