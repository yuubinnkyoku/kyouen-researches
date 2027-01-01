#!/usr/bin/env python3
"""Compute direct sums of the 169 six-vertex swap-exception games.

The input is the published census in game-structure.  For every class we
rebuild its safe family from minimal_forbidden and require it to equal the
published safe_mask before doing any game computation.

h is the terminal-1 auxiliary mex: h=1 at a terminal position and otherwise
the mex of the children's h values.  Thus h=0 is exactly misere P.  No depth
cut-off, heuristic verdict, or random position sampling is used.  The only
randomness is the fixed-seed selection of whole test cases, recorded in the
output together with their class indices.
"""
from __future__ import annotations

from collections import Counter
import hashlib
import json
from pathlib import Path
import random

EXP = Path(__file__).resolve().parents[1]
REPO = Path(__file__).resolve().parents[4]
SOURCE = REPO / "research/experiments/game-structure/output/game_structure_20261003_complexes.json"
OUT = EXP / "output"
SEED = 20270101
QUAD_INDICES = [0, 1, 8, 17, 31, 50, 100, 168]


def mex(seen: int) -> int:
    return (~seen & -~seen).bit_length() - 1


def dump(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def load_classes() -> list[dict]:
    data = json.loads(SOURCE.read_text(encoding="utf-8"))
    classes = data["censuses"][5]["exception_isomorphism_classes"]
    assert len(classes) == 169
    for c in classes:
        edges = [int(e) for e in c["minimal_forbidden"]]
        rebuilt = sum(1 << s for s in range(64) if all(s & e != e for e in edges))
        assert rebuilt == int(c["safe_mask"]), "safe_mask/minimal_forbidden mismatch"
        for state in range(64):
            if rebuilt >> state & 1:
                for point in range(6):
                    if state >> point & 1:
                        assert rebuilt >> (state ^ (1 << point)) & 1, "not downward closed"
    return classes


def prepare(c: dict) -> dict:
    safe = int(c["safe_mask"])
    by = [[] for _ in range(7)]
    moves = [[] for _ in range(64)]
    for s in range(64):
        if safe >> s & 1:
            by[s.bit_count()].append(s)
            moves[s] = [s | (1 << p) for p in range(6)
                        if not (s >> p & 1) and (safe >> (s | (1 << p)) & 1)]
    return {"safe": safe, "by": by, "moves": moves, "count": safe.bit_count()}


def single(c: dict) -> tuple[int, int, list[int]]:
    p = prepare(c)
    g = [255] * 64
    h = [255] * 64
    for k in range(6, -1, -1):
        for s in p["by"][k]:
            if not p["moves"][s]:
                g[s], h[s] = 0, 1
                continue
            sg = sh = 0
            for t in p["moves"][s]:
                sg |= 1 << g[t]
                sh |= 1 << h[t]
            g[s], h[s] = mex(sg), mex(sh)
    children = sorted(g[1 << point] for point in range(6))
    return g[0], h[0], children


def pair(a: dict, b: dict) -> tuple[int, int]:
    tab = bytearray([255]) * (64 * 64)
    visited = 0
    for total in range(12, -1, -1):
        for ka in range(max(0, total - 6), min(6, total) + 1):
            kb = total - ka
            for x in a["by"][ka]:
                base = x * 64
                for y in b["by"][kb]:
                    seen = 0
                    for t in a["moves"][x]:
                        seen |= 1 << tab[t * 64 + y]
                    for t in b["moves"][y]:
                        seen |= 1 << tab[base + t]
                    tab[base + y] = 1 if seen == 0 else mex(seen)
                    visited += 1
    return tab[0], visited


def triple(a: dict, b: dict, c: dict) -> int:
    tab = bytearray([255]) * (64 ** 3)
    for total in range(18, -1, -1):
        for ka in range(max(0, total - 12), min(6, total) + 1):
            for kb in range(max(0, total - ka - 6), min(6, total - ka) + 1):
                kc = total - ka - kb
                if kc < 0 or kc > 6:
                    continue
                for x in a["by"][ka]:
                    for y in b["by"][kb]:
                        for z in c["by"][kc]:
                            seen = 0
                            index = x * 4096 + y * 64 + z
                            for t in a["moves"][x]:
                                seen |= 1 << tab[t * 4096 + y * 64 + z]
                            for t in b["moves"][y]:
                                seen |= 1 << tab[x * 4096 + t * 64 + z]
                            for t in c["moves"][z]:
                                seen |= 1 << tab[x * 4096 + y * 64 + t]
                            tab[index] = 1 if seen == 0 else mex(seen)
    return tab[0]


def sum_dp(indices: list[int], prepped: list[dict]) -> int:
    """Generic small-k DP used for the C6 copy ladder (k <= 4 here)."""
    k = len(indices)
    ps = [prepped[i] for i in indices]
    strides = [64 ** (k - 1 - i) for i in range(k)]
    tab = bytearray([255]) * (64 ** k)
    for total in range(6 * k, -1, -1):
        def visit(comp: int, remaining: int, states: list[int]) -> None:
            if comp == k:
                seen = 0
                index = sum(s * strides[i] for i, s in enumerate(states))
                for i, s in enumerate(states):
                    for t in ps[i]["moves"][s]:
                        child = states.copy()
                        child[i] = t
                        seen |= 1 << tab[sum(child[j] * strides[j] for j in range(k))]
                tab[index] = 1 if seen == 0 else mex(seen)
                return
            low = max(0, remaining - 6 * (k - comp - 1))
            high = min(6, remaining)
            for ka in range(low, high + 1):
                for s in ps[comp]["by"][ka]:
                    visit(comp + 1, remaining - ka, states + [s])
        visit(0, total, [])
    return tab[0]


def histogram(values: list[int]) -> dict[str, int]:
    return {str(k): v for k, v in sorted(Counter(values).items())}


def make_cpp_cases(classes: list[dict], prepped: list[dict]) -> list[dict]:
    cases: list[dict] = []

    def add(name: str, indices: list[int]) -> None:
        masks = [int(classes[i]["safe_mask"]) for i in indices]
        expected = 1
        for i in indices:
            expected *= prepped[i]["count"]
        cases.append({"id": name, "indices": indices, "masks": masks,
                      "expected_states": expected})

    for k in range(1, 6):
        add(f"C6_x{k}", [8] * k)
    for i in QUAD_INDICES:
        add(f"same_quad_{i}", [i] * 4)
    rng = random.Random(SEED + 1)
    for number in range(20):
        add(f"random_quad_{number:02d}", sorted(rng.sample(range(len(classes)), 4)))
    return cases


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    classes = load_classes()
    prepped = [prepare(c) for c in classes]
    n = len(classes)
    source_sha256 = hashlib.sha256(SOURCE.read_bytes()).hexdigest()

    for i, c in enumerate(classes):
        g, h, children = single(c)
        assert (g, h) == (0, 0), (i, g, h)
        assert children == c["child_normal_values"], (i, children, c["child_normal_values"])

    pair_values: list[int] = []
    pair_states = 0
    for i in range(n):
        for j in range(i, n):
            pair_h, pair_used = pair(prepped[i], prepped[j])
            expected_pair_states = prepped[i]["count"] * prepped[j]["count"]
            assert pair_used == expected_pair_states, (i, j, pair_used, expected_pair_states)
            pair_values.append(pair_h)
            pair_states += pair_used

    same_triple_values: list[int] = []
    same_triple_states = 0
    for i in range(n):
        same_triple_values.append(triple(prepped[i], prepped[i], prepped[i]))
        same_triple_states += prepped[i]["count"] ** 3

    rng = random.Random(SEED)
    random_triples = []
    for _ in range(200):
        ids = sorted(rng.sample(range(n), 3))
        random_triples.append({
            "indices": ids,
            "h": triple(*(prepped[i] for i in ids)),
            "states": prepped[ids[0]]["count"] * prepped[ids[1]]["count"] * prepped[ids[2]]["count"],
        })

    c6_copies = []
    for k in range(1, 5):
        c6_copies.append({"copies": k, "h": sum_dp([8] * k, prepped),
                          "states": prepped[8]["count"] ** k})

    cpp_cases = make_cpp_cases(classes, prepped)
    (OUT / "cpp_cases.txt").write_text(
        str(len(cpp_cases)) + "\n" + "".join(
            f"{case['id']} {len(case['indices'])} {' '.join(map(str, case['masks']))}\n"
            for case in cpp_cases), encoding="utf-8")
    dump(OUT / "case_metadata.json", {
        "seed": SEED,
        "quad_seed": SEED + 1,
        "source": "research/experiments/game-structure/output/game_structure_20261003_complexes.json",
        "source_sha256": source_sha256,
        "cases": cpp_cases,
    })
    case_groups: dict[tuple[int, ...], list[str]] = {}
    for case in cpp_cases:
        case_groups.setdefault(tuple(case["indices"]), []).append(case["id"])
    duplicate_cases = [ids for ids in case_groups.values() if len(ids) > 1]

    result = {
        "definitions": {
            "h": "terminal 1; otherwise mex of child h values; h=0 iff misere P",
            "sum": "disjunctive sum on disjoint copies of the six vertices",
            "pair_order": "unordered pairs i<=j in published class order",
        },
        "source": "research/experiments/game-structure/output/game_structure_20261003_complexes.json",
        "source_sha256": source_sha256,
        "seed": SEED,
        "quad_seed": SEED + 1,
        "class_count": n,
        "downward_closed_classes": n,
        "state_count_basis": "measured pair visits asserted against safe-count products; other Python totals use safe-state popcount products, with verified downward closure making the products reachable-state counts",
        "scope": {
            "exhaustive_here": ["all unordered pairs i<=j", "all same-type triples (i,i,i)"],
            "exhaustive_separate_script": "mixed_triples.py covers every (i,i,j) with i!=j",
            "samples": ["200 distinct-type triples", "20 distinct-type quads", "selected C6 and same-type copy ladders"],
            "universal_finite_direct_sum_conjecture": "unproved; see K8448",
        },
        "single_class_checks": {"count": n, "root_g_h": [0, 0], "child_normal_values_match": n},
        "pairs": {
            "count": len(pair_values),
            "histogram": histogram(pair_values),
            "state_visits": pair_states,
            "values": pair_values,
        },
        "same_type_triples": {
            "count": n,
            "histogram": histogram(same_triple_values),
            "state_visits": same_triple_states,
            "values": same_triple_values,
        },
        "random_triples": {
            "count": len(random_triples),
            "histogram": histogram([case["h"] for case in random_triples]),
            "state_visits": sum(case["states"] for case in random_triples),
            "cases": random_triples,
        },
        "c6_copies_python": c6_copies,
        "cpp_case_count": len(cpp_cases),
        "cpp_distinct_case_count": len(case_groups),
        "cpp_duplicate_cases": duplicate_cases,
    }
    dump(OUT / "results.json", result)
    print(json.dumps({
        "pairs": result["pairs"]["histogram"],
        "pair_states": pair_states,
        "same_type_triples": result["same_type_triples"]["histogram"],
        "same_triple_states": same_triple_states,
        "random_triples": result["random_triples"]["histogram"],
        "c6_copies": c6_copies,
        "cpp_cases": len(cpp_cases),
    }, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
