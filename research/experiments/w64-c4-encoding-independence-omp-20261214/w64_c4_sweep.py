"""W64: C4 falsification test on p=2207, candidate-B analogue.

Builds the (x,c,e)=(1,1,3) shape-class CNF of size h-1 for p=2207 (the same
construction W7/W21b used for p=2647 at size 1322) and solves the tail
k = h-d in [7,44] with a 100,000-conflict budget per query.

Two protocols are recorded for every k:

* ``assump`` -- one CaDiCaL instance over the class CNF, sweeping d with
  ``solve_limited(assumptions=[B_d])`` (the W7/W21b protocol; learned clauses
  are shared across d).
* ``proof_run`` -- a fresh proof-logging CaDiCaL instance over the class CNF
  plus the unit clause ``B_d``.  An UNSAT answer yields a DRAT proof whose
  lines/bytes are recorded and which is checked by the independent
  incremental RUP/RAT checker from the p=2207 audits.

Output is written after every query so an interrupted run resumes.
"""
from __future__ import annotations

import gzip
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
PY2207 = HERE.parent / "parabola-p2207-no-equality-witness-20261107"
sys.path.insert(0, str(PY2207))
from search_shape_class import build  # noqa: E402

ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "research/experiments/parabola-equality-extension-2143-2500-20261107"))
from probe_driver import run_gen  # noqa: E402

from pysat.solvers import Cadical195  # noqa: E402

P = 2207
H = (P - 1) // 2
SIZE = H - 1          # 1102
CLASS = (1, 1, 3)     # x + 2c + (h-c-e) = 1 + 2 + 1099 = 1102
K_LO, K_HI = 7, 44
BUDGET = 100_000
CHECKER_SOURCE = PY2207 / "drat_check_incremental.cpp"
OUT = HERE / "output"


def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def save(path: Path, value) -> None:
    path.write_text(json.dumps(value, indent=1) + "\n", encoding="utf-8", newline="\n")


def save_gz(path: Path, raw: bytes) -> None:
    with path.open("wb") as stream, gzip.GzipFile(filename="", fileobj=stream, mode="wb", mtime=0) as zipped:
        zipped.write(raw)


def v(pair: int, kind: str) -> int:
    return 4 * pair - 4 + {"B": 1, "N": 2, "L": 3, "H": 4}[kind]


def decode(model):
    pos = {i for i in model if i > 0}
    chosen = {0} if CLASS[0] else set()
    for i in range(1, H + 1):
        if v(i, "B") in pos:
            chosen.update({i, P - i})
        elif v(i, "L") in pos:
            chosen.add(i)
        elif v(i, "H") in pos:
            chosen.add(P - i)
    return sorted(chosen)


def dimacs(clauses, nv) -> bytes:
    return (f"p cnf {nv} {len(clauses)}\n" + "".join(
        " ".join(map(str, c)) + " 0\n" for c in clauses)).encode("ascii")


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    out_path = OUT / f"w64-assump-{P}-{SIZE}-1_1_3-k{K_LO}-{K_HI}-100k.json"
    proof_dir = OUT / f"w64-drat-{P}-{SIZE}-1_1_3-k{K_LO}-{K_HI}"
    proof_dir.mkdir(parents=True, exist_ok=True)

    gen = str(Path(os.environ["TEMP"]) / "forbidden_edges.exe")
    t0 = time.monotonic()
    edges = run_gen(gen, P)
    edge_seconds = time.monotonic() - t0
    edge_sets = [frozenset(q) for q in edges]
    clauses, nv, kept = build(P, edges, *CLASS)
    raw_cnf = dimacs(clauses, nv)
    print(f"p={P} h={H} size={SIZE} class={CLASS} edges={len(edges)} "
          f"kept_edges={kept} vars={nv} clauses={len(clauses)} "
          f"edge_gen_seconds={edge_seconds:.1f}", flush=True)

    doc = {
        "p": P, "h": H, "target_size": SIZE, "class": list(CLASS),
        "budget": BUDGET, "k_range": [K_LO, K_HI],
        "generator": gen,
        "builder": "search_shape_class.build",
        "builder_source_sha256": sha((PY2207 / "search_shape_class.py").read_bytes()),
        "generator_source_sha256": sha(Path(__file__).read_bytes()),
        "edges": len(edges), "kept_edges": kept,
        "vars": nv, "clauses": len(clauses),
        "edge_gen_seconds": round(edge_seconds, 2),
        "edge_list_sha256": sha("\n".join(
            " ".join(map(str, q)) for q in edges).encode("ascii")),
        "cnf_sha256": sha(raw_cnf),
        "protocol": {
            "assump": "one Cadical195 over the class CNF; conf_budget(100000); "
                      "solve_limited(assumptions=[B_d]) per d, learned clauses shared",
            "proof_run": "fresh Cadical195 over class CNF + unit clause [B_d], "
                         "with_proof=True; conf_budget(100000); solve_limited(); "
                         "UNSAT proof kept and checked",
        },
        "records": [],
    }
    if out_path.exists():
        old = json.loads(out_path.read_text())
        doc["records"] = old.get("records", [])
    done = {(r["k"], r["d"]) for r in doc["records"]}

    def flush() -> None:
        save(out_path, doc)

    # ----- protocol 1: assumption sweep (W7/W21b) -----
    ks = list(range(K_LO, K_HI + 1))
    pending = [k for k in ks if (k, H - k) not in done]
    if pending:
        solver = Cadical195(bootstrap_with=clauses)
        prev_conf = 0
        try:
            for k in ks:
                d = H - k
                rec = next((r for r in doc["records"] if r["k"] == k), None)
                if rec is None:
                    rec = {"k": k, "d": d}
                    doc["records"].append(rec)
                if "assump" not in rec:
                    solver.conf_budget(BUDGET)
                    t1 = time.monotonic()
                    res = solver.solve_limited(assumptions=[v(d, "B")])
                    dt = time.monotonic() - t1
                    stats = solver.accum_stats()
                    conf = stats.get("conflicts", 0)
                    rec["assump"] = {
                        "status": "SAT" if res is True else
                                  "SOLVER_UNSAT" if res is False else "UNKNOWN",
                        "sat": res, "unknown": res is None,
                        "seconds": round(dt, 3),
                        "conflicts": conf - prev_conf,
                    }
                    prev_conf = conf
                    if res is True:
                        chosen = decode(solver.get_model())
                        cs = frozenset(chosen)
                        rec["assump"]["witness_size"] = len(chosen)
                        rec["assump"]["safe_against_edges"] = not any(q <= cs for q in edge_sets)
                        rec["assump"]["points"] = chosen
                    flush()
                    print(f"  assump k={k} d={d} {rec['assump']['status']} "
                          f"{dt:.2f}s conf={rec['assump']['conflicts']}", flush=True)
        finally:
            solver.delete()

    # ----- protocol 2: fresh proof-logging run per d -----
    checker = Path(tempfile.gettempdir()) / f"w64-check-{sha(CHECKER_SOURCE.read_bytes())[:16]}.exe"
    if not checker.exists():
        subprocess.run(["g++", "-O2", "-std=c++17", str(CHECKER_SOURCE), "-o", str(checker)],
                       check=True, timeout=180)
    checker_sha = sha(checker.read_bytes())
    for k in ks:
        d = H - k
        rec = next(r for r in doc["records"] if r["k"] == k)
        if "proof_run" in rec:
            continue
        t1 = time.monotonic()
        with Cadical195(bootstrap_with=clauses + [[v(d, "B")]], with_proof=True) as solver:
            solver.conf_budget(BUDGET)
            res = solver.solve_limited()
            proof = solver.get_proof() if res is False else None
            stats = solver.accum_stats()
        dt = time.monotonic() - t1
        item = {
            "status": "SAT" if res is True else "SOLVER_UNSAT" if res is False else "UNKNOWN",
            "sat": res, "unknown": res is None,
            "seconds": round(dt, 3), "conflicts": stats.get("conflicts", 0),
            "budget": BUDGET,
        }
        if res is True:
            with Cadical195(bootstrap_with=clauses + [[v(d, "B")]]) as check_solver:
                check_solver.solve()
                chosen = decode(check_solver.get_model())
            cs = frozenset(chosen)
            item.update(witness_size=len(chosen), points=chosen,
                        safe_against_edges=not any(q <= cs for q in edge_sets))
        if proof is not None:
            raw_proof = ("\n".join(proof) + "\n").encode("ascii")
            proof_path = proof_dir / f"d{d}.drat.gz"
            save_gz(proof_path, raw_proof)
            item.update(proof_lines=len(proof), proof_bytes=len(raw_proof),
                        proof_sha256=sha(raw_proof),
                        proof_gz_sha256=sha(proof_path.read_bytes()))
            cnf_path = proof_dir / f"d{d}.cnf"
            cnf_path.write_bytes(dimacs(clauses + [[v(d, "B")]], nv))
            run = subprocess.run([str(checker), str(cnf_path), str(proof_dir / "tmp.drat")],
                                 capture_output=True, text=True) if False else None
            # write the plain proof for the checker, then remove it
            plain = proof_dir / f"d{d}.drat"
            plain.write_bytes(raw_proof)
            run = subprocess.run([str(checker), str(cnf_path), str(plain)],
                                 capture_output=True, text=True, timeout=600)
            item["proof_check"] = {
                "verified": run.returncode == 0 and "VERIFIED" in run.stdout.splitlines(),
                "returncode": run.returncode,
                "stdout_tail": run.stdout.splitlines()[-3:],
                "checker_binary_sha256": checker_sha,
                "checker_source_sha256": sha(CHECKER_SOURCE.read_bytes()),
            }
            plain.unlink()
            cnf_path.unlink()
        rec["proof_run"] = item
        flush()
        print(f"  proof k={k} d={d} {item['status']} {dt:.2f}s "
              f"lines={item.get('proof_lines')} verified={item.get('proof_check', {}).get('verified')}",
              flush=True)

    doc["checker_binary_sha256"] = checker_sha
    doc["checker_source_sha256"] = sha(CHECKER_SOURCE.read_bytes())
    flush()
    print(f"wrote {out_path} ({len(doc['records'])} records)", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
