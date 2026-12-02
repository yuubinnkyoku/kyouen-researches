"""Exact max independent set on H' (294 v, 6048 e) via cardinality-constrained SAT.

Decision form:  is there an independent set of size k?   (hard edge clauses + one
cardinality constraint).  UNSAT for k proves alpha < k; SAT returns a witness.
Three encodings x several CDCL backends, all inside PySAT.
"""
import argparse, json, sys, threading, time
from pathlib import Path

HERE = Path(__file__).resolve().parent

from pysat.formula import CNF, IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver


def load(path):
    toks = Path(path).read_text().split()
    n, m = int(toks[0]), int(toks[1])
    vals = list(map(int, toks[2:]))
    E = [(vals[2 * i], vals[2 * i + 1]) for i in range(m)]
    return n, E


ENC = {"totalizer": EncType.totalizer, "seqcounter": EncType.seqcounter,
       "cardnetwrk": EncType.cardnetwrk, "sortnetwrk": EncType.sortnetwrk,
       "kmtotalizer": EncType.kmtotalizer, "mtotalizer": EncType.mtotalizer}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--graph", default=str(HERE / "Hprime_q7.txt"))
    ap.add_argument("--k", type=int, default=32)
    ap.add_argument("--enc", default="totalizer")
    ap.add_argument("--solver", default="cadical195")
    ap.add_argument("--time", type=float, default=480.0)
    ap.add_argument("--witness", default="", help="file of literals to phase-set")
    ap.add_argument("--out", default="")
    a = ap.parse_args()

    n, E = load(a.graph)
    t0 = time.time()
    vp = IDPool()
    cnf = CNF()
    for u, v in E:
        cnf.append([-vp.id(u + 1), -vp.id(v + 1)])
    lits = [vp.id(i + 1) for i in range(n)]
    card = CardEnc.atleast(lits, bound=a.k, encoding=ENC[a.enc], top_id=vp.top)
    cnf.extend(card.clauses)
    elab = time.time() - t0
    info = dict(graph=str(a.graph), n=n, m=len(E), k=a.k, enc=a.enc,
                solver=a.solver, nv=cnf.nv, nclauses=len(cnf.clauses),
                encode_s=round(elab, 2), time_limit=a.time)

    phases = []
    if a.witness and Path(a.witness).exists():
        toks = Path(a.witness).read_text().split()
        sz = int(toks[0])
        phases = [vp.id(int(x) + 1) for x in toks[1:1 + sz]]

    status = {"res": "TIMEOUT", "witness": None}
    solver = Solver(name=a.solver, bootstrap_with=cnf.clauses)
    if phases:
        solver.set_phases(phases)
    timer = threading.Timer(a.time, solver.interrupt)
    timer.start()
    t1 = time.time()
    try:
        res = solver.solve_limited(expect_interrupt=True)
    finally:
        timer.cancel()
    dt = time.time() - t1
    st = solver.get_status()
    if st is True:
        model = solver.get_model()
        W = [i for i in range(n) if model[i] > 0]
        assert len(W) >= a.k
        # independent-set check, independent of the solver
        Es = {tuple(sorted(e)) for e in E}
        bad = sum(1 for i in range(len(W)) for j in range(i + 1, len(W))
                  if tuple(sorted((W[i], W[j]))) in Es)
        status = {"res": "SAT", "size": len(W), "witness": sorted(W),
                  "witness_edges_inside": bad}
    elif st is False:
        status = {"res": "UNSAT"}
    else:
        status = {"res": "TIMEOUT", "partial": solver.get_status()}
    solver.delete()
    info.update(status)
    info["solve_s"] = round(dt, 2)
    print(json.dumps(info))
    if a.out:
        Path(a.out).write_text(json.dumps(info, indent=1))


if __name__ == "__main__":
    main()
