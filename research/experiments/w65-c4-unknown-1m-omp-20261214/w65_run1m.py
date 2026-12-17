"""W65: one 1M-conflict run per (solver, k), unit-clause protocol.

Formula: W64 CNF for p=2207 candidate-B class (1,1,3) size 1102, plus unit
clause B_d (d = h-k). Same variable numbering as W64, asserted by CNF sha256.

For every run a receipt is written to output/d<d>/<solver>_receipt_budget<B>.json:
  status      SAT | SOLVER_UNSAT | UNKNOWN
  conflicts   solver-reported conflicts (budget cap)
  proof_*     lines/bytes of DRAT proof (UNSAT only)
  check       drat-trim verdict (UNSAT only)
  points/witness_* decoded and independently re-checked witness (SAT only)

SAT witnesses are re-verified against the CNF clauses and the forbidden-edge
list; UNSAT proofs are verified by drat-trim.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "w64-c4-encoding-independence-omp-20261213"))
import w64_c4_p2207 as W  # noqa: E402

OUT = HERE / "output"
KISSAT = HERE / "kissat"
DRAT_TRIM = Path("/home/hatch/workspace/kyouen-omp/tasks/drat-trim-src/drat-trim")
CNF_SHA = "e49ea0cb69f7a1b5977c027a97798184efe03782a050dc2fa8201f4003700f1a"
P, H = W.P, W.H
CLASS = W.CLASS


def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    for attempt in range(50):
        try:
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text)
            return
        except OSError:
            time.sleep(0.2)
    raise SystemExit(f"cannot write {path}")


def write_bytes(path: Path, raw: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    for attempt in range(50):
        try:
            with open(path, "wb") as fh:
                fh.write(raw)
            return
        except OSError:
            time.sleep(0.2)
    raise SystemExit(f"cannot write {path}")


def decode(model, nv: int):
    val = {abs(l): l > 0 for l in model}
    aux = nv - (P - 1)
    chosen = [0]
    for t in range(1, H + 1):
        if val[W.v(t, "B")]:
            chosen += [t, P - t]
        elif val[W.v(t, "L")]:
            chosen.append(t)
        elif val[W.v(t, "H")]:
            chosen.append(P - t)
    return sorted(set(chosen)), val, aux


def verify_sat(model, nv, clauses, edge_sets, d):
    chosen, val, aux = decode(model, nv)
    unsat = [cl for cl in clauses if not any(val[abs(l)] == (l > 0) for l in cl)]
    safe = not any(q <= set(chosen) for q in edge_sets)
    both = [t for t in range(1, H + 1) if val[W.v(t, "B")]]
    none = [t for t in range(1, H + 1) if val[W.v(t, "N")]]
    return {
        "witness_size": len(chosen), "points": chosen,
        "class_check": {"x": 1 if 0 in chosen else 0, "c": len(both), "e": len(none),
                        "both_pairs": both, "none_pairs": none},
        "clauses_unsatisfied": len(unsat), "safe_against_edges": safe,
        "unit_clause_satisfied": bool(val[W.v(d, "B")]),
        "contains_forced_pair": W.v(d, "B") > 0 and val[W.v(d, "B")],
        "witness_verified": (len(unsat) == 0 and safe and val[W.v(d, "B")]
                             and len(both) == CLASS[1] and len(none) == CLASS[2]
                             and 0 in chosen and len(chosen) == W.SIZE),
    }


def run_drat(cnf: Path, proof: Path):
    t0 = time.time()
    r = subprocess.run([str(DRAT_TRIM), str(cnf), str(proof)],
                       capture_output=True, text=True, timeout=7200)
    verdict = "VERIFIED" if "s VERIFIED" in r.stdout else "FAILED"
    tail = "\n".join(r.stdout.strip().splitlines()[-2:])
    return {"checker": "drat-trim", "verdict": verdict,
            "check_seconds": round(time.time() - t0, 3), "tail": tail}


def solve_pysat(name: str, cnf: bytes, clauses, nv, d, budget: int):
    from pysat.solvers import Cadical195, Glucose4
    cls = {"cadical195": Cadical195, "glucose4": Glucose4}[name]
    unit_var = W.v(d, "B")
    solver = cls(bootstrap_with=list(clauses) + [[unit_var]], with_proof=True)
    solver.conf_budget(budget)
    t0 = time.time()
    res = solver.solve_limited()
    secs = round(time.time() - t0, 3)
    rec = {"k": H - d, "d": d, "budget": budget, "solver": name,
           "protocol": "unit", "cnf_sha256": sha(cnf),
           "unit_clause": f"{W.v(d, 'B')} 0", "seconds": secs}
    if res is None:
        rec.update(status="UNKNOWN", conflicts=budget)
    elif res:
        model = solver.get_model()
        rec.update(status="SAT")
        _, val, _ = decode(model, nv)
        # solver-reported conflicts are not exposed by pysat; leave None
        rec.update(verify_sat(model, nv, clauses, EDGE_SETS, d))
    else:
        proof_lines = solver.get_proof()
        raw = ("\n".join(proof_lines) + "\n").encode()
        proof_path = OUT / f"d{d}" / f"{name}.drat"
        write_bytes(proof_path, raw)
        rec.update(status="SOLVER_UNSAT", proof_path=str(proof_path),
                   proof_lines=len(proof_lines), proof_bytes=len(raw),
                   proof_sha256=sha(raw))
        rec["check"] = run_drat(OUT / f"d{d}" / "input_unit.cnf", proof_path)
    solver.delete()
    return rec


def solve_kissat(cnf: bytes, clauses, nv, d, budget: int):
    dd = OUT / f"d{d}"
    cnf_path = dd / "input_unit.cnf"
    write_bytes(cnf_path, cnf)
    proof_path = dd / "kissat.drat"
    try:
        proof_path.unlink()
    except OSError:
        pass
    cmd = [str(KISSAT), f"--conflicts={budget}", "--no-binary",
           str(cnf_path), str(proof_path)]
    t0 = time.time()
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=7200)
    secs = round(time.time() - t0, 3)
    m = re.search(r"^c conflicts:\s+(\d+)", r.stdout, re.M)
    conflicts = int(m.group(1)) if m else None
    rec = {"k": H - d, "d": d, "budget": budget, "solver": "kissat 4.0.0",
           "command": " ".join(cmd[1:]), "protocol": "unit",
           "cnf_sha256": sha(cnf), "unit_clause": f"{W.v(d, 'B')} 0",
           "seconds": secs, "exit_code": r.returncode,
           "conflicts": conflicts,
           "stdout_tail": r.stdout.strip().splitlines()[-5:],
           "stderr_tail": r.stderr.strip().splitlines()[-5:]}
    if r.returncode == 10:
        # parse "v " model lines
        model = []
        for line in r.stdout.splitlines():
            if line.startswith("v "):
                model += [int(t) for t in line[2:].split()]
        rec.update(status="SAT")
        rec.update(verify_sat(model, nv, clauses, EDGE_SETS, d))
    elif r.returncode == 20:
        raw = proof_path.read_bytes()
        rec.update(status="SOLVER_UNSAT", proof_path=str(proof_path),
                   proof_lines=sum(1 for _ in raw.splitlines()),
                   proof_bytes=len(raw), proof_sha256=sha(raw))
        rec["check"] = run_drat(cnf_path, proof_path)
    else:
        rec.update(status="UNKNOWN")
    return rec


EDGE_SETS: list[frozenset] = []


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--solver", required=True,
                    choices=["cadical195", "glucose4", "kissat"])
    ap.add_argument("--ks", required=True)
    ap.add_argument("--budget", type=int, default=1_000_000)
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()
    ks = [int(x) for x in args.ks.split(",") if x.strip()]

    edges = W.load_edges()
    global EDGE_SETS
    EDGE_SETS = [frozenset(q) for q in edges]
    clauses, nv, kept = W.build(P, edges, *CLASS)
    cnf = W.dimacs(clauses, nv)
    assert sha(cnf) == CNF_SHA, "CNF drifted from W64"
    print(f"CNF vars={nv} clauses={len(clauses)} kept={kept} sha256={CNF_SHA}", flush=True)

    for k in ks:
        d = H - k
        dd = OUT / f"d{d}"
        dd.mkdir(parents=True, exist_ok=True)
        tag = {"cadical195": "cadical195", "glucose4": "glucose4", "kissat": "kissat"}[args.solver]
        receipt = dd / f"{tag}_receipt_budget{args.budget}.json"
        if receipt.exists() and not args.force:
            try:
                prev = json.loads(receipt.read_text())
                if prev.get("status") in ("SAT", "SOLVER_UNSAT"):
                    print(f"k={k} d={d} skip existing {prev['status']}", flush=True)
                    continue
            except Exception:
                pass
        unit_cnf = W.cnf_plus_unit(cnf, W.v(d, "B"))
        write_bytes(dd / "input_unit.cnf", unit_cnf)
        print(f"k={k} d={d} solver={args.solver} start", flush=True)
        if args.solver == "kissat":
            rec = solve_kissat(unit_cnf, clauses, nv, d, args.budget)
        else:
            rec = solve_pysat(args.solver, unit_cnf, clauses, nv, d, args.budget)
        write_text(receipt, json.dumps(rec, indent=1) + "\n")
        extra = ""
        if "check" in rec:
            extra = f" check={rec['check']['verdict']}"
        if rec.get("status") == "SAT":
            extra = f" witness_verified={rec.get('witness_verified')} size={rec.get('witness_size')}"
        print(f"k={k} d={d} status={rec['status']} secs={rec.get('seconds')} "
              f"conflicts={rec.get('conflicts')}{extra}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
