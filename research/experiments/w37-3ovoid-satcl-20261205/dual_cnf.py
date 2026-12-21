"""Dual side: m-covers of W(3,q) = m-ovoids of Q(4,q), as cardinality SAT.

Variables are the 400 isotropic lines.  The constraint is, for every point p,
exactly m of the q+1 lines through p are selected (A^T y = m*1).  K1663 records
this side as decided only at m = 1 and m = q (and unused at q = 7 for m = 2..6).

    python dual_cnf.py --q 7 --m 1 --time 60
"""

import argparse
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "w37-3ovoid-plane-20261205"))

import wplane  # noqa: E402
from pysat.card import IDPool, CardEnc, EncType  # noqa: E402
from pysat.formula import CNF  # noqa: E402
from pysat.solvers import Solver  # noqa: E402


def build(q, m, sb=True):
    geo = wplane.build(q)
    n = geo["n"]
    nl = len(geo["iso_lines"])
    cnf = CNF()
    vpool = IDPool()

    def v(i):
        return vpool.id(("y", i))

    for p in range(n):
        lits = [v(li) for li in geo["lines_through"][p]]
        for cl in CardEnc.atmost(lits=lits, bound=m, vpool=vpool,
                                 encoding=EncType.totalizer).clauses:
            cnf.append(cl)
        for cl in CardEnc.atleast(lits=lits, bound=m, vpool=vpool,
                                 encoding=EncType.totalizer).clauses:
            cnf.append(cl)
    if sb:
        cnf.append([v(0)])  # PSp(4,q) is transitive on the lines
    return cnf, v, nl


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, required=True)
    ap.add_argument("--m", type=int, required=True)
    ap.add_argument("--solver", default="cadical195")
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    t0 = time.time()
    cnf, v, nl = build(a.q, a.m)
    t1 = time.time()
    with Solver(name=a.solver) as s:
        s.append_formula(cnf.clauses)
        res = s.solve()
        st = s.accum_stats()
        rec = {"side": "line", "q": a.q, "m": a.m, "solver": a.solver,
               "vars": cnf.nv, "clauses": len(cnf.clauses),
               "build_s": round(t1 - t0, 2),
               "wall_s": round(time.time() - t1, 2),
               "status": "sat" if res else "unsat",
               "stats": {k: int(x) for k, x in st.items()}}
        if res:
            model = s.get_model()
            tgt = {v(i): i for i in range(nl)}
            sol = sorted(tgt[lit] for lit in model if lit in tgt)
            rec["size"] = len(sol)
            rec["solution"] = sol
    if a.out:
        os.makedirs(os.path.dirname(a.out), exist_ok=True)
        json.dump(rec, open(a.out, "w"), indent=1)
    print(json.dumps({k: rec[k] for k in rec if k != "solution"}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
