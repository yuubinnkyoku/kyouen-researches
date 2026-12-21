"""One bounded SAT attempt for the W(3,7) 3-ovoid question.

Encodes exactly-k points on every line (plus the unit clause x_{p0}=1) with pysat's
sequential-counter cardinality encoding, calls one pysat solver, and writes
sat_run.json.

The global size row is omitted on purpose: summing the 400 line equalities counts
each point once per line through it, i.e. 8 times, so |S| = 400*k/8 = 50*k
automatically (the geometry asserts 8 lines per point).

Callers should bound this script by hard-killing the process: pysat's cooperative
interrupt() did not take effect on Cadical195 in this environment.

Usage:
    python sat_attempt.py --solver cadical195 --k 3 [--encoding seqcounter|totalizer]
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import w37_geom as G  # noqa: E402

P0 = 0


def card_encoding(g, k: int = 3, include_total: bool = False,
                  encoding: str = "seqcounter"):
    """Exactly-k per line (+ unit x_p0).  Returns (clauses, nvars)."""
    from pysat.card import CardEnc, EncType

    enc = {"seqcounter": EncType.seqcounter,
           "totalizer": EncType.totalizer,
           "cardnetwrk": EncType.kmtotalizer}[encoding]
    clauses: list[list[int]] = []
    top = g.n_points
    for L in g.lines:
        cnf = CardEnc.equals(lits=[p + 1 for p in L], bound=k, top_id=top, encoding=enc)
        clauses.extend(cnf.clauses)
        top = max(top, cnf.nv)
    if include_total:
        cnf = CardEnc.equals(lits=list(range(1, g.n_points + 1)), bound=50 * k,
                             top_id=top, encoding=enc)
        clauses.extend(cnf.clauses)
        top = max(top, cnf.nv)
    clauses.append([P0 + 1])
    return clauses, top


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--solver", default="cadical195")
    ap.add_argument("--encoding", default="seqcounter",
                    choices=["seqcounter", "totalizer", "cardnetwrk"])
    ap.add_argument("--k", type=int, default=3)
    ap.add_argument("--budget-seconds", type=float, default=150.0)
    args = ap.parse_args()

    import pysat
    from pysat.solvers import Solver

    g = G.build(7, verify=True, cross_check=False)
    t0 = time.time()
    clauses, nvars = card_encoding(g, k=args.k, include_total=False,
                                   encoding=args.encoding)
    enc_s = time.time() - t0

    out: dict = {
        "solver": args.solver,
        "k": args.k,
        "expected_size": 50 * args.k,
        "pysat_version": pysat.__version__,
        "encoding": args.encoding,
        "budget_seconds": args.budget_seconds,
        "n_clauses": len(clauses),
        "n_vars": nvars,
        "seconds_encoding": round(enc_s, 2),
        "size_constraint_implied": ("global size row omitted: summing the 400 line "
                                    "equalities counts each point 8 times, so "
                                    "|S| = 400k/8 = 50k automatically"),
    }

    def dump(obj: dict) -> None:
        with open(os.path.join(HERE, "sat_run.json"), "w", encoding="utf-8") as fh:
            json.dump(obj, fh, indent=1)
            fh.write("\n")

    dump(dict(out, status="RUNNING"))  # survives a hard kill

    t1 = time.time()
    try:
        with Solver(name=args.solver, bootstrap_with=clauses) as s:
            sat = s.solve_limited(expect_interrupt=True)
            out["seconds_solve"] = round(time.time() - t1, 2)
            out["status"] = {True: "SAT", False: "UNSAT", None: "UNKNOWN"}[sat]
            if sat is True:
                x = np.zeros(g.n_points, dtype=np.int64)
                for lit in s.get_model():
                    if 1 <= lit <= g.n_points:
                        x[lit - 1] = 1
                sums = g.dense_incidence() @ x
                out["solution_check"] = {
                    "size": int(x.sum()),
                    "line_sum_histogram": {str(int(v)): int((sums == v).sum())
                                           for v in np.unique(sums)},
                    "verified": bool(x.sum() == 50 * args.k
                                     and (sums == args.k).all() and x[P0] == 1),
                }
                out["x"] = x.tolist()
    except Exception as exc:
        out["status"] = "ERROR"
        out["error"] = f"{type(exc).__name__}: {exc}"
        out["seconds_solve"] = round(time.time() - t1, 2)

    dump(out)
    print("SATRUN_JSON " + json.dumps(out))


if __name__ == "__main__":
    main()
