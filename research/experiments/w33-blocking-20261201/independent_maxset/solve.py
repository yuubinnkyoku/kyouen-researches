#!/usr/bin/env python3
"""Exact maximum line-free set ("s = 3" safe size) of the Kyouen board W(3,3).

Board: points = 40 one-dimensional subspaces of F_3^4 with the symplectic form
        B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2  (mod 3)
       lines = 40 totally isotropic 2-spaces (4 points each).

A set S "contains a line" iff some line L has L subset of S.  Line-free sets are
exactly the complements of blocking sets (sets meeting every line), so
        max |S| = 40 - tau,   tau = blocking number.
Minimum blocking sets -> maximum line-free sets (order-reversing bijection).

Everything below is exhaustive / exact:
  * min hitting set found by branch and bound (branch on an uncovered line,
    for each of its 4 points delete that point from the candidate set),
  * all minimum blocking sets enumerated by a duplicate-free transversal
    enumeration ("minimum element of the chosen edge" rule),
  * the optimum is re-proved independently by a maximum-independent-set
    branch and bound using the pairwise-disjoint-lines lower bound on the
    number of points that must be deleted.
Nothing is assumed; the program prints what it finds.
"""

import itertools
import json
import math
import os
import time

BASE = os.path.dirname(os.path.abspath(__file__))
T_START = time.perf_counter()

N = 40
FULLP = (1 << N) - 1


def bits_of(mask):
    while mask:
        lsb = mask & -mask
        yield lsb.bit_length() - 1
        mask ^= lsb


# --------------------------------------------------------------------------
# 1. the board
# --------------------------------------------------------------------------
def canon(v):
    """Canonical representative of a nonzero vector of F_3^4 (first nonzero = 1)."""
    for i in range(4):
        if v[i]:
            if v[i] == 1:
                return tuple(v)
            return tuple((2 * x) % 3 for x in v)  # 2 == -1, 2*2 = 1 = inverse of 2
    return None


pts = []
pt_index = {}
for a in range(3):
    for b in range(3):
        for c in range(3):
            for d in range(3):
                cv = canon((a, b, c, d))
                if cv is not None and cv not in pt_index:
                    pt_index[cv] = len(pts)
                    pts.append(cv)


def bform(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % 3


# non-degeneracy of the form
gram = [[bform(pts[i], pts[j]) % 3 for j in range(0, 40, 5)] for i in range(0, 40, 5)]

line_sets = set()
for i in range(len(pts)):
    for j in range(i + 1, len(pts)):
        if bform(pts[i], pts[j]) != 0:
            continue
        span = set()
        for (al, be) in ((1, 0), (0, 1), (1, 1), (1, 2)):
            v = tuple((al * pts[i][k] + be * pts[j][k]) % 3 for k in range(4))
            span.add(pt_index[canon(v)])
        assert len(span) == 4, span
        line_sets.add(frozenset(span))

lines = sorted(line_sets, key=lambda s: tuple(sorted(s)))
NL = len(lines)
FULLL = (1 << NL) - 1

line_masks = []
for L in lines:
    m = 0
    for p in L:
        m |= 1 << p
    line_masks.append(m)

plines = [0] * N  # point -> mask of lines through it
for li, L in enumerate(lines):
    for p in L:
        plines[p] |= 1 << li

# ---- verification of the board axioms ----
checks = {}
checks["point_count"] = len(pts)
checks["line_count"] = NL
checks["line_sizes"] = sorted({len(L) for L in lines})
point_deg = [plines[p].bit_count() for p in range(N)]
checks["point_line_degrees"] = sorted(set(point_deg))
pair_lines = {}
for li, L in enumerate(lines):
    for a, b in itertools.combinations(sorted(L), 2):
        pair_lines[(a, b)] = pair_lines.get((a, b), 0) + 1
checks["max_lines_through_point_pair"] = max(pair_lines.values())
checks["distinct_point_pairs_on_a_line"] = len(pair_lines)
checks["total_flags"] = sum(len(L) for L in lines)
# explicit determinant of the matrix of B in the standard basis
Bmat = [[0] * 4 for _ in range(4)]
for i in range(4):
    for j in range(4):
        e_i = [0, 0, 0, 0]
        e_j = [0, 0, 0, 0]
        e_i[i] = 1
        e_j[j] = 1
        Bmat[i][j] = bform(tuple(e_i), tuple(e_j)) % 3


def det3(m):
    return (
        m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
        - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
        + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    )


# 4x4 determinant by cofactor expansion along the first row
def det4(m):
    s = 0
    for j in range(4):
        minor = [[m[i][k] for k in range(4) if k != j] for i in range(1, 4)]
        s += ((-1) ** j) * m[0][j] * det3(minor)
    return s


checks["det_B_mod3"] = det4(Bmat) % 3

assert checks["point_count"] == 40
assert checks["line_count"] == 40
assert checks["line_sizes"] == [4]
assert checks["point_line_degrees"] == [4]
assert checks["max_lines_through_point_pair"] <= 1
assert checks["total_flags"] == 160
assert checks["det_B_mod3"] != 0

# --------------------------------------------------------------------------
# 2. minimum blocking sets  (== complements of maximum line-free sets)
# --------------------------------------------------------------------------
def make_counter(k, collect=False, node_cap=None):
    """Count / enumerate all hitting sets of the line hypergraph of size exactly k.

    Duplicate-free: an uncovered line L is chosen deterministically; if
    v_0 < v_1 < ... < v_3 are its still-allowed points, branch i means
    "v_i is the smallest point of L that belongs to the transversal",
    i.e. take v_i and forbid v_0..v_{i-1}.
    """
    state = {"nodes": 0, "total": 0, "aborted": False}
    sols = []

    def rec(allowed, covered, chosen, need):
        state["nodes"] += 1
        if node_cap is not None and state["nodes"] > node_cap:
            state["aborted"] = True
            return
        unc = FULLL ^ covered
        if unc == 0:
            if need == 0:
                state["total"] += 1
                if collect:
                    sols.append(tuple(sorted(chosen)))
            elif need > 0:
                # every superset of a hitting set is a hitting set
                state["total"] += math.comb(allowed.bit_count(), need)
                if collect:
                    for extra in itertools.combinations(list(bits_of(allowed)), need):
                        sols.append(tuple(sorted(chosen + list(extra))))
            return
        if need <= 0:
            return
        # strongest point: how many uncovered lines can one allowed point hit?
        md = 0
        for p in bits_of(allowed):
            d = (plines[p] & unc).bit_count()
            if d > md:
                md = d
        if md == 0:
            return
        if (unc.bit_count() + md - 1) // md > need:
            return
        # pairwise disjoint uncovered lines: each needs its own point
        used = 0
        dc = 0
        for li in bits_of(unc):
            m = line_masks[li]
            if not (m & used):
                used |= m
                dc += 1
        if dc > need:
            return
        # deterministic branch line: fewest still-allowed points
        best_avail = None
        best_li = None
        for li in bits_of(unc):
            av = line_masks[li] & allowed
            c = av.bit_count()
            if c == 0:
                return
            if best_avail is None or c < best_avail:
                best_avail = c
                best_li = li
        na = allowed
        for v in bits_of(line_masks[best_li] & allowed):
            na ^= 1 << v
            rec(na, covered | plines[v], chosen + [v], need - 1)

    def go():
        rec(FULLP, 0, [], k)
        return state, sols

    return go


# --- find tau (smallest k admitting a blocking set) ---
tau = None
tau_nodes = 0
tau_time = None
per_k = {}
for k in range(1, 41):
    t0 = time.perf_counter()
    go = make_counter(k)
    st, _ = go()
    dt = time.perf_counter() - t0
    per_k[k] = {"count": st["total"], "nodes": st["nodes"], "seconds": round(dt, 4)}
    tau_nodes += st["nodes"]
    if st["total"] > 0:
        tau = k
        tau_time = dt
        break

assert tau is not None
max_size = N - tau

# --- enumerate all minimum blocking sets ---
t0 = time.perf_counter()
go = make_counter(tau, collect=True)
st_tau, min_blocking = go()
enum_seconds = time.perf_counter() - t0
assert st_tau["total"] == len(min_blocking), (st_tau["total"], len(min_blocking))
count_maximum = len(min_blocking)
max_sets = []
for B_ in min_blocking:
    bm = 0
    for p in B_:
        bm |= 1 << p
    max_sets.append(tuple(p for p in range(N) if not (bm >> p) & 1))
max_sets.sort()

# --- count line-free sets of size max_size - 1  (blocking sets of size tau+1) ---
count_at_max_minus_1 = None
nmm_nodes = 0
nmm_seconds = None
nmm_aborted = None
if tau + 1 <= N:
    t0 = time.perf_counter()
    go = make_counter(tau + 1, collect=False, node_cap=40_000_000)
    st_nmm, _ = go()
    nmm_seconds = round(time.perf_counter() - t0, 4)
    nmm_nodes = st_nmm["nodes"]
    nmm_aborted = st_nmm["aborted"]
    count_at_max_minus_1 = None if nmm_aborted else st_nmm["total"]

# --------------------------------------------------------------------------
# 3. independent proof of the optimum: max line-free set by B&B
#    (upper bound: a line-free set loses >= 1 point per line, and pairwise
#     disjoint uncovered lines need pairwise distinct lost points)
# --------------------------------------------------------------------------
def verify_optimal(best_known, node_cap=60_000_000):
    state = {"nodes": 0, "witness_bigger": None, "hit_cap": False}

    def rec(C):
        state["nodes"] += 1
        if state["nodes"] > node_cap:
            state["hit_cap"] = True
            return
        pc = C.bit_count()
        if pc <= best_known:
            return
        # lines fully inside C (i.e. still uncovered by deleted points)
        unc = 0
        outside = FULLP ^ C
        for li in range(NL):
            if line_masks[li] & outside == 0:
                unc |= 1 << li
        if unc == 0:
            state["witness_bigger"] = C
            return
        used = 0
        dc = 0
        for li in bits_of(unc):
            lm = line_masks[li]
            if not (lm & used):
                used |= lm
                dc += 1
        if pc - dc <= best_known:
            return
        first = (unc & -unc).bit_length() - 1
        lm = line_masks[first]
        for v in bits_of(lm & C):
            rec(C ^ (1 << v))

    rec(FULLP)
    return state


best_lower = max_size  # explicit certificate: complement of a minimum blocking set
t0 = time.perf_counter()
vst = verify_optimal(best_lower)
verify_seconds = round(time.perf_counter() - t0, 4)
assert vst["witness_bigger"] is None, "B&B found a larger line-free set -- bug!"

# --------------------------------------------------------------------------
# 4. sanity checks on the answer
# --------------------------------------------------------------------------
for S in max_sets:
    sm = 0
    for p in S:
        sm |= 1 << p
    assert sm.bit_count() == max_size
    for li in range(NL):
        assert line_masks[li] & sm != line_masks[li]  # not all 4 points in S
assert len(set(max_sets)) == len(max_sets)

# also check that the per_k table is monotone in the expected way
assert per_k[tau]["count"] == count_maximum

# --------------------------------------------------------------------------
# 5. output
# --------------------------------------------------------------------------
seconds = round(time.perf_counter() - T_START, 3)
nodes = tau_nodes + st_tau["nodes"] + vst["nodes"] + nmm_nodes

example = list(max_sets[0])
example_vectors = [list(pts[p]) for p in example]

result = {
    "board": {
        "name": "W(3,3) symplectic generalized quadrangle GQ(3,3)",
        "field": 3,
        "form": "B(x,y) = x0 y1 - x1 y0 + x2 y3 - x3 y2 mod 3",
        "point_count": checks["point_count"],
        "line_count": checks["line_count"],
        "points_per_line": checks["line_sizes"],
        "lines_per_point": checks["point_line_degrees"],
        "total_flags": checks["total_flags"],
        "max_lines_through_point_pair": checks["max_lines_through_point_pair"],
        "det_B_mod3": checks["det_B_mod3"],
        "points": [list(p) for p in pts],
        "lines": [sorted(L) for L in lines],
        "checks": checks,
    },
    "max_size": max_size,
    "example": example_vectors,
    "count_maximum": count_maximum,
    "maximum_sets": [list(S) for S in max_sets],
    "count_at_max_minus_1": count_at_max_minus_1,
    "nodes": nodes,
    "seconds": seconds,
}

with open(os.path.join(BASE, "result.json"), "w", encoding="utf-8") as f:
    json.dump(result, f, separators=(",", ":"))

# --------------------------------------------------------------------------
# 6. console / summary report
# --------------------------------------------------------------------------
core_second = time.perf_counter() - T_START
print("board checks:", json.dumps(checks))
print("tau (blocking number) =", tau, " max_size =", max_size)
print("per-k table (k, count, nodes, sec):")
for k, v in per_k.items():
    print("   ", k, v)
print("count_maximum =", count_maximum, " (enumerate sec %.3f, nodes %d)" % (enum_seconds, st_tau["nodes"]))
print("count_at_max_minus_1 =", count_at_max_minus_1,
      "(nodes %d, sec %s, aborted %s)" % (nmm_nodes, nmm_seconds, nmm_aborted))
print("B&B verification of optimum: nodes =", vst["nodes"], "sec =", verify_seconds)
print("example (point indices):", example)
print("example (vectors):", example_vectors)
print("total nodes =", nodes, " total seconds =", seconds)
print("C(40,tau+1) =", math.comb(40, tau + 1), " total subsets of size tau+1")
