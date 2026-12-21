"""W65: Kissat-4.0.0 lane (unit protocol) over a k list, one run per k.

Usage: python w65_kissat_lane.py --ks 9,10,11,12,41,42,43,44 --budget 1000000
Writes output/d<d>/kissat_receipt_budget<B>.json and appends to lane log.
"""
from __future__ import annotations

import argparse
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "w64-c4-encoding-independence-omp-20261213"))
import w64_c4_p2207 as W  # noqa: E402
import w65_robust as R  # noqa: E402

OUT = HERE / "output"
KISSAT = HERE / "kissat"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ks", required=True)
    ap.add_argument("--budget", type=int, default=1_000_000)
    args = ap.parse_args()
    edges = W.load_edges()
    edge_sets = [frozenset(q) for q in edges]
    x, c, e = W.CLASS
    clauses, nv, kept = W.build(W.P, edges, x, c, e)
    cnf = W.dimacs(clauses, nv)
    cnf_sha = W.sha(cnf)
    assert cnf_sha == "e49ea0cb69f7a1b5977c027a97798184efe03782a050dc2fa8201f4003700f1a"
    print(f"CNF vars={nv} clauses={len(clauses)} sha256={cnf_sha}", flush=True)
    for k in [int(s) for s in args.ks.split(",") if s.strip()]:
        d = W.H - k
        dd = OUT / f"d{d}"
        dd.mkdir(parents=True, exist_ok=True)
        bvar = W.v(d, "B")
        cnfp = dd / "input_unit.cnf"
        prfp = dd / "kissat.drat"
        with open(cnfp, "wb") as fh:
            fh.write(W.cnf_plus_unit(cnf, bvar))
        rec = {"k": k, "d": d, "budget": args.budget,
               "solver": "kissat 4.0.0 (rel-4.0.0)", "protocol": "unit",
               "command": f"kissat --conflicts={args.budget} --no-binary input_unit.cnf kissat.drat",
               "cnf_sha256": cnf_sha, "unit_clause": f"{bvar} 0"}
        t0 = time.time()
        run = subprocess.run([str(KISSAT), f"--conflicts={args.budget}", "--no-binary",
                              str(cnfp), str(prfp)], capture_output=True, text=True)
        rec["seconds"] = round(time.time() - t0, 3)
        rec["exit_code"] = run.returncode
        rec["conflicts"] = R.parse_conflicts(run.stdout)
        rec["stdout_tail"] = run.stdout.strip().splitlines()[-6:]
        rec["stderr_tail"] = run.stderr.strip().splitlines()[-3:]
        if run.returncode == 10:
            # Kissat prints the model as several `v ...` lines; consume all of
            # them (stopping at the first one truncates the witness).
            lits = []
            for line in run.stdout.splitlines():
                line = line.strip()
                if not line.startswith("v "):
                    continue
                for tok in line[2:].split():
                    lit = int(tok)
                    if lit:
                        lits.append(lit)
            chosen = W.decode(lits, x)
            cs = frozenset(chosen)
            rec.update({"status": "SAT", "witness_size": len(chosen),
                        "safe_against_edges": not any(q <= cs for q in edge_sets),
                        "points": chosen})
        elif run.returncode == 20:
            rec["status"] = "SOLVER_UNSAT"
            raw = prfp.read_bytes()
            R.save_gz(dd / f"kissat_proof_budget{args.budget}.drat.gz", raw)
            rec.update({"proof_lines": raw.count(b"\n"), "proof_bytes": len(raw),
                        "proof_sha256": W.sha(raw)})
            verdict, tail, secs = W.run_drat_trim(cnfp, prfp, 3600.0)
            rec["check"] = {"checker": "drat-trim", "checker_sha256": W.DRAT_TRIM_SHA,
                            "verdict": verdict, "check_seconds": round(secs, 3),
                            "tail": tail}
        else:
            rec["status"] = "UNKNOWN"
        for p in (cnfp, prfp):
            try:
                p.unlink()
            except OSError:
                pass
        R.save_json(dd / f"kissat_receipt_budget{args.budget}.json", rec)
        print(f"k={k} d={d} status={rec['status']} exit={run.returncode} "
              f"conflicts={rec.get('conflicts')} secs={rec['seconds']}"
              + (f" check={rec['check']['verdict']}" if "check" in rec else "")
              + (f" safe={rec.get('safe_against_edges')}" if rec['status'] == 'SAT' else ''),
              flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
