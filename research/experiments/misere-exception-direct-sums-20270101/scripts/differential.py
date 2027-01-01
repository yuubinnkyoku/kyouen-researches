#!/usr/bin/env python3
"""Deterministic non-zero differential controls for the direct-sum DPs.

Verify removes the previous report, compiles and executes the current C++
engines, then requires the saved outputs to equal the fresh results.
"""
from __future__ import annotations

import argparse
from functools import lru_cache
import json
import os
from pathlib import Path
import random
import runpy
import subprocess
import tempfile

EXP = Path(__file__).resolve().parents[1]
OUT = EXP / "output"
SEED = 20270104
CASE_COUNT = 80


def dump(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def random_mask(rng: random.Random) -> int:
    while True:
        edges = set()
        for _ in range(rng.randint(1, 6)):
            size = rng.choice((1, 2, 2, 3, 3, 4))
            edge = sum(1 << point for point in rng.sample(range(6), size))
            edges.add(edge)
        safe = sum(1 << state for state in range(64)
                   if all(state & edge != edge for edge in edges))
        if 4 <= safe.bit_count() < 64:
            return safe


def brute(masks: tuple[int, ...]) -> tuple[int, int]:
    @lru_cache(None)
    def h(states: tuple[int, ...]) -> int:
        seen = 0
        move = False
        for component, state in enumerate(states):
            for point in range(6):
                if state >> point & 1:
                    continue
                child_state = state | (1 << point)
                if masks[component] >> child_state & 1:
                    move = True
                    child = list(states)
                    child[component] = child_state
                    seen |= 1 << h(tuple(child))
        if not move:
            return 1
        value = 0
        while seen >> value & 1:
            value += 1
        return value

    value = h(tuple(0 for _ in masks))
    return value, h.cache_info().currsize


def production():
    return runpy.run_path(str(EXP / "scripts" / "compute.py"))


def parse_cpp_results(text: str) -> dict[str, tuple[int, int, int]]:
    results = {}
    for line in text.splitlines():
        name, h, used, expected = line.split()
        assert name not in results
        results[name] = (int(h), int(used), int(expected))
    return results


def read_cpp_results(path: Path) -> dict[str, tuple[int, int, int]]:
    return parse_cpp_results(path.read_text(encoding="utf-8"))


def run_cpp_engines() -> tuple[
    dict[str, tuple[int, int, int]],
    dict[str, tuple[int, int, int]],
    dict[str, tuple[int, int, int]],
]:
    with tempfile.TemporaryDirectory(prefix="direct-sum-differential-") as temporary:
        root = Path(temporary)
        suffix = ".exe" if os.name == "nt" else ""
        sum_dp = root / f"sum_dp{suffix}"
        mixed = root / f"mixed{suffix}"
        for source, binary in (("sum_dp.cpp", sum_dp), ("mixed_triples.cpp", mixed)):
            completed = subprocess.run([
                "g++", "-O3", "-std=c++17", "-Wall", "-Wextra", "-Werror",
                str(EXP / "scripts" / source), "-o", str(binary),
            ], check=False, capture_output=True, text=True, timeout=120)
            if completed.returncode:
                raise RuntimeError(f"{source} compilation failed:\n{completed.stderr}")

        def run(binary: Path, input_name: str) -> dict[str, tuple[int, int, int]]:
            completed = subprocess.run([
                str(binary),
            ], input=(OUT / input_name).read_text(encoding="utf-8"),
                check=False, capture_output=True, text=True, timeout=120)
            if completed.returncode:
                raise RuntimeError(f"{input_name} engine failed:\n{completed.stderr}")
            return parse_cpp_results(completed.stdout)

        return (run(sum_dp, "differential_cases.txt"),
                run(mixed, "mixed_differential_cases.txt"),
                run(sum_dp, "cpp_cases.txt"))


def mixed_input_lines(records: list[dict]) -> list[str]:
    lines = [str(2 * len(records))]
    for record in records:
        lines.extend(str(mask) for mask in record["masks"])
    lines.append(str(len(records)))
    for record in records:
        triple = record["triple"]
        indices = triple["mixed_indices"]
        lines.append(f"{triple['mixed_id']} {indices[0]} {indices[1]} {indices[2]}")
    return lines


def generate() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    rng = random.Random(SEED)
    compute = production()
    records = []
    cpp_lines = []
    production_mismatches = []
    for number in range(CASE_COUNT):
        a, b = random_mask(rng), random_mask(rng)
        pa = compute["prepare"]({"safe_mask": a})
        pb = compute["prepare"]({"safe_mask": b})
        pair_h, pair_states = brute((a, b))
        triple_h, triple_states = brute((a, b, a))
        produced_pair, produced_pair_states = compute["pair"](pa, pb)
        produced_triple = compute["triple"](pa, pb, pa)
        produced_sum = compute["sum_dp"]([0, 1, 0], [pa, pb])
        if (produced_pair, produced_pair_states) != (pair_h, pair_states):
            production_mismatches.append({
                "case": number, "path": "pair",
                "actual": [produced_pair, produced_pair_states],
                "expected": [pair_h, pair_states],
            })
        if produced_triple != triple_h:
            production_mismatches.append({"case": number, "path": "triple", "actual": produced_triple, "expected": triple_h})
        if produced_sum != triple_h:
            production_mismatches.append({"case": number, "path": "sum_dp", "actual": produced_sum, "expected": triple_h})
        pair_id = f"diff_pair_{number:03d}"
        triple_id = f"diff_triple_{number:03d}"
        mixed_id = f"diff_mixed_{number:03d}"
        mixed_indices = [2 * number, 2 * number + 1, 2 * number]
        cpp_lines.append(f"{pair_id} 2 {a} {b}")
        cpp_lines.append(f"{triple_id} 3 {a} {b} {a}")
        records.append({
            "case": number,
            "masks": [a, b],
            "pair": {"id": pair_id, "h": pair_h, "states": pair_states,
                     "production_h": produced_pair, "production_states": produced_pair_states},
            "triple": {"id": triple_id, "mixed_id": mixed_id, "mixed_indices": mixed_indices,
                       "h": triple_h, "states": triple_states,
                       "production_h": produced_triple, "production_sum_h": produced_sum},
        })
    (OUT / "differential_cases.txt").write_text(
        str(len(cpp_lines)) + "\n" + "\n".join(cpp_lines) + "\n", encoding="utf-8")
    (OUT / "mixed_differential_cases.txt").write_text(
        "\n".join(mixed_input_lines(records)) + "\n", encoding="utf-8")
    dump(OUT / "differential_expected.json", {
        "seed": SEED,
        "case_count": CASE_COUNT,
        "mixed_case_count": len(records),
        "production_mismatches": production_mismatches,
        "records": records,
    })
    print(json.dumps({
        "games": CASE_COUNT,
        "cpp_cases": len(cpp_lines),
        "mixed_cpp_cases": len(records),
        "production_mismatches": len(production_mismatches),
        "nonzero_pairs": sum(record["pair"]["h"] != 0 for record in records),
        "nonzero_triples": sum(record["triple"]["h"] != 0 for record in records),
    }, sort_keys=True))


def verify() -> None:
    report_path = OUT / "differential.json"
    report_path.unlink(missing_ok=True)
    expected_doc = json.loads((OUT / "differential_expected.json").read_text(encoding="utf-8"))
    records = expected_doc["records"]
    saved_cpp = read_cpp_results(OUT / "differential_cpp_results.txt")
    saved_mixed_cpp = read_cpp_results(OUT / "mixed_differential_results.txt")
    saved_battery_cpp = read_cpp_results(OUT / "cpp_results.txt")
    cpp, mixed_cpp, battery_cpp = run_cpp_engines()
    mismatches: list[dict] = []
    checks = 0

    def check(name: str, actual: object, expected: object) -> None:
        nonlocal checks
        checks += 1
        if actual != expected:
            mismatches.append({"check": name, "actual": actual, "expected": expected})

    check("metadata/seed", expected_doc["seed"], SEED)
    check("metadata/case_count", expected_doc["case_count"], CASE_COUNT)
    check("metadata/record_count", len(records), CASE_COUNT)
    check("metadata/mixed_case_count", expected_doc["mixed_case_count"], len(records))
    check("metadata/generation_production_mismatches", len(expected_doc["production_mismatches"]), 0)
    check("cpp/saved_results_match_fresh", saved_cpp == cpp, True)
    check("mixed_cpp/saved_results_match_fresh", saved_mixed_cpp == mixed_cpp, True)
    check("battery_cpp/saved_results_match_fresh", saved_battery_cpp == battery_cpp, True)
    check("cpp/case_set", set(cpp), {
        record[kind]["id"] for record in records for kind in ("pair", "triple")
    })
    check("mixed_cpp/case_set", set(mixed_cpp), {record["triple"]["mixed_id"] for record in records})
    differential_lines = (OUT / "differential_cases.txt").read_text(encoding="utf-8").splitlines()
    expected_differential_lines = [str(2 * len(records))]
    for record in records:
        a, b = record["masks"]
        expected_differential_lines.append(f"{record['pair']['id']} 2 {a} {b}")
        expected_differential_lines.append(f"{record['triple']['id']} 3 {a} {b} {a}")
    check("differential_input/full_lines", differential_lines, expected_differential_lines)
    input_lines = (OUT / "mixed_differential_cases.txt").read_text(encoding="utf-8").splitlines()
    expected_input = mixed_input_lines(records)
    check("mixed_input/full_lines", input_lines, expected_input)

    compute = production()
    nonzero_pairs = 0
    nonzero_triples = 0
    nonzero_mixed_cpp = 0
    for record in records:
        masks = tuple(record["masks"])
        pa = compute["prepare"]({"safe_mask": masks[0]})
        pb = compute["prepare"]({"safe_mask": masks[1]})
        produced_pair, produced_pair_states = compute["pair"](pa, pb)
        produced_triple = compute["triple"](pa, pb, pa)
        produced_sum = compute["sum_dp"]([0, 1, 0], [pa, pb])
        actual = {
            "pair": brute((masks[0], masks[1])),
            "triple": brute((masks[0], masks[1], masks[0])),
        }
        nonzero_pairs += actual["pair"][0] != 0
        nonzero_triples += actual["triple"][0] != 0

        check(f"production/{record['case']}/pair_h", produced_pair, actual["pair"][0])
        check(f"production/{record['case']}/pair_states", produced_pair_states, actual["pair"][1])
        check(f"production/{record['case']}/triple_h", produced_triple, actual["triple"][0])
        check(f"production/{record['case']}/sum_h", produced_sum, actual["triple"][0])

        for kind in ("pair", "triple"):
            expected = record[kind]
            actual_h, actual_states = actual[kind]
            check(f"brute-{kind}/{record['case']}/h", actual_h, expected["h"])
            check(f"brute-{kind}/{record['case']}/states", actual_states, expected["states"])
            name = expected["id"]
            check(f"cpp-{kind}/{record['case']}/present", name in cpp, True)
            if name in cpp:
                h, used, reported_expected = cpp[name]
                check(f"cpp-{kind}/{record['case']}/h", h, actual_h)
                check(f"cpp-{kind}/{record['case']}/states", used, actual_states)
                check(f"cpp-{kind}/{record['case']}/expected", reported_expected, actual_states)

        expected = record["triple"]
        name = expected["mixed_id"]
        check(f"mixed-cpp/{record['case']}/present", name in mixed_cpp, True)
        if name in mixed_cpp:
            h, used, reported_expected = mixed_cpp[name]
            nonzero_mixed_cpp += h != 0
            check(f"mixed-cpp/{record['case']}/h", h, actual["triple"][0])
            check(f"mixed-cpp/{record['case']}/states", used, actual["triple"][1])
            check(f"mixed-cpp/{record['case']}/expected", reported_expected, actual["triple"][1])

    check("discriminating-control/nonzero_pairs", nonzero_pairs > 0, True)
    check("discriminating-control/nonzero_triples", nonzero_triples > 0, True)
    check("discriminating-control/nonzero_mixed_cpp", nonzero_mixed_cpp > 0, True)
    check("discriminating-control/mixed_nonzero_match", nonzero_mixed_cpp, nonzero_triples)
    report = {
        "all_pass": not mismatches,
        "checks": checks,
        "mismatches": mismatches,
        "seed": SEED,
        "game_pairs": len(records),
        "cpp_cases": len(cpp),
        "mixed_cpp_cases": len(mixed_cpp),
        "battery_cpp_cases": len(battery_cpp),
        "nonzero_pair_cases": nonzero_pairs,
        "nonzero_triple_cases": nonzero_triples,
        "nonzero_mixed_cpp_cases": nonzero_mixed_cpp,
        "production_recheck": "compute.py pair/triple/sum_dp are rerun during verify against fresh brute force",
        "cpp_execution": "verify compiles and runs current sum_dp.cpp and mixed_triples.cpp; saved outputs must equal fresh results",
        "battery_engine_control": "sum_dp.cpp is re-executed on all 33 cpp_cases.txt cases including K=4/5; saved outputs must equal fresh results",
        "report_invalidation": "existing differential.json is removed at verify start; exceptions leave no stale passing report",
        "brute_stored_replay_role": "stale-artifact regression only, not independent model validation",
        "mixed_engine_control": "mixed_triples.cpp executes every synthetic (a,b,a) triple",
        "note": "Synthetic masks make the all-zero exception census discriminating; these are not exception classes.",
    }
    dump(report_path, report)
    print(json.dumps(report, ensure_ascii=False, sort_keys=True))
    if mismatches:
        raise SystemExit(1)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("generate", "verify"))
    args = parser.parse_args()
    if args.action == "generate":
        generate()
    else:
        verify()


if __name__ == "__main__":
    main()
