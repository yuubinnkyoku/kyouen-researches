#!/usr/bin/env python3
"""Build the deterministic recursive-behavior table for the 169 exception games."""
from __future__ import annotations

from collections import Counter, defaultdict
from functools import lru_cache
import hashlib
import json
from pathlib import Path

EXP = Path(__file__).resolve().parents[1]
REPO = Path(__file__).resolve().parents[4]
SOURCE = REPO / "research/experiments/game-structure/output/game_structure_20261003_complexes.json"
OUT = EXP / "output"


def mex(values) -> int:
    seen = set(values)
    value = 0
    while value in seen:
        value += 1
    return value


@lru_cache(None)
def behavior_key(b) -> tuple:
    return (b[0], b[1], tuple(sorted(behavior_key(child) for child in b[2])))


@lru_cache(None)
def depth(b) -> int:
    return 0 if not b[2] else 1 + max(depth(child) for child in b[2])


def main() -> None:
    source_bytes = SOURCE.read_bytes()
    classes = json.loads(source_bytes)["censuses"][5]["exception_isomorphism_classes"]
    assert len(classes) == 169
    behaviors = set()
    witnesses = {}
    signatures = Counter()
    signature_flavors = defaultdict(Counter)
    behavior_positions = Counter()
    nonroot_a = 0

    for class_index, c in enumerate(classes):
        edges = [int(edge) for edge in c["minimal_forbidden"]]
        safe = sum(1 << state for state in range(64)
                   if all(state & edge != edge for edge in edges))
        assert safe == int(c["safe_mask"])
        states = [state for state in range(64) if safe >> state & 1]
        for state in states:
            for point in range(6):
                if state >> point & 1:
                    assert safe >> (state ^ (1 << point)) & 1, "not downward closed"
        moves = {
            state: tuple(state | (1 << point) for point in range(6)
                         if not (state >> point & 1) and safe >> (state | (1 << point)) & 1)
            for state in states
        }
        g, h = {}, {}
        for state in sorted(states, key=int.bit_count, reverse=True):
            if moves[state]:
                g[state] = mex(g[child] for child in moves[state])
                h[state] = mex(h[child] for child in moves[state])
            else:
                g[state], h[state] = 0, 1

        @lru_cache(None)
        def behavior(state):
            return (g[state], h[state], frozenset(behavior(child) for child in moves[state]))

        for state in states:
            b = behavior(state)
            behaviors.add(b)
            behavior_positions[b] += 1
            witnesses.setdefault(b, (class_index, state))
            signature = (g[state], h[state])
            signatures[signature] += 1
            child_signatures = frozenset((g[child], h[child]) for child in moves[state])
            signature_flavors[signature][child_signatures] += 1
            if state != 0 and signature == (0, 0):
                nonroot_a += 1

    assert nonroot_a == 0
    assert signatures == Counter({
        (0, 0): 169, (0, 1): 1597, (1, 0): 1650, (2, 2): 936, (3, 3): 423,
    })
    ordered = sorted(behaviors, key=behavior_key)
    ids = {b: index for index, b in enumerate(ordered)}
    assert len(ordered) == 15
    rows = []
    for index, b in enumerate(ordered):
        class_index, state = witnesses[b]
        rows.append({
            "id": index,
            "g": b[0],
            "h": b[1],
            "depth": depth(b),
            "is_a": b[:2] == (0, 0),
            "witness_class": class_index,
            "witness_state": state,
            "position_count": behavior_positions[b],
            "children": sorted(ids[child] for child in b[2]),
        })
    assert sum(row["position_count"] for row in rows) == sum(signatures.values()) == 4775
    flavor_rows = []
    for signature, flavors in sorted(signature_flavors.items()):
        for child_signatures, count in sorted(flavors.items(), key=lambda item: sorted(item[0])):
            flavor_rows.append({
                "signature": f"{signature[0]},{signature[1]}",
                "children_signatures": [f"{g},{h}" for g, h in sorted(child_signatures)],
                "count": count,
            })
    assert len(flavor_rows) == 7
    document = {
        "source": "research/experiments/game-structure/output/game_structure_20261003_complexes.json",
        "source_sha256": hashlib.sha256(source_bytes).hexdigest(),
        "class_count": len(classes),
        "safe_position_count": sum(signatures.values()),
        "nonroot_a_count": nonroot_a,
        "signatures": {f"{g},{h}": count for (g, h), count in sorted(signatures.items())},
        "signature_flavor_count": len(flavor_rows),
        "signature_flavors": flavor_rows,
        "behavior_count": len(rows),
        "behaviors": rows,
    }
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / "behavior_table.json"
    path.write_bytes((json.dumps(document, indent=2, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8"))
    print(json.dumps({
        "output": str(path),
        "source_sha256": document["source_sha256"],
        "table_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "behavior_count": len(rows),
        "signature_flavor_count": len(flavor_rows),
        "safe_position_count": sum(signatures.values()),
        "nonroot_a_count": nonroot_a,
    }, sort_keys=True))


if __name__ == "__main__":
    main()
