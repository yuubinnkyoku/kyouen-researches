#!/usr/bin/env python3
"""Independent PySAT/CaDiCaL exact test of a=28 proper subtrades.

CNF variables 1..28 are x_A[0..27], 29..56 are y_R[0..27].

For each of the 400 points:
  * full incidence (0,0): no constraint;
  * (1,1), with unique lines a,r: x_A[a] <-> y_R[r] (2 clauses);
  * (2,2), with A-lines a1,a2 and R-lines r1,r2: direct truth-table
    encoding of x_a1+x_a2 = y_r1+y_r2 (10 forbidding clauses per point).
Then exact equal-cardinality on both sides via PySAT's totalizer cardinality
encoder, for k=1..14.  Controls k=0,28 must be SAT. Extension k=15..27 is
also checked.

This file is self-contained except for clean-room geom30.py and reads tracked
a28_trade.json read-only.  Writes results/sat_results.json,
results/sat_cnf_stats.json.
"""
from __future__ import annotations

import itertools
import json
import sys
import time
from collections import Counter
from pathlib import Path

from pysat.card import CardEnc, EncType, IDPool
from pysat.solvers import Solver

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "results"
OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(HERE))
import geom30

TRADE_PATH = ROOT / "research/experiments/w37-trades25-20261226/output/a28_trade.json"


def incidence(line_ids, lines):
    v = [0] * 400
    for li in line_ids:
        for p in lines[li]:
            v[p] += 1
    return v


def build_base_cnf(geo, A, R):
    through = geo["through"]
    Aidx = {li: i for i, li in enumerate(A)}
    Ridx = {li: j for j, li in enumerate(R)}
    clauses = []
    rows = Counter()
    for p in range(400):
        al = [Aidx[li] for li in through[p] if li in Aidx]
        rl = [Ridx[li] for li in through[p] if li in Ridx]
        if not al and not rl:
            rows["0_0"] += 1
            continue
        if len(al) == len(rl) == 1:
            xv = 1 + al[0]
            yv = 29 + rl[0]
            clauses.append([-xv, yv])
            clauses.append([xv, -yv])
            rows["single_1_1"] += 1
        elif len(al) == len(rl) == 2:
            xs = [1 + al[0], 1 + al[1]]
            ys = [29 + rl[0], 29 + rl[1]]
            nforbid = 0
            for vals in itertools.product([0, 1], repeat=4):
                if vals[0] + vals[1] == vals[2] + vals[3]:
                    continue
                # Forbid exactly this assignment: clause is false only there.
                cl = []
                for var, val in zip(xs + ys, vals):
                    cl.append(-var if val == 1 else var)
                clauses.append(cl)
                nforbid += 1
            assert nforbid == 10
            rows["double_2_2"] += 1
        else:
            raise AssertionError((p, al, rl))
    assert rows == {"0_0": 192, "single_1_1": 192, "double_2_2": 16}
    return clauses, dict(rows)


def solve_one(base_clauses, k, solver_name="cadical195"):
    xs = list(range(1, 29))
    ys = list(range(29, 57))
    pool = IDPool(start_from=57)
    cnf = list(base_clauses)
    cnf.extend(CardEnc.equals(lits=xs, bound=k, vpool=pool, encoding=EncType.totalizer))
    cnf.extend(CardEnc.equals(lits=ys, bound=k, vpool=pool, encoding=EncType.totalizer))
    t0 = time.perf_counter()
    with Solver(name=solver_name, bootstrap_with=cnf) as s:
        sat = s.solve()
        stats = s.accum_stats()
        model = s.get_model() if sat else None
    elapsed = time.perf_counter() - t0
    rec = {
        "k": k, "solver": solver_name,
        "status": "SAT" if sat else "UNSAT",
        "seconds_wall": round(elapsed, 6),
        "stats": stats,
        "n_clauses_including_cardinality": len(cnf),
        "aux_top_var": pool.top,
    }
    if sat:
        aset = {v for v in model if v > 0}
        xsel = [i for i in range(28) if 1 + i in aset]
        ysel = [j for j in range(28) if 29 + j in aset]
        rec["model_positive_vars_among_56"] = sorted(v for v in aset if v <= 56)
        rec["x_indices"] = xsel
        rec["y_indices"] = ysel
        rec["sizes"] = [len(xsel), len(ysel)]
        # The returned model may omit don't-care variables; after cardinality
        # equality all are fixed. Check explicitly.
        assert len(xsel) == k and len(ysel) == k
    return rec


def main():
    geo = geom30.build()
    lines = geo["lines"]
    trade = json.loads(TRADE_PATH.read_text(encoding="utf-8"))
    A, R = sorted(trade["A"]), sorted(trade["R"])
    assert incidence(A, lines) == incidence(R, lines)
    base, rows = build_base_cnf(geo, A, R)
    print("base CNF clauses:", len(base), "rows:", rows, flush=True)
    results = []
    solver_names = ["cadical195"]
    for k in range(1, 15):
        r = solve_one(base, k, solver_name="cadical195")
        results.append(r)
        print(f"[cadical195] k={k:2d} {r['status']:5s} wall={r['seconds_wall']:.4f}s "
              f"conflicts={r['stats'].get('conflicts')} decisions={r['stats'].get('decisions')} "
              f"props={r['stats'].get('propagations')}", flush=True)
    for k in [0, 28]:
        r = solve_one(base, k, solver_name="cadical195")
        results.append(r)
        print(f"[cadical195] control k={k:2d} {r['status']:5s} wall={r['seconds_wall']:.4f}s "
              f"sizes={r.get('sizes')} x={r.get('x_indices')} y={r.get('y_indices')}", flush=True)
    for k in range(15, 28):
        r = solve_one(base, k, solver_name="cadical195")
        results.append(r)
        print(f"[cadical195] extension k={k:2d} {r['status']:5s} wall={r['seconds_wall']:.4f}s "
              f"conflicts={r['stats'].get('conflicts')}", flush=True)
    summary = {
        "generated_by": "solve_sat.py",
        "pysat_version": __import__("pysat").__version__,
        "trade_path": str(TRADE_PATH.relative_to(ROOT)),
        "encoding": "direct truth-table incidence clauses + totalizer equals on x and y",
        "base_cnf_clauses": len(base),
        "base_row_hist": rows,
        "results": results,
    }
    (OUT / "sat_results.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
    print("wrote", OUT / "sat_results.json")


if __name__ == "__main__":
    main()
