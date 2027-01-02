#!/usr/bin/env python3
"""Independently verify the exhaustive v<=4 exact-h pair census."""
from __future__ import annotations

from collections import Counter
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import random
import struct

EXP = Path(__file__).resolve().parents[1]
OUT = EXP / "output"
SEED = 20270102
RANDOM_PAIRS = 200
EXPECTED_FAMILY_COUNTS = {1: 1, 2: 2, 3: 9, 4: 114}


def mex(values) -> int:
    seen = set(values)
    value = 0
    while value in seen:
        value += 1
    return value


def tau(value: int) -> int:
    return 1 - value if value in (0, 1) else value


def antichain_families(v: int) -> list[int]:
    candidates = [s for s in range(1, 1 << v) if s.bit_count() >= 2]
    families = {}
    for bits in range(1 << len(candidates)):
        edges = [edge for i, edge in enumerate(candidates) if bits >> i & 1]
        if any(e != f and e & f == e for e in edges for f in edges):
            continue
        safe = 0
        for state in range(1 << v):
            if all(state & edge != edge for edge in edges):
                safe |= 1 << state
        previous = families.setdefault(safe, edges)
        assert previous == edges, "non-minimal duplicate antichain"
    assert len(families) == EXPECTED_FAMILY_COUNTS[v]
    return sorted(families)


def component_values(v: int, safe: int) -> dict[int, tuple[int, int]]:
    @lru_cache(None)
    def solve(state: int) -> tuple[int, int]:
        children = [solve(state | (1 << p)) for p in range(v)
                    if not state >> p & 1 and safe >> (state | (1 << p)) & 1]
        if not children:
            return 0, 1
        return mex(child[0] for child in children), mex(child[1] for child in children)

    return {state: solve(state) for state in range(1 << v) if safe >> state & 1}


def build_components() -> list[tuple[int, int, int, int, int]]:
    components = []
    for v in range(1, 5):
        for safe in antichain_families(v):
            values = component_values(v, safe)
            for state, (g, h) in sorted(values.items()):
                assert h == tau(g)
                assert not (g == 0 and h == 0)
                components.append((v, safe, state, g, h))
    return components


def direct_sum_h(a: tuple[int, int, int, int, int],
                 b: tuple[int, int, int, int, int]) -> int:
    va, safe_a, start_a, _, _ = a
    vb, safe_b, start_b, _, _ = b

    @lru_cache(None)
    def solve(x: int, y: int) -> int:
        children = []
        for p in range(va):
            if not x >> p & 1 and safe_a >> (x | (1 << p)) & 1:
                children.append(solve(x | (1 << p), y))
        for p in range(vb):
            if not y >> p & 1 and safe_b >> (y | (1 << p)) & 1:
                children.append(solve(x, y | (1 << p)))
        return mex(children) if children else 1

    return solve(start_a, start_b)


def main() -> None:
    checks = 0
    failures = []

    def require(condition: bool, message: str) -> None:
        nonlocal checks
        checks += 1
        if not condition:
            failures.append(message)

    summary_raw = (OUT / "summary.json").read_bytes()
    summary = json.loads(summary_raw)
    components_raw = (OUT / "components.bin").read_bytes()
    pairs_raw = (OUT / "pair_values.bin").read_bytes()
    require(len(components_raw) % 6 == 0, "component binary size")
    require(len(pairs_raw) % 6 == 0, "pair binary size")
    components = build_components()
    stored_components = list(struct.iter_unpack("<BHBBB", components_raw))
    require(stored_components == components, "independent component enumeration mismatch")
    require(len(components) <= 2000, "component cap")

    records = list(struct.iter_unpack("<HHBB", pairs_raw))
    expected_pairs = len(components) * (len(components) + 1) // 2
    require(len(records) <= 1000000, "pair cap")
    require(summary.get("component_count") == len(components), "summary component count")
    require(summary.get("expected_pair_count") == expected_pairs, "summary expected pair count")
    require(summary.get("pair_count") == len(records), "summary pair count")
    require(summary.get("family_counts") == {"1": 1, "2": 2, "3": 9, "4": 114},
            "summary family counts")

    witness_pairs = {(w["i"], w["j"])
                     for key in ("value_witnesses", "pn_witnesses")
                     for w in summary.get(key, [])}
    selected = set()
    value_mismatches = 0
    pn_mismatches = 0
    next_i, next_j = 0, 0
    eligible_v4 = []
    h_histogram = Counter()
    f_histogram = Counter()
    actual_p_count = 0
    big_or_has_a_pair_count = 0
    has_a_pair_count = 0
    for index, (i, j, h_sum, stored_f) in enumerate(records):
        require((i, j) == (next_i, next_j), f"pair order at {index}: {(i, j)} != {(next_i, next_j)}")
        if not (0 <= i < len(components) and 0 <= j < len(components)):
            require(False, f"pair index bounds at {index}")
            break
        a, b = components[i], components[j]
        g1, h1, g2, h2 = a[3], a[4], b[3], b[4]
        x = g1 ^ g2
        big = g1 >= 2 or g2 >= 2
        has_a = (g1 == 0 and h1 == 0) or (g2 == 0 and h2 == 0)
        require(not has_a, f"unexpected A at pair {index}")
        expected_f = x if big or has_a else tau(x)
        require(stored_f == expected_f, f"F mismatch at pair {index}")
        predicted_p = (x == 0) if big else (x == 1)
        actual_p = h_sum == 0
        h_histogram[h_sum] += 1
        f_histogram[stored_f] += 1
        actual_p_count += actual_p
        big_or_has_a_pair_count += big or has_a
        has_a_pair_count += has_a
        value_mismatches += h_sum != stored_f
        pn_mismatches += predicted_p != actual_p
        if (i, j) in witness_pairs:
            selected.add(index)
        if a[0] == 4 or b[0] == 4:
            eligible_v4.append(index)
        next_j += 1
        if next_j == len(components):
            next_i += 1
            next_j = next_i

    require(value_mismatches == summary.get("value_mismatch_count"), "value mismatch count")
    require(pn_mismatches == summary.get("pn_mismatch_count"), "P/N mismatch count")
    require(sum(1 for a in components if a[0] <= 3) == 61, "v<=3 component count")
    for index, (i, j, _, _) in enumerate(records):
        if components[i][0] <= 3 and components[j][0] <= 3:
            selected.add(index)
    rng = random.Random(SEED)
    require(len(eligible_v4) >= RANDOM_PAIRS, "v4 sample pool")
    selected.update(rng.sample(eligible_v4, RANDOM_PAIRS))

    dp_mismatches = []
    for index in sorted(selected):
        i, j, stored_h, stored_f = records[index]
        actual_h = direct_sum_h(components[i], components[j])
        require(actual_h == stored_h, f"independent DP h mismatch at pair {index}")
        if actual_h != stored_h:
            dp_mismatches.append(index)

    complete = bool(summary.get("complete"))
    require(complete, "census did not complete within caps")
    require((next_i, next_j) == (len(components), len(components)), "pair enumeration did not finish")
    require(len(records) == expected_pairs, "complete pair count")
    require(summary.get("status") in ("no_mismatch", "value_mismatch"), "summary status")
    if summary.get("status") == "no_mismatch":
        require(value_mismatches == 0 and pn_mismatches == 0, "no_mismatch status counts")
    else:
        require(value_mismatches > 0, "value_mismatch status without mismatch")

    report = {
        "all_pass": not failures,
        "checks": checks,
        "formula_status": summary.get("status"),
        "complete": complete,
        "family_counts": summary.get("family_counts"),
        "component_count": len(components),
        "pair_count": len(records),
        "expected_pair_count": expected_pairs,
        "value_mismatch_count": value_mismatches,
        "pn_mismatch_count": pn_mismatches,
        "h_histogram": dict(sorted(h_histogram.items())),
        "F_histogram": dict(sorted(f_histogram.items())),
        "actual_p_count": actual_p_count,
        "actual_n_count": len(records) - actual_p_count,
        "big_or_has_a_pair_count": big_or_has_a_pair_count,
        "tau_pair_count": len(records) - big_or_has_a_pair_count,
        "has_a_pair_count": has_a_pair_count,
        "dp_recomputations": len(selected),
        "dp_mismatch_indices": dp_mismatches,
        "random_seed": SEED,
        "random_v4_pairs": RANDOM_PAIRS,
        "components_sha256": hashlib.sha256(components_raw).hexdigest(),
        "pair_values_sha256": hashlib.sha256(pairs_raw).hexdigest(),
        "summary_sha256": hashlib.sha256(summary_raw).hexdigest(),
        "failures": failures[:50],
    }
    (OUT / "verification.json").write_bytes(
        (json.dumps(report, indent=2, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8"))
    print(json.dumps(report, ensure_ascii=False, sort_keys=True))
    if failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
