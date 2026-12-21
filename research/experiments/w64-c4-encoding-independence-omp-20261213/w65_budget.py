"""W65: larger conflict budget / alternate solver at selected k (p=2207 class (1,1,3)).

Reuses the W64 generator (edges_2207.txt + search_shape_class.build) and the
W64 receipt format.  One k per process so several k can run in parallel.

Protocols:
  cadical195 (default)  CNF with assumption B_d, Cadical195, with_proof=True,
                        proof saved and verified by drat-trim against CNF+B_d unit.
  glucose42             CNF with unit clause B_d, Glucose42, with_proof=True,
                        proof saved and verified by drat-trim.
  kissat404             CNF with unit clause B_d, Kissat404 (no assumptions,
                        no stats, no proof logging in PySAT).  Status only.
  cadical300            like glucose42.

Usage:
  uv run --locked --with python-sat==1.9.dev21 python w65_budget.py \
      --solver cadical195 --budget 1000000 --ks 7,8,9,11,12,41,42,43,44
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
UNIT_CNF = {"cadical195": True, "cadical300": True,
            "glucose42": True, "kissat404": True}
# cadical195 keeps W64's assumption protocol; the others put B_d in the CNF
# (Kissat ignores assumptions entirely; the unit clause is also what drat-trim
# needs either way).
ASSUMPTION = {"cadical195"}


def receipt_path(d: int, solver: str, budget: int) -> Path:
    tag = f"budget{budget}" if solver == "cadical195" else f"{solver}_budget{budget}"
    return W.FULL / f"d{d}" / f"receipt_{tag}.json"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--solver", default="cadical195", choices=sorted(SOLVERS))
    ap.add_argument("--budget", type=int, default=1_000_000)
    ap.add_argument("--ks", required=True)
    ap.add_argument("--proof", action="store_true",
                    help="request proof logging (ignored for kissat404)")
    ap.add_argument("--force", action="store_true",
                    help="recompute even if the receipt already exists")
    args = ap.parse_args()

    edges = W.load_edges()
    clauses, nv, _kept = W.build(W.P, edges, *W.CLASS)
    edge_sets = None  # built lazily only if a SAT model needs checking
    cnf_bytes = W.dimacs(clauses, nv)
    assert W.sha(cnf_bytes) == ("e49ea0cb69f7a1b5977c027a97798184"
                                "efe03782a050dc2fa8201f4003700f1a"), "CNF drift"

    cls = SOLVERS[args.solver]
    for k in [int(s) for s in args.ks.split(",") if s.strip()]:
        d = W.H - k
        B = W.v(d, "B")
        dd = W.FULL / f"d{d}"
        dd.mkdir(parents=True, exist_ok=True)
        dest = receipt_path(d, args.solver, args.budget)
        if dest.exists() and not args.force:
            print(f"k={k} d={d} solver={args.solver} budget={args.budget} SKIP existing {dest.name}", flush=True)
            continue
        use_assumption = args.solver in ASSUMPTION
        base = clauses if use_assumption else clauses + [[B]]
        with_proof = args.proof and args.solver != "kissat404"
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
                proof = solver.get_proof()
                raw = "".join(line + "\n" for line in proof).encode("ascii")
            solver.delete()
            if raw is not None:
                tag = (f"budget{args.budget}" if args.solver == "cadical195"
                       else f"{args.solver}_budget{args.budget}")
                with gzip.GzipFile(filename="", fileobj=open(
                        dd / f"proof_{tag}.drat.gz", "wb"), mode="wb", mtime=0) as gz:
                    gz.write(raw)
                rec["proof_lines"] = raw.count(b"\n")
                rec["proof_bytes"] = len(raw)
                rec["proof_sha256"] = W.sha(raw)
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
                # keep an input copy for re-verification (only for the new runs)
                if not (dd / "input.cnf.gz").exists():
                    W.save_gz(dd / "input.cnf.gz", cnf_bytes)
        W.save(dest, rec)
        print(f"k={k} d={d} solver={args.solver} budget={args.budget} "
              f"status={rec['status']} secs={rec['seconds']} "
              f"conflicts={rec.get('conflicts')} "
              + (f"check={rec['check']['verdict']}" if "check" in rec else ""),
              flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
