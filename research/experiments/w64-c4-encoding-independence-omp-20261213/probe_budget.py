"""W64 follow-up: larger conflict budget at selected k (default k=7,41)."""
from __future__ import annotations
import argparse, gzip, json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import w64_c4_p2207 as W
from pysat.solvers import Cadical195

ap = argparse.ArgumentParser()
ap.add_argument("--ks", default="7,41")
ap.add_argument("--budget", type=int, default=500_000)
args = ap.parse_args()

edges = W.load_edges()
edge_sets = [frozenset(q) for q in edges]
x, c, e = W.CLASS
clauses, nv, kept = W.build(W.P, edges, x, c, e)
for k in [int(s) for s in args.ks.split(",") if s.strip()]:
    d = W.H - k
    dd = W.FULL / f"d{d}"
    dd.mkdir(parents=True, exist_ok=True)
    rec = {"k": k, "d": d, "budget": args.budget, "sweep_budget": 100_000}
    solver = Cadical195(bootstrap_with=clauses, with_proof=True)
    solver.conf_budget(args.budget)
    t0 = time.time()
    res = solver.solve_limited(assumptions=[W.v(d, "B")])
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
        cnfp = dd / "probe.cnf"
        prfp = dd / "probe.drat"
        cnfp.write_bytes(W.cnf_plus_unit(W.dimacs(clauses, nv), W.v(d, "B")))
        prfp.write_bytes(raw)
        (dd / f"proof_budget{args.budget}.drat.gz").write_bytes(gzip.compress(raw, 9))
        rec["proof_lines"] = raw.count(b"\n")
        rec["proof_bytes"] = len(raw)
        rec["proof_sha256"] = W.sha(raw)
        verdict, tail, secs = W.run_drat_trim(cnfp, prfp, 3600.0)
        rec["check"] = {"checker": "drat-trim", "checker_sha256": W.DRAT_TRIM_SHA,
                        "assumption_unit": W.v(d, "B"), "verdict": verdict,
                        "check_seconds": round(secs, 3), "tail": tail}
        cnfp.unlink(); prfp.unlink()
    W.save(dd / f"receipt_budget{args.budget}.json", rec)
    print(json.dumps(rec)[:400], flush=True)
