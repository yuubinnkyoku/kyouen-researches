"""W65 cross-solver lane: Glucose4 and CaDiCaL195 (pysat) on the same p=2207
candidate-B (1,1,3) size-1102 CNF, 1M-conflict budget, assumption protocol
(identical to W64's protocol), proofs verified with the pinned drat-trim.

CNF is rebuilt with W64's builder and pinned by sha256, so this is the same
instance as the Kissat unit-protocol lane up to appending B_d as a unit clause
for proof checking.

Usage:
  uv run --locked --with python-sat==1.9.dev21 python w65_pysat.py \
      --solver glucose4 --ks 7,8,9,11,12,41,42,43,44 --budget 1000000
"""
from __future__ import annotations

import argparse
import hashlib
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
OUT = HERE / "output"
W64_CNF_SHA = "e49ea0cb69f7a1b5977c027a97798184efe03782a050dc2fa8201f4003700f1a"


def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def save_json(path: Path, value) -> None:
    raw = json.dumps(value, indent=1) + "\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    for _ in range(30):
        tmp = path.with_suffix(path.suffix + ".tmp")
        try:
            tmp.write_text(raw, encoding="utf-8")
            tmp.replace(path)
            return
        except OSError:
            try:
                tmp.unlink()
            except OSError:
                pass
            time.sleep(0.5)
    path.write_text(raw, encoding="utf-8")


def check_witness(points, d, edges) -> dict:
    pts = sorted(set(points))
    errs = []
    if len(pts) != W.SIZE:
        errs.append(f"size {len(pts)} != {W.SIZE}")
    s = set(pts)
    if not (d in s and W.P - d in s):
        errs.append(f"B_d not satisfied for d={d}")
    for q in edges:
        if all(t in s for t in q):
            errs.append(f"superimposed edge {q}")
            break
    return {"ok": not errs, "errors": errs, "size": len(pts),
            "has_d_and_p-d": (d in s and W.P - d in s)}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--solver", choices=sorted(SOLVERS), required=True)
    ap.add_argument("--ks", default="7,8,9,11,12,41,42,43,44")
    ap.add_argument("--budget", type=int, default=1_000_000)
    ap.add_argument("--timeout", type=int, default=7200)
    args = ap.parse_args()
    solver_cls = SOLVERS[args.solver]
    out = OUT / args.solver

    edges = W.load_edges()
    edge_sets = [frozenset(q) for q in edges]
    clauses, nv, kept = W.build(W.P, edges, *W.CLASS)
    cnf_bytes = W.dimacs(clauses, nv)
    cnf_sha = sha(cnf_bytes)
    if cnf_sha != W64_CNF_SHA:
        raise SystemExit(f"CNF sha mismatch {cnf_sha}")
    meta = {"p": W.P, "h": W.H, "size": W.SIZE, "class": list(W.CLASS),
            "vars": nv, "clauses": len(clauses), "kept_edges": kept,
            "edges": len(edges), "edges_sha256": sha(W.EDGES.read_bytes()),
            "cnf_sha256": cnf_sha, "budget": args.budget,
            "solver": args.solver, "protocol": "assump"}
    save_json(out / "cnf_meta.json", meta)
    print(f"{args.solver}: CNF vars={nv} clauses={len(clauses)} kept={kept}",
          flush=True)

    for k in [int(t) for t in args.ks.split(",") if t.strip()]:
        d = W.H - k
        dd = out / f"d{d}"
        rec = {"k": k, "d": d, "budget": args.budget, "solver": args.solver,
               "protocol": "assump", "cnf_sha256": cnf_sha,
               "assumption_unit": W.v(d, "B")}
        solver = solver_cls(bootstrap_with=clauses, with_proof=True)
        solver.conf_budget(args.budget)
        t0 = time.monotonic()
        try:
            res = solver.solve_limited(assumptions=[W.v(d, "B")])
        except Exception as exc:
            rec.update({"status": "UNKNOWN", "seconds": round(time.monotonic() - t0, 3),
                        "error": f"{type(exc).__name__}: {exc}"})
            solver.delete()
            save_json(dd / "receipt_final_budget1000000.json", rec)
            print(f"k={k} ERROR {rec['error']}", flush=True)
            continue
        rec["seconds"] = round(time.monotonic() - t0, 3)
        stats = solver.accum_stats() or {}
        rec["conflicts"] = stats.get("conflicts")
        if res is True:
            model = solver.get_model()
            solver.delete()
            chosen = W.decode(model, W.CLASS[0])
            rec["status"] = "SAT"
            rec["witness_size"] = len(chosen)
            rec["safe_against_edges"] = not any(q <= frozenset(chosen) for q in edge_sets)
            chk = check_witness(chosen, d, edges)
            rec["witness_check"] = chk
            save_json(dd / "witness.json", {"points": sorted(set(chosen)), "check": chk})
        elif res is None:
            rec["status"] = "UNKNOWN"
            solver.delete()
        else:
            rec["status"] = "SOLVER_UNSAT"
            proof = solver.get_proof()
            solver.delete()
            raw = "".join(line + "\n" for line in proof).encode("ascii")
            rec["proof_lines"] = len(proof)
            rec["proof_bytes"] = len(raw)
            rec["proof_sha256"] = sha(raw)
            cnfp = dd / "check.cnf"
            prfp = dd / "check.drat"
            cnfp.write_bytes(W.cnf_plus_unit(cnf_bytes, W.v(d, "B")))
            prfp.write_bytes(raw)
            verdict, tail, secs = W.run_drat_trim(cnfp, prfp, 3600.0)
            cnfp.unlink(missing_ok=True)
            prfp.unlink(missing_ok=True)
            rec["check"] = {"checker": "drat-trim",
                            "checker_sha256": W.DRAT_TRIM_SHA,
                            "verdict": verdict,
                            "check_seconds": round(secs, 3), "tail": tail}
        save_json(dd / "receipt_final_budget1000000.json", rec)
        extra = f" check={rec['check']['verdict']}" if "check" in rec else ""
        if rec["status"] == "SAT":
            extra += f" witness_ok={rec['witness_check']['ok']} size={rec['witness_size']}"
        print(f"k={k} d={d} status={rec['status']} secs={rec['seconds']} "
              f"conflicts={rec['conflicts']}{extra}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
