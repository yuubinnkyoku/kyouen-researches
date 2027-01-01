#!/usr/bin/env python3
"""Independent verification for compute.py and sum_dp.cpp.

These are independent implementations, not independent models of the game:
the terminal/mex and safe-move definitions are shared.  The paths are:
* single positions: recursive g/h from minimal_forbidden;
* all pairs: iterative DP with the opposite component-major index order
  (an index-order regression, not an independent algorithm);
* triples and higher orders: recursive product DP directly from the minimal
  forbidden edges, also checking that every safe product state was visited.
The C++ hash-recursive DP is the main algorithmically independent cross-check.

--slow additionally recomputes C6_x5 in Python (about two minutes on the
author's host).  Without it, that one case is checked only for C++ full-state
coverage and is explicitly listed as skipped here.
"""
from __future__ import annotations

import argparse
from functools import lru_cache
import json
import math
from pathlib import Path

EXP = Path(__file__).resolve().parents[1]
REPO = Path(__file__).resolve().parents[4]
SOURCE = REPO / "research/experiments/game-structure/output/game_structure_20261003_complexes.json"
OUT = EXP / "output"


def mex(seen: int) -> int:
    return (~seen & -~seen).bit_length() - 1


def dump(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def load_classes() -> list[dict]:
    data = json.loads(SOURCE.read_text(encoding="utf-8"))
    classes = data["censuses"][5]["exception_isomorphism_classes"]
    assert len(classes) == 169
    for c in classes:
        c["edges"] = [int(e) for e in c["minimal_forbidden"]]
        c["rebuilt_safe"] = sum(1 << s for s in range(64)
                                if all(s & e != e for e in c["edges"]))
        assert c["rebuilt_safe"] == int(c["safe_mask"])
        for state in range(64):
            if c["rebuilt_safe"] >> state & 1:
                for point in range(6):
                    if state >> point & 1:
                        assert c["rebuilt_safe"] >> (state ^ (1 << point)) & 1, "not downward closed"
    return classes


def prepare(c: dict) -> dict:
    safe = c["rebuilt_safe"]
    by = [[] for _ in range(7)]
    moves = [[] for _ in range(64)]
    for s in range(64):
        if safe >> s & 1:
            by[s.bit_count()].append(s)
            moves[s] = [s | (1 << p) for p in range(6)
                        if not (s >> p & 1) and (safe >> (s | (1 << p)) & 1)]
    return {"by": by, "moves": moves, "count": safe.bit_count()}


def single_recursive(c: dict) -> tuple[tuple[int, int], list[int], int]:
    p = prepare(c)

    @lru_cache(None)
    def solve(s: int) -> tuple[int, int]:
        options = [solve(t) for t in p["moves"][s]]
        if not options:
            return 0, 1
        answer = []
        for dimension in (0, 1):
            seen = {option[dimension] for option in options}
            value = 0
            while value in seen:
                value += 1
            answer.append(value)
        return tuple(answer)

    children = sorted(solve(1 << point)[0] for point in range(6))
    return solve(0), children, solve.cache_info().currsize


def pair_reverse(a: dict, b: dict) -> tuple[int, int]:
    """Pair DP with index y*64+x, opposite to compute.py's x*64+y."""
    tab = bytearray([255]) * (64 * 64)
    visited = 0
    for total in range(12, -1, -1):
        for kb in range(max(0, total - 6), min(6, total) + 1):
            ka = total - kb
            for y in b["by"][kb]:
                base = y * 64
                for x in a["by"][ka]:
                    seen = 0
                    for t in a["moves"][x]:
                        seen |= 1 << tab[base + t]
                    for t in b["moves"][y]:
                        seen |= 1 << tab[t * 64 + x]
                    tab[base + x] = 1 if seen == 0 else mex(seen)
                    visited += 1
    return tab[0], visited


def edge_sum(classes: list[dict], indices: list[int]) -> tuple[int, int]:
    # Precompute each component's moves directly from minimal_forbidden.
    # This avoids rescanning every edge at every product state while keeping
    # this path independent of compute.py's safe_mask transition tables.
    move_tables = []
    for i in indices:
        edges = classes[i]["edges"]
        moves = [[] for _ in range(64)]
        for state in range(64):
            if any(state & edge == edge for edge in edges):
                continue
            for point in range(6):
                if state >> point & 1:
                    continue
                child_state = state | (1 << point)
                if all(child_state & edge != edge for edge in edges):
                    moves[state].append(child_state)
        move_tables.append(moves)

    # Seven-bit lanes deliberately differ from compute.py's base-64 index
    # and sum_dp.cpp's six-bit key.  Integer keys avoid tuple allocation in
    # the recursive product DP without changing the game graph.
    lane_bits = 7

    @lru_cache(None)
    def h(key: int) -> int:
        seen = 0
        move = False
        for i in range(len(indices)):
            state = (key >> (lane_bits * i)) & 63
            for child_state in move_tables[i][state]:
                move = True
                child_key = key | ((child_state ^ state) << (lane_bits * i))
                seen |= 1 << h(child_key)
        if not move:
            return 1
        value = 0
        while seen >> value & 1:
            value += 1
        return value

    value = h(0)
    return value, h.cache_info().currsize


def read_cpp() -> dict[str, tuple[int, int, int]]:
    answer = {}
    for line in (OUT / "cpp_results.txt").read_text(encoding="utf-8").splitlines():
        name, h, used, expected = line.split()
        answer[name] = (int(h), int(used), int(expected))
    return answer


def read_cpp_inputs() -> dict[str, tuple[int, list[int]]]:
    lines = (OUT / "cpp_cases.txt").read_text(encoding="utf-8").splitlines()
    count = int(lines[0])
    assert len(lines) == count + 1
    answer = {}
    for line in lines[1:]:
        fields = line.split()
        name, k = fields[0], int(fields[1])
        masks = [int(value) for value in fields[2:]]
        assert len(masks) == k and name not in answer
        answer[name] = (k, masks)
    return answer


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--slow", action="store_true", help="also recompute C6_x5 in Python")
    args = parser.parse_args()

    classes = load_classes()
    prepped = [prepare(c) for c in classes]
    results = json.loads((OUT / "results.json").read_text(encoding="utf-8"))
    metadata_doc = json.loads((OUT / "case_metadata.json").read_text(encoding="utf-8"))
    metadata = metadata_doc["cases"]
    cpp = read_cpp()
    cpp_inputs = read_cpp_inputs()
    independent_results: dict[str, dict] = {}
    mismatches: list[dict] = []
    checks = 0
    skipped: list[str] = []

    def check(name: str, actual: object, expected: object) -> None:
        nonlocal checks
        checks += 1
        if actual != expected:
            mismatches.append({"check": name, "actual": actual, "expected": expected})

    for i, c in enumerate(classes):
        root, children, used = single_recursive(c)
        check(f"single/{i}/root", root, (0, 0))
        check(f"single/{i}/children", children, c["child_normal_values"])
        check(f"single/{i}/states", used, prepped[i]["count"])
    print(f"verified singles: {len(classes)}", flush=True)

    pair_index = 0
    pair_states = 0
    for i in range(len(classes)):
        for j in range(i, len(classes)):
            actual, used = pair_reverse(prepped[i], prepped[j])
            expected_states = prepped[i]["count"] * prepped[j]["count"]
            check(f"pair/{i}/{j}/h", actual, results["pairs"]["values"][pair_index])
            check(f"pair/{i}/{j}/states", used, expected_states)
            pair_states += used
            pair_index += 1
    check("pairs/count", pair_index, results["pairs"]["count"])
    check("pairs/state_visits", pair_states, results["pairs"]["state_visits"])
    print(f"verified pairs: {pair_index}", flush=True)

    for i in range(len(classes)):
        actual, used = edge_sum(classes, [i, i, i])
        check(f"same_triple/{i}/h", actual, results["same_type_triples"]["values"][i])
        check(f"same_triple/{i}/states", used, prepped[i]["count"] ** 3)
    check("same_triple/state_visits",
          sum(prepped[i]["count"] ** 3 for i in range(len(classes))),
          results["same_type_triples"]["state_visits"])
    print(f"verified same-type triples: {len(classes)}", flush=True)

    for number, case in enumerate(results["random_triples"]["cases"]):
        ids = case["indices"]
        actual, used = edge_sum(classes, ids)
        check(f"random_triple/{number}/h", actual, case["h"])
        check(f"random_triple/{number}/states", used, case["states"])
    print(f"verified random triples: {len(results['random_triples']['cases'])}", flush=True)

    check("metadata/seed", metadata_doc["seed"], results["seed"])
    check("metadata/quad_seed", metadata_doc["quad_seed"], results["quad_seed"])
    check("metadata/source_sha256", metadata_doc["source_sha256"], results["source_sha256"])
    cpp_names = set(cpp)
    check("cpp/case_set", cpp_names, {case["id"] for case in metadata})
    check("cpp/input_case_set", set(cpp_inputs), {case["id"] for case in metadata})
    independent_cpp = 0
    for case in metadata:
        name = case["id"]
        print(f"checking cpp case: {name}", flush=True)
        ids = case["indices"]
        expected_states = case["expected_states"]
        expected_masks = [int(classes[i]["safe_mask"]) for i in ids]
        check(f"cpp/{name}/census_masks", case["masks"], expected_masks)
        check(f"cpp/{name}/input_k", cpp_inputs[name][0], len(ids))
        check(f"cpp/{name}/input_masks", cpp_inputs[name][1], expected_masks)
        check(f"cpp/{name}/expected_product", expected_states,
              math.prod(prepped[i]["count"] for i in ids))
        check(f"cpp/{name}/metadata_states", cpp[name][2], expected_states)
        check(f"cpp/{name}/full_states", cpp[name][1], expected_states)
        k = len(ids)
        if k <= 4 or (name == "C6_x5" and args.slow):
            actual, used = edge_sum(classes, ids)
            independent_results[name] = {"h": actual, "states": used}
            check(f"cpp/{name}/independent_h", actual, cpp[name][0])
            check(f"cpp/{name}/independent_states", used, expected_states)
            independent_cpp += 1
            if name.startswith("C6_x") and k <= 4:
                check(f"cpp/{name}/python_ladder_h", actual,
                      results["c6_copies_python"][k - 1]["h"])
        else:
            skipped.append(name)

    report = {
        "all_pass": not mismatches,
        "checks": checks,
        "mismatches": mismatches,
        "independent_single_classes": len(classes),
        "pair_reverse_regression_cases": pair_index,
        "independent_same_type_triples": len(classes),
        "independent_random_triples": len(results["random_triples"]["cases"]),
        "python_recomputed_cpp_cases": independent_cpp,
        "python_recomputed_cpp_distinct_cases": len({
            tuple(case["indices"]) for case in metadata if case["id"] in independent_results
        }),
        "python_recomputed_case_results": independent_results,
        "pair_state_count_basis": "measured visits per pair, each checked against the safe-count product",
        "cpp_full_state_cases": len(metadata),
        "cpp_input_mask_cases": len(cpp_inputs),
        "downward_closed_classes": len(classes),
        "implementation_independence": "implementations differ; terminal/mex and safe-move modeling are shared",
        "pair_reverse_role": "index-order regression, not an independent algorithm",
        "slow_c6_x5": args.slow,
        "skipped_independent_recomputation": skipped,
    }
    dump(OUT / "verification.json", report)
    print(json.dumps(report, ensure_ascii=False, sort_keys=True))
    if mismatches:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
