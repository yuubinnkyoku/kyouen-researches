"""W65: re-probe the W64 UNKNOWN k points with a 1M budget and a second solver.

Same CNF as W64 (encoder imported from the canonical module, edges_2207.txt
identified by sha256), same per-query conflict budget, receipts in the W64
style.  Two protocols:

  cadical195/assump : solve_limited(assumptions=[B_d]) with proof logging.
                      The proof is checked against CNF plus the unit B_d, the
                      same cnf_plus_unit trick W64 used.
  glucose4/unit     : the unit B_d is added to the CNF up front; the refutation
                      is checked against that CNF directly.

Every UNSAT proof is verified with drat-trim before the receipt is written.

Usage:
  uv run --locked --with python-sat==1.9.dev21 python w65_probe.py \
      --solver cadical195 --ks 7,8,9,11,12,41,42,43,44 --budget 1000000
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
sys.path.insert(0, str(W64.parent / "parabola-p2207-no-equality-witness-20261107"))
import w64_c4_p2207 as W  # noqa: E402

from pysat.solvers import Cadical195, Cadical300, Glucose4  # noqa: E402

W65_OUT = HERE / "output"
FULL = W65_OUT / "p2207-class-113"
AGG = W65_OUT / "w65_status.json"

# CNF identity recorded by W64 (section 2 of the W64 log).
W64_CNF_SHA = "e49ea0cb69f7a1b5977c027a97798184efe03782a050dc2fa8201f4003700f1a"
W64_EDGES_SHA = "d1eb1385dce47715054f71ad4ffe7768dee44071eea5bbd0d5a4f8988e47c7f6"

SOLVERS = {
    "cadical195": (Cadical195, "assump"),
    "cadical300": (Cadical300, "unit"),
    "glucose4": (Glucose4, "unit"),
}


def save_gz(path: Path, raw: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("wb") as stream, gzip.GzipFile(filename="", fileobj=stream,
                                                  mode="wb", mtime=0) as zipped:
        zipped.write(raw)


def dimacs_to_clauses(cnf_bytes: bytes):
    out = []
    for line in cnf_bytes.decode("ascii").splitlines():
        if not line or line[0] == "p":
            continue
        out.append([int(x) for x in line.split()[:-1]])
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--solver", choices=sorted(SOLVERS), default="cadical195")
    ap.add_argument("--ks", default="7,8,9,11,12,41,42,43,44")
    ap.add_argument("--budget", type=int, default=1_000_000)
    args = ap.parse_args()

    cls, protocol = SOLVERS[args.solver]
    ks = [int(s) for s in args.ks.split(",") if s.strip()]

    edges = W.load_edges()
    if W.sha(W.EDGES.read_bytes()) != W64_EDGES_SHA:
        raise SystemExit("edges_2207.txt sha256 differs from W64")
    edge_sets = [frozenset(q) for q in edges]
    x, c, e = W.CLASS
    clauses, nv, kept = W.build(W.P, edges, x, c, e)
    cnf_bytes = W.dimacs(clauses, nv)
    cnf_sha = W.sha(cnf_bytes)
    if cnf_sha != W64_CNF_SHA:
        raise SystemExit(f"CNF sha256 {cnf_sha} differs from W64 {W64_CNF_SHA}")

    meta = {"p": W.P, "h": W.H, "size": W.SIZE, "class": list(W.CLASS),
            "vars": nv, "clauses": len(clauses), "kept_edges": kept,
            "edges": len(edges), "edges_sha256": W64_EDGES_SHA,
            "cnf_sha256": cnf_sha, "solver": args.solver,
            "protocol": protocol, "budget": args.budget}

    aggregate = {"meta": meta, "records": []}
    if AGG.exists():
        old = json.loads(AGG.read_text(encoding="utf-8"))
        if old.get("meta") == meta:
            aggregate = old
    done = {(r["d"]) for r in aggregate["records"]}

    for k in ks:
        d = W.H - k
        dd = FULL / f"d{d}"
        tag = f"w65_{args.solver}_budget{args.budget}"
        rec_path = dd / f"receipt_{tag}.json"
        if d in done and rec_path.exists():
            print(f"k={k} d={d} already recorded", flush=True)
            continue
        rec = {"k": k, "d": d, "budget": args.budget, "solver": args.solver,
               "protocol": protocol, "cnf_sha256": cnf_sha,
               "assumption_unit": W.v(d, "B")}
        checked_cnf = W.cnf_plus_unit(cnf_bytes, W.v(d, "B"))
        if protocol == "unit":
            solver = cls(bootstrap_with=dimacs_to_clauses(checked_cnf), with_proof=True)
        else:
            solver = cls(bootstrap_with=clauses, with_proof=True)
        solver.conf_budget(args.budget)
        t0 = time.time()
        try:
            if protocol == "unit":
                res = solver.solve_limited()
            else:
                res = solver.solve_limited(assumptions=[W.v(d, "B")])
        except Exception as exc:
            rec.update({"status": "UNKNOWN", "error": f"{type(exc).__name__}: {exc}",
                        "seconds": round(time.time() - t0, 3)})
            solver.delete()
            W.save(rec_path, rec)
            aggregate["records"].append(rec)
            aggregate["records"].sort(key=lambda r: (r["k"], r["solver"]))
            W.save(AGG, aggregate)
            print(f"k={k} d={d} {args.solver} ERROR {rec['error']}", flush=True)
            continue
        rec["seconds"] = round(time.time() - t0, 3)
        try:
            rec["conflicts"] = solver.accum_stats().get("conflicts")
        except Exception:
            rec["conflicts"] = None
        if res:
            chosen = W.decode(solver.get_model(), x)
            cs = frozenset(chosen)
            rec.update({"status": "SAT", "witness_size": len(chosen),
                        "safe_against_edges": not any(q <= cs for q in edge_sets),
                        "points": chosen})
            W.save(dd / f"witness_{tag}.json", rec["points"])
        elif res is None:
            rec["status"] = "UNKNOWN"
        else:
            rec["status"] = "SOLVER_UNSAT"
            proof = solver.get_proof()
            raw = "".join(line + "\n" for line in proof).encode("ascii")
            save_gz(dd / f"proof_{tag}.drat.gz", raw)
            save_gz(dd / f"input_{tag}.cnf.gz", checked_cnf)
            rec["proof_lines"] = len(proof)
            rec["proof_bytes"] = len(raw)
            rec["proof_sha256"] = W.sha(raw)
            cnfp = dd / f"check_{tag}.cnf"
            prfp = dd / f"check_{tag}.drat"
            cnfp.write_bytes(checked_cnf)
            prfp.write_bytes(raw)
            try:
                verdict, tail, secs = W.run_drat_trim(cnfp, prfp, 7200.0)
            finally:
                cnfp.unlink(missing_ok=True)
                prfp.unlink(missing_ok=True)
            rec["check"] = {"checker": "drat-trim",
                            "checker_sha256": W.DRAT_TRIM_SHA,
                            "assumption_unit": W.v(d, "B"),
                            "verdict": verdict,
                            "check_seconds": round(secs, 3), "tail": tail}
        solver.delete()
        W.save(rec_path, rec)
        if d not in done:
            aggregate["records"].append(rec)
        aggregate["records"].sort(key=lambda r: (r["k"], r["solver"]))
        W.save(AGG, aggregate)
        extra = f" check={rec['check']['verdict']}" if "check" in rec else ""
        print(f"k={k} d={d} {args.solver} status={rec['status']}"
              f" secs={rec['seconds']} conflicts={rec.get('conflicts')}"
              f" proof={rec.get('proof_bytes')}{extra}", flush=True)
        if rec["status"] == "SAT":
            print(f"!!! SAT k={k} d={d} solver={args.solver}"
                  f" safe={rec['safe_against_edges']}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
