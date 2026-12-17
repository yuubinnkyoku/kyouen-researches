"""W65: cross-solver check with Kissat 4.0.0 (different solver from W64's CaDiCaL 1.9.5).

Builds the same p=2207 candidate-B (1,1,3) size-1102 CNF, appends the unit
clause B_d = 4d-3, and runs

    kissat --conflicts=<budget> input.cnf proof.drat

Kissat exit status: 10 = SAT, 20 = UNSAT, 0 = limit reached (UNKNOWN).
UNSAT proofs are checked with the same drat-trim build as W64, against the
same CNF (which already contains the unit clause).

Witnesses (SAT) are decoded from the `v ...` model lines Kissat prints on
stdout and checked against the forbidden-edge list.
"""
from __future__ import annotations

import argparse
import gzip
import json
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
W64 = HERE.parent / "w64-c4-encoding-independence-omp-20261213"
sys.path.insert(0, str(W64))
import w64_c4_p2207 as W  # noqa: E402

OUT = HERE / "output"
KISSAT = HERE / "kissat"


def read_witness(text: str, nv: int) -> list[int] | None:
    """Parse a kissat model printed on stdout: 'v <lits> 0' lines."""
    lits: list[int] = []
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("v "):
            continue
        for tok in line[2:].split():
            lit = int(tok)
            if lit == 0:
                continue
            lits.append(lit)
    if not lits:
        return None
    return lits


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ks", default="")
    ap.add_argument("--budget", type=int, default=1_000_000)
    args = ap.parse_args()
    if not args.ks:
        raise SystemExit("--ks required")

    edges = W.load_edges()
    edge_sets = [frozenset(q) for q in edges]
    x, c, e = W.CLASS
    clauses, nv, kept = W.build(W.P, edges, x, c, e)
    print(f"CNF vars={nv} clauses={len(clauses)}", flush=True)

    for k in [int(s) for s in args.ks.split(",") if s.strip()]:
        d = W.H - k
        dd = OUT / f"d{d}"
        dd.mkdir(parents=True, exist_ok=True)
        bvar = W.v(d, "B")
        cnfp = dd / "input_unit.cnf"
        prfp = dd / "kissat.drat"
        cnfp.write_bytes(W.cnf_plus_unit(W.dimacs(clauses, nv), bvar))
        rec = {"k": k, "d": d, "budget": args.budget,
               "solver": "kissat 4.0.0 (rel-4.0.0)",
               "command": f"kissat --conflicts={args.budget} --no-binary input_unit.cnf kissat.drat",
               "cnf_sha256": W.sha(W.dimacs(clauses, nv)),
               "unit_clause": f"{bvar} 0"}
        t0 = time.time()
        run = subprocess.run([str(KISSAT), f"--conflicts={args.budget}", "--no-binary",
                              str(cnfp), str(prfp)],
                             capture_output=True, text=True)
        rec["seconds"] = round(time.time() - t0, 3)
        rec["exit_code"] = run.returncode
        rec["stdout_tail"] = run.stdout.strip().splitlines()[-6:]
        rec["stderr_tail"] = run.stderr.strip().splitlines()[-3:]
        if run.returncode == 10:
            model = read_witness(run.stdout, nv)
            if model is None:
                rec["status"] = "SAT"
                rec["witness_parse"] = "no v lines in stdout"
            else:
                chosen = W.decode(model, x)
                cs = frozenset(chosen)
                rec.update({"status": "SAT", "witness_size": len(chosen),
                            "safe_against_edges": not any(q <= cs for q in edge_sets),
                            "points": chosen})
        elif run.returncode == 20:
            rec["status"] = "SOLVER_UNSAT"
            raw = prfp.read_bytes()
            W.save_gz(dd / f"kissat_proof_budget{args.budget}.drat.gz", raw)
            rec["proof_lines"] = raw.count(b"\n")
            rec["proof_bytes"] = len(raw)
            rec["proof_sha256"] = W.sha(raw)
            verdict, tail, secs = W.run_drat_trim(cnfp, prfp, 3600.0)
            rec["check"] = {"checker": "drat-trim", "checker_sha256": W.DRAT_TRIM_SHA,
                            "verdict": verdict, "check_seconds": round(secs, 3),
                            "tail": tail}
        else:
            rec["status"] = "UNKNOWN"
        for p in (cnfp, prfp):
            p.unlink(missing_ok=True)
        W.save(dd / f"kissat_receipt_budget{args.budget}.json", rec)
        print(f"k={k} d={d} status={rec['status']} exit={run.returncode} "
              f"secs={rec['seconds']}"
              + (f" check={rec['check']['verdict']}" if "check" in rec else ""), flush=True)
        if rec["status"] == "SAT":
            print(f"!!! SAT k={k} d={d} safe={rec.get('safe_against_edges')}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
