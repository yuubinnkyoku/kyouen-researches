"""W65 third-solver lane: Glucose4 (Glucose-family CDCL) at a fixed conflict budget.

Same pinned base CNF as run_one.py. Uses the unit-clause protocol: unit B_d is
added to the clause set, then solve_limited() with no assumptions. Glucose4 in
python-sat supports with_proof=True; UNSAT proofs are verified with drat-trim
against the unit-augmented CNF.
"""
from __future__ import annotations

import argparse
import gzip
import json
import os
import time
from pathlib import Path

import run_one as R
from pysat.solvers import Glucose4

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, required=True)
    ap.add_argument("--budget", type=int, default=1_000_000)
    args = ap.parse_args()
    k = args.k
    d = R.H - k
    bvar = R.W.v(d, "B")
    edges, clauses, nv, base = R.build_cnf()
    dd = OUT / "glucose4" / f"d{d}"
    rp = dd / f"receipt_budget{args.budget}.json"
    if rp.exists():
        print(f"exists {rp}", flush=True)
        return 0
    dd.mkdir(parents=True, exist_ok=True)
    rec = {"k": k, "d": d, "budget": args.budget, "solver": "pysat Glucose4",
           "protocol": "unit clause B_d", "cnf_sha256": R.CNF_SHA,
           "unit_clause": f"{bvar} 0"}
    solver = Glucose4(bootstrap_with=clauses + [[bvar]], with_proof=True)
    solver.conf_budget(args.budget)
    t0 = time.time()
    res = solver.solve_limited()
    rec["seconds"] = round(time.time() - t0, 3)
    try:
        rec["conflicts"] = solver.accum_stats().get("conflicts")
    except Exception:
        pass
    if res is True:
        rec["status"] = "SAT"
        rec.update(R.decode_verify(solver.get_model(), clauses, nv, d, edges, 1))
    elif res is None:
        rec["status"] = "UNKNOWN"
    else:
        rec["status"] = "SOLVER_UNSAT"
        proof = solver.get_proof()
        raw = "".join(line + "\n" for line in proof).encode("ascii")
        cnf = R.W.cnf_plus_unit(base, bvar)
        cnfp = dd / "input_plus_unit.cnf"
        cnfp.write_bytes(cnf)
        prfp = dd / "glucose.drat"
        prfp.write_bytes(raw)
        rec["proof_lines"] = len(proof)
        rec["proof_bytes"] = len(raw)
        rec["proof_sha256"] = R.sha(raw)
        rec["check"] = R.run_drat(cnfp, prfp)
        with gzip.open(str(dd / f"proof_budget{args.budget}.drat.gz"), "wb", compresslevel=6) as z:
            z.write(raw)
        prfp.unlink(missing_ok=True)
        cnfp.unlink(missing_ok=True)
    solver.delete()
    R.write_json(rp, rec)
    print(json.dumps({kk: rec.get(kk) for kk in
                      ("k", "d", "solver", "status", "conflicts", "seconds")}), flush=True)
    if rec["status"] == "SAT":
        print(f"!!! SAT k={k} d={d} verified={rec.get('witness_verified')}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
