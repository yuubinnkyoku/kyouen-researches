"""W65: one (solver, k) run at a fixed conflict budget, p=2207 class (1,1,3) size 1102.

CNF identity is asserted against the W64 sha256 (edges and base CNF).  The
target B_d (d = h - k) is a unit clause in the CNF, which is also the form
drat-trim needs.

Two passes per point:
  1. status pass, no proof logging (Kissat otherwise streams a multi-hundred-MB
     proof even when it exhausts the budget);
  2. only when pass 1 returns UNSAT, a deterministic re-run with proof logging,
     drat-trim verification, then gzip into the experiment directory.

Solvers:
  kissat    external binary 4.0.0 (sha256 pinned below)
  cadical195 pysat wheel, same solver generation as W64's lane 1
Receipts follow the W64 format.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
W64 = HERE.parent / "w64-c4-encoding-independence-omp-20261213"
sys.path.insert(0, str(W64))
import w64_c4_p2207 as W  # noqa: E402

OUT = HERE / "output"
SCRATCH = HERE / "scratch"
DRAT_TRIM = Path("/home/hatch/workspace/kyouen-omp/tasks/drat-trim-src/drat-trim")
DRAT_SHA = "92f0aa9575ed519d66a99b8b1b3dde6ece4618ae4c202a3a4b200265dda0aa7a"
CNF_SHA = "e49ea0cb69f7a1b5977c027a97798184efe03782a050dc2fa8201f4003700f1a"
EDGES_SHA = "d1eb1385dce47715054f71ad4ffe7768dee44071eea5bbd0d5a4f8988e47c7f6"
KISSAT_SHA = "975ad864f9543bc675baee60a327fab3295ba09950426cd3d40c1a49aefe25ea"

P, H = W.P, W.H


def sha_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def write_json(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(obj, indent=1) + "\n", encoding="utf-8", newline="\n")
    os.replace(tmp, path)


def build_cnf():
    assert sha_bytes(W.EDGES.read_bytes()) == EDGES_SHA
    edges = W.load_edges()
    clauses, nv, kept = W.build(P, edges, *W.CLASS)
    base = W.dimacs(clauses, nv)
    assert sha_bytes(base) == CNF_SHA, sha_bytes(base)
    assert (nv, len(clauses), kept) == (14320, 62713, 31868)
    return edges, clauses, nv, base


def verify_witness(lits, clauses, nv, d, edges):
    val = {abs(l): l > 0 for l in lits}
    assert all(v in val for v in range(1, nv + 1)), "incomplete model"
    unsat = [c for c in clauses if not any(val[abs(l)] == (l > 0) for l in c)]
    chosen = sorted(W.decode(lits[:], 1))
    cs = set(chosen)
    both = [i for i in range(1, H + 1) if i in cs and (P - i) in cs]
    neither = [i for i in range(1, H + 1) if i not in cs and (P - i) not in cs]
    bad = [q for q in edges if set(q) <= cs]
    return {
        "witness_size": len(chosen),
        "points": chosen,
        "class_check": {"x": 1 if 0 in cs else 0, "c": len(both), "e": len(neither),
                        "both_pairs": both, "neither_pairs": neither},
        "unit_clause_satisfied": bool(val[W.v(d, "B")]),
        "clauses_checked": len(clauses),
        "clauses_unsatisfied": len(unsat),
        "forbidden_quadruples_contained": len(bad),
        "witness_verified": (not unsat and not bad and bool(val[W.v(d, "B")])
                             and len(chosen) == 1102 and 0 in cs
                             and len(both) == 1 and len(neither) == 3),
    }


def drat_check(cnf_path: Path, proof_path: Path):
    t0 = time.time()
    r = subprocess.run([str(DRAT_TRIM), str(cnf_path), str(proof_path)],
                       capture_output=True, text=True, timeout=14400)
    ok = "s VERIFIED" in r.stdout and r.returncode == 0
    tail = (r.stdout.strip().splitlines() or [""])[-1]
    return {"checker": "drat-trim", "checker_sha256": DRAT_SHA,
            "verdict": "VERIFIED" if ok else "FAILED",
            "check_seconds": round(time.time() - t0, 3), "tail": tail}


def parse_kissat(stdout: str):
    conflicts = None
    m = re.search(r"^c conflicts:\s+(\d+)", stdout, re.M)
    if m:
        conflicts = int(m.group(1))
    return conflicts, stdout.strip().splitlines()[-8:]


def run_kissat(cnfp: Path, budget: int, dd: Path, rec: dict):
    binary = HERE / "kissat"
    assert sha_bytes(binary.read_bytes()) == KISSAT_SHA
    rec["binary_sha256"] = KISSAT_SHA
    cmd = [str(binary), f"--conflicts={budget}", "--no-binary", str(cnfp)]
    t0 = time.time()
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=14400)
    rec["seconds"] = round(time.time() - t0, 3)
    rec["exit_code"] = r.returncode
    rec["command"] = " ".join(cmd[1:])
    rec["conflicts"], rec["stdout_tail"] = parse_kissat(r.stdout)
    if r.returncode == 10:
        lits = []
        for line in r.stdout.splitlines():
            if line.startswith("v "):
                lits += [int(t) for t in line[2:].split() if t != "0"]
        rec["status"] = "SAT"
        rec.update(verify_witness(lits, *rec.pop("_ctx")))
        (dd / "model.stdout").write_text(r.stdout, encoding="utf-8")
    elif r.returncode == 20:
        rec["status"] = "SOLVER_UNSAT"
        proof = SCRATCH / f"kissat-d{rec['d']}.drat"
        proof.parent.mkdir(parents=True, exist_ok=True)
        cmd2 = [str(binary), f"--conflicts={budget}", "--no-binary",
                str(cnfp), str(proof)]
        t1 = time.time()
        r2 = subprocess.run(cmd2, capture_output=True, text=True, timeout=14400)
        rec["proof_rerun_seconds"] = round(time.time() - t1, 3)
        if r2.returncode != 20:
            rec["status"] = f"PROOF_RERUN_EXIT_{r2.returncode}"
            rec["proof_rerun_stdout_tail"] = r2.stdout.strip().splitlines()[-20:]
            return rec
        raw = proof.read_bytes()
        rec["proof_lines"] = raw.count(b"\n")
        rec["proof_bytes"] = len(raw)
        rec["proof_sha256"] = sha_bytes(raw)
        rec["check"] = drat_check(cnfp, proof)
        if rec["check"]["verdict"] == "VERIFIED":
            with gzip.open(dd / f"proof_budget{budget}.drat.gz", "wb",
                           compresslevel=6) as z:
                z.write(raw)
        proof.unlink(missing_ok=True)
    elif r.returncode == 0:
        rec["status"] = "UNKNOWN"
        (dd / "solver.stdout.tail").write_text(
            "\n".join(r.stdout.strip().splitlines()[-60:]) + "\n", encoding="utf-8")
    else:
        rec["status"] = f"ERROR_EXIT_{r.returncode}"
        (dd / "solver.stdout.tail").write_text(r.stdout, encoding="utf-8")
        (dd / "solver.stderr.tail").write_text(r.stderr, encoding="utf-8")
    return rec


def run_cadical(cnfp: Path, budget: int, dd: Path, rec: dict):
    from pysat.solvers import Cadical195
    import pysat
    rec["solver_version"] = f"pysat {pysat.__version__} Cadical195"
    clauses = []
    for line in cnfp.read_text(encoding="ascii").splitlines():
        if not line or line[0] == "p":
            continue
        clauses.append([int(x) for x in line.split()[:-1]])
    # pass 1: status only (no proof memory)
    solver = Cadical195(bootstrap_with=clauses)
    solver.conf_budget(budget)
    t0 = time.time()
    res = solver.solve_limited()
    rec["seconds"] = round(time.time() - t0, 3)
    stats = solver.accum_stats()
    rec["conflicts"] = stats.get("conflicts")
    if res is True:
        rec["status"] = "SAT"
        model = solver.get_model()
        rec.update(verify_witness(model, *rec.pop("_ctx")))
    elif res is None:
        rec["status"] = "UNKNOWN"
    else:
        rec["status"] = "SOLVER_UNSAT"
    solver.delete()
    if rec["status"] != "SOLVER_UNSAT":
        rec.pop("_ctx", None)
        return rec
    # pass 2: deterministic re-run with proof
    solver = Cadical195(bootstrap_with=clauses, with_proof=True)
    solver.conf_budget(budget)
    t1 = time.time()
    res2 = solver.solve_limited()
    rec["proof_rerun_seconds"] = round(time.time() - t1, 3)
    rec["proof_rerun_conflicts"] = solver.accum_stats().get("conflicts")
    if res2 is not False:
        rec["status"] = "PROOF_RERUN_NONUNSAT"
        solver.delete()
        return rec
    proof = solver.get_proof()
    solver.delete()
    raw = "".join(line + "\n" for line in proof).encode("ascii")
    rec["proof_lines"] = len(proof)
    rec["proof_bytes"] = len(raw)
    rec["proof_sha256"] = sha_bytes(raw)
    scratch = SCRATCH / f"cadical-d{rec['d']}.drat"
    scratch.parent.mkdir(parents=True, exist_ok=True)
    scratch.write_bytes(raw)
    rec["check"] = drat_check(cnfp, scratch)
    if rec["check"]["verdict"] == "VERIFIED":
        with gzip.open(dd / f"proof_budget{budget}.drat.gz", "wb",
                       compresslevel=6) as z:
            z.write(raw)
    scratch.unlink(missing_ok=True)
    rec.pop("_ctx", None)
    return rec


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--solver", required=True, choices=["kissat", "cadical195"])
    ap.add_argument("--k", type=int, required=True)
    ap.add_argument("--budget", type=int, default=1_000_000)
    args = ap.parse_args()
    k, budget = args.k, args.budget
    d = H - k
    bvar = W.v(d, "B")
    edges, clauses, nv, base = build_cnf()
    dd = OUT / args.solver / f"d{d}"
    rp = dd / f"receipt_budget{budget}.json"
    if rp.exists():
        print(f"skip {rp}", flush=True)
        return 0
    dd.mkdir(parents=True, exist_ok=True)
    cnfp = dd / "input_unit.cnf"
    cnfp.write_bytes(W.cnf_plus_unit(base, bvar))
    rec = {"k": k, "d": d, "budget": budget, "protocol": "unit-clause",
           "cnf_sha256": CNF_SHA, "unit_clause": f"{bvar} 0",
           "assumption_unit": bvar,
           "_ctx": (clauses, nv, d, edges)}
    if args.solver == "kissat":
        rec = run_kissat(cnfp, budget, dd, rec)
    else:
        rec = run_cadical(cnfp, budget, dd, rec)
    # never persist the internal context / model points twice
    rec.pop("_ctx", None)
    write_json(rp, rec)
    print(json.dumps({kk: rec.get(kk) for kk in
                      ("k", "d", "solver", "status", "conflicts", "seconds",
                       "proof_lines", "check")}, default=str), flush=True)
    if rec.get("status") == "SAT":
        print(f"!!! SAT k={k} d={d} witness_verified={rec.get('witness_verified')}",
              flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
