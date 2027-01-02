#!/usr/bin/env python3
"""Independently verify the exhaustive v<=3 exact-h quad census."""
from __future__ import annotations

from collections import Counter
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import struct
import time

EXP = Path(__file__).resolve().parents[1]
OUT = EXP / "output"
EXPECTED_FAMILY_COUNTS = {1: 1, 2: 2, 3: 9}
EXPECTED_COMPONENTS = 61
EXPECTED_CONFIGS = 635376
EXPECTED_SUM_STATES = 23080481
EXPECTED_HISTOGRAM = {0: 265845, 1: 266291, 2: 51832, 3: 51408}
EXPECTED_BIG_OR_HAS_A = 113521
EXPECTED_COMPONENTS_SHA256 = "de4c8d09beb7987e7d2d14aebda1e28176c990b1b25b22956edcf35e3606927d"
MAX_COMPONENTS = 100
MAX_CONFIGS = 700000
MAX_SUM_STATES = 250000000
MAX_WALL_SECONDS = 300


class CapExceeded(Exception):
    def __init__(self, reason: str) -> None:
        self.reason = reason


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
        if previous != edges:
            raise RuntimeError("non-minimal duplicate antichain")
    if len(families) != EXPECTED_FAMILY_COUNTS[v]:
        raise RuntimeError(f"family count mismatch at v={v}")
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
    for v in range(1, 4):
        for safe in antichain_families(v):
            values = component_values(v, safe)
            for state, (g, h) in sorted(values.items()):
                if h != tau(g):
                    raise RuntimeError("swap assertion failed")
                if g == 0 and h == 0:
                    raise RuntimeError("unexpected A signature in v<=3")
                components.append((v, safe, state, g, h))
    return components


def direct_sum_h(a: tuple[int, int, int, int, int],
                 b: tuple[int, int, int, int, int],
                 c: tuple[int, int, int, int, int],
                 d: tuple[int, int, int, int, int], counter: list[int]) -> int:
    va, safe_a, start_a, _, _ = a
    vb, safe_b, start_b, _, _ = b
    vc, safe_c, start_c, _, _ = c
    vd, safe_d, start_d, _, _ = d

    @lru_cache(None)
    def solve(x: int, y: int, z: int, w: int) -> int:
        counter[0] += 1
        if counter[0] > MAX_SUM_STATES:
            raise CapExceeded("sum_states")
        children = []
        for p in range(va):
            if not x >> p & 1 and safe_a >> (x | (1 << p)) & 1:
                children.append(solve(x | (1 << p), y, z, w))
        for p in range(vb):
            if not y >> p & 1 and safe_b >> (y | (1 << p)) & 1:
                children.append(solve(x, y | (1 << p), z, w))
        for p in range(vc):
            if not z >> p & 1 and safe_c >> (z | (1 << p)) & 1:
                children.append(solve(x, y, z | (1 << p), w))
        for p in range(vd):
            if not w >> p & 1 and safe_d >> (w | (1 << p)) & 1:
                children.append(solve(x, y, z, w | (1 << p)))
        return mex(children) if children else 1

    return solve(start_a, start_b, start_c, start_d)


def main() -> None:
    started = time.monotonic()
    verification_path = OUT / "verification.json"
    verification_path.unlink(missing_ok=True)
    checks = 0
    failures = []

    def require(condition: bool, message: str) -> None:
        nonlocal checks
        checks += 1
        if not condition:
            failures.append(message)

    def write_report(report: dict) -> None:
        verification_path.write_bytes(
            (json.dumps(report, indent=2, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8"))
        print(json.dumps(report, ensure_ascii=False, sort_keys=True))

    summary_raw = (OUT / "summary.json").read_bytes()
    summary = json.loads(summary_raw)
    components_raw = (OUT / "components.bin").read_bytes()
    quads_raw = (OUT / "quad_values.bin").read_bytes()
    require(len(components_raw) % 6 == 0, "component binary size")
    require(len(quads_raw) % 10 == 0, "quad binary size")
    components = build_components()
    stored_components = list(struct.iter_unpack("<BHBBB", components_raw))
    require(stored_components == components, "independent component enumeration mismatch")
    require(hashlib.sha256(components_raw).hexdigest() == EXPECTED_COMPONENTS_SHA256, "component artifact pin")
    require(len(components) == EXPECTED_COMPONENTS, "component calibration")
    require(len(components) <= MAX_COMPONENTS, "component cap")

    records = list(struct.iter_unpack("<HHHHBB", quads_raw))
    n = len(components)
    expected_configs = n * (n + 1) * (n + 2) * (n + 3) // 24
    require(expected_configs == EXPECTED_CONFIGS, "quad calibration")
    require(len(records) <= MAX_CONFIGS, "quad cap")
    require(summary.get("component_count") == n, "summary component count")
    require(summary.get("expected_quad_count") == expected_configs, "summary expected quad count")
    require(summary.get("quad_count") == len(records), "summary quad count")
    require(summary.get("family_counts") == {"1": 1, "2": 2, "3": 9}, "summary family counts")
    require(summary.get("caps") == {"components": MAX_COMPONENTS, "configs": MAX_CONFIGS,
                                   "sum_states": MAX_SUM_STATES, "wall_seconds": MAX_WALL_SECONDS},
            "summary caps")

    value_mismatches = 0
    pn_mismatches = 0
    dp_recomputations = 0
    dp_states = [0]
    dp_mismatches = []
    next_i, next_j, next_k, next_l = 0, 0, 0, 0
    h_histogram = Counter()
    f_histogram = Counter()
    actual_p_count = 0
    big_or_has_a_quad_count = 0
    has_a_quad_count = 0
    try:
        for index, (i, j, k, l, h_sum, stored_f) in enumerate(records):
            if time.monotonic() - started > MAX_WALL_SECONDS:
                raise CapExceeded("wall_time")
            require((i, j, k, l) == (next_i, next_j, next_k, next_l),
                    f"quad order at {index}: {(i, j, k, l)} != {(next_i, next_j, next_k, next_l)}")
            if not (0 <= i < n and 0 <= j < n and 0 <= k < n and 0 <= l < n):
                require(False, f"quad index bounds at {index}")
                break
            a, b, c, d = components[i], components[j], components[k], components[l]
            g1, h1, g2, h2, g3, h3, g4, h4 = a[3], a[4], b[3], b[4], c[3], c[4], d[3], d[4]
            x = g1 ^ g2 ^ g3 ^ g4
            big = g1 >= 2 or g2 >= 2 or g3 >= 2 or g4 >= 2
            has_a = ((g1 == 0 and h1 == 0) or (g2 == 0 and h2 == 0) or
                     (g3 == 0 and h3 == 0) or (g4 == 0 and h4 == 0))
            require(not has_a, f"unexpected A at quad {index}")
            expected_f = x if big or has_a else tau(x)
            require(stored_f == expected_f, f"F mismatch at quad {index}")
            predicted_p = (x == 0) if big else (x == 1)
            actual_p = h_sum == 0
            h_histogram[h_sum] += 1
            f_histogram[stored_f] += 1
            actual_p_count += actual_p
            big_or_has_a_quad_count += big or has_a
            has_a_quad_count += has_a
            value_mismatches += h_sum != expected_f
            pn_mismatches += predicted_p != actual_p

            actual_h = direct_sum_h(a, b, c, d, dp_states)
            dp_recomputations += 1
            require(actual_h == h_sum, f"independent DP h mismatch at quad {index}")
            if actual_h != h_sum:
                dp_mismatches.append(index)

            next_l += 1
            if next_l == n:
                next_k += 1
                if next_k == n:
                    next_j += 1
                    if next_j == n:
                        next_i += 1
                        next_j = next_i
                    next_k = next_j
                next_l = next_k
    except CapExceeded as cap:
        report = {
            "all_pass": False,
            "status": "inconclusive",
            "reason": cap.reason,
            "formula_status": summary.get("status"),
            "checks": checks,
            "dp_recomputations": dp_recomputations,
            "dp_states": dp_states[0],
            "value_mismatch_count": value_mismatches,
            "pn_mismatch_count": pn_mismatches,
            "components_sha256": hashlib.sha256(components_raw).hexdigest(),
            "quad_values_sha256": hashlib.sha256(quads_raw).hexdigest(),
            "summary_sha256": hashlib.sha256(summary_raw).hexdigest(),
            "failures": failures[:50],
        }
        write_report(report)
        raise SystemExit(2)

    require(value_mismatches == summary.get("value_mismatch_count"), "value mismatch count")
    require(pn_mismatches == summary.get("pn_mismatch_count"), "P/N mismatch count")
    require(dp_states[0] <= MAX_SUM_STATES, "DP state cap")
    require(dp_recomputations == len(records), "full independent DP coverage")
    require(summary.get("expected_sum_states") == EXPECTED_SUM_STATES, "summary expected DP states")
    require(summary.get("sum_states") == dp_states[0], "primary/verifier DP state mismatch")
    require(dp_states[0] == EXPECTED_SUM_STATES, "DP state calibration")
    complete = bool(summary.get("complete"))
    require(complete, "census did not complete within caps")
    require((next_i, next_j, next_k, next_l) == (n, n, n, n), "quad enumeration did not finish")
    require(dict(sorted(h_histogram.items())) == EXPECTED_HISTOGRAM, "h histogram prediction")
    require(dict(sorted(f_histogram.items())) == EXPECTED_HISTOGRAM, "F histogram calibration")
    require(big_or_has_a_quad_count == EXPECTED_BIG_OR_HAS_A, "branch calibration")
    require(len(records) == expected_configs, "complete quad count")
    require(summary.get("status") in ("no_mismatch", "value_mismatch"), "summary status")
    if summary.get("status") == "no_mismatch":
        require(value_mismatches == 0 and pn_mismatches == 0, "no_mismatch status counts")
    else:
        require(value_mismatches > 0, "value_mismatch status without mismatch")
    require(value_mismatches == 0 and pn_mismatches == 0, "nonzero mismatch counts")

    report = {
        "all_pass": not failures,
        "checks": checks,
        "formula_status": summary.get("status"),
        "complete": complete,
        "family_counts": summary.get("family_counts"),
        "component_count": n,
        "quad_count": len(records),
        "expected_quad_count": expected_configs,
        "value_mismatch_count": value_mismatches,
        "pn_mismatch_count": pn_mismatches,
        "h_histogram": dict(sorted(h_histogram.items())),
        "F_histogram": dict(sorted(f_histogram.items())),
        "actual_p_count": actual_p_count,
        "actual_n_count": len(records) - actual_p_count,
        "big_or_has_a_quad_count": big_or_has_a_quad_count,
        "tau_quad_count": len(records) - big_or_has_a_quad_count,
        "has_a_quad_count": has_a_quad_count,
        "dp_recomputations": dp_recomputations,
        "dp_mismatch_indices": dp_mismatches,
        "dp_states": dp_states[0],
        "expected_sum_states": EXPECTED_SUM_STATES,
        "primary_sum_states": summary.get("sum_states"),
        "components_sha256": hashlib.sha256(components_raw).hexdigest(),
        "quad_values_sha256": hashlib.sha256(quads_raw).hexdigest(),
        "summary_sha256": hashlib.sha256(summary_raw).hexdigest(),
        "failures": failures[:50],
    }
    write_report(report)
    if failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
