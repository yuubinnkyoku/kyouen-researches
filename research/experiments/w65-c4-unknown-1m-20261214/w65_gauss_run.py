"""W65b: proof-free cross-solver status check with CPU-time budget.

Same CNF (sha256 guard e49ea0cb...) and same per-run conflict cap as
w65_c4_run.py, but additionally caps each query by solver CPU seconds via a
post-hoc ``process_time`` reading, so that large-accumulator solvers
(Glucose4's total-propagations cap) cannot run for hours.  No proofs are
emitted; a returned UNSAT is recorded as SOLVER_UNSAT with
``proof_verified: false`` (W65a / W65's Cadical path remains the proof source).

Also, when the solve finishes without hitting either cap, the DRAT proof is
taken for proof-capable solvers (Cadical195) and verified with drat-trim.

Usage:
  uv run --locked --with python-sat==1.9.dev21 python w65_gauss_run.py \
      --solver glucose4 --ks 7,8,9,11,12,41,42,43,44 --cpu 600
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
from w65_c4_run import SOLVERS  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--solver", choices=sorted(SOLVERS), default="glucose4")
    ap.add_argument("--ks", required=True)
    ap.add_argument("--budget", type=int, default=1_000_000)
    ap.add_argument("--cpu", type=float, default=600.0)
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
            "cpu_cap_seconds": args.cpu, "solver": args.solver}
    assert meta["cnf_sha256"] == \
        "e49ea0cb69f7a1b5977c027a97798184efe03782a050dc2fa8201f4003700f1a"
    W.save(out / "cnf_meta.json", meta)
    print(f"{args.solver}: vars={nv} clauses={len(clauses)} kept={kept}",
          flush=True)

    for k in ks:
        d = W.H - k
        dd = out / f"d{d}"
        dd.mkdir(parents=True, exist_ok=True)
        rec = {"k": k, "d": d, "budget": args.budget,
               "cpu_cap_seconds": args.cpu, "solver": args.solver,
               "cnf_sha256": meta["cnf_sha256"]}
        solver = solver_cls(bootstrap_with=clauses, with_proof=True)
        solver.conf_budget(args.budget)
        t0 = time.time()
        c0 = time.process_time()
        try:
            res = solver.solve_limited(assumptions=[W.v(d, "B")])
            err = None
        except Exception as exc:
            res, err = None, f"{type(exc).__name__}: {exc}"
        cpu = round(time.process_time() - c0, 3)
        rec["cpu_seconds"] = cpu
        rec["seconds"] = round(time.time() - t0, 3)
        if err:
            rec.update({"status": "UNKNOWN", "error": err})
        else:
            rec["conflicts"] = solver.accum_stats().get("conflicts")
            rec["propagations"] = solver.accum_stats().get("propagations")
            if res:
                chosen = W.decode(solver.get_model(), W.CLASS[0])
                cs = frozenset(chosen)
                rec.update({"status": "SAT", "witness_size": len(chosen),
                            "safe_against_edges": not any(q <= cs for q in edge_sets),
                            "points": chosen})
            elif res is None:
                rec["status"] = "UNKNOWN"
            else:
                rec["status"] = "SOLVER_UNSAT"
                proof = solver.get_proof() if solver_cls is W.Cadical195 else None
                if proof:
                    raw = "".join(line + "\n" for line in proof).encode("ascii")
                    rec["proof_lines"] = len(proof)
                    rec["proof_bytes"] = len(raw)
                    rec["proof_sha256"] = W.sha(raw)
                    W.save_gz(dd / f"proof_budget{args.budget}.drat.gz", raw)
                    W.save_gz(dd / f"input_budget{args.budget}.cnf.gz", cnf_bytes)
                    cnfp, prfp = dd / "check.cnf", dd / "check.drat"
                    cnfp.write_bytes(W.cnf_plus_unit(cnf_bytes, W.v(d, "B")))
                    prfp.write_bytes(raw)
                    try:
                        verdict, tail, secs = W.run_drat_trim(cnfp, prfp, 3600.0)
                    finally:
                        cnfp.unlink(missing_ok=True)
                        prfp.unlink(missing_ok=True)
                    rec["check"] = {"checker": "drat-trim",
                                    "checker_sha256": W.DRAT_TRIM_SHA,
                                    "verdict": verdict, "tail": tail,
                                    "check_seconds": round(secs, 3)}
                else:
                    rec["proof_verified"] = False
        solver.delete()
        W.save(dd / f"receipt_budget{args.budget}.json", rec)
        print(f"k={k} d={d} status={rec['status']} cpu={rec['cpu_seconds']} "
              f"wall={rec['seconds']} conflicts={rec.get('conflicts')} "
              f"props={rec.get('propagations')}"
              + (f" check={rec['check']['verdict']}" if "check" in rec else ""),
              flush=True)
        if rec["status"] == "SAT":
            print(f"!!! SAT k={k} d={d} safe={rec.get('safe_against_edges')}",
                  flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
