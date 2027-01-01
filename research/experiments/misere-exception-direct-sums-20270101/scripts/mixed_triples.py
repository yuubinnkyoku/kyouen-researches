#!/usr/bin/env python3
"""Generate and verify the exhaustive mixed-triple census (i,i,j), i != j."""
from __future__ import annotations

import argparse
from collections import Counter
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import random

EXP = Path(__file__).resolve().parents[1]
REPO = Path(__file__).resolve().parents[4]
SOURCE = REPO / "research/experiments/game-structure/output/game_structure_20261003_complexes.json"
OUT = EXP / "output"
SAMPLE_SEED = 20270103
SAMPLE_SIZE = 256


def dump(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def load_classes() -> list[dict]:
    raw = SOURCE.read_bytes()
    data = json.loads(raw)
    classes = data["censuses"][5]["exception_isomorphism_classes"]
    assert len(classes) == 169
    for c in classes:
        c["edges"] = [int(edge) for edge in c["minimal_forbidden"]]
        c["mask"] = int(c["safe_mask"])
        rebuilt = sum(1 << state for state in range(64)
                      if all(state & edge != edge for edge in c["edges"]))
        assert rebuilt == c["mask"]
        for state in range(64):
            if rebuilt >> state & 1:
                for point in range(6):
                    if state >> point & 1:
                        assert rebuilt >> (state ^ (1 << point)) & 1, "not downward closed"
        c["count"] = rebuilt.bit_count()
    return classes


def all_cases() -> list[tuple[int, int, int]]:
    cases = [(i, i, j) for i in range(169) for j in range(169) if i != j]
    assert len(cases) == 28392
    assert len({tuple(sorted(case)) for case in cases}) == len(cases)
    return cases


def case_id(number: int) -> str:
    return f"mix_{number:05d}"


def sample_numbers() -> list[int]:
    return sorted(random.Random(SAMPLE_SEED).sample(range(28392), SAMPLE_SIZE))


def generate() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    classes = load_classes()
    cases = all_cases()
    lines = [str(len(classes))]
    lines.extend(str(c["mask"]) for c in classes)
    lines.append(str(len(cases)))
    lines.extend(f"{case_id(number)} {case[0]} {case[1]} {case[2]}"
                 for number, case in enumerate(cases))
    (OUT / "mixed_cases.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")

    sample = sample_numbers()
    sample_lines = [str(len(sample))]
    for number in sample:
        case = cases[number]
        masks = " ".join(str(classes[index]["mask"]) for index in case)
        sample_lines.append(f"{case_id(number)} 3 {masks}")
    (OUT / "mixed_sample.txt").write_text("\n".join(sample_lines) + "\n", encoding="utf-8")
    dump(OUT / "mixed_metadata.json", {
        "class_count": len(classes),
        "case_count": len(cases),
        "distinct_case_count": len({tuple(sorted(case)) for case in cases}),
        "enumeration": "components (i,i,j) for every ordered repeated index i and singleton j with i!=j; each multiset occurs once",
        "source": "research/experiments/game-structure/output/game_structure_20261003_complexes.json",
        "source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        "sample_seed": SAMPLE_SEED,
        "sample_size": len(sample),
        "sample_numbers": sample,
        "sample_ids": [case_id(number) for number in sample],
    })
    print(json.dumps({"cases": len(cases), "sample": len(sample)}, sort_keys=True))


def edge_sum(classes: list[dict], indices: tuple[int, int, int]) -> tuple[int, int]:
    """Independent recursive DP with eight-bit lanes from minimal edges."""
    move_tables = []
    for index in indices:
        edges = classes[index]["edges"]
        moves = [[] for _ in range(64)]
        for state in range(64):
            if any(state & edge == edge for edge in edges):
                continue
            for point in range(6):
                if state >> point & 1:
                    continue
                child = state | (1 << point)
                if all(child & edge != edge for edge in edges):
                    moves[state].append(child)
        move_tables.append(moves)

    @lru_cache(None)
    def h(key: int) -> int:
        seen = 0
        move = False
        for component in range(3):
            state = (key >> (8 * component)) & 63
            for child in move_tables[component][state]:
                move = True
                child_key = key | ((child ^ state) << (8 * component))
                seen |= 1 << h(child_key)
        if not move:
            return 1
        value = 0
        while seen >> value & 1:
            value += 1
        return value

    return h(0), h.cache_info().currsize


def read_full_results() -> dict[str, tuple[int, int, int]]:
    results = {}
    for line in (OUT / "mixed_results.txt").read_text(encoding="utf-8").splitlines():
        name, h, used, expected = line.split()
        assert name not in results, f"duplicate result {name}"
        results[name] = (int(h), int(used), int(expected))
    return results


def read_sample_cpp() -> dict[str, tuple[int, int, int]]:
    results = {}
    for line in (OUT / "mixed_sample_cpp_results.txt").read_text(encoding="utf-8").splitlines():
        name, h, used, expected = line.split()
        assert name not in results, f"duplicate sample result {name}"
        results[name] = (int(h), int(used), int(expected))
    return results


def verify() -> None:
    classes = load_classes()
    cases = all_cases()
    metadata = json.loads((OUT / "mixed_metadata.json").read_text(encoding="utf-8"))
    results = read_full_results()
    sample_cpp = read_sample_cpp()
    mismatches: list[dict] = []
    checks = 0

    def check(name: str, actual: object, expected: object) -> None:
        nonlocal checks
        checks += 1
        if actual != expected:
            mismatches.append({"check": name, "actual": actual, "expected": expected})

    check("metadata/class_count", metadata["class_count"], 169)
    check("metadata/case_count", metadata["case_count"], len(cases))
    check("metadata/distinct_case_count", metadata["distinct_case_count"], len(cases))
    check("metadata/source_sha256", metadata["source_sha256"],
          hashlib.sha256(SOURCE.read_bytes()).hexdigest())
    check("metadata/sample_seed", metadata["sample_seed"], SAMPLE_SEED)
    check("metadata/sample_numbers", metadata["sample_numbers"], sample_numbers())
    check("metadata/sample_ids", metadata["sample_ids"],
          [case_id(number) for number in sample_numbers()])

    lines = (OUT / "mixed_cases.txt").read_text(encoding="utf-8").splitlines()
    check("input/class_count", int(lines[0]), 169)
    check("input/class_masks", [int(value) for value in lines[1:170]],
          [c["mask"] for c in classes])
    check("input/case_count", int(lines[170]), len(cases))
    expected_lines = [f"{case_id(number)} {case[0]} {case[1]} {case[2]}"
                      for number, case in enumerate(cases)]
    check("input/case_lines", lines[171:], expected_lines)
    check("results/case_set", set(results), {case_id(number) for number in range(len(cases))})

    histogram: Counter[int] = Counter()
    total_states = 0
    nonzero: list[dict] = []
    expected_by_id: dict[str, int] = {}
    for number, case in enumerate(cases):
        name = case_id(number)
        expected = classes[case[0]]["count"] * classes[case[1]]["count"] * classes[case[2]]["count"]
        expected_by_id[name] = expected
        if name not in results:
            check(f"results/{name}/present", False, True)
            continue
        h, used, reported_expected = results[name]
        check(f"results/{name}/expected", reported_expected, expected)
        check(f"results/{name}/full_states", used, expected)
        histogram[h] += 1
        total_states += used
        if h != 0:
            nonzero.append({"id": name, "indices": case, "h": h, "states": used})

    sample_lines = (OUT / "mixed_sample.txt").read_text(encoding="utf-8").splitlines()
    sample = sample_numbers()
    check("sample/count", int(sample_lines[0]), len(sample))
    expected_sample_lines = []
    for number in sample:
        case = cases[number]
        masks = " ".join(str(classes[index]["mask"]) for index in case)
        expected_sample_lines.append(f"{case_id(number)} 3 {masks}")
    check("sample/lines", sample_lines[1:], expected_sample_lines)
    check("sample_cpp/case_set", set(sample_cpp), {case_id(number) for number in sample})

    independent_ids = list(dict.fromkeys(sample + [int(item["id"].split("_")[1]) for item in nonzero]))
    independent_python = 0
    for number in independent_ids:
        name = case_id(number)
        case = cases[number]
        expected = expected_by_id[name]
        actual, used = edge_sum(classes, case)
        check(f"python/{name}/h", actual, results[name][0])
        check(f"python/{name}/states", used, expected)
        independent_python += 1
        if name in sample_cpp:
            check(f"sample_cpp/{name}/h", sample_cpp[name][0], results[name][0])
            check(f"sample_cpp/{name}/states", sample_cpp[name][1], expected)
            check(f"sample_cpp/{name}/expected", sample_cpp[name][2], expected)

    report = {
        "all_pass": not mismatches,
        "checks": checks,
        "mismatches": mismatches,
        "case_count": len(cases),
        "distinct_case_count": len({tuple(sorted(case)) for case in cases}),
        "histogram": {str(key): value for key, value in sorted(histogram.items())},
        "total_states": total_states,
        "nonzero_cases": nonzero,
        "sample_seed": SAMPLE_SEED,
        "sample_size": len(sample),
        "independent_python_cases": independent_python,
        "independent_sample_cpp_cases": len(sample_cpp),
        "downward_closed_classes": len(classes),
        "implementations": {
            "full_census": "dense layered C++ with uncomputed-child fail-closed reads",
            "python_sample": "eight-bit-lane recursion directly from minimal_forbidden",
            "cpp_sample": "existing hash-recursive sum_dp.cpp",
        },
    }
    dump(OUT / "mixed_verification.json", report)
    print(json.dumps({
        "all_pass": report["all_pass"],
        "checks": checks,
        "cases": len(cases),
        "histogram": report["histogram"],
        "total_states": total_states,
        "nonzero_cases": len(nonzero),
        "independent_python_cases": independent_python,
    }, ensure_ascii=False, sort_keys=True))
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
