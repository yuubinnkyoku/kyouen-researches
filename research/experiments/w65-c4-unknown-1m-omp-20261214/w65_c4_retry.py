"""W65: 1M-conflict retry of the W64 UNKNOWN k values at p=2207.

Reuses the W64 encoder path (search_shape_class.build, imported) and the W64
CNF definition: p=2207, h=1103, class (1,1,3), size 1102, assumption B_d, d=h-k.

Solver: pysat Cadical195 (same as W64) -- a second, different solver is run by
w65_kissat_run.sh on the k values that stay UNKNOWN here.

Output per k:
  output/d<d>/receipt_budget<B>.json
  output/d<d>/proof_budget<B>.drat.gz   (only when UNSAT)
  output/d<d>/input.cnf.gz              (only when UNSAT)
CNF identity is re-checked against the W64 sha256 before solving.
"""
from __future__ import annotations

import argparse
import gzip
import json
import os
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
W64 = HERE.parent / "w64-c4-encoding-independence-omp-20261213"
sys.path.insert(0, str(W64))
import w64_c4_p2207 as W  # noqa: E402

from pysat.solvers import Cadical195  # noqa: E402

OUT = HERE / "output"
W64_CNF_SHA = "e49ea0cb69f7a1b5977c027a97798184efe03782a050dc2fa8201f4003700f1a"


def save_receipt(path: Path, value) -> None:
    """Atomic write with a plain-write fallback (overlayfs rename can fail)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = json.dumps(value, indent=1) + "\n"
    tmp = path.with_suffix(path.suffix + ".tmp")
    try:
        tmp.write_text(raw, encoding="utf-8", newline="\n")
        os.replace(tmp, path)
    except OSError:
        tmp.unlink(missing_ok=True)
        path.write_text(raw, encoding="utf-8", newline="\n")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ks", default="8,9,11,12,41,42,43,44")
    ap.add_argument("--budget", type=int, default=1_000_000)
    args = ap.parse_args()

    edges = W.load_edges()
    edge_sets = [frozenset(q) for q in edges]
    x, c, e = W.CLASS
    clauses, nv, kept = W.build(W.P, edges, x, c, e)
    cnf_bytes = W.dimacs(clauses, nv)
    cnf_sha = W.sha(cnf_bytes)
    if cnf_sha != W64_CNF_SHA:
        raise SystemExit(f"CNF mismatch: {cnf_sha}")
    print(f"CNF vars={nv} clauses={len(clauses)} sha256={cnf_sha}", flush=True)

    for k in [int(s) for s in args.ks.split(",") if s.strip()]:
        d = W.H - k
        dd = OUT / f"d{d}"
        dd.mkdir(parents=True, exist_ok=True)
        rec = {"k": k, "d": d, "budget": args.budget, "solver": "pysat Cadical195",
               "cnf_sha256": cnf_sha}
        solver = Cadical195(bootstrap_with=clauses, with_proof=True)
        solver.conf_budget(args.budget)
        t0 = time.time()
        try:
            res = solver.solve_limited(assumptions=[W.v(d, "B")])
        except Exception as exc:
            rec.update({"status": "UNKNOWN", "error": f"{type(exc).__name__}: {exc}",
                        "seconds": round(time.time() - t0, 3)})
            solver.delete()
            save_receipt(dd / f"receipt_budget{args.budget}.json", rec)
            print(f"k={k} ERROR {rec['error']}", flush=True)
            continue
        rec["seconds"] = round(time.time() - t0, 3)
        rec["conflicts"] = solver.accum_stats().get("conflicts")
        if res:
            chosen = W.decode(solver.get_model(), x)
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
            W.save_gz(dd / f"proof_budget{args.budget}.drat.gz", raw)
            W.save_gz(dd / "input.cnf.gz", cnf_bytes)
            rec["proof_lines"] = raw.count(b"\n")
            rec["proof_bytes"] = len(raw)
            rec["proof_sha256"] = W.sha(raw)
            cnfp, prfp = dd / "chk.cnf", dd / "chk.drat"
            cnfp.write_bytes(W.cnf_plus_unit(cnf_bytes, W.v(d, "B")))
            prfp.write_bytes(raw)
            try:
                verdict, tail, secs = W.run_drat_trim(cnfp, prfp, 3600.0)
            finally:
                cnfp.unlink(missing_ok=True)
                prfp.unlink(missing_ok=True)
            rec["check"] = {"checker": "drat-trim", "checker_sha256": W.DRAT_TRIM_SHA,
                            "assumption_unit": W.v(d, "B"), "verdict": verdict,
                            "check_seconds": round(secs, 3), "tail": tail}
        save_receipt(dd / f"receipt_budget{args.budget}.json", rec)
        print(f"k={k} d={d} status={rec['status']} conflicts={rec.get('conflicts')} "
              f"secs={rec['seconds']}"
              + (f" check={rec['check']['verdict']}" if "check" in rec else ""), flush=True)
        if rec["status"] == "SAT":
            print(f"!!! SAT k={k} d={d} safe={rec.get('safe_against_edges')}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
