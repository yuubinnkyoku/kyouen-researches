#!/usr/bin/env python3
"""Independent SAT verification of the uniform-2 safe-set question at n=10.

Run with the system Python that provides python-sat (PySAT), not the repo uv env.
Each column has exactly one pair selector. Selector implications and point-cover
clauses force exactly its two points. Every forbidden quadruple is one clause.
"""
from __future__ import annotations

import argparse
from hashlib import sha256
import importlib.metadata
import importlib.util
from itertools import combinations
import json
from pathlib import Path
import random

from pysat.solvers import Solver

EXP = Path(__file__).resolve().parents[1]
REPO = Path(__file__).resolve().parents[4]
OUT = EXP / "output"
DET4_PATH = REPO / "research/experiments/original-claims/scripts/round25_forced_verify.py"
spec = importlib.util.spec_from_file_location("round25_forced_verify", DET4_PATH)
round25 = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(round25)
det4 = round25.det4
BACKENDS = ("cadical195", "glucose42")


def pairs(n: int) -> list[tuple[int, int]]:
    return [(f, g) for f in range(n) for g in range(f + 1, n)]


def encode(n: int) -> tuple[list[list[int]], int, dict]:
    pair_list = pairs(n)
    pcount = len(pair_list)
    point_count = n * n

    def point(x: int, y: int) -> int:
        return 1 + x + n * y

    def selector(x: int, p: int) -> int:
        return point_count + 1 + x * pcount + p

    clauses = []
    for x in range(n):
        selectors = [selector(x, p) for p in range(pcount)]
        clauses.append(selectors)
        for a, b in combinations(selectors, 2):
            clauses.append([-a, -b])
        for p, (f, g) in enumerate(pair_list):
            s = selector(x, p)
            clauses.append([-s, point(x, f)])
            clauses.append([-s, point(x, g)])
        for y in range(n):
            containing = [selector(x, p) for p, pair in enumerate(pair_list) if y in pair]
            clauses.append([-point(x, y)] + containing)
    forbidden = 0
    for cells in combinations(range(point_count), 4):
        points = [(cell % n, cell // n) for cell in cells]
        if det4(points) == 0:
            clauses.append([-(1 + cell) for cell in cells])
            forbidden += 1
    metadata = {
        "point_variables": point_count,
        "selector_variables": n * pcount,
        "variables": point_count + n * pcount,
        "clauses": len(clauses),
        "forbidden_quadruples": forbidden,
        "pair_count_per_column": pcount,
    }
    return clauses, point_count + n * pcount, metadata


def dimacs(clauses: list[list[int]], variables: int) -> bytes:
    lines = [f"p cnf {variables} {len(clauses)}"]
    lines.extend(" ".join(map(str, clause)) + " 0" for clause in clauses)
    return ("\n".join(lines) + "\n").encode()


def calibrate(backend: str) -> dict:
    with Solver(name=backend) as solver:
        solver.add_clause([1])
        sat = solver.solve()
    with Solver(name=backend) as solver:
        solver.add_clause([1])
        solver.add_clause([-1])
        unsat = not solver.solve()
    rng = random.Random(20270104)
    random_pass = 0
    for _ in range(100):
        clauses = [[rng.choice((-1, 1)) * rng.randrange(1, 6) for _ in range(3)]
                   for _ in range(20)]
        expected = any(
            all(any((lit > 0) == bool((mask >> (abs(lit) - 1)) & 1) for lit in clause)
                for clause in clauses)
            for mask in range(32)
        )
        with Solver(name=backend, bootstrap_with=clauses) as solver:
            actual = solver.solve()
        random_pass += actual == expected
    return {"sat_calibration": sat, "unsat_calibration": unsat,
            "random_brute_force_pass": random_pass, "random_cases": 100,
            "all_pass": sat and unsat and random_pass == 100}


def decode_model(model: list[int], n: int) -> list[tuple[int, int]]:
    positive = {lit for lit in model if lit > 0}
    pair_list = pairs(n)
    pcount = len(pair_list)
    point_count = n * n
    assignment = []
    for x in range(n):
        chosen = [p for p in range(pcount)
                  if point_count + 1 + x * pcount + p in positive]
        if len(chosen) != 1:
            raise ValueError(f"column {x} has {len(chosen)} selectors")
        assignment.append(pair_list[chosen[0]])
    points = [(x, y) for x, pair in enumerate(assignment) for y in pair]
    if len(points) != 2 * n or len(set(points)) != 2 * n:
        raise ValueError("decoded points are not uniform-2")
    for quad in combinations(points, 4):
        if det4(list(quad)) == 0:
            raise ValueError(f"decoded witness is unsafe: {quad}")
    return assignment


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, action="append", help="run only this n (repeatable)")
    parser.add_argument("--backend", choices=BACKENDS, action="append")
    parser.add_argument("--append", action="store_true", help="merge with other backend results already in sat_results.json")
    args = parser.parse_args()
    ns = args.n or [10]
    backends = args.backend or list(BACKENDS)
    try:
        pysat_version = importlib.metadata.version("python-sat")
    except importlib.metadata.PackageNotFoundError:
        pysat_version = "unknown"
    report = {
        "all_pass": False,
        "complete": False,
        "pysat_version": pysat_version,
        "det4_sha256": sha256(DET4_PATH.read_bytes()).hexdigest(),
        "encoding": "exactly one pair selector per column; selector=>two points; point=>a containing selector; one clause per forbidden quadruple",
        "calibration": {},
        "cases": [],
        "scope": "UNSAT is independent evidence for no uniform-2 safe set at that finite n. SAT requires decoded witness verification. Native solver crashes/timeouts are not negative evidence.",
        "valid_cases": False,
    }
    result_path = OUT / "sat_results.json"
    if args.append and result_path.exists():
        previous = json.loads(result_path.read_text(encoding="utf-8"))
        report["calibration"] = previous.get("calibration", {})
        report["cases"] = [case for case in previous.get("cases", [])
                           if not (case["n"] in ns and case["backend"] in backends)]
    for backend in backends:
        calibration = calibrate(backend)
        report["calibration"][backend] = calibration
        print(json.dumps({"calibration": backend, **calibration}), flush=True)
        if not calibration["all_pass"]:
            raise SystemExit(1)
    for n in ns:
        dfs = json.loads((OUT / f"dfs_n{n}.json").read_text(encoding="utf-8"))
        dfs_conclusive = dfs["conclusive_negative"] or dfs["conclusive_positive"]
        expected_negative = dfs["conclusive_negative"] if dfs_conclusive else None
        clauses, variables, metadata = encode(n)
        raw = dimacs(clauses, variables)
        cnf_path = OUT / f"sat_n{n}.cnf"
        cnf_path.write_bytes(raw)
        for backend in backends:
            with Solver(name=backend, bootstrap_with=clauses) as solver:
                satisfiable = solver.solve()
                model = solver.get_model() if satisfiable else []
            expectation = "inconclusive" if expected_negative is None else ("negative" if expected_negative else "positive")
            case = {"n": n, "backend": backend, "status": "SAT" if satisfiable else "UNSAT",
                    **metadata, "cnf": cnf_path.name, "cnf_sha256": sha256(raw).hexdigest(),
                    "dfs_expectation": expectation}
            if satisfiable:
                assignment = decode_model(model, n)
                case["witness"] = ";".join(f"{x}:{f}-{g}" for x, (f, g) in enumerate(assignment))
                case["witness_verified"] = True
            if expected_negative is None:
                case["matches_dfs"] = None
                case["dfs_compatible"] = True
            else:
                case["matches_dfs"] = ((not satisfiable) if expected_negative
                                       else satisfiable and case.get("witness_verified") is True)
                case["dfs_compatible"] = case["matches_dfs"]
            report["cases"].append(case)
            report["all_pass"] = False
            report["valid_cases"] = all(
                item["dfs_compatible"] and (item["status"] == "UNSAT" or item.get("witness_verified") is True)
                for item in report["cases"]
            )
            result_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
            print(json.dumps(case), flush=True)
    expected_cases = {(n, backend) for n in ns for backend in BACKENDS}
    actual_cases = {(case["n"], case["backend"]) for case in report["cases"]}
    report["complete"] = actual_cases == expected_cases
    report["valid_cases"] = all(
        item["dfs_compatible"] and (item["status"] == "UNSAT" or item.get("witness_verified") is True)
        for item in report["cases"]
    )
    report["all_pass"] = report["complete"] and report["valid_cases"]
    result_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"all_pass": report["all_pass"], "complete": report["complete"],
                      "valid_cases": report["valid_cases"], "cases": len(report["cases"])}), flush=True)
    if not report["valid_cases"]:
        raise SystemExit(1)
    if not report["complete"]:
        raise SystemExit(2)
    if not report["all_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
