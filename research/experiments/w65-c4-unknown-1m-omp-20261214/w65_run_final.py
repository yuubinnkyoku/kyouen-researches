"""W65: 1M-conflict retry and cross-solver check at p=2207 candidate-B.

Reuses the W64 encoder import and edges_2207.txt (pinned by sha256).
For each k:
  - build CNF = search_shape_class.build(2207, edges, 1, 1, 3)
  - cadical195: pysat Cadical195, solve_limited(assumptions=[B_d]) (W64 protocol)
  - kissat: standalone kissat 4.0.0, unit clause B_d appended to the CNF
  - on SOLVER_UNSAT: save proof, verify with drat-trim against CNF + unit B_d
  - on SAT: decode full model, check class/edges/clauses (separately re-checked
    by w65_check_witness.py); save full point set and stdout
  - on budget exhaustion: UNKNOWN (not UNSAT evidence)

Usage:
  uv run --locked --with python-sat==1.9.dev21 python w65_run_final.py \
      --solver cadical195 --ks 11,12,7 --budget 1000000
  python w65_run_final.py --solver kissat --ks 9,11,12 --budget 1000000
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

OUT = HERE / "final"
KISSAT = HERE / "kissat"
KISSAT_SHA = "975ad864f9543bc675baee60a327fab3295ba09950426cd3d40c1a49aefe25ea"
EDGES_SHA = "d1eb1385dce47715054f71ad4ffe7768dee44071eea5bbd0d5a4f8988e47c7f6"
CNF_SHA = "e49ea0cb69f7a1b5977c027a97798184efe03782a050dc2fa8201f4003700f1a"
CONF_RE = re.compile(r"^c conflicts:\s+(\d+)", re.M)


def save_json(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(value, indent=1) + "\n", encoding="utf-8", newline="\n")
    os.replace(tmp, path)


def save_gz(path: Path, raw: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("wb") as stream, gzip.GzipFile(filename="", fileobj=stream,
                                                 mode="wb", mtime=0) as z:
        z.write(raw)
    os.replace(tmp, path)


def read_model(text: str) -> list[int] | None:
    lits: list[int] = []
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("v "):
            continue
        for tok in line[2:].split():
            lit = int(tok)
            if lit:
                lits.append(lit)
    return lits or None


def quick_witness_check(points, edge_sets, d):
    cs = frozenset(points)
    x, c, e = W.CLASS
    both = [i for i in range(1, W.H + 1) if i in cs and (W.P - i) in cs]
    neither = [i for i in range(1, W.H + 1) if i not in cs and (W.P - i) not in cs]
    return {
        "witness_size": len(points),
        "both_pairs": both,
        "neither_pairs": neither,
        "d_satisfied": d in both,
        "forbidden_quadruples_contained": sum(1 for q in edge_sets if q <= cs),
    }


def solve_cadical(clauses, cnf_bytes, k, d, budget, dd):
    from pysat.solvers import Cadical195
    bvar = W.v(d, "B")
    rec = {"k": k, "d": d, "budget": budget, "solver": "pysat Cadical195",
           "protocol": "assumption B_d", "assumption_unit": bvar,
           "cnf_sha256": CNF_SHA, "unit_clause": f"{bvar} 0"}
    solver = Cadical195(bootstrap_with=clauses, with_proof=True)
    solver.conf_budget(budget)
    t0 = time.time()
    try:
        res = solver.solve_limited(assumptions=[bvar])
    except Exception as exc:  # memory blow-up etc.
        rec.update({"status": "UNKNOWN",
                    "error": f"{type(exc).__name__}: {exc}",
                    "seconds": round(time.time() - t0, 3)})
        solver.delete()
        return rec
    rec["seconds"] = round(time.time() - t0, 3)
    try:
        stats = solver.accum_stats()
        rec["conflicts"] = stats.get("conflicts")
    except Exception:
        pass
    if res is True:
        model = solver.get_model()
        chosen = W.decode(model, W.CLASS[0])
        cs = frozenset(chosen)
        rec.update({"status": "SAT", "witness_size": len(chosen),
                    "safe_against_edges": not any(q <= cs for q in edge_sets),
                    "points": chosen})
    elif res is None:
        rec["status"] = "UNKNOWN"
    else:
        rec["status"] = "SOLVER_UNSAT"
        proof = solver.get_proof()
        raw = "".join(line + "\n" for line in proof).encode("ascii")
        save_gz(dd / f"proof_cadical195_budget{budget}.drat.gz", raw)
        save_gz(dd / "input.cnf.gz", cnf_bytes)
        rec["proof_lines"] = len(proof)
        rec["proof_bytes"] = len(raw)
        rec["proof_sha256"] = W.sha(raw)
        cnfp = dd / "check.cnf"
        prfp = dd / "check.drat"
        cnfp.write_bytes(W.cnf_plus_unit(cnf_bytes, bvar))
        prfp.write_bytes(raw)
        try:
            verdict, tail, secs = W.run_drat_trim(cnfp, prfp, 7200.0)
        finally:
            cnfp.unlink(missing_ok=True)
            prfp.unlink(missing_ok=True)
        rec["check"] = {"checker": "drat-trim", "checker_sha256": W.DRAT_TRIM_SHA,
                        "verdict": verdict, "check_seconds": round(secs, 3),
                        "tail": tail}
    solver.delete()
    return rec


def solve_kissat(cnf_bytes, k, d, budget, dd):
    bvar = W.v(d, "B")
    rec = {"k": k, "d": d, "budget": budget, "solver": "kissat 4.0.0",
           "kissat_sha256": KISSAT_SHA, "protocol": "unit clause B_d",
           "cnf_sha256": CNF_SHA, "unit_clause": f"{bvar} 0"}
    cnfp = dd / "input_unit.cnf"
    prfp = dd / "kissat.proof"
    cnfp.write_bytes(W.cnf_plus_unit(cnf_bytes, bvar))
    cmd = [str(KISSAT), f"--conflicts={budget}", str(cnfp), str(prfp)]
    rec["command"] = "kissat --conflicts=%d input_unit.cnf kissat.proof" % budget
    t0 = time.time()
    run = subprocess.run(cmd, capture_output=True, text=True, timeout=7200)
    rec["seconds"] = round(time.time() - t0, 3)
    rec["exit_code"] = run.returncode
    m = CONF_RE.search(run.stdout)
    if m:
        rec["conflicts"] = int(m.group(1))
    rec["stdout_tail"] = run.stdout.strip().splitlines()[-8:]
    rec["stderr_tail"] = run.stderr.strip().splitlines()[-3:]
    if run.returncode == 10:
        model = read_model(run.stdout)
        if model is None:
            rec["status"] = "SAT"
            rec["witness_error"] = "no v lines on stdout"
            # still keep stdout to audit
            (dd / "sat.stdout").write_text(run.stdout, encoding="ascii")
        else:
            chosen = W.decode(model, W.CLASS[0])
            cs = frozenset(chosen)
            rec.update({"status": "SAT", "model_literals": len(model),
                        "witness_size": len(chosen),
                        "safe_against_edges": not any(q <= cs for q in edge_sets),
                        "points": chosen})
            (dd / "sat.stdout").write_text(run.stdout, encoding="ascii")
    elif run.returncode == 20:
        rec["status"] = "SOLVER_UNSAT"
        raw = prfp.read_bytes()
        save_gz(dd / f"proof_kissat_budget{budget}.bin.drat.gz", raw)
        rec["proof_lines"] = raw.count(b"\n")
        rec["proof_bytes"] = len(raw)
        rec["proof_sha256"] = W.sha(raw)
        rec["proof_format"] = "binary DRAT (kissat default)"
        try:
            verdict, tail, secs = W.run_drat_trim(cnfp, prfp, 7200.0)
        finally:
            pass
        rec["check"] = {"checker": "drat-trim", "checker_sha256": W.DRAT_TRIM_SHA,
                        "verdict": verdict, "check_seconds": round(secs, 3),
                        "tail": tail}
    else:
        rec["status"] = "UNKNOWN"
    for p in (cnfp, prfp):
        p.unlink(missing_ok=True)
    # leftover sat/proof cleanup handled separately
    return rec


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--solver", choices=["cadical195", "kissat"], required=True)
    ap.add_argument("--ks", required=True)
    ap.add_argument("--budget", type=int, default=1_000_000)
    args = ap.parse_args()

    if W.sha(W.EDGES.read_bytes()) != EDGES_SHA:
        raise SystemExit("edges sha256 drift")
    edges = W.load_edges()
    edge_sets = [frozenset(q) for q in edges]
    clauses, nv, kept = W.build(W.P, edges, *W.CLASS)
    cnf_bytes = W.dimacs(clauses, nv)
    if W.sha(cnf_bytes) != CNF_SHA:
        raise SystemExit("CNF sha256 drift")
    print(f"CNF vars={nv} clauses={len(clauses)} kept={kept} sha256={CNF_SHA} "
          f"solver={args.solver} budget={args.budget}", flush=True)

    for k in [int(s) for s in args.ks.split(",") if s.strip()]:
        d = W.H - k
        dd = OUT / f"d{d}"
        dd.mkdir(parents=True, exist_ok=True)
        t0 = time.time()
        if args.solver == "cadical195":
            rec = solve_cadical(clauses, cnf_bytes, k, d, args.budget, dd)
            rpath = dd / f"receipt_cadical195_budget{args.budget}.json"
        else:
            rec = solve_kissat(cnf_bytes, k, d, args.budget, dd)
            rpath = dd / f"receipt_kissat_budget{args.budget}.json"
        rec["wall_seconds_including_verify"] = round(time.time() - t0, 3)
        save_json(rpath, rec)
        print(f"k={k} d={d} solver={args.solver} status={rec['status']} "
              f"conflicts={rec.get('conflicts')} secs={rec['seconds']} "
              f"verify={rec.get('check', {}).get('verdict')}", flush=True)
        if rec["status"] == "SAT":
            print(f"!!! SAT k={k} d={d} witness_size={rec.get('witness_size')} "
                  f"safe={rec.get('safe_against_edges')}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
