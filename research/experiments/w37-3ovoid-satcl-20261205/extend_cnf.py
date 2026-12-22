"""Extend a fixed 2-ovoid of the line side (Q(4,7)) to m = 3 or m = 4.

The line side has 400 variables (the isotropic lines) and one row per point:
exactly m of the 8 lines through the point are selected (A^T y = m*1).

Given a 2-cover Y0 (a set of 100 lines with every point on exactly 2 of them),
the extension problem keeps Y0 fixed:

    every point already has 2 used lines, so among the 6 remaining lines
    through it we need   m = 3 -> exactly 1,   m = 4 -> exactly 2.

Written as: unit clauses y_L for L in Y0, and one cardinality row per point on
the remaining 7 lines with bound m - 2.  The fixed lines are also frozen to 1
in the cardinality rows, which is equivalent and tighter: the row on all 8
lines with target m and the 2 fixed units gives the same thing; we use the
6-line row to keep the encoding small.

    python extend_cnf.py --fix output/dual_q7_m2.json --m 3 --time 600
    python extend_cnf.py --gen2 --seed 7 --out output/dual_q7_m2_seed7.json
"""

import argparse
import json
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "w37-3ovoid-plane-20261205"))

import wplane  # noqa: E402
from pysat.card import IDPool, CardEnc, EncType  # noqa: E402
from pysat.formula import CNF  # noqa: E402
from pysat.solvers import Solver  # noqa: E402


def row_exactly(cnf, vpool, lits, need):
    if need < 0 or need > len(lits):
        return
    for cl in CardEnc.atmost(lits=lits, bound=need, vpool=vpool,
                             encoding=EncType.totalizer).clauses:
        cnf.append(cl)
    for cl in CardEnc.atleast(lits=lits, bound=need, vpool=vpool,
                              encoding=EncType.totalizer).clauses:
        cnf.append(cl)


def cover_profile(q, Y):
    """Recompute, from the geometry, how many selected lines pass through each point."""
    geo = wplane.build(q)
    nl = len(geo["iso_lines"])
    if any(not (0 <= y < nl) for y in Y) or len(set(Y)) != len(Y):
        return None
    loads = {}
    for p in range(geo["n"]):
        k = sum(1 for li in geo["lines_through"][p] if li in set(Y))
        loads[k] = loads.get(k, 0) + 1
    return loads


def plane_lines(geo):
    """For every point p, the isotropic lines contained in the plane p^perp.

    A line L satisfies L subset p^perp iff p lies on L^perp, and there are
    exactly q+1 such lines (the perps of the q+1 lines through p).
    """
    out = []
    lines = [set(L) for L in geo["iso_lines"]]
    for p in range(geo["n"]):
        S = set(geo["perp"][p])
        out.append([li for li, L in enumerate(lines) if L <= S])
    return out


def build_fixed(q, m, fixed, planes=False):
    geo = wplane.build(q)
    nl = len(geo["iso_lines"])
    fixed = set(fixed)
    cnf = CNF()
    vpool = IDPool()

    def v(i):
        return vpool.id(("y", i))

    for L in fixed:
        cnf.append([v(L)])
    need = m - 2
    for p in range(geo["n"]):
        rem = [v(li) for li in geo["lines_through"][p] if li not in fixed]
        row_exactly(cnf, vpool, rem, need)
    if planes:
        # implied by the point rows for any m-cover: the plane p^perp holds
        # exactly m lines of the cover (50m lines cover 57m point-plane
        # incidences as 1 per line outside the plane, 8 per line inside:
        # 50m + 7*s = 57m -> s = m).  With the fixed 2-cover this is
        # sum of the remaining 6 lines in p^perp = m - 2.
        for p in range(geo["n"]):
            rem = [v(li) for li in plane_lines_cache(geo)[p] if li not in fixed]
            row_exactly(cnf, vpool, rem, need)
    return cnf, v, nl


_PLANE_CACHE = {}


def plane_lines_cache(geo):
    key = geo["q"]
    if key not in _PLANE_CACHE:
        _PLANE_CACHE[key] = plane_lines(geo)
    return _PLANE_CACHE[key]


def solve_cnf(cnf, solver_name, limit=0.0):
    """Solve cnf.  limit > 0 is honoured only by the interruptible solvers
    (glucose4 etc.; cadical195 ignores interrupt); res is None at the limit."""
    import threading
    t1 = time.time()
    with Solver(name=solver_name, use_timer=bool(limit)) as s:
        s.append_formula(cnf.clauses)
        if limit:
            th = threading.Timer(limit, s.interrupt)
            th.daemon = True
            th.start()
            res = s.solve_limited(expect_interrupt=True)
            th.cancel()
        else:
            res = s.solve()
        st = s.accum_stats()
        status = "limit" if res is None else ("sat" if res else "unsat")
        rec = {"status": status,
               "wall_s": round(time.time() - t1, 2),
               "stats": {k: int(x) for k, x in st.items()}}
        sol = None
        if res:
            model = s.get_model()
            sol = [lit for lit in model if lit > 0]
        return rec, sol


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, default=0)
    ap.add_argument("--fix", default="")
    ap.add_argument("--m", type=int, default=0)
    ap.add_argument("--solver", default="cadical195")
    ap.add_argument("--time", type=float, default=0.0)
    ap.add_argument("--limit", type=float, default=0.0)
    ap.add_argument("--out", default="")
    ap.add_argument("--cnf", default="")
    ap.add_argument("--proof", default="")
    ap.add_argument("--budget", type=int, default=0)
    ap.add_argument("--planes", action="store_true")
    ap.add_argument("--gen2", action="store_true")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--force1", type=int, default=0)
    ap.add_argument("--force0", type=int, default=0)
    a = ap.parse_args()

    if a.gen2:
        # generate another 2-cover: plain dual CNF for m=2 plus random units
        geo = wplane.build(a.q)
        nl = len(geo["iso_lines"])
        rng = random.Random(a.seed)
        cnf = CNF()
        vpool = IDPool()

        def v(i):
            return vpool.id(("y", i))

        for p in range(geo["n"]):
            row_exactly(cnf, vpool, [v(li) for li in geo["lines_through"][p]], 2)
        picks = rng.sample(range(nl), a.force1 + a.force0)
        for i in picks[:a.force1]:
            cnf.append([v(i)])
        for i in picks[a.force1:]:
            cnf.append([-v(i)])
        t0 = time.time()
        with Solver(name=a.solver) as s:
            s.append_formula(cnf.clauses)
            res = s.solve()
            st = s.accum_stats()
            rec = {"q": a.q, "m": 2, "seed": a.seed, "solver": a.solver,
                   "forced_one": picks[:a.force1], "forced_zero": picks[a.force1:],
                   "status": "sat" if res else "unsat",
                   "wall_s": round(time.time() - t0, 2),
                   "stats": {k: int(x) for k, x in st.items()}}
            if res:
                model = s.get_model()
                tgt = {v(i): i for i in range(nl)}
                sol = sorted(tgt[lit] for lit in model if lit in tgt)
                rec["solution"] = sol
                rec["size"] = len(sol)
                rec["profile"] = {str(k): c for k, c in
                                  cover_profile(a.q, sol).items()}
        if a.out:
            os.makedirs(os.path.dirname(a.out), exist_ok=True)
            json.dump(rec, open(a.out, "w"), indent=1)
        print(json.dumps({k: rec[k] for k in rec if k != "solution"}, indent=1))
        return 0

    fixrec = json.load(open(a.fix))
    fixed = fixrec["solution"]
    if not a.q:
        a.q = fixrec["q"]
    prof = cover_profile(a.q, fixed)
    rec = {"q": a.q, "m": a.m, "fix": a.fix, "fixed_size": len(fixed),
           "fixed_profile": None if prof is None else {str(k): c for k, c in prof.items()},
           "solver": a.solver}
    cnf, v, nl = build_fixed(a.q, a.m, fixed, planes=a.planes)
    rec["planes"] = bool(a.planes)
    rec["vars"] = cnf.nv
    rec["clauses"] = len(cnf.clauses)
    rec["limit_s"] = a.limit
    if a.cnf:
        with open(a.cnf, "w") as fh:
            fh.write(f"p cnf {cnf.nv} {len(cnf.clauses)}\n")
            for cl in cnf.clauses:
                fh.write(" ".join(str(x) for x in cl) + " 0\n")
    if a.proof or a.budget:
        # CaDiCaL195: DRAT proof output and/or a conflict budget
        from pysat.solvers import Cadical195
        t1 = time.time()
        s = Cadical195(bootstrap_with=cnf.clauses, with_proof=bool(a.proof))
        if a.budget:
            s.conf_budget(a.budget)
        res = s.solve_limited() if (a.budget or a.limit) else s.solve()
        st = s.accum_stats()
        status = "limit" if res is None else ("sat" if res else "unsat")
        sub = {"status": status, "wall_s": round(time.time() - t1, 2),
               "stats": {k: int(x) for k, x in st.items()}}
        sol = None
        if res:
            sol = [lit for lit in s.get_model() if lit > 0]
        elif res is False and a.proof:
            proof = s.get_proof()
            rec["proof_lines"] = len(proof)
            rec["proof_literals"] = sum(len(line.split()) - 1 for line in proof)
            if a.proof != "-":
                with open(a.proof, "w") as fh:
                    for line in proof:
                        fh.write(line + "\n")
                rec["proof"] = a.proof
        s.delete()
    else:
        sub, sol = solve_cnf(cnf, a.solver, a.limit)
    rec.update(sub)
    if sol is not None:
        # keep only the line variables (auxiliary cardinality variables exist too)
        tgt = {v(i): i for i in range(nl)}
        Y = sorted(tgt[lit] for lit in sol if lit in tgt)
        rec["size"] = len(Y)
        rec["profile"] = {str(k): c for k, c in cover_profile(a.q, Y).items()}
        rec["includes_fixed"] = set(fixed) <= set(Y)
        rec["solution"] = Y if rec["profile"] == {str(a.m): wplane.build(a.q)["n"]} \
            and rec["includes_fixed"] else None
    if a.out:
        os.makedirs(os.path.dirname(a.out), exist_ok=True)
        json.dump(rec, open(a.out, "w"), indent=1)
    print(json.dumps({k: rec[k] for k in rec if k != "solution"}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
