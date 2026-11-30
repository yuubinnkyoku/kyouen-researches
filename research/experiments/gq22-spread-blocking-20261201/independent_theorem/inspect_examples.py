#!/usr/bin/env python3
"""Pull concrete witness positions out of result.json for AUDIT.md.

Prints (a) the E(S) distribution, (b) one uniform-parity S with differing maximal
sizes, (c) one mixed-parity S with G(S) <= 1, (d) singleton-E(S) counts.
Nothing is recomputed here; this is a read-only view of verify_local_parity.py output.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
res = json.loads((HERE / "result.json").read_text(encoding="utf-8"))

print("== totals ==")
print(json.dumps(res["totals"], indent=1))
print()
print("== maximal sizes ==", res["maximal_sizes"], "parity classes", res["maximal_parity_classes"])
print()
print("== E(S) profile ==")
for key, count in res["E_profile"].items():
    print(f"  E = {{{key}}}: {count}")

singleton = sum(c for key, c in res["E_profile"].items() if "," not in key)
print()
print("singleton-E(S) positions:", singleton)
print("of which maximal:", res["totals"]["maximal_safe_sets"])
print("non-maximal with singleton E(S):", singleton - res["totals"]["maximal_safe_sets"])
print()

# rebuild just enough board structure to name points of witness masks
points = [frozenset(p) for p in itertools.combinations(range(1, 7), 2)]


def name(mask: int) -> str:
    return "{" + ",".join(
        "".join(map(str, sorted(points[i]))) for i in range(len(points)) if mask >> i & 1
    ) + "}"


def perfect_matchings(elems):
    if not elems:
        yield ()
        return
    a, rest = elems[0], elems[1:]
    for i, b in enumerate(rest):
        yield from (((a, b),) + tail for tail in perfect_matchings(rest[:i] + rest[i + 1 :]))


lines = [frozenset(frozenset(e) for e in m) for m in perfect_matchings(tuple(range(1, 7)))]
line_masks = []
for line in lines:
    mask = 0
    for point in line:
        mask |= 1 << points.index(point)
    line_masks.append(mask)


def safe(mask: int) -> bool:
    return all(mask & lm != lm for lm in line_masks)


def kids(mask: int):
    return [mask | (1 << i) for i in range(15) if not mask >> i & 1 and safe(mask | (1 << i))]


g_cache: dict[int, int] = {}


def g(mask: int) -> int:
    if mask in g_cache:
        return g_cache[mask]
    seen = {g(c) for c in kids(mask)}
    v = 0
    while v in seen:
        v += 1
    g_cache[mask] = v
    return v


e_cache: dict[int, frozenset[int]] = {}


def e(mask: int) -> frozenset[int]:
    if mask in e_cache:
        return e_cache[mask]
    ks = kids(mask)
    val = frozenset({bin(mask).count("1")}) if not ks else frozenset().union(*map(e, ks))
    e_cache[mask] = val
    return val


print("== witness A: uniform parity, differing sizes ==")
for mask in range(1 << 15):
    if safe(mask) and bin(mask).count("1") == 5 and e(mask) == frozenset({8, 10}):
        print(f"  S = {name(mask)}  |S| = 5  E(S) = {sorted(e(mask))}  G(S) = {g(mask)}  "
              f"formula (8-5)%2 = {(8 - 5) % 2}, (10-5)%2 = {(10 - 5) % 2}")
        break

print()
print("== witness B: uniform parity {6,8,10}, G(S) vs formula ==")
for mask in range(1 << 15):
    if safe(mask) and e(mask) == frozenset({6, 8, 10}):
        print(f"  S = {name(mask)}  |S| = {bin(mask).count('1')}  E(S) = {sorted(e(mask))}  "
              f"G(S) = {g(mask)}  formula = {(6 - bin(mask).count('1')) % 2}")
        break

print()
print("== witness C: mixed parity E(S) but G(S) <= 1 (K1298 note) ==")
for mask in range(1 << 15):
    if safe(mask) and bin(mask).count("1") == 6 and len({m % 2 for m in e(mask)}) == 2 and g(mask) <= 1:
        print(f"  S = {name(mask)}  E(S) = {sorted(e(mask))}  G(S) = {g(mask)}")
        break

print()
print("== witness D: mixed parity E(S) and G(S) >= 2 ==")
for mask in range(1 << 15):
    if safe(mask) and bin(mask).count("1") == 6 and len({m % 2 for m in e(mask)}) == 2 and g(mask) >= 2:
        print(f"  S = {name(mask)}  E(S) = {sorted(e(mask))}  G(S) = {g(mask)}")
        break
