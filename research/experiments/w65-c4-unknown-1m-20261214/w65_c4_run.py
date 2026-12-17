"""W65: 1M-conflict retry / cross-solver check for p=2207 candidate-B.

Reuses the W64 CNF builder and receipt helpers (imported, not copied) so the
instance is byte-identical to the 100k sweep:

  cnf_sha256 = e49ea0cb69f7a1b5977c027a97798184efe03782a050dc2fa8201f4003700f1a

For each k it solves `CNF with assumption B_d` (d = h-k) under a per-query
conflict budget, records the receipt, and verifies UNSAT proofs with drat-trim
against `CNF and B_d` (assumption appended as a unit clause).

Usage:
  uv run --locked --with python-sat==1.9.dev21 python w65_c4_run.py \
      --solver cadical195 --ks 8,9,11,12,42,43,44 --budget 1000000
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

from pysat.solvers import Cadical195, Glucose4  # noqa: E402

SOLVERS = {"cadical195": Cadical195, "glucose4": Glucose4}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--solver", choices=sorted(SOLVERS), default="cadical195")
    ap.add_argument("--ks", default="8,9,11,12,42,43,44")
    ap.add_argument("--budget", type=int, default=1_000_000)
    ap.add_argument("--out", default=str(HERE / "output"))
    args = ap.parse_args()

    ks = [int(s) for s in args.ks.split(",") if s.strip()]
    solver_cls = SOLVERS[args.solver]
    out = Path(args.out) / args.solver

    edges = W.load_edges()
    edge_sets = [frozenset(q) for q in edges]
    clauses, nv, kept = W.build(W.P, edges, *W.CLASS)
    cnf_bytes = W.dimacs(clauses, nv)
    meta = {"p": W.P, "h": W.H, "size": W.SIZE, "class": list(W.CLASS),
            "vars": nv, "clauses": len(clauses), "kept_edges": kept,
            "edges": len(edges), "edges_sha256": W.sha(W.EDGES.read_bytes()),
            "cnf_sha256": W.sha(cnf_bytes), "budget": args.budget,
            "solver": args.solver}
    # Guard: the instance must be the W64 instance.
    assert meta["cnf_sha256"] == \
        "e49ea0cb69f7a1b5977c027a97798184efe03782a050dc2fa8201f4003700f1a"
    W.save(out / "cnf_meta.json", meta)
    print(f"{args.solver}: CNF vars={nv} clauses={len(clauses)} kept={kept}",
          flush=True)

    for k in ks:
        d = W.H - k
        dd = out / f"d{d}"
        dd.mkdir(parents=True, exist_ok=True)
        rec = {"k": k, "d": d, "budget": args.budget,
               "solver": args.solver, "cnf_sha256": meta["cnf_sha256"]}
        solver = solver_cls(bootstrap_with=clauses, with_proof=True)
        solver.conf_budget(args.budget)
        t0 = time.time()
        try:
            res = solver.solve_limited(assumptions=[W.v(d, "B")])
        except Exception as exc:  # solver blowup / memory
            rec.update({"status": "UNKNOWN",
                        "error": f"{type(exc).__name__}: {exc}",
                        "seconds": round(time.time() - t0, 3)})
            solver.delete()
            W.save(dd / f"receipt_budget{args.budget}.json", rec)
            print(json.dumps(rec)[:300], flush=True)
            continue
        rec["seconds"] = round(time.time() - t0, 3)
        rec["conflicts"] = solver.accum_stats().get("conflicts")
        if res:
            chosen = W.decode(solver.get_model(), W.CLASS[0])
            cs = frozenset(chosen)
            rec.update({"status": "SAT", "witness_size": len(chosen),
                        "safe_against_edges": not any(q <= cs for q in edge_sets),
                        "points": chosen})
            solver.delete()
        elif res is None:
            rec["status"] = "UNKNOWN"
            solver.delete()
        else:
            rec["status"] = "SOLVER_UNSAT"
            proof = solver.get_proof()
            solver.delete()
            raw = "".join(line + "\n" for line in proof).encode("ascii")
            W.save_gz(dd / f"input_budget{args.budget}.cnf.gz", cnf_bytes)
            W.save_gz(dd / f"proof_budget{args.budget}.drat.gz", raw)
            rec["proof_lines"] = len(proof)
            rec["proof_bytes"] = len(raw)
            rec["proof_sha256"] = W.sha(raw)
            cnfp = dd / "check.cnf"
            prfp = dd / "check.drat"
            cnfp.write_bytes(W.cnf_plus_unit(cnf_bytes, W.v(d, "B")))
            prfp.write_bytes(raw)
            try:
                verdict, tail, secs = W.run_drat_trim(cnfp, prfp, 3600.0)
            finally:
                cnfp.unlink(missing_ok=True)
                prfp.unlink(missing_ok=True)
            rec["check"] = {"checker": "drat-trim",
                            "checker_sha256": W.DRAT_TRIM_SHA,
                            "assumption_unit": W.v(d, "B"),
                            "verdict": verdict,
                            "check_seconds": round(secs, 3), "tail": tail}
        W.save(dd / f"receipt_budget{args.budget}.json", rec)
        print(f"k={k} d={d} status={rec['status']} secs={rec['seconds']} "
              f"conflicts={rec.get('conflicts')} proof={rec.get('proof_bytes')}"
              + (f" check={rec['check']['verdict']}" if "check" in rec else ""),
              flush=True)
        if rec["status"] == "SAT":
            print(f"!!! SAT k={k} d={d} safe={rec.get('safe_against_edges')}",
                  flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
