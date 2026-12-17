"""W65c: cross-solver status check with Kissat404 at the same 1M conflict cap.

KiSSAT is an independent CDCL solver (not a CaDiCaL build), so a differing
status at the same conflict budget implies solver dependence.  pysat does not
expose KiSSAT statistics nor proof logging, so receipts record the solver's
own UNSAT claim as ``proof_verified: false`` (status-only cross-check).

Usage:
  uv run --locked --with python-sat==1.9.dev21 python w65_kissat_run.py \
      --ks 7,8,9,11,12,41,42,43,44 --budget 1000000
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
W64 = HERE.parent / "w64-c4-encoding-independence-omp-20261213"
sys.path.insert(0, str(W64))
import w64_c4_p2207 as W  # noqa: E402

from pysat.solvers import Kissat404  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ks", required=True)
    ap.add_argument("--budget", type=int, default=1_000_000)
    ap.add_argument("--out", default=str(HERE / "output"))
    args = ap.parse_args()

    ks = [int(s) for s in args.ks.split(",") if s.strip()]
    out = Path(args.out) / "kissat404"

    edges = W.load_edges()
    edge_sets = [frozenset(q) for q in edges]
    clauses, nv, kept = W.build(W.P, edges, *W.CLASS)
    cnf_bytes = W.dimacs(clauses, nv)
    meta = {"p": W.P, "h": W.H, "size": W.SIZE, "class": list(W.CLASS),
            "vars": nv, "clauses": len(clauses), "kept_edges": kept,
            "edges": len(edges), "edges_sha256": W.sha(W.EDGES.read_bytes()),
            "cnf_sha256": W.sha(cnf_bytes), "budget": args.budget,
            "solver": "kissat404", "proof_support": False}
    assert meta["cnf_sha256"] == \
        "e49ea0cb69f7a1b5977c027a97798184efe03782a050dc2fa8201f4003700f1a"
    W.save(out / "cnf_meta.json", meta)
    print(f"kissat404: vars={nv} clauses={len(clauses)} kept={kept}", flush=True)

    for k in ks:
        d = W.H - k
        dd = out / f"d{d}"
        dd.mkdir(parents=True, exist_ok=True)
        rec = {"k": k, "d": d, "budget": args.budget, "solver": "kissat404",
               "cnf_sha256": meta["cnf_sha256"]}
        solver = Kissat404(bootstrap_with=clauses)
        solver.conf_budget(args.budget)
        t0 = time.time()
        try:
            res = solver.solve_limited(assumptions=[W.v(d, "B")])
            err = None
        except Exception as exc:
            res, err = None, f"{type(exc).__name__}: {exc}"
        rec["seconds"] = round(time.time() - t0, 3)
        if err:
            rec.update({"status": "UNKNOWN", "error": err})
        elif res:
            chosen = W.decode(solver.get_model(), W.CLASS[0])
            cs = frozenset(chosen)
            rec.update({"status": "SAT", "witness_size": len(chosen),
                        "safe_against_edges": not any(q <= cs for q in edge_sets),
                        "points": chosen})
        elif res is None:
            rec["status"] = "UNKNOWN"
        else:
            rec.update({"status": "SOLVER_UNSAT", "proof_verified": False})
        solver.delete()
        W.save(dd / f"receipt_kissat_budget{args.budget}.json", rec)
        print(f"k={k} d={d} status={rec['status']} secs={rec['seconds']}"
              + (f" error={rec['error']}" if "error" in rec else ""), flush=True)
        if rec["status"] == "SAT":
            print(f"!!! SAT k={k} d={d} safe={rec.get('safe_against_edges')}",
                  flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
