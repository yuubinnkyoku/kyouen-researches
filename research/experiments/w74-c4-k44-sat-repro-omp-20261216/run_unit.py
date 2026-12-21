"""W74: unit-assumption protocol, the one that produced the W73 k=44 SAT sighting.

The W73 ad-hoc run (/tmp/w73/cad.py, cad_save.py) read `input_unit.cnf`
(class CNF + unit clause B_d), called Cadical195.solve_limited() with NO
assumptions and with_proof=False, budget 1,000,000 conflicts.  This script
repeats exactly that protocol and persists the witness inside the repo.

CNF identity is re-checked against W64 sha256 at every run:
  base class CNF  e49ea0cb...   edges list  d1eb1385...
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

CNF_SHA = "e49ea0cb69f7a1b5977c027a97798184efe03782a050dc2fa8201f4003700f1a"
EDGES_SHA = "d1eb1385dce47715054f71ad4ffe7768dee44071eea5bbd0d5a4f8988e47c7f6"
OUT = HERE / "output"
VERIFY = HERE.parent / "w65-c4-unknown-1m-complete-20261215/verify_witness_det"


def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def put(path: Path, data: bytes | str) -> None:
    """Straight-through write; O_TMPFILE is unimplemented on this mount."""
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(data, str):
        data = data.encode("utf-8")
    path.write_bytes(data)
    assert path.read_bytes() == data


def build():
    assert sha(W.EDGES.read_bytes()) == EDGES_SHA, "edges sha256 mismatch"
    edges = W.load_edges()
    clauses, nv, kept = W.build(W.P, edges, *W.CLASS)
    raw = W.dimacs(clauses, nv)
    assert sha(raw) == CNF_SHA, "base CNF sha256 mismatch"
    return edges, clauses, nv, raw


def check_witness(points, edges, clauses, nv, b):
    chosen = set(points)
    cs = frozenset(chosen)
    both = [i for i in range(1, W.H + 1) if i in cs and (W.P - i) in cs]
    neither = [i for i in range(1, W.H + 1) if i not in cs and (W.P - i) not in cs]
    edge_hits = sum(1 for q in edges if set(q) <= cs)
    val = {}
    for i in range(1, W.H + 1):
        bo = i in cs and (W.P - i) in cs
        no = i not in cs and (W.P - i) not in cs
        lo = i in cs and not bo
        hi = (W.P - i) in cs and not bo
        for kind, t in (("B", bo), ("N", no), ("L", lo), ("H", hi)):
            val[W.v(i, kind)] = t
    aux_base = nv - (W.P - 1)
    for t in range(1, W.P):
        pair = t if t <= W.H else W.P - t
        sv = W.v(pair, "L" if t <= W.H else "H")
        val[aux_base + t] = val[sv] and not val[W.v(pair, "B")]
    checked = bad = 0
    for cl in clauses:
        if all(abs(lit) in val for lit in cl):
            checked += 1
            if not any(val[abs(lit)] == (lit > 0) for lit in cl):
                bad += 1
    return {"witness_size": len(chosen), "contains_0": 0 in cs,
            "complete_pairs": both, "empty_pairs": neither,
            "forbidden_quadruples_in_edges": edge_hits,
            "clauses_checked": checked, "clauses_unsatisfied": bad,
            "safe_against_edges": edge_hits == 0,
            "B_d_true": d in chosen and (W.P - d) in chosen}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, required=True)
    ap.add_argument("--budget", type=int, default=1_000_000)
    a = ap.parse_args()
    from pysat.solvers import Cadical195
    import pysat

    edges, clauses, nv, base = build()
    d = W.H - a.k
    b = W.v(d, "B")
    dd = OUT / f"unit-k{a.k}-d{d}-cadical195-b{a.budget}"
    dd.mkdir(parents=True, exist_ok=True)
    unit = W.cnf_plus_unit(base, b)
    rec = {"k": a.k, "d": d, "budget": a.budget, "solver": "cadical195",
           "protocol": "unit-no-assumptions", "cnf_sha256": CNF_SHA,
           "edges_sha256": EDGES_SHA, "pysat_version": getattr(pysat, "__version__", None),
           "vars": nv, "clauses": len(clauses), "kept_edges": len(edges),
           "unit_var": b}
    put(dd / "input_unit.cnf", unit)
    rec["input_unit_sha256"] = sha(unit)

    t0 = time.time()
    s = Cadical195(bootstrap_with=clauses)
    s.conf_budget(a.budget)
    r = s.solve_limited()
    rec["seconds"] = round(time.time() - t0, 3)
    rec["conflicts"] = s.accum_stats().get("conflicts")
    rec["status"] = {True: "SAT", False: "SOLVER_UNSAT", None: "UNKNOWN"}[r]
    model = s.get_model() if r else None
    proof = s.get_proof() if r is False else None
    s.delete()
    print(json.dumps({k: rec.get(k) for k in ("k", "d", "status", "conflicts", "seconds")}),
          flush=True)

    if r is True:
        chosen = W.decode(model, W.CLASS[0])
        rec.update(check_witness(chosen, edges, clauses, nv, b))
        rec["points"] = chosen
        put(dd / "witness_points.txt", "\n".join(map(str, chosen)) + "\n")
        # exact determinant verifier, independent of the edge list
        import subprocess
        v = subprocess.run([str(VERIFY), str(W.P), str(dd / "witness_points.txt")],
                           capture_output=True, text=True)
        rec["det_verifier"] = {"exit_code": v.returncode,
                               "stdout": v.stdout.strip(),
                               "stderr": v.stderr.strip()}
        put(dd / "verify_witness_det.out",
            v.stdout + (("stderr:\n" + v.stderr) if v.stderr else ""))
    elif r is False and proof is not None:
        raw = "".join(line + "\n" for line in proof).encode("ascii")
        put(dd / "proof.drat", raw)
        rec.update({"proof_lines": len(proof), "proof_bytes": len(raw),
                    "proof_sha256": sha(raw)})
        import subprocess
        drat = Path("/home/hatch/workspace/kyouen-omp/tasks/drat-trim-src/drat-trim")
        t1 = time.time()
        v = subprocess.run([str(drat), str(dd / "input_unit.cnf"), str(dd / "proof.drat")],
                           capture_output=True, text=True, timeout=3600)
        rec["check"] = {"checker": "drat-trim", "verdict":
                        "VERIFIED" if "s VERIFIED" in v.stdout and v.returncode == 0 else "FAILED",
                        "seconds": round(time.time() - t1, 3),
                        "tail": (v.stdout.strip().splitlines() or [""])[-1]}
    put(dd / "receipt.json", json.dumps(rec, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
