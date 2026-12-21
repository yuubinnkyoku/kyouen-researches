"""W74 final clean reproduction: rebuild class CNF, assert sha256, solve
CNF + unit clause B_d (bootstrap_with=clauses+[[b]]) with Cadical195 under a
conflict budget, persist witness/receipt inside the repo, and run independent
checks.  Generation command is recorded in the receipt."""
from __future__ import annotations
import argparse, hashlib, json, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
W64 = HERE.parent / "w64-c4-encoding-independence-omp-20261213"
sys.path.insert(0, str(W64))
import w64_c4_p2207 as W  # noqa: E402

CNF_SHA = "e49ea0cb69f7a1b5977c027a97798184efe03782a050dc2fa8201f4003700f1a"
EDGES_SHA = "d1eb1385dce47715054f71ad4ffe7768dee44071eea5bbd0d5a4f8988e47c7f6"
PY = str(Path("/home/hatch/workspace/kyouen-omp/full/.venv/bin/python"))
DET = HERE.parent / "w65-c4-unknown-1m-complete-20261215/verify_witness_det"

def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()

def put(p: Path, data):
    p.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(data, str): data = data.encode()
    with open(p, "wb") as f:
        f.write(data)
    assert p.read_bytes() == data

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, required=True)
    ap.add_argument("--budget", type=int, default=1_000_000)
    ap.add_argument("--tag", default="final")
    a = ap.parse_args()
    assert sha(W.EDGES.read_bytes()) == EDGES_SHA
    edges = W.load_edges()
    clauses, nv, kept = W.build(W.P, edges, *W.CLASS)
    base = W.dimacs(clauses, nv)
    assert sha(base) == CNF_SHA
    d = W.H - a.k
    b = W.v(d, "B")
    unit = W.cnf_plus_unit(base, b)
    dd = HERE / "output" / f"{a.tag}-k{a.k}-d{d}-cadical195-b{a.budget}"
    put(dd / "input_unit.cnf", unit)
    rec = {"k": a.k, "d": d, "budget": a.budget, "solver": "cadical195",
           "protocol": "unit-clause (bootstrap_with=clauses+[[B_d]])",
           "generator": "w64-c4-encoding-independence-omp-20261213/w64_c4_p2207.py (imports search_shape_class.build)",
           "class": list(W.CLASS), "p": W.P, "h": W.H,
           "cnf_sha256": CNF_SHA, "edges_sha256": EDGES_SHA,
           "vars": nv, "clauses": len(clauses), "kept_edges": kept,
           "unit_var": b, "input_unit_sha256": sha(unit),
           "repro_command": f".venv/bin/python research/experiments/w74-c4-k44-sat-repro-omp-20261216/final_run.py --k {a.k} --budget {a.budget} --tag {a.tag}"}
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
    print(json.dumps({k: rec[k] for k in ("k","d","status","conflicts","seconds")}), flush=True)
    if r:
        chosen = W.decode(model, W.CLASS[0])
        cs = frozenset(chosen)
        both = [i for i in range(1, W.H+1) if i in cs and (W.P-i) in cs]
        neither = [i for i in range(1, W.H+1) if i not in cs and (W.P-i) not in cs]
        hits = sum(1 for q in edges if set(q) <= cs)
        rec.update({"witness_size": len(chosen), "contains_0": 0 in cs,
                    "complete_pairs": both, "empty_pairs": neither,
                    "forbidden_quadruples_in_edges": hits,
                    "B_d_true": d in cs and (W.P-d) in cs,
                    "points": chosen})
        wp = dd / "witness_points.txt"
        put(wp, "\n".join(map(str, chosen)) + "\n")
        v = subprocess.run([str(DET), str(W.P), str(wp)], capture_output=True, text=True)
        rec["det_verifier"] = {"exit_code": v.returncode, "stdout": v.stdout.strip()}
        put(dd / "verify_witness_det.out", v.stdout + v.stderr)
        ic = subprocess.run([PY, str(HERE/"independent_check.py"), str(a.k), str(dd/"input_unit.cnf"), str(wp)],
                            capture_output=True, text=True)
        rec["independent_check"] = {"exit_code": ic.returncode, "stdout": ic.stdout.strip()}
        put(dd / "independent_check.out", ic.stdout + ic.stderr)
    put(dd / "receipt.json", json.dumps(rec, indent=1) + "\n")
    print("receipt", dd / "receipt.json", flush=True)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
