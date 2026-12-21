"""m-ovoids of W(3,q) as a cardinality-constraint SAT instance (pysat).

Rows
  (L)  every isotropic line:  exactly m of its q+1 points
  (P)  every point p:         sum_{x in p^perp} x_x = (q+1)m - q*x_p
       imposed as two guarded cardinality rows on the q^2+q points of
       p^perp minus p:
           x_p  ->  sum >= (q+1)m - q - 1  and  sum <= (q+1)m - q - 1
           ~x_p ->  sum >= (q+1)m          and  sum <= (q+1)m
  (PP) every non-isotropic line pair (M, M^perp):
           |S cap M| + |S cap M^perp| = 2m   (implied, redundant)
  (SB) x_0 = 1 (lossless: PSp(4,q) is transitive on the points);
       optional x_q0 = 1 on a fixed isotropic line through 0 (lossless per
       the G_L transitivity used in w37-thas-envelope).

All rows are exact 0/1 cardinality constraints, so the encoding has no
relaxation.  `--proof` runs CaDiCaL with proof logging (DRAT) when it answers
UNSAT.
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
import lines as linemod  # noqa: E402
from pysat.card import IDPool, CardEnc, EncType  # noqa: E402
from pysat.formula import CNF  # noqa: E402
from pysat.solvers import Solver  # noqa: E402


def _card_atmost(lits, bound, vpool):
    if bound >= len(lits):
        return []
    if bound < 0:
        return [[]]
    return CardEnc.atmost(lits=lits, bound=bound, vpool=vpool,
                         encoding=EncType.totalizer).clauses


def _card_atleast(lits, bound, vpool):
    if bound <= 0:
        return []
    if bound > len(lits):
        return [[]]
    return CardEnc.atleast(lits=lits, bound=bound, vpool=vpool,
                           encoding=EncType.totalizer).clauses


def build(q, m, planes=True, polar=False, break2=False, sb=True):
    t0 = time.time()
    geo = wplane.build(q)
    n = geo["n"]
    cnf = CNF()
    vpool = IDPool()

    def v(i):
        return vpool.id(("x", i))

    # (L)
    for L in geo["iso_lines"]:
        lits = [v(i) for i in L]
        for cl in _card_atmost(lits, m, vpool):
            cnf.append(cl)
        for cl in _card_atleast(lits, m, vpool):
            cnf.append(cl)

    # (P)
    if planes:
        for p in range(n):
            others = [i for i in geo["perp"][p] if i != p]
            lits = [v(i) for i in others]
            hi = (q + 1) * m
            lo = hi - q - 1  # value of sum(others) when x_p = 1
            # x_p = 1 -> lo <= sum <= lo ; x_p = 0 -> hi <= sum <= hi
            for cl in _card_atmost(lits, lo, vpool):
                cnf.append([-v(p)] + cl)
            for cl in _card_atleast(lits, lo, vpool):
                cnf.append([-v(p)] + cl)
            for cl in _card_atmost(lits, hi, vpool):
                cnf.append([v(p)] + cl)
            for cl in _card_atleast(lits, hi, vpool):
                cnf.append([v(p)] + cl)

    # (PP)
    npairs = 0
    if polar:
        _, pairs = linemod.polar_pairs(q)
        for M, Mp in pairs:
            lits = [v(i) for i in sorted(set(M) | set(Mp))]
            for cl in _card_atmost(lits, 2 * m, vpool):
                cnf.append(cl)
            for cl in _card_atleast(lits, 2 * m, vpool):
                cnf.append(cl)
            npairs += 1

    # (SB)
    if sb:
        cnf.append([v(0)])
        if break2:
            L0 = geo["iso_lines"][geo["lines_through"][0][0]]
            q0 = min(i for i in L0 if i != 0)
            cnf.append([v(q0)])
    return cnf, v, n, npairs, round(time.time() - t0, 2)


def solve(q, m, time_limit=0.0, solver_name="cadical195", planes=True,
          polar=False, break2=False, proof=False, out=None):
    t0 = time.time()
    cnf, v, n, npairs, build_s = build(q, m, planes, polar, break2)
    rec = {"q": q, "m": m, "solver": solver_name, "planes": planes,
           "polar": polar, "polar_rows": npairs, "break2": break2,
           "vars": cnf.nv, "clauses": len(cnf.clauses),
           "build_s": build_s}
    t1 = time.time()
    kwargs = {}
    proof_file = None
    if proof and solver_name.startswith("cadical") or proof and solver_name.startswith("glucose"):
        proof_file = (out or os.path.join(HERE, "output", f"q{q}_m{m}")) + ".drat"
        kwargs["with_proof"] = True
    import threading
    print(f"[build] vars={cnf.nv} clauses={len(cnf.clauses)} build_s={build_s}",
          flush=True)
    with Solver(name=solver_name, **kwargs) as s:
        t_imp = time.time()
        s.append_formula(cnf.clauses)
        print(f"[import] {round(time.time() - t_imp, 2)} s", flush=True)
        # cadical is not reliably interruptible from a Python thread, so we do
        # not rely on an in-process limit: a monitor thread prints live stats
        # and the wall clock limit is enforced by the caller (`timeout`).
        stop = threading.Event()

        def mon():
            while not stop.wait(15):
                st = s.accum_stats()
                print("[stat] " + json.dumps({k: int(x) for k, x in st.items()}),
                      flush=True)

        if time_limit > 0:
            threading.Thread(target=mon, daemon=True).start()
        res = s.solve_limited(expect_interrupt=True)
        stop.set()
        stat = s.accum_stats()
        rec["wall_s"] = round(time.time() - t1, 2)
        rec["status"] = "sat" if res is True else ("unsat" if res is False else "limit")
        rec["stats"] = {k: int(x) for k, x in stat.items()}
        if proof_file:
            try:
                pf = s.get_proof()
                with open(proof_file, "w") as fh:
                    fh.write(pf)
                rec["proof_file"] = proof_file
            except Exception as exc:  # noqa: BLE001
                rec["proof_error"] = str(exc)
        if res is True:
            model = s.get_model()
            target = {v(i): i for i in range(n)}
            sol = sorted(target[lit] for lit in model if lit in target)
            rec["size"] = len(sol)
            rec["solution"] = sol
    if out:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        json.dump(rec, open(out, "w"), indent=1)
    print(json.dumps({k: rec[k] for k in rec if k != "solution"}, indent=1))
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, required=True)
    ap.add_argument("--m", type=int, required=True)
    ap.add_argument("--time", type=float, default=0.0)
    ap.add_argument("--solver", default="cadical195")
    ap.add_argument("--no-planes", action="store_true")
    ap.add_argument("--polar", action="store_true")
    ap.add_argument("--break2", action="store_true")
    ap.add_argument("--proof", action="store_true")
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    solve(a.q, a.m, a.time, a.solver, not a.no_planes, a.polar, a.break2,
          a.proof, a.out or None)
    return 0


if __name__ == "__main__":
    sys.exit(main())
