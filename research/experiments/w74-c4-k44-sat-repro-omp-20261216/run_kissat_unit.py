"""W74: Kissat 4.0.0 over CNF + unit B_d, conflict-capped, receipt inside repo.

Same query as run_exact.py (base class CNF e49ea0cb... plus the unit clause
B_d).  Kissat is run with --conflicts=<budget>; a SAT model is read from the
`v` lines of its stdout and decoded to the point set for independent checks.
An UNSAT run would need a proof stream; this script does not claim UNSAT
without drat-trim.

Usage:
  .venv/bin/python run_kissat_unit.py --k 41 --budget 2000000 [--timeout 3600]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
W64 = HERE.parent / "w64-c4-encoding-independence-omp-20261213"
sys.path.insert(0, str(W64))
import w64_c4_p2207 as W  # noqa: E402

CNF_SHA = "e49ea0cb69f7a1b5977c027a97798184efe03782a050dc2fa8201f4003700f1a"
EDGES_SHA = "d1eb1385dce47715054f71ad4ffe7768dee44071eea5bbd0d5a4f8988e47c7f6"
KISSAT = HERE.parent / "w65-c4-unknown-1m-omp-20261214/kissat"
KISSAT_SHA = "975ad864f9543bc675baee60a327fab3295ba09950426cd3d40c1a49aefe25ea"
OUT = HERE / "output"
VERIFY = HERE.parent / "w65-c4-unknown-1m-complete-20261215/verify_witness_det"


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def put(p: Path, data) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(data, str):
        data = data.encode()
    p.write_bytes(data)
    assert p.read_bytes() == data


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, required=True)
    ap.add_argument("--budget", type=int, required=True)
    ap.add_argument("--timeout", type=float, default=3600.0)
    a = ap.parse_args()

    assert sha(W.EDGES.read_bytes()) == EDGES_SHA
    assert sha(KISSAT.read_bytes()) == KISSAT_SHA
    edges = W.load_edges()
    clauses, nv, kept = W.build(W.P, edges, *W.CLASS)
    base = W.dimacs(clauses, nv)
    assert sha(base) == CNF_SHA
    d = W.H - a.k
    b = W.v(d, "B")
    unit = W.cnf_plus_unit(base, b)
    dd = OUT / f"kissat-unit-k{a.k}-d{d}-b{a.budget}"
    put(dd / "input_unit.cnf", unit)
    rec = {"k": a.k, "d": d, "budget": a.budget, "solver": "kissat-4.0.0",
           "protocol": "unit-clause", "cnf_sha256": CNF_SHA,
           "edges_sha256": EDGES_SHA, "kissat_sha256": KISSAT_SHA,
           "vars": nv, "clauses": len(clauses), "kept_edges": len(edges),
           "unit_var": b, "input_unit_sha256": sha(unit)}

    t0 = time.time()
    try:
        run = subprocess.run([str(KISSAT), f"--conflicts={a.budget}",
                              str(dd / "input_unit.cnf")],
                             capture_output=True, text=True, timeout=a.timeout)
        out, err, rc = run.stdout, run.stderr, run.returncode
    except subprocess.TimeoutExpired as exc:
        out = (exc.stdout or b"").decode() if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        err, rc = "TIMEOUT", "TIMEOUT"
    rec["seconds"] = round(time.time() - t0, 3)
    rec["exit_code"] = rc
    put(dd / "stdout.txt", out + (("\nstderr:\n" + err) if err else ""))

    status = "TIMEOUT" if rc == "TIMEOUT" else "UNKNOWN"
    conflicts = None
    for line in out.splitlines():
        s = line.strip()
        if s.startswith("s "):
            word = s.split()[1]
            if word == "SATISFIABLE":
                status = "SAT"
            elif word == "UNSATISFIABLE":
                status = "SOLVER_UNSAT"
            else:
                status = "UNKNOWN"
        elif s.startswith("c conflicts"):
            conflicts = int(s.split()[2])
    rec["status"] = status
    rec["conflicts"] = conflicts

    if status == "SAT":
        model = [int(t) for line in out.splitlines() if line.startswith("v ")
                 for t in line[2:].split()]
        rec["model_size"] = len(model)
        chosen = W.decode(model, W.CLASS[0])
        cs = frozenset(chosen)
        hits = sum(1 for q in edges if set(q) <= cs)
        rec.update({"witness_size": len(chosen), "contains_0": 0 in cs,
                    "complete_pairs": [i for i in range(1, W.H + 1)
                                       if i in cs and (W.P - i) in cs],
                    "empty_pairs": [i for i in range(1, W.H + 1)
                                    if i not in cs and (W.P - i) not in cs],
                    "forbidden_quadruples_in_edges": hits,
                    "B_d_true": d in chosen and (W.P - d) in chosen,
                    "safe_against_edges": hits == 0})
        put(dd / "witness_points.txt", "\n".join(map(str, chosen)) + "\n")
        v = subprocess.run([str(VERIFY), str(W.P), str(dd / "witness_points.txt")],
                           capture_output=True, text=True)
        rec["det_verifier"] = {"exit_code": v.returncode, "stdout": v.stdout.strip()}
        put(dd / "verify_witness_det.out", v.stdout + v.stderr)
    put(dd / "receipt.json", json.dumps(rec, indent=1) + "\n")
    print(json.dumps({k: rec[k] for k in ("k", "status", "conflicts", "seconds")}),
          flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
