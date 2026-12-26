"""CaDiCaL DRUP proof production on reduced R direct CNF (symmetry-broken).
If UNSAT is reached, saves proof lines to sat_cadical195_sym.proof.gz and JSON.
"""
from __future__ import annotations
import argparse, gzip, json, threading, time
from pathlib import Path
import numpy as np
from pysat.solvers import Solver
from sat_direct import build_cnf, HERE

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--solver", default="cadical195")
    ap.add_argument("--time", type=float, default=900.0)
    ap.add_argument("--tag", default="sat_proof_sym")
    ap.add_argument("--no-break", action="store_true")
    args = ap.parse_args()
    cnf, nx, ny, units = build_cnf(break_sym=not args.no_break)
    t0 = time.time()
    res = dict(tag=args.tag, solver=args.solver, n_vars=nx + ny, n_clauses=len(cnf), units=units,
               break_sym=not args.no_break, time_limit_s=args.time, with_proof=True)
    with Solver(name=args.solver, bootstrap_with=cnf, with_proof=True) as s:
        timer = threading.Timer(args.time, s.interrupt); timer.start()
        try:
            ans = s.solve_limited(expect_interrupt=True)
        finally:
            timer.cancel()
        el = time.time() - t0
        res.update(answer=ans, elapsed=round(el, 3))
        if ans is False:
            proof = s.get_proof()
            res["proof_lines"] = len(proof) if proof is not None else None
            if proof:
                pf = HERE / f"{args.tag}.proof.gz"
                with gzip.open(pf, "wt", encoding="ascii") as f:
                    for line in proof:
                        f.write(line + "\n")
                res["proof_file"] = pf.name
            print(f"[{args.tag}] UNSAT proof_lines={res.get('proof_lines')} elapsed={el:.2f}s", flush=True)
        else:
            print(f"[{args.tag}] answer={ans} elapsed={el:.2f}s", flush=True)
    (HERE / f"{args.tag}.json").write_text(json.dumps(res, indent=1) + "\n")
