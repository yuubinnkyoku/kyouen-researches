#!/usr/bin/env python3
"""Deterministic non-zero differential controls for the direct-sum DPs."""
from __future__ import annotations

import argparse
from functools import lru_cache
import json
from pathlib import Path
import random
import runpy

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
        produced_pair = compute["pair"](pa, pb)
        produced_triple = compute["triple"](pa, pb, pa)
        produced_sum = compute["sum_dp"]([0, 1, 0], [pa, pb])
        if produced_pair != pair_h:
            production_mismatches.append({"case": number, "path": "pair", "actual": produced_pair, "expected": pair_h})
        if produced_triple != triple_h:
            production_mismatches.append({"case": number, "path": "triple", "actual": produced_triple, "expected": triple_h})
        if produced_sum != triple_h:
            production_mismatches.append({"case": number, "path": "sum_dp", "actual": produced_sum, "expected": triple_h})
        pair_id = f"diff_pair_{number:03d}"
        triple_id = f"diff_triple_{number:03d}"
        cpp_lines.append(f"{pair_id} 2 {a} {b}")
        cpp_lines.append(f"{triple_id} 3 {a} {b} {a}")
        records.append({
            "case": number,
            "masks": [a, b],
            "pair": {"id": pair_id, "h": pair_h, "states": pair_states, "production_h": produced_pair},
            "triple": {"id": triple_id, "h": triple_h, "states": triple_states,
                       "production_h": produced_triple, "production_sum_h": produced_sum},
        })
    (OUT / "differential_cases.txt").write_text(
        str(len(cpp_lines)) + "\n" + "\n".join(cpp_lines) + "\n", encoding="utf-8")
    dump(OUT / "differential_expected.json", {
        "seed": SEED,
        "case_count": CASE_COUNT,
        "production_mismatches": production_mismatches,
        "records": records,
    })
    print(json.dumps({
        "games": CASE_COUNT,
        "cpp_cases": len(cpp_lines),
        "production_mismatches": len(production_mismatches),
        "nonzero_pairs": sum(record["pair"]["h"] != 0 for record in records),
        "nonzero_triples": sum(record["triple"]["h"] != 0 for record in records),
    }, sort_keys=True))


def verify() -> None:
    expected_doc = json.loads((OUT / "differential_expected.json").read_text(encoding="utf-8"))
    records = expected_doc["records"]
    cpp = {}
    for line in (OUT / "differential_cpp_results.txt").read_text(encoding="utf-8").splitlines():
        name, h, used, expected = line.split()
        assert name not in cpp
        cpp[name] = (int(h), int(used), int(expected))
    mismatches = list(expected_doc["production_mismatches"])
    checks = 0
    for record in records:
        masks = tuple(record["masks"])
        for kind, indices in (("pair", (0, 1)), ("triple", (0, 1, 0))):
            expected = record[kind]
            actual_h, actual_states = brute(tuple(masks[index] for index in indices))
            checks += 2
            if actual_h != expected["h"] or actual_states != expected["states"]:
                mismatches.append({"case": record["case"], "path": f"brute-{kind}",
                                   "actual": [actual_h, actual_states],
                                   "expected": [expected["h"], expected["states"]]})
            name = expected["id"]
            checks += 3
            if name not in cpp:
                mismatches.append({"case": record["case"], "path": f"missing-{kind}"})
                continue
            h, used, reported_expected = cpp[name]
            if (h, used, reported_expected) != (expected["h"], expected["states"], expected["states"]):
                mismatches.append({"case": record["case"], "path": f"cpp-{kind}",
                                   "actual": [h, used, reported_expected],
                                   "expected": [expected["h"], expected["states"], expected["states"]]})
    nonzero_pairs = sum(record["pair"]["h"] != 0 for record in records)
    nonzero_triples = sum(record["triple"]["h"] != 0 for record in records)
    if nonzero_pairs == 0 or nonzero_triples == 0:
        mismatches.append({"check": "discriminating-control", "nonzero_pairs": nonzero_pairs,
                           "nonzero_triples": nonzero_triples})
    report = {
        "all_pass": not mismatches,
        "checks": checks,
        "mismatches": mismatches,
        "seed": SEED,
        "game_pairs": len(records),
        "cpp_cases": len(cpp),
        "nonzero_pair_cases": nonzero_pairs,
        "nonzero_triple_cases": nonzero_triples,
        "note": "Synthetic masks make the all-zero exception census discriminating; these are not exception classes.",
    }
    dump(OUT / "differential.json", report)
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
