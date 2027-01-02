#!/usr/bin/env python3
"""Verify the finite quotient induction and construct every context witness."""
from __future__ import annotations

import argparse
from collections import Counter
from itertools import combinations
import hashlib
import json
from pathlib import Path

EXP = Path(__file__).resolve().parents[1]
OUT = EXP / "output"
EXPECTED_TABLE_SHA256 = "94f265932b2966bec98aa1d7c5b7103b41e634dd559b270267074a693e5ef8ba"
EXPECTED_TABLE_LF_CANONICAL_SHA256 = "94f265932b2966bec98aa1d7c5b7103b41e634dd559b270267074a693e5ef8ba"


def mex(values) -> int:
    seen = set(values)
    value = 0
    while value in seen:
        value += 1
    return value


def configurations(group):
    for size in range(len(group) + 1):
        for subset in combinations(group, size):
            frozen = frozenset(subset)
            if size == 1:
                yield frozen, True
                yield frozen, False
            else:
                yield frozen, False


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--table", type=Path, default=OUT / "behavior_table.json")
    parser.add_argument("--output", type=Path, default=OUT / "quotient_verification.json")
    args = parser.parse_args()
    raw = args.table.read_bytes()
    table_sha256 = hashlib.sha256(raw).hexdigest()
    table_lf_canonical_sha256 = hashlib.sha256(raw.replace(b"\r\n", b"\n")).hexdigest()
    document = json.loads(raw)
    rows = document["behaviors"]
    N = len(rows)
    assert N == document["behavior_count"] == 15
    assert [row["id"] for row in rows] == list(range(N))
    g = [row["g"] for row in rows]
    h = [row["h"] for row in rows]
    children = [tuple(row["children"]) for row in rows]
    is_a = [row["is_a"] for row in rows]
    A = tuple(i for i in range(N) if is_a[i])
    BIG = tuple(i for i in range(N) if g[i] >= 2)
    OTHER = tuple(i for i in range(N) if not is_a[i] and g[i] < 2)
    assert (len(A), len(BIG), len(OTHER)) == (7, 5, 3)
    assert all(0 <= child < N for options in children for child in options)
    assert all(not is_a[child] for options in children for child in options)
    assert all(rows[child]["depth"] < rows[parent]["depth"]
               for parent, options in enumerate(children) for child in options)
    assert sum(row["position_count"] for row in rows) == document["safe_position_count"] == 4775
    assert all(is_a[i] == ((g[i], h[i]) == (0, 0)) for i in range(N))
    for i, options in enumerate(children):
        if not options:
            assert (g[i], h[i]) == (0, 1)
        else:
            assert g[i] == mex(g[child] for child in options)
            assert h[i] == mex(h[child] for child in options)

    def possible_x(aset, a_single, bset, b_single, oset):
        fixed = 0
        generators = []
        for b in aset | bset | oset:
            fixed_single = ((b in aset and len(aset) == 1 and a_single)
                            or (b in bset and len(bset) == 1 and b_single))
            if fixed_single:
                fixed ^= g[b]
            elif g[b]:
                generators.append(g[b])
        values = {fixed}
        for generator in generators:
            values |= {x ^ generator for x in tuple(values)}
        return sorted(values)

    def tau(x):
        return 1 - x if x in (0, 1) else x

    def formula(x, big, has_a):
        return x if big or has_a else tau(x)

    def predicted(state):
        x = 0
        big = False
        has_a = False
        for b in state:
            x ^= g[b]
            big |= g[b] >= 2
            has_a |= is_a[b]
        return formula(x, big, has_a)

    def state_key(state):
        counts = Counter(state)
        aset = frozenset(b for b in counts if is_a[b])
        bset = frozenset(b for b in counts if g[b] >= 2)
        oset = frozenset(b for b in counts if not is_a[b] and g[b] < 2)
        a_single = len(aset) == 1 and sum(counts[b] for b in aset) == 1
        b_single = len(bset) == 1 and sum(counts[b] for b in bset) == 1
        x = 0
        for b in state:
            x ^= g[b]
        return aset, a_single, bset, b_single, oset, x

    A_configs = list(configurations(A))
    BIG_configs = list(configurations(BIG))
    OTHER_configs = [frozenset(subset) for size in range(len(OTHER) + 1)
                     for subset in combinations(OTHER, size)]
    assert (len(A_configs), len(BIG_configs), len(OTHER_configs)) == (135, 37, 8)
    contexts = {}
    failures = []
    terminal_context_count = 0
    for aset, a_single in A_configs:
        has_a = bool(aset)
        for bset, b_single in BIG_configs:
            big = bool(bset)
            for oset in OTHER_configs:
                present = aset | bset | oset
                for x in possible_x(aset, a_single, bset, b_single, oset):
                    current = formula(x, big, has_a)
                    child_values = set()
                    for b in present:
                        next_has_a = (not (len(aset) == 1 and a_single)) if b in aset else has_a
                        next_big = (not (len(bset) == 1 and b_single)) if b in bset else big
                        for child in children[b]:
                            child_x = x ^ g[b] ^ g[child]
                            child_big = next_big or g[child] >= 2
                            child_has_a = next_has_a or is_a[child]
                            child_values.add(formula(child_x, child_big, child_has_a))
                    if not child_values:
                        terminal_context_count += 1
                    actual = 1 if not child_values else next(v for v in range(100) if v not in child_values)
                    key = (aset, a_single, bset, b_single, oset, x)
                    assert key not in contexts
                    contexts[key] = (current, frozenset(child_values))
                    if actual != current:
                        failures.append({"context": str(key), "current": current, "actual": actual})

    def make_witness(key, extra):
        aset, a_single, bset, b_single, oset, x = key
        present = aset | bset | oset
        fixed = 0
        generators = []
        for b in sorted(present):
            fixed_single = ((b in aset and len(aset) == 1 and a_single)
                            or (b in bset and len(bset) == 1 and b_single))
            if fixed_single:
                fixed ^= g[b]
            elif g[b]:
                generators.append((b, g[b]))
        choices = {0: 0}
        for index, (_, generator) in enumerate(generators):
            for value, mask in list(choices.items()):
                new_value = value ^ generator
                if new_value not in choices:
                    choices[new_value] = mask | (1 << index)
        target = x ^ fixed
        assert target in choices
        mask = choices[target]
        generator_indices = {b: index for index, (b, _) in enumerate(generators)}
        state = []
        for b in sorted(present):
            fixed_single = ((b in aset and len(aset) == 1 and a_single)
                            or (b in bset and len(bset) == 1 and b_single))
            if fixed_single:
                count = 1
            else:
                singleton_multiple = ((b in aset and len(aset) == 1 and not a_single)
                                      or (b in bset and len(bset) == 1 and not b_single))
                count = 2 if singleton_multiple else 1
                if g[b]:
                    odd = bool(mask & (1 << generator_indices[b]))
                    if odd:
                        count = 3 if singleton_multiple else 1
                    else:
                        count = 2
                count += extra
            state.extend([b] * count)
        return tuple(sorted(state))

    def check_witnesses(extra):
        stats = Counter()
        for key, (current, quotient_children) in contexts.items():
            state = make_witness(key, extra)
            if state_key(state) != key:
                stats["context_mismatches"] += 1
                continue
            stats["checked"] += 1
            stats["current_mismatches"] += predicted(state) != current
            direct_children = set()
            for i, b in enumerate(state):
                for child in children[b]:
                    child_state = tuple(sorted(state[:i] + state[i + 1:] + (child,)))
                    direct_children.add(predicted(child_state))
            stats["child_set_mismatches"] += frozenset(direct_children) != quotient_children
        return stats

    primary_witnesses = check_witnesses(0)
    alternative_witnesses = check_witnesses(2)
    if (table_sha256 != EXPECTED_TABLE_SHA256
            or table_lf_canonical_sha256 != EXPECTED_TABLE_LF_CANONICAL_SHA256):
        failures.append({
            "check": "table_hash_pin",
            "actual": {
                "raw": table_sha256,
                "lf_canonical": table_lf_canonical_sha256,
            },
            "expected": {
                "raw": EXPECTED_TABLE_SHA256,
                "lf_canonical": EXPECTED_TABLE_LF_CANONICAL_SHA256,
            },
        })

    report = {
        "table_sha256": table_sha256,
        "table_lf_canonical_sha256": table_lf_canonical_sha256,
        "source_sha256": document["source_sha256"],
        "behavior_count": N,
        "behavior_position_count_total": sum(row["position_count"] for row in rows),
        "behavior_mex_consistency": "terminal (g,h)=(0,1); otherwise g and h are the mex of child values",
        "signature_flavor_count": document["signature_flavor_count"],
        "nonroot_a_count": document["nonroot_a_count"],
        "configuration_counts": {
            "A": len(A_configs), "BIG": len(BIG_configs), "OTHER": len(OTHER_configs),
        },
        "quotient_contexts": len(contexts),
        "quotient_failures": failures,
        "terminal_context_count": terminal_context_count,
        "witnesses_checked": primary_witnesses["checked"],
        "witness_context_mismatches": primary_witnesses["context_mismatches"],
        "witness_current_mismatches": primary_witnesses["current_mismatches"],
        "witness_child_set_mismatches": primary_witnesses["child_set_mismatches"],
        "alternative_witnesses_checked": alternative_witnesses["checked"],
        "alternative_witness_context_mismatches": alternative_witnesses["context_mismatches"],
        "alternative_witness_current_mismatches": alternative_witnesses["current_mismatches"],
        "alternative_witness_child_set_mismatches": alternative_witnesses["child_set_mismatches"],
        "proof_obligations": {
            "coverage": "every presence/singleton/parity context is enumerated and realized by an explicit witness",
            "context_key_lemma": "S_enum depends only on presence sets, singleton flags, and X; two multiplicity representatives are checked per context",
            "transition_set_exactness": "direct child F sets are compared for both witnesses of every context",
            "well_foundedness": "every child depth is strictly smaller than its parent depth",
            "terminal_base": "empty sum and all-terminal behavior contexts are checked with h=1",
        },
    }
    report["all_pass"] = (
        table_sha256 == EXPECTED_TABLE_SHA256
        and table_lf_canonical_sha256 == EXPECTED_TABLE_LF_CANONICAL_SHA256
        and not failures and len(contexts) == 132840 and terminal_context_count == 2
        and primary_witnesses["checked"] == 132840
        and not primary_witnesses["context_mismatches"]
        and not primary_witnesses["current_mismatches"]
        and not primary_witnesses["child_set_mismatches"]
        and alternative_witnesses["checked"] == 132840
        and not alternative_witnesses["context_mismatches"]
        and not alternative_witnesses["current_mismatches"]
        and not alternative_witnesses["child_set_mismatches"]
    )
    args.output.write_bytes((json.dumps(report, indent=2, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8"))
    print(json.dumps(report, ensure_ascii=False, sort_keys=True))
    if not report["all_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
