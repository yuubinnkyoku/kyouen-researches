"""W74: one (k, budget) Cadical195 lane over the candidate-B class CNF + unit B_d.

Fresh, self-contained run: rebuilds the class CNF from the W64 encoder
(asserting the W64 sha256 values), appends the unit clause B_d = v(d,"B"),
solves with a conflict budget, and on SAT writes the decoded point set plus a
receipt inside the repo.  Independent checks (edge list, full-CNF residual,
exact determinant verifier) are run afterwards and recorded in the receipt.

Usage: .venv/bin/python w74_lane.py --k 44 --budget 1000000 [--tag ...]
"""
from __future__ import annotations
import argparse, hashlib, json, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
W64 = HERE.parent / "w64-c4-encoding-independence-omp-20261213"
sys.path.insert(0, str(W64))
import w64_c4_p2207 as W  # noqa: E402

CNF_SHA = "e49ea0cb69f7a1b5977c027a97798184efe03782a050dc2fa8201f4003700f1a"
EDGES_SHA = "d1eb1385dce47715054f71ad4ffe7768dee44071eea5bbd0d5a4f8988e47c7f6"
DET = HERE.parent / "w65-c4-unknown-1m-complete-20261215/verify_witness_det"
PY = str(ROOT / ".venv/bin/python")


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, required=True)
    ap.add_argument("--budget", type=int, required=True)
    ap.add_argument("--tag", default="")
    a = ap.parse_args()
    assert sha(W.EDGES.read_bytes()) == EDGES_SHA
    edges = W.load_edges()
    clauses, nv, kept = W.build(W.P, edges, *W.CLASS)
    base = W.dimacs(clauses, nv)
    assert sha(base) == CNF_SHA
    d = W.H - a.k
    b = W.v(d, "B")
    unit = W.cnf_plus_unit(base, b)
    dd = HERE / "output" / f"{a.tag}unit-k{a.k}-d{d}-cadical195-b{a.budget}"
    dd.mkdir(parents=True, exist_ok=True)
    (dd / "input_unit.cnf").write_bytes(unit)
    rec = {"k": a.k, "d": d, "budget": a.budget, "solver": "cadical195",
           "protocol": "unit-clause (bootstrap CNF + [B_d])",
           "cnf_sha256": CNF_SHA, "edges_sha256": EDGES_SHA,
           "vars": nv, "clauses": len(clauses), "kept_edges": kept,
           "unit_var": b, "input_unit_sha256": sha(unit)}
    from pysat.solvers import Cadical195
    t0 = time.time()
    s = Cadical195(bootstrap_with=clauses + [[b]])
    s.conf_budget(a.budget)
    r = s.solve_limited()
    rec["seconds"] = round(time.time() - t0, 3)
    rec["conflicts"] = s.accum_stats().get("conflicts")
    rec["status"] = {True: "SAT", False: "SOLVER_UNSAT", None: "UNKNOWN"}[r]
    model = s.get_model() if r else None
    s.delete()
    print(json.dumps({x: rec[x] for x in ("k", "d", "status", "conflicts", "seconds")}), flush=True)
    if r:
        chosen = W.decode(model, W.CLASS[0])
        cs = frozenset(chosen)
        both = [i for i in range(1, W.H + 1) if i in cs and (W.P - i) in cs]
        neither = [i for i in range(1, W.H + 1) if i not in cs and (W.P - i) not in cs]
        hits = sum(1 for q in edges if set(q) <= cs)
        rec.update({"witness_size": len(chosen), "contains_0": 0 in cs,
                    "complete_pairs": both, "empty_pairs": neither,
                    "forbidden_quadruples_in_edges": hits,
                    "B_d_true": d in cs and (W.P - d) in cs,
                    "points": chosen})
        wp = dd / "witness_points.txt"
        wp.write_text("\n".join(map(str, chosen)) + "\n", encoding="ascii")
        assert {int(x) for x in wp.read_text().split()} == cs
        det = subprocess.run([str(DET), str(W.P), str(wp)], capture_output=True, text=True)
        rec["det_verifier"] = {"exit_code": det.returncode, "stdout": det.stdout.strip()}
        (dd / "verify_witness_det.out").write_text(det.stdout + det.stderr, encoding="utf-8")
        full = subprocess.run([PY, str(HERE / "verify_full_cnf.py"), str(a.k), str(wp)],
                              capture_output=True, text=True)
        rec["full_cnf_verifier"] = {"exit_code": full.returncode, "stdout": full.stdout.strip()}
        (dd / "verify_full_cnf.out").write_text(full.stdout + full.stderr, encoding="utf-8")
        unitv = subprocess.run([PY, str(HERE / "verify_unit_witness.py"), str(a.k), str(wp)],
                               capture_output=True, text=True)
        rec["unit_verifier"] = {"exit_code": unitv.returncode, "stdout": unitv.stdout.strip()}
        (dd / "verify_unit_witness.out").write_text(unitv.stdout + unitv.stderr, encoding="utf-8")
    (dd / "receipt.json").write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
    print("receipt", dd / "receipt.json", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
