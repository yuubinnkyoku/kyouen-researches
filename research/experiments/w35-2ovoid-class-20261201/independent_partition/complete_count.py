"""Complete census of the 2-ovoids S2 disjoint from the stored S1, by a second,
structurally different exact search.

enumerate_partners.py branches over the 2-subsets of the remaining candidates of a
line; here we branch over a single point (IN / OUT) and let unit propagation do the
rest.  Same constraint system, different search tree, both complete.  Agreement of
the solution counts is therefore a real cross-check of exhaustiveness.

Also records, for every solution, the invariant class of S2 and of the forced
complement S3 = complement(S1 u S2).
"""

from __future__ import annotations

import json
import sys
import time
from collections import Counter
from itertools import combinations
from pathlib import Path

T0 = time.perf_counter()
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
SRC = REPO / "research/experiments/cis-constant-intersection-20261201/output/w35_ovoid.json"

# optional: python complete_count.py <start.json> <out.json>
# <start.json> must hold a "points" list of a verified 2-ovoid; the default start is
# the stored S1.
START_PATH = Path(sys.argv[1]) if len(sys.argv) > 1 else SRC
OUT_PATH = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / "complete_count.json"

P = 5
TIME_CAP_S = 90.0
NODE_CAP = 3_000_000


def B(u, v):
    return (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % P


def canon(v):
    for c in v:
        if c % P:
            inv = pow(c, -1, P)
            return tuple((inv * x) % P for x in v)
    raise ValueError


POINTS = sorted(
    {
        canon((a, b, c, d))
        for a in range(P)
        for b in range(P)
        for c in range(P)
        for d in range(P)
        if (a, b, c, d) != (0, 0, 0, 0)
    }
)
NP = len(POINTS)
PIDX = {p: i for i, p in enumerate(POINTS)}
LINE_SET = set()
for i in range(NP):
    for j in range(i + 1, NP):
        if B(POINTS[i], POINTS[j]) != 0:
            continue
        LINE_SET.add(
            frozenset(
                PIDX[canon(tuple((a * POINTS[i][k] + b * POINTS[j][k]) % P for k in range(4)))]
                for a in range(P)
                for b in range(P)
                if (a, b) != (0, 0)
            )
        )
LINES = sorted(LINE_SET, key=sorted)
NL = len(LINES)
assert NL == 156
LINE_MASK = [sum(1 << q for q in L) for L in LINES]
NBR_MASK = [
    sum(1 << q for q in range(NP) if q != p and B(POINTS[p], POINTS[q]) == 0) for p in range(NP)
]
assert all(m.bit_count() == 30 for m in NBR_MASK)

S1 = sorted(json.loads(START_PATH.read_text(encoding="utf-8"))["points"])
S1_mask = sum(1 << p for p in S1)
assert S1_mask.bit_count() == 52
assert all((LINE_MASK[L] & S1_mask).bit_count() == 2 for L in range(NL))
print(f"start 2-ovoid: {START_PATH}  ({S1_mask.bit_count()} points, verified 2-ovoid)")

comp = [p for p in range(NP) if not (S1_mask >> p) & 1]
n = len(comp)
local = [-1] * NP
for i, p in enumerate(comp):
    local[p] = i
inc = [[] for _ in range(n)]
masks0 = []
for L in range(NL):
    m = 0
    for p in LINES[L]:
        li = local[p]
        if li < 0:
            continue
        m |= 1 << li
        inc[li].append(L)
    masks0.append(m)
assert all(m.bit_count() == 4 for m in masks0), "every line must leave exactly 4 candidates"


def propagate(cnts, masks, inm):
    """Unit propagation on the copied state; returns the IN mask or None on conflict."""
    while True:
        changed = False
        for L in range(NL):
            c = cnts[L]
            m = masks[L]
            pc = m.bit_count()
            if c > 2 or c + pc < 2:
                return None
            if pc == 0:
                continue
            if c == 2 or pc == 2 - c:
                mm = m
                if c == 2:
                    while mm:
                        b = mm & -mm
                        mm ^= b
                        for L2 in inc[b.bit_length() - 1]:
                            if masks[L2] & b:
                                masks[L2] &= ~b
                else:
                    while mm:
                        b = mm & -mm
                        mm ^= b
                        p = b.bit_length() - 1
                        inm |= b
                        for L2 in inc[p]:
                            if masks[L2] & b:
                                masks[L2] &= ~b
                                cnts[L2] += 1
                changed = True
        if not changed:
            return inm


solutions = []
nodes = 0
stopped = [False]
deadline = T0 + TIME_CAP_S


def dfs(cnts, masks, inm):
    global nodes
    nodes += 1
    if (nodes & 255) == 0:
        if time.perf_counter() > deadline or nodes > NODE_CAP:
            stopped[0] = True
            return
    inm2 = propagate(cnts, masks, inm)
    if inm2 is None:
        return
    # most constrained line, then a single point of it: branch IN / OUT
    bestL, bestpc = -1, 99
    for L in range(NL):
        if cnts[L] < 2:
            pc = masks[L].bit_count()
            if pc < bestpc:
                bestL, bestpc = L, pc
    if bestL < 0:
        solutions.append(inm2)
        return
    p = (masks[bestL] & -masks[bestL]).bit_length() - 1
    b = 1 << p
    # branch 1: p IN
    c2 = cnts[:]
    m2 = masks[:]
    for L2 in inc[p]:
        if m2[L2] & b:
            m2[L2] &= ~b
            c2[L2] += 1
    dfs(c2, m2, inm2 | b)
    if stopped[0]:
        return
    # branch 2: p OUT
    c3 = cnts[:]
    m3 = masks[:]
    for L2 in inc[p]:
        if m3[L2] & b:
            m3[L2] &= ~b
    dfs(c3, m3, inm2)
    if stopped[0]:
        return


dfs([0] * NL, masks0[:], 0)
complete = not stopped[0]
print(f"point-branching search: {len(solutions)} solutions, {nodes} nodes, "
      f"complete={complete}  [{time.perf_counter() - T0:.2f}s]")


def signature(mask):
    pts = [i for i in range(NP) if (mask >> i) & 1]
    deg = Counter((mask & NBR_MASK[p]).bit_count() for p in pts)
    cn = Counter()
    for u, v in combinations(pts, 2):
        cn[(mask & NBR_MASK[u] & NBR_MASK[v]).bit_count()] += 1
    return (
        tuple(sorted(deg.items())),
        tuple(sorted(cn.items())),
    )


def fmt(sig):
    deg, cn = sig
    return json.dumps(
        {"degrees": {str(k): v for k, v in deg}, "common_neighbours": {str(k): v for k, v in cn}},
        sort_keys=True,
    )


S1_sig = signature(S1_mask)
ALL = (1 << NP) - 1
sol_set = []
class_pairs = Counter()
sol_classes = []
for idx, sol in enumerate(solutions):
    m2 = 0
    for i in range(n):
        if (sol >> i) & 1:
            m2 |= 1 << comp[i]
    m3 = ALL & ~S1_mask & ~m2
    assert (m2 & S1_mask) == 0
    assert all((LINE_MASK[L] & m2).bit_count() == 2 for L in range(NL))
    assert all((LINE_MASK[L] & m3).bit_count() == 2 for L in range(NL))
    s2, s3 = signature(m2), signature(m3)
    class_pairs[(fmt(s2), fmt(s3))] += 1
    sol_classes.append({"index": idx, "S2_class": fmt(s2), "S3_class": fmt(s3),
                        "S2_equals_start_class": fmt(s2) == fmt(S1_sig)})
    sol_set.append(sorted(comp[i] for i in range(n) if (sol >> i) & 1))

assert len({tuple(s) for s in sol_set}) == len(sol_set), "duplicate solutions reported"

out = {
    "method": "single-point IN/OUT branching with unit propagation (complete search)",
    "start_ovoid_file": str(START_PATH.relative_to(REPO)) if START_PATH.is_absolute() else str(START_PATH),
    "start_ovoid": S1,
    "disjoint_partners_found": len(solutions),
    "complete": complete,
    "nodes": nodes,
    "s1_class": fmt(S1_sig),
    "s2_s3_class_pairs": [{"S2": a, "S3": b, "count": v} for (a, b), v in class_pairs.items()],
    "solution_classes": sol_classes,
    "all_parts_verified_as_2ovoids": True,
    "solutions": sol_set,
    "seconds": round(time.perf_counter() - T0, 3),
}
Path(OUT_PATH).write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
print(f"wrote {OUT_PATH} ({out['seconds']}s)")
for (a, b), v in class_pairs.items():
    print(f"  {v} x\n    S2 {a}\n    S3 {b}")
