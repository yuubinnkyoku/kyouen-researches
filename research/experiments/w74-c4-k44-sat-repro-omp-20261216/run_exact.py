"""W74: honest unit protocol.

The W73/W74 'unit' runs solved the base class CNF with NO unit clause, so the
returned model is a model of the unconstrained class CNF, not of B_d.  This
script solves CNF + unit B_d (as a clause, not an assumption) and records
status/conflicts/witness/receipt inside the repo.

  base CNF  e49ea0cb...   edges d1eb1385...   (re-checked every run)
"""
from __future__ import annotations
import argparse, hashlib, json, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
W64 = HERE.parent / "w64-c4-encoding-independence-omp-20261213"
sys.path.insert(0, str(W64))
import w64_c4_p2207 as W  # noqa: E402

CNF_SHA = "e49ea0cb69f7a1b5977c027a97798184efe03782a050dc2fa8201f4003700f1a"
EDGES_SHA = "d1eb1385dce47715054f71ad4ffe7768dee44071eea5bbd0d5a4f8988e47c7f6"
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
    ap.add_argument("--budget", type=int, default=1_000_000)
    ap.add_argument("--base-only", action="store_true",
                    help="reproduce the W74 artifact: solve the class CNF with no unit")
    a = ap.parse_args()
    from pysat.solvers import Cadical195
    import pysat

    assert sha(W.EDGES.read_bytes()) == EDGES_SHA
    edges = W.load_edges()
    clauses, nv, kept = W.build(W.P, edges, *W.CLASS)
    base = W.dimacs(clauses, nv)
    assert sha(base) == CNF_SHA
    d = W.H - a.k
    b = W.v(d, "B")
    tag = "base" if a.base_only else "clean-unit"
    dd = OUT / f"honest-{tag}-k{a.k}-d{d}-cadical195-b{a.budget}"
    unit = W.cnf_plus_unit(base, b)
    put(dd / "input_unit.cnf", unit)
    rec = {"k": a.k, "d": d, "budget": a.budget, "solver": "cadical195",
           "protocol": "base-no-unit-artifact" if a.base_only else "unit-clause",
           "cnf_sha256": CNF_SHA, "edges_sha256": EDGES_SHA,
           "pysat_version": getattr(pysat, "__version__", None),
           "vars": nv, "clauses": len(clauses), "kept_edges": len(edges),
           "unit_var": b, "input_unit_sha256": sha(unit)}
    t0 = time.time()
    boot = list(clauses) if a.base_only else clauses + [[b]]
    s = Cadical195(bootstrap_with=boot)
    s.conf_budget(a.budget)
    r = s.solve_limited()
    rec["seconds"] = round(time.time() - t0, 3)
    rec["conflicts"] = s.accum_stats().get("conflicts")
    rec["status"] = {True: "SAT", False: "SOLVER_UNSAT", None: "UNKNOWN"}[r]
    model = s.get_model() if r else None
    s.delete()
    print(json.dumps({k: rec[k] for k in ("k", "status", "conflicts", "seconds")}), flush=True)
    if r:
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
        import subprocess
        v = subprocess.run([str(VERIFY), str(W.P), str(dd / "witness_points.txt")],
                           capture_output=True, text=True)
        rec["det_verifier"] = {"exit_code": v.returncode, "stdout": v.stdout.strip()}
        put(dd / "verify_witness_det.out", v.stdout + v.stderr)
    put(dd / "receipt.json", json.dumps(rec, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
