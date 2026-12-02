"""Calibration of the exact pipeline: alpha(H) = 6 at q=3 and 17 at q=5.

Same encoding as sat_mis.py (edge clauses + totalizer cardinality constraint),
run on H(q) directly: SAT at k=alpha (witness), UNSAT at k=alpha+1.
"""
import json, time
from pysat.formula import CNF, IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
from build import build, chart


def alpha_exact(q):
    POINTS, IDX, LINES, adj = build(q)
    coord, Hg, mism = chart(q, adj, POINTS)
    keys = sorted(Hg)
    idx = {c: i for i, c in enumerate(keys)}
    E = [(idx[c], idx[d]) for c in keys for d in Hg[c] if idx[c] < idx[d]]
    n = len(keys)
    res = {"q": q, "n": n, "m": len(E), "chart_mismatch": mism}
    for k in range(n, 0, -1):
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
        if st:
            W = [i for i in range(n) if model[i] > 0]
            res.update(alpha_lb=k, sat_at_k=k, witness=sorted(W), solve_s=dt)
            # prove k+1 UNSAT
            vp2 = IDPool(); cnf2 = CNF()
            for u, v in E:
                cnf2.append([-vp2.id(u + 1), -vp2.id(v + 1)])
            card2 = CardEnc.atleast([vp2.id(i + 1) for i in range(n)], bound=k + 1,
                                    encoding=EncType.totalizer, top_id=vp2.top)
            cnf2.extend(card2.clauses)
            t1 = time.time()
            with Solver(name="cadical195", bootstrap_with=cnf2.clauses) as s2:
                st2 = s2.solve()
            res.update(unsat_at_k1=(st2 is False), alpha_ub=k,
                       unsat_s=round(time.time() - t1, 3))
            res["alpha_exact"] = k if (st and st2 is False) else None
            print(json.dumps(res))
            return res
    print(json.dumps(res))
    return res


if __name__ == "__main__":
    out = [alpha_exact(3), alpha_exact(5)]
    open("calibration.json", "w").write(json.dumps(out, indent=1))
