"""W64: C4 counter-test at p=2207.

Builds the candidate-B (1,1,3) size-1102 class CNF for p=2207 exactly as
search_shape_class.build does (encoder imported, not copied), then for every
k in K_RANGE solves `CNF with assumption B_d`, d = h-k, under a per-query
conflict budget.  Records SOLVER_UNSAT/SAT/UNKNOWN, conflicts, seconds and
proof size (lines/bytes), and verifies UNSAT proofs with drat-trim.

Output layout (per k):
  output/p2207-class-113/d<d>/receipt.json
  output/p2207-class-113/d<d>/input.cnf.gz
  output/p2207-class-113/d<d>/proof.drat.gz   (only when UNSAT)
  output/w64_c4_p2207.json                    aggregate, rewritten atomically

Usage:
  uv run --locked --with python-sat==1.9.dev21 python w64_c4_p2207.py \
      [--budget 100000] [--ks 7..44] [--timeout 3600]
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "parabola-p2207-no-equality-witness-20261107"))
from search_shape_class import build  # noqa: E402

from pysat.solvers import Cadical195  # noqa: E402

P = 2207
H = (P - 1) // 2
SIZE = 1102  # h - 1
CLASS = (1, 1, 3)
EDGES = HERE / "edges_2207.txt"
OUT = HERE / "output"
FULL = OUT / "p2207-class-113"
AGG = OUT / "w64_c4_p2207.json"

DRAT_TRIM = Path("/home/hatch/workspace/kyouen-omp/tasks/drat-trim-src/drat-trim")
DRAT_TRIM_SHA = "92f0aa9575ed519d66a99b8b1b3dde6ece4618ae4c202a3a4b200265dda0aa7a"


def v(pair: int, kind: str) -> int:
    return 4 * pair - 4 + {"B": 1, "N": 2, "L": 3, "H": 4}[kind]


def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def save(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(value, indent=1) + "\n", encoding="utf-8", newline="\n")
    os.replace(tmp, path)


def save_gz(path: Path, raw: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("wb") as stream, gzip.GzipFile(filename="", fileobj=stream,
                                                  mode="wb", mtime=0) as zipped:
        zipped.write(raw)


def parse_ks(spec: str) -> list[int]:
    out: set[int] = set()
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if ".." in part:
            lo, hi = part.split("..", 1)
            out.update(range(int(lo), int(hi) + 1))
        else:
            out.add(int(part))
    return sorted(out)


def dimacs(clauses, nv) -> bytes:
    return (f"p cnf {nv} {len(clauses)}\n" + "".join(
        " ".join(map(str, c)) + " 0\n" for c in clauses)).encode("ascii")


def decode(model, x: int) -> list[int]:
    pos = {i for i in model if i > 0}
    chosen = {0} if x else set()
    for i in range(1, H + 1):
        if v(i, "B") in pos:
            chosen.update({i, P - i})
        elif v(i, "L") in pos:
            chosen.add(i)
        elif v(i, "H") in pos:
            chosen.add(P - i)
    return sorted(chosen)


def load_edges() -> list[tuple[int, int, int, int]]:
    return [tuple(map(int, line.split())) for line in
            EDGES.read_text(encoding="ascii").splitlines()]


def cnf_plus_unit(cnf_bytes: bytes, var: int) -> bytes:
    """drat-trim needs the assumption as a unit clause.

    Cadical's proof under ``assumptions=[var]`` derives ``-var`` (or its
    negation) and stops; it never derives the empty clause.  Checking against
    the bare CNF therefore reports NOT VERIFIED.  Appending ``var 0`` to the
    clause set turns the derivable conflict into a refutation of
    ``CNF ∧ var``, which is exactly the statement being audited.
    """
    head, _, body = cnf_bytes.partition(b"\n")
    fields = head.split()
    fields[3] = str(int(fields[3]) + 1).encode("ascii")
    unit = f"{var} 0\n".encode("ascii")
    return b" ".join(fields) + b"\n" + body + unit


def run_drat_trim(cnf: Path, proof: Path, timeout: float):
    t0 = time.monotonic()
    try:
        run = subprocess.run([str(DRAT_TRIM), str(cnf), str(proof)],
                             capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return None, "timeout", time.monotonic() - t0
    verdict = "VERIFIED" if "s VERIFIED" in run.stdout and run.returncode == 0 else "FAILED"
    tail = (run.stdout.strip().splitlines() or [""])[-1]
    return verdict, tail, time.monotonic() - t0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget", type=int, default=100_000)
    ap.add_argument("--ks", default="7..44")
    ap.add_argument("--timeout", type=float, default=3600.0,
                    help="wall timeout per query (solver is also conflict-capped)")
    ap.add_argument("--no-proof", action="store_true")
    args = ap.parse_args()

    ks = parse_ks(args.ks)
    edges = load_edges()
    edge_sets = [frozenset(q) for q in edges]
    x, c, e = CLASS
    clauses, nv, kept = build(P, edges, x, c, e)
    cnf_bytes = dimacs(clauses, nv)
    meta = {"p": P, "h": H, "size": SIZE, "class": list(CLASS), "vars": nv,
            "clauses": len(clauses), "kept_edges": kept, "edges": len(edges),
            "edges_sha256": sha(EDGES.read_bytes()), "cnf_sha256": sha(cnf_bytes),
            "budget": args.budget, "solver": "pysat Cadical195"}
    FULL.mkdir(parents=True, exist_ok=True)
    save(OUT / "cnf_meta.json", meta)
    print(f"CNF vars={nv} clauses={len(clauses)} kept_edges={kept}", flush=True)

    aggregate = {"meta": meta, "records": []}
    if AGG.exists():
        old = json.loads(AGG.read_text(encoding="utf-8"))
        if old.get("meta") == meta:
            aggregate = old
    done = {r["d"] for r in aggregate["records"]}

    for k in ks:
        d = H - k
        if d in done:
            print(f"k={k} d={d} already recorded", flush=True)
            continue
        rec = {"k": k, "d": d, "budget": args.budget}
        # Deterministic SAT check first: SAT would be the headline result.
        if args.no_proof:
            solver = Cadical195(bootstrap_with=clauses)
            solver.conf_budget(args.budget)
            t0 = time.time()
            res = solver.solve_limited(assumptions=[v(d, "B")])
            rec["seconds"] = round(time.time() - t0, 3)
            if res:
                chosen = decode(solver.get_model(), x)
                cs = frozenset(chosen)
                rec.update({"status": "SAT", "witness_size": len(chosen),
                            "safe_against_edges": not any(q <= cs for q in edge_sets),
                            "points": chosen})
            elif res is None:
                rec["status"] = "UNKNOWN"
            else:
                rec["status"] = "SOLVER_UNSAT"
            solver.delete()
        else:
            solver = Cadical195(bootstrap_with=clauses, with_proof=True)
            solver.conf_budget(args.budget)
            t0 = time.time()
            try:
                res = solver.solve_limited(assumptions=[v(d, "B")])
            except Exception as exc:  # solver blowup / memory
                rec.update({"status": "UNKNOWN", "error": f"{type(exc).__name__}: {exc}",
                            "seconds": round(time.time() - t0, 3)})
                solver.delete()
                aggregate["records"].append(rec)
                aggregate["records"].sort(key=lambda r: r["k"])
                save(AGG, aggregate)
                continue
            rec["seconds"] = round(time.time() - t0, 3)
            rec["conflicts"] = solver.accum_stats().get("conflicts")
            if res:
                chosen = decode(solver.get_model(), x)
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
                dd = FULL / f"d{d}"
                save_gz(dd / "proof.drat.gz", raw)
                save_gz(dd / "input.cnf.gz", cnf_bytes)
                rec["proof_lines"] = len(proof)
                rec["proof_bytes"] = len(raw)
                rec["proof_sha256"] = sha(raw)
                # verify CNF ∧ B_d, i.e. the CNF with the assumption as a unit
                cnfp = dd / "input.cnf"
                prfp = dd / "proof.drat"
                cnfp.write_bytes(cnf_plus_unit(cnf_bytes, v(d, "B")))
                prfp.write_bytes(raw)
                try:
                    verdict, tail, secs = run_drat_trim(cnfp, prfp, args.timeout)
                finally:
                    cnfp.unlink(missing_ok=True)
                    prfp.unlink(missing_ok=True)
                rec["check"] = {"checker": "drat-trim", "checker_sha256": DRAT_TRIM_SHA,
                                "assumption_unit": v(d, "B"),
                                "verdict": verdict, "check_seconds": round(secs, 3),
                                "tail": tail}
            solver.delete()
        save(FULL / f"d{d}" / "receipt.json", rec)
        aggregate["records"].append(rec)
        aggregate["records"].sort(key=lambda r: r["k"])
        save(AGG, aggregate)
        print(f"k={k} d={d} status={rec['status']} secs={rec['seconds']}"
              f" conflicts={rec.get('conflicts')} proof={rec.get('proof_bytes')}"
              + (f" check={rec['check']['verdict']}" if 'check' in rec else ""), flush=True)
        if rec["status"] == "SAT":
            print(f"!!! SAT k={k} d={d} safe={rec.get('safe_against_edges')}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
