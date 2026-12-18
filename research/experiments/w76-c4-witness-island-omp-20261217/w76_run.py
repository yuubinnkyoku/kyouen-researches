"""W76: one candidate-B (x,c,e)=(1,1,3), size h-1 run for p in {2531,2647,3251}.
Uses the W64/W21b class encoder (search_shape_class.build) and the unit-clause
protocol (CNF + unit clause B_d, fresh solver), like W74/W65.
Usage:
  python w76_run.py --p 2647 --edges PATH --k 13 --budget 100000 --outdir DIR
"""
from __future__ import annotations

import argparse
import array
import hashlib
import os
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SHAPE_DIR = ROOT / "research/experiments/parabola-p2207-no-equality-witness-20261107"
sys.path.insert(0, str(SHAPE_DIR))
from search_shape_class import build  # noqa: E402
from pysat.solvers import Cadical195, Kissat404  # noqa: E402

SOLVERS = {"Cadical195": Cadical195, "Kissat404": Kissat404}


def load_edges(path: Path):
    arr = array.array("H")
    with open(path, "rb") as f:
        data = f.read()
    # parse whitespace-separated integers in bulk
    for tok in data.split():
        arr.append(int(tok))
    if len(arr) % 4:
        raise ValueError("edge file not a multiple of 4 ints")
    return arr


def edge_iter(arr):
    for i in range(0, len(arr), 4):
        yield (arr[i], arr[i + 1], arr[i + 2], arr[i + 3])


def var(pair: int, kind: str) -> int:
    base = 4 * pair - 4
    return base + {"B": 1, "N": 2, "L": 3, "H": 4}[kind]


def sha_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--p", type=int, required=True)
    ap.add_argument("--edges", type=Path, required=True)
    ap.add_argument("--k", type=int, required=True)
    ap.add_argument("--budget", type=int, required=True)
    ap.add_argument("--outdir", type=Path, required=True)
    ap.add_argument("--solver", default="Cadical195")
    args = ap.parse_args()

    p = args.p
    h = (p - 1) // 2
    k = args.k
    d = h - k
    x, c, e = 1, 1, 3
    size = x + c + h - e  # h - 1
    assert size == h - 1
    out = args.outdir / f"p{p}-k{k}-d{d}-b{args.budget}"
    if args.solver != "Cadical195":
        out = args.outdir / f"p{p}-k{k}-d{d}-b{args.budget}-{args.solver}"
    out.mkdir(parents=True, exist_ok=True)

    t0 = time.monotonic()
    arr = load_edges(args.edges)
    edges_sha = sha_file(args.edges)
    edges_count = len(arr) // 4
    clauses, nv, kept = build(p, edge_iter(arr), x, c, e)
    build_sec = round(time.monotonic() - t0, 3)

    # canonical clause hash (stable text)
    hs = hashlib.sha256()
    for cl in clauses:
        hs.update((" ".join(map(str, cl)) + "\n").encode())
    assert d >= 1
    clauses_unit = clauses + [[var(d, "B")]]
    solver = SOLVERS[args.solver](bootstrap_with=clauses_unit)
    solver.conf_budget(args.budget)
    t1 = time.monotonic()
    res = solver.solve_limited()
    solve_sec = round(time.monotonic() - t1, 3)
    try:
        stats = solver.accum_stats()
    except NotImplementedError:
        stats = {}
    status = "SAT" if res is True else "SOLVER_UNSAT" if res is False else "UNKNOWN"
    receipt = {
        "p": p,
        "h": h,
        "k": k,
        "d": d,
        "class": [x, c, e],
        "size": size,
        "solver": args.solver,
        "protocol": "class CNF + unit clause B_d (fresh solver, conf_budget)",
        "budget": args.budget,
        "status": status,
        "conflicts": stats.get("conflicts", 0),
        "build_seconds": build_sec,
        "solve_seconds": solve_sec,
        "variables": nv,
        "clauses": len(clauses),
        "kept_edge_clauses": kept,
        "edges_path": str(args.edges),
        "edges_sha256": edges_sha,
        "edges_count": edges_count,
        "cnf_sha256": hs.hexdigest(),
    }
    if res is True:
        model = set(l for l in solver.get_model() if l > 0)
        points = [0]
        kinds = []
        for i in range(1, h + 1):
            if var(i, "B") in model:
                points.extend([i, p - i])
                kinds.append("B")
            elif var(i, "N") in model:
                kinds.append("N")
            elif var(i, "L") in model:
                points.append(i)
                kinds.append("L")
            elif var(i, "H") in model:
                points.append(p - i)
                kinds.append("H")
            else:
                raise RuntimeError(f"no pair kind for {i}")
        points.sort()
        pointset = set(points)
        # check witness against classes and edges directly
        complete = [i for i, kd in enumerate(kinds, 1) if kd == "B"]
        empty = [i for i, kd in enumerate(kinds, 1) if kd == "N"]
        forbidden = 0
        for i in range(0, len(arr), 4):
            if arr[i] in pointset and arr[i + 1] in pointset and arr[i + 2] in pointset and arr[i + 3] in pointset:
                forbidden += 1
                if forbidden <= 5:
                    print("FORBIDDEN", arr[i], arr[i + 1], arr[i + 2], arr[i + 3], flush=True)
        unsat_clauses = sum(1 for cl in clauses_unit if not any(lit in model for lit in cl))
        receipt.update({
            "witness_size": len(points),
            "complete_pairs": complete,
            "empty_pairs": empty,
            "forbidden_quadruples_in_edges": forbidden,
            "clauses_unsatisfied": unsat_clauses,
            "contains_0": 0 in pointset,
            "witness_sha256": hashlib.sha256(("\n".join(map(str, points)) + "\n").encode()).hexdigest(),
        })
        (out / "witness_points.txt").write_text("\n".join(map(str, points)) + "\n", encoding="utf-8")
        (out / "kinds.txt").write_text("".join(kinds) + "\n", encoding="utf-8")
    text = json.dumps(receipt, indent=2) + "\n"
    tmp = out / "receipt.json.tmp"
    try:
        tmp.write_text(text, encoding="utf-8")
        os.replace(tmp, out / "receipt.json")
    except OSError:
        # Some shared filesystems reject tmp+rename transiently; write in place.
        try:
            tmp.unlink(missing_ok=True)
        except OSError:
            pass
        (out / "receipt.json").write_text(text, encoding="utf-8")
    print(json.dumps({"p": p, "k": k, "d": d, "status": status,
                      "conflicts": receipt["conflicts"],
                      "solve_seconds": solve_sec,
                      "build_seconds": build_sec,
                      "witness_size": receipt.get("witness_size"),
                      "forbidden": receipt.get("forbidden_quadruples_in_edges")}, ensure_ascii=False), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
