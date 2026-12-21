"""Independent ILP check of the orbit-subset problem (HiGHS via scipy).

Reads an orbinc file (K orbits x NL constraints) and decides
    A x = m,  x in {0,1}^K
exactly as a 0/1 program, independently of orbsearch.c.
"""

import sys
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds


def load(path):
    with open(path) as f:
        K, NL = map(int, f.readline().split())
        A = np.zeros((NL, K), dtype=float)
        for i in range(K):
            row = list(map(int, f.readline().split()))
            assert len(row) == NL
            A[:, i] = row
    return A, K, NL


def solve(path, m, time_limit=300.0):
    A, K, NL = load(path)
    res = milp(
        c=np.zeros(K),
        constraints=LinearConstraint(A, lb=m, ub=m),
        integrality=np.ones(K),
        bounds=Bounds(0, 1),
        options=dict(time_limit=time_limit, presolve=True, disp=False),
    )
    return dict(path=path, m=m, K=K, NL=NL, status=int(res.status),
                message=str(res.message), fun=None if res.fun is None else float(res.fun),
                x=None if res.x is None else [int(round(v)) for v in res.x])


if __name__ == "__main__":
    import json
    out = []
    for path in sys.argv[1:]:
        for m in (3,):
            r = solve(path, m)
            r["path"] = r["path"].split("/")[-1].split("\\")[-1]
            if r["x"] is not None:
                r["nchosen"] = sum(r["x"])
            out.append(r)
            print(json.dumps(r)[:400])
    json.dump(out, open("output/ilp_m3.json", "w"), indent=1)
