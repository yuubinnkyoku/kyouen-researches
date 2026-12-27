#!/usr/bin/env python3
"""Residual 2cover completion containing a fixed partial spread R (42 lines).

Usage: python residual.py --partner-k K [--solver cpsat|highs|sat] --time-limit S --workers W
Partner K identifies T=spreads[K] with |S0 & T|=8; R=S0-T (42 lines).

All solvers use the tracked W(3,7) line ordering (wplane.build(7), equal to
common.get_geom()).  A solution is a set C of 100 lines containing R with every
point load exactly 2; equivalently 58 further lines such that every point in
the R-support (336 points) gets one further line and every other point (64)
gets two.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
import argparse, json, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PACK = ROOT / "research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json"


def load_geom():
    sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
    import wplane
    geo = wplane.build(7)
    lines = [tuple(sorted(L)) for L in geo["iso_lines"]]
    through = geo["lines_through"]
    return lines, through


def get_R(spreads, k):
    S0 = set(spreads[8])
    T = set(spreads[k])
    assert len(S0 & T) == 8 and k != 8
    return sorted(S0 - T), sorted(T - S0), sorted(S0 & T)


def make_model(lines, through, R):
    Rset = set(R)
    incR = [0] * 400
    for l in R:
        for p in lines[l]:
            incR[p] += 1
    target = [2 - incR[p] for p in range(400)]
    assert set(target) == {1, 2} and target.count(1) == 8 * len(R) and target.count(2) == 400 - 8 * len(R)
    cand = [l for l in range(400) if l not in Rset]
    assert len(cand) == 400 - len(R)
    return cand, target, 100 - len(R)


def verify_solution(lines, through, R, chosen):
    C = sorted(set(R) | set(chosen))
    out = dict(size=len(C), distinct=len(C) == len(set(C)), contains_R=set(R) <= set(C))
    loads = [0] * 400
    for l in C:
        for p in lines[l]:
            loads[p] += 1
    out["loads_hist"] = {str(k): v for k, v in sorted(Counter(loads).items())}
    out["all_loads_2"] = all(x == 2 for x in loads)
    out["ok"] = bool(out["distinct"] and out["contains_R"] and out["all_loads_2"] and len(C) == 100)
    out["mask_hex"] = f"{sum(1 << l for l in C):0100x}"
    out["C"] = C
    return out


def solve_cpsat(lines, through, R, tl, workers, seed=0, objective=None, hint_C=None, log=False):
    from ortools.sat.python import cp_model
    cand, target, need = make_model(lines, through, R)
    Rset = set(R)
    model = cp_model.CpModel()
    x = {l: model.NewBoolVar(f"x{l}") for l in cand}
    for p in range(400):
        expr = sum(x[l] for l in through[p] if l not in Rset)
        model.Add(expr == target[p])
    # redundant cardinality (implied by summing point loads)
    model.Add(sum(x.values()) == need)
    if hint_C is not None:
        hs = set(hint_C)
        for l in cand:
            model.AddHint(x[l], 1 if l in hs else 0)
    if objective == "random":
        import random
        rnd = random.Random(seed)
        model.Minimize(sum(rnd.randint(0, 1000) * x[l] for l in cand))
    elif objective == "y0":
        y0 = set(load_y0())
        model.Minimize(sum(x[l] for l in cand if l in y0))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = tl
    solver.parameters.num_search_workers = workers
    solver.parameters.random_seed = seed
    if log:
        solver.parameters.log_search_progress = True
    t0 = time.time()
    status = solver.Solve(model)
    wall = time.time() - t0
    out = dict(solver="cpsat", status=solver.StatusName(status), wall=wall,
               workers=workers, time_limit=tl, seed=seed, objective=objective,
               num_branches=solver.NumBranches(), num_conflicts=solver.NumConflicts(),
               R=R, partner_hint=None)
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        chosen = [l for l in cand if solver.Value(x[l])]
        out["solution"] = verify_solution(lines, through, R, chosen)
    return out


def load_y0():
    # Y0 mask: K2903 / tracked artifacts.  Optional objective only.
    root = ROOT / "research/experiments"
    for p in root.rglob("y0_hex.txt"):
        h = p.read_text().strip().split()[0]
        return [i for i in range(400) if (int(h, 16) >> i) & 1]
    return []


def solve_highs(lines, through, R, tl, seed=0):
    import numpy as np
    from scipy.optimize import milp, LinearConstraint, Bounds
    from scipy.sparse import lil_matrix
    cand, target, need = make_model(lines, through, R)
    Rset = set(R)
    index = {l: j for j, l in enumerate(cand)}
    n = len(cand)
    A = lil_matrix((401, n), dtype=float)
    for p in range(400):
        for l in through[p]:
            if l not in Rset:
                A[p, index[l]] = 1.0
    A[400, :] = 1.0
    rhs = np.array(target + [need], dtype=float)
    c = np.zeros(n)
    t0 = time.time()
    res = milp(c=c, integrality=np.ones(n), bounds=Bounds(0, 1),
               constraints=LinearConstraint(A.tocsr(), rhs, rhs),
               options=dict(time_limit=tl, presolve=True, disp=False, mip_rel_gap=0.0))
    wall = time.time() - t0
    out = dict(solver="highs", status=str(res.status), message=res.message, wall=wall,
               time_limit=tl, R=R)
    if res.x is not None:
        chosen = [l for l, v in zip(cand, res.x) if v > 0.5]
        out["solution"] = verify_solution(lines, through, R, chosen)
        out["integrality_max_dev"] = float(np.max(np.abs(res.x - np.round(res.x))))
    return out


def solve_sat(lines, through, R, tl, seed=0, cardinality=False):
    from pysat.formula import CNF
    from pysat.card import CardEnc
    from pysat.solvers import Solver
    cand, target, need = make_model(lines, through, R)
    Rset = set(R)
    index = {l: j + 1 for j, l in enumerate(cand)}
    cnf = CNF()
    var_count = len(cand)
    def enc_exactly(vs, k):
        nonlocal var_count
        # pairwise at-most for k<=2
        if k == 1:
            for i in range(len(vs)):
                for j in range(i + 1, len(vs)):
                    cnf.append([-vs[i], -vs[j]])
            cnf.append(list(vs))
        elif k == 2:
            for i in range(len(vs)):
                for j in range(i + 1, len(vs)):
                    for k2 in range(j + 1, len(vs)):
                        cnf.append([-vs[i], -vs[j], -vs[k2]])
            for i in range(len(vs)):
                cnf.append([vs[j] for j in range(len(vs)) if j != i])
        else:
            raise ValueError(k)
    for p in range(400):
        vs = [index[l] for l in through[p] if l not in Rset]
        enc_exactly(vs, target[p])
    # cardinality total 58 (redundant; totalizer)
    if cardinality:
        lits = list(index.values())
        top_id = var_count
        enc = CardEnc.equals(lits=lits, bound=need, top_id=top_id, encoding=1)
        cnf.extend(enc.clauses)
        var_count = max(var_count, max(abs(x) for x in enc.clauses[-1]) if enc.clauses else top_id)
    t0 = time.time()
    out = dict(solver="sat", time_limit=tl, R=R, nvars_estimate=var_count)
    out["clauses"] = len(cnf.clauses)
    out["cardinality"] = cardinality
    with Solver(name="cadical195", bootstrap_with=cnf.clauses) as s:
        # static time limit via interrupt timer
        import threading
        timer = threading.Timer(tl, s.interrupt)
        timer.start()
        try:
            sat = s.solve_limited(expect_interrupt=True)
        finally:
            timer.cancel()
        wall = time.time() - t0
        out["status"] = "SAT" if sat is True else ("UNSAT" if sat is False else "UNKNOWN")
        out["wall"] = wall
        if sat is True:
            model = s.get_model()
            chosen = [l for l in cand if model[index[l] - 1] > 0]
            # cardinality top vars are above len(cand), ignored
            out["solution"] = verify_solution(lines, through, R, chosen)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--partner-k", type=int, required=True)
    ap.add_argument("--solver", default="cpsat", choices=["cpsat", "highs", "sat"])
    ap.add_argument("--time-limit", type=float, default=60.0)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--objective", default=None, choices=[None, "random", "y0"])
    ap.add_argument("--log", action="store_true")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    import json as J
    spreads = J.load(open(PACK))["spreads"]
    lines, through = load_geom()
    R, A, D = get_R(spreads, args.partner_k)
    if args.solver == "cpsat":
        out = solve_cpsat(lines, through, R, args.time_limit, args.workers, args.seed, args.objective, log=args.log)
    elif args.solver == "highs":
        out = solve_highs(lines, through, R, args.time_limit, args.seed)
    else:
        out = solve_sat(lines, through, R, args.time_limit, args.seed)
    out["partner_k"] = args.partner_k
    out["A"] = A
    out["D"] = D
    if args.out:
        Path(args.out).write_text(J.dumps(out, indent=1))
    summary = {k: v for k, v in out.items() if k not in ("R", "A", "D", "solution")}
    if "solution" in out:
        s = out["solution"]
        summary["solution"] = {k: v for k, v in s.items() if k != "C"}
        summary["solution"]["C_head"] = s["C"][:10]
    print(J.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
