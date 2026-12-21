"""Calibration of the exact pipeline: alpha(H) = 6 at q=3 and 17 at q=5.

Same encoding as sat_mis.py (edge clauses + totalizer cardinality constraint),
run on H(q) directly: SAT at k=alpha_lb (witness), UNSAT at k=alpha_lb+1.
"""
import json, time
from pysat.formula import CNF, IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
from build import build, chart


def one(q, k):
    POINTS, IDX, LINES, adj = build(q)
    coord, Hg, mism = chart(q, adj, POINTS)
    keys = sorted(Hg)
    idx = {c: i for i, c in enumerate(keys)}
    E = [(idx[c], idx[d]) for c in keys for d in Hg[c] if idx[c] < idx[d]]
    n = len(keys)
    vp = IDPool(); cnf = CNF()
    for u, v in E:
        cnf.append([-vp.id(u + 1), -vp.id(v + 1)])
    card = CardEnc.atleast([vp.id(i + 1) for i in range(n)], bound=k,
                           encoding=EncType.totalizer, top_id=vp.top)
    cnf.extend(card.clauses)
    t0 = time.time()
    with Solver(name="cadical195", bootstrap_with=cnf.clauses) as s:
        st = s.solve()
        model = s.get_model() if st else None
    dt = round(time.time() - t0, 3)
    res = dict(q=q, n=n, m=len(E), chart_mismatch=mism, k=k,
               result="SAT" if st else "UNSAT", solve_s=dt, nv=cnf.nv)
    if st:
        W = [i for i in range(n) if model[i] > 0]
        Es = {tuple(sorted(e)) for e in E}
        bad = sum(1 for i in range(len(W)) for j in range(i + 1, len(W))
                  if tuple(sorted((W[i], W[j]))) in Es)
        res.update(witness_size=len(W), witness=sorted(W), edges_inside=bad)
    return res


if __name__ == "__main__":
    out = []
    for q, lb in ((3, 6), (5, 17)):
        r1 = one(q, lb)        # must be SAT with a witness of size lb
        r2 = one(q, lb + 1)    # must be UNSAT  => alpha = lb
        out.append({"q": q, "alpha_lb": lb, "sat_run": r1, "unsat_run": r2,
                    "alpha_exact": lb if (r1["result"] == "SAT"
                                          and r2["result"] == "UNSAT") else None})
        print(json.dumps(out[-1]))
    open("calibration.json", "w").write(json.dumps(out, indent=1))
