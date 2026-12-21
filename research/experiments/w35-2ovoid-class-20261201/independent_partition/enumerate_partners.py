"""Bounded enumeration of the 2-ovoids S2 disjoint from the stored S1.

For every S2 found (up to a cap), S3 = complement(S1 u S2) is automatically a
2-ovoid (each line holds exactly 4 points outside S1 and exactly 2 of them are in
S2, so the other 2 lie in S3); this is re-verified here for every recorded
solution.  Each of S2 and S3 is classified by the exact integer invariant

    (vertex-degree histogram, pair common-neighbour histogram)

of its induced collinearity graph.  That invariant is isomorphism-invariant, so a
difference proves the two parts lie in different Sp(4,5)-orbits on 2-ovoids.

Purpose: the task asks whether the partition members sit in the same or in
different orbits.  One partition alone gives one data point; the enumeration shows
which invariant pairs actually occur.  Bounded (solutions / seconds), so it is a
census of a prefix of the solution set, not a complete classification.
"""

from __future__ import annotations

import json
import time
from collections import Counter
from itertools import combinations
from pathlib import Path

T0 = time.perf_counter()
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
SRC = REPO / "research/experiments/cis-constant-intersection-20261201/output/w35_ovoid.json"

P = 5
MAX_SOLUTIONS = 400
TIME_CAP_S = 20.0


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
NBR = [[q for q in range(NP) if q != p and B(POINTS[p], POINTS[q]) == 0] for p in range(NP)]
assert all(len(x) == 30 for x in NBR)
NBR_MASK = [sum(1 << q for q in nbr) for nbr in NBR]

S1 = sorted(json.loads(SRC.read_text(encoding="utf-8"))["points"])
S1_mask = sum(1 << p for p in S1)
assert S1_mask.bit_count() == 52
assert all((LINE_MASK[L] & S1_mask).bit_count() == 2 for L in range(NL))


def signature(mask):
    """Exact integer isomorphism invariant of the induced collinearity graph."""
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
    d = {str(k): v for k, v in deg}
    c = {str(k): v for k, v in cn}
    return json.dumps({"degrees": d, "common_neighbours": c}, sort_keys=True)


S1_sig = signature(S1_mask)
print(f"S1 invariant class: {fmt(S1_sig)}")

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
assert all(m.bit_count() == 4 for m in masks0)


def propagate(cnts, masks, inm):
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
deadline = T0 + TIME_CAP_S + 30.0  # leave room for the board build


def dfs(cnts, masks, inm):
    global nodes
    if len(solutions) >= MAX_SOLUTIONS:
        return
    nodes += 1
    if (nodes & 255) == 0 and time.perf_counter() > deadline:
        return
    inm2 = propagate(cnts, masks, inm)
    if inm2 is None:
        return
    bestL, bestpc = -1, 99
    for L in range(NL):
        if cnts[L] < 2:
            pc = masks[L].bit_count()
            if pc < bestpc:
                bestL, bestpc = L, pc
    if bestL < 0:
        solutions.append(inm2)
        return
    free = [i for i in range(n) if (masks[bestL] >> i) & 1]
    k = 2 - cnts[bestL]
    for sub in combinations(free, k):
        cnts2 = cnts[:]
        masks2 = masks[:]
        inm3 = inm2
        for p in sub:
            b = 1 << p
            inm3 |= b
            for L2 in inc[p]:
                if masks2[L2] & b:
                    masks2[L2] &= ~b
                    cnts2[L2] += 1
        dfs(cnts2, masks2, inm3)
        if len(solutions) >= MAX_SOLUTIONS:
            return


dfs([0] * NL, masks0[:], 0)
print(f"enumerated {len(solutions)} solutions of S2 in {time.perf_counter() - T0:.2f}s "
      f"({nodes} nodes, caps {MAX_SOLUTIONS} sols / {TIME_CAP_S}s)")

ALL = (1 << NP) - 1
S1_sig_text = fmt(S1_sig)
pairs = Counter()
class_count = Counter()
rows = []
for sol in solutions:
    m2 = 0
    for i in range(n):
        if (sol >> i) & 1:
            m2 |= 1 << comp[i]
    m3 = ALL & ~S1_mask & ~m2
    h2 = Counter((LINE_MASK[L] & m2).bit_count() for L in range(NL))
    h3 = Counter((LINE_MASK[L] & m3).bit_count() for L in range(NL))
    assert dict(h2) == {2: 156} and m2.bit_count() == 52, h2
    assert dict(h3) == {2: 156} and m3.bit_count() == 52, h3
    s2, s3 = signature(m2), signature(m3)
    pairs[(fmt(s2), fmt(s3))] += 1
    class_count[fmt(s2)] += 1
    if len(rows) < 6:
        rows.append({"S2_class": fmt(s2), "S3_class": fmt(s3),
                     "S2_class_equals_S1": fmt(s2) == S1_sig_text,
                     "S3_class_equals_S1": fmt(s3) == S1_sig_text})
print(f"distinct S2 classes: {len(class_count)}")
for k, v in class_count.items():
    print(f"  {v:5d} x S2 class {k}")
print("distinct (S2,S3) class pairs:")
for (a, b), v in pairs.items():
    tag = "  <-- all three parts S1-class" if a == b == S1_sig_text else ""
    print(f"  {v:5d} x\n        S2 {a}\n        S3 {b}{tag}")

out = {
    "s1_class": S1_sig_text,
    "solutions_enumerated": len(solutions),
    "nodes": nodes,
    "caps": {"max_solutions": MAX_SOLUTIONS, "time_cap_s": TIME_CAP_S},
    "s2_class_counts": {k: v for k, v in class_count.items()},
    "s2_s3_class_pair_counts": [{"S2": a, "S3": b, "count": v} for (a, b), v in pairs.items()],
    "all_solutions_verified_as_2ovoids": True,
    "first_rows": rows,
    "seconds": round(time.perf_counter() - T0, 3),
}
(HERE / "partners.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
print(f"wrote partners.json ({out['seconds']}s)")
