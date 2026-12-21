"""W65: conflict-budget / alternate-solver probe for p=2207 class (1,1,3).

Same CNF and receipt layout as W64 (`w65_budget.py`), but:
  * 1M-class budgets are usable on this 8 GiB host because only the status is
    requested (no DRAT buffered in memory);
  * four solvers (CaDiCaL195/300, Glucose42, Kissat404) each get their own
    receipt, so a status is comparable across solvers at one budget;
  * optional `--proof` re-solves a decided point and verifies with drat-trim.

Protocols: cadical195 keeps W64's assumption protocol (B_d as assumption);
the others receive `B_d` as a unit clause (drat-trim needs it either way).
Kissat ignores assumptions and exposes neither proof logging nor stats.
"""
from __future__ import annotations

import argparse
import gzip
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import w64_c4_p2207 as W  # noqa: E402

from pysat.solvers import (Cadical195, Cadical300, Glucose42,  # noqa: E402
                           Kissat404)

SOLVERS = {"cadical195": Cadical195, "cadical300": Cadical300,
           "glucose42": Glucose42, "kissat404": Kissat404}
ASSUMPTION = {"cadical195"}


def tag(solver: str, budget: int) -> str:
    return f"budget{budget}" if solver == "cadical195" else f"{solver}_budget{budget}"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--solver", default="cadical195", choices=sorted(SOLVERS))
    ap.add_argument("--budget", type=int, default=200_000)
    ap.add_argument("--ks", required=True)
    ap.add_argument("--proof", action="store_true")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()

    edges = W.load_edges()
    clauses, nv, _kept = W.build(W.P, edges, *W.CLASS)
    cnf_bytes = W.dimacs(clauses, nv)
    assert W.sha(cnf_bytes) == ("e49ea0cb69f7a1b5977c027a97798184"
                                "efe03782a050dc2fa8201f4003700f1a"), "CNF drift"
    cls = SOLVERS[args.solver]
    use_assumption = args.solver in ASSUMPTION
    with_proof = args.proof and args.solver != "kissat404"
    edge_sets = None

    for k in [int(s) for s in args.ks.split(",") if s.strip()]:
        d = W.H - k
        B = W.v(d, "B")
        dd = W.FULL / f"d{d}"
        dd.mkdir(parents=True, exist_ok=True)
        dest = dd / f"receipt_{tag(args.solver, args.budget)}.json"
        if dest.exists() and not args.force:
            print(f"k={k} d={d} {args.solver} budget={args.budget} SKIP", flush=True)
            continue
        base = clauses if use_assumption else clauses + [[B]]
        rec = {"k": k, "d": d, "budget": args.budget, "solver": args.solver,
               "protocol": "assumption" if use_assumption else "unit-clause"}
        solver = cls(bootstrap_with=base, with_proof=with_proof)
        solver.conf_budget(args.budget)
        t0 = time.time()
        res = solver.solve_limited(assumptions=[B] if use_assumption else [])
        rec["seconds"] = round(time.time() - t0, 3)
        if args.solver != "kissat404":
            rec["conflicts"] = solver.accum_stats().get("conflicts")
        if res:
            if edge_sets is None:
                edge_sets = [frozenset(q) for q in edges]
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
            raw = None
            if with_proof:
                raw = "".join(line + "\n" for line in solver.get_proof()).encode("ascii")
            solver.delete()
            if raw is not None:
                rec["proof_lines"] = raw.count(b"\n")
                rec["proof_bytes"] = len(raw)
                rec["proof_sha256"] = W.sha(raw)
                with gzip.GzipFile(filename="", fileobj=open(
                        dd / f"proof_{tag(args.solver, args.budget)}.drat.gz", "wb"),
                        mode="wb", mtime=0) as gz:
                    gz.write(raw)
                cnfp = dd / "probe.cnf"
                prfp = dd / "probe.drat"
                cnfp.write_bytes(W.cnf_plus_unit(cnf_bytes, B))
                prfp.write_bytes(raw)
                try:
                    verdict, tail, secs = W.run_drat_trim(cnfp, prfp, 7200.0)
                finally:
                    cnfp.unlink(missing_ok=True)
                    prfp.unlink(missing_ok=True)
                rec["check"] = {"checker": "drat-trim",
                                "checker_sha256": W.DRAT_TRIM_SHA,
                                "assumption_unit": B, "verdict": verdict,
                                "check_seconds": round(secs, 3), "tail": tail}
        W.save(dest, rec)
        print(f"k={k} d={d} {args.solver} budget={args.budget} status={rec['status']} "
              f"secs={rec['seconds']} conflicts={rec.get('conflicts')} "
              + (f"check={rec['check']['verdict']}" if "check" in rec else "")
              + (f" proof_lines={rec.get('proof_lines')}" if "proof_lines" in rec else ""),
              flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
