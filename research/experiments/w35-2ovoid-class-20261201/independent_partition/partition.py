"""Independent verification of the 3-way partition of W(3,5) = GQ(5,5) into 2-ovoids.

Target (Bamberg--Law--Penttila, Combinatorica 29 (2009), Cor. 5.2): for odd q the
point set of W(3,q) splits into (q+1)/2 disjoint 2-ovoids; for q = 5 that is three
disjoint 52-point 2-ovoids covering all 156 points.

Board (from the task statement, rebuilt here from raw field arithmetic):
  points = 1-dimensional subspaces of F_5^4          (156 of them)
  B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2   (mod 5)   (alternating bilinear form)
  lines  = totally isotropic 2-dimensional subspaces  (156 of them, 6 points each)
A 2-ovoid is a point set meeting every line in exactly 2 points.

Nothing is imported from the other experiments; the only external input is the
stored 2-ovoid S1 (a list of 52 point indices) at
  research/experiments/cis-constant-intersection-20261201/output/w35_ovoid.json
which is itself re-verified here from scratch.

S2 is found by an exact DFS with unit propagation on the 104 points outside S1.
Every line already carries 2 points of S1, so on the complement each line has
exactly 4 allowed points and S2 must take exactly 2 of them -- a very tight
constraint.  S3 is then simply the remaining 52 points (no search), and is
verified to be a 2-ovoid as well.
"""

from __future__ import annotations

import json
import time
from collections import Counter
from itertools import combinations
from pathlib import Path

import numpy as np

T0 = time.perf_counter()

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
SRC = (
    REPO
    / "research"
    / "experiments"
    / "cis-constant-intersection-20261201"
    / "output"
    / "w35_ovoid.json"
)

P = 5
DFS_LIMIT_S = 180.0


# --------------------------------------------------------------- field helpers
def canon(v):
    """Scale v so that its first non-zero coordinate is 1 (mod 5)."""
    for i in range(4):
        x = v[i] % P
        if x:
            inv = pow(x, -1, P)
            return tuple((inv * c) % P for c in v)
    raise ValueError("zero vector")


def bform(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % P


def vadd(a, b):
    return tuple((x + y) % P for x, y in zip(a, b))


def smul(c, a):
    return tuple((c * x) % P for x in a)


# ------------------------------------------------------------------ build board
print("== building W(3,5)")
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
assert NP == 156, NP

# every pair of orthogonal points spans a totally isotropic 2-space
LINE_SET = set()
for i in range(NP):
    pi = POINTS[i]
    for j in range(i + 1, NP):
        if bform(pi, POINTS[j]) != 0:
            continue
        span = frozenset(
            PIDX[canon(vadd(smul(a, pi), smul(b, POINTS[j])))]
            for a in range(P)
            for b in range(P)
            if (a, b) != (0, 0)
        )
        LINE_SET.add(span)
LINES = sorted(LINE_SET, key=sorted)
NL = len(LINES)
print(f"   {NP} points, {NL} lines")

LINE_MASK = [sum(1 << q for q in L) for L in LINES]
PERP = [0] * NP
for i in range(NP):
    m = 0
    for j in range(NP):
        if i != j and bform(POINTS[i], POINTS[j]) == 0:
            m |= 1 << j
    PERP[i] = m

# ------------------------------------------------------------- verify the board
board = {"points": NP, "lines": NL, "index_convention": "sorted canonical reps (first non-zero coord = 1)"}
assert NL == 156
board["lines_per_point"] = sorted({sum(1 for L in LINES if p in L) for p in range(NP)})
board["points_per_line"] = sorted({len(L) for L in LINES})
assert board["points_per_line"] == [6]
assert board["lines_per_point"] == [6]

# every line totally isotropic
tot = True
for L in LINES:
    pts = sorted(L)
    for a in range(len(pts)):
        for b in range(a + 1, len(pts)):
            if bform(POINTS[pts[a]], POINTS[pts[b]]) != 0:
                tot = False
board["all_lines_totally_isotropic"] = tot
assert tot

# orthogonal pair count and pair-uniqueness of lines
coll_pairs = sum(1 for i in range(NP) for j in range(i + 1, NP) if bform(POINTS[i], POINTS[j]) == 0)
board["orthogonal_point_pairs"] = coll_pairs
assert coll_pairs == NL * 15 == 2340, coll_pairs
board["non_orthogonal_point_pairs"] = NP * (NP - 1) // 2 - coll_pairs

pair_on = {}
for li, L in enumerate(LINES):
    for pr in combinations(sorted(L), 2):
        pair_on[pr] = li
board["two_points_on_exactly_one_line"] = len(pair_on) == coll_pairs

meet = Counter()
for a in range(NL):
    for b in range(a + 1, NL):
        meet[len(LINES[a] & LINES[b])] += 1
board["line_meet_histogram"] = {str(k): v for k, v in sorted(meet.items())}
board["two_lines_meet_in_at_most_one_point"] = max(meet) <= 1
assert board["two_points_on_exactly_one_line"]
assert board["two_lines_meet_in_at_most_one_point"]
board["collinearity_degree"] = sorted({PERP[i].bit_count() for i in range(NP)})
assert board["collinearity_degree"] == [30]
print(f"   board verified: 156 points, 156 lines, 6/line, 6 lines/point, "
      f"{coll_pairs} collinear pairs, max line meet 1")


# ------------------------------------------------------------------ S1 handling
def line_hist(mask):
    return dict(sorted(Counter((LINE_MASK[L] & mask).bit_count() for L in range(NL)).items()))


def is_2ovoid(mask):
    return mask.bit_count() == 52 and all((LINE_MASK[L] & mask).bit_count() == 2 for L in range(NL))


stored = json.loads(SRC.read_text(encoding="utf-8"))
S1_list = sorted(stored["points"])
S1_mask = sum(1 << p for p in S1_list)
print(f"== S1 loaded: {len(S1_list)} indices, stored histogram {stored['histogram']}")
assert len(S1_list) == 52 == len(set(S1_list))
assert all(0 <= p < NP for p in S1_list)
assert is_2ovoid(S1_mask), "stored S1 is not a 2-ovoid"
print("   S1 verified as a 2-ovoid:", line_hist(S1_mask))


# ------------------------------------------------------- exact DFS for S2 in C
def find_S2(comp_points, limit_s=DFS_LIMIT_S):
    """Exact DFS with unit propagation: S2 subset of comp_points with 2 per line."""
    n = len(comp_points)
    local = [-1] * NP
    for i, p in enumerate(comp_points):
        local[p] = i
    inc = [[] for _ in range(n)]
    masks0 = []
    for L in range(NL):
        m = 0
        for p in LINES[L]:
            li = local[p]
            if li < 0:  # in S1, hence excluded from S2
                continue
            m |= 1 << li
            inc[li].append(L)
        masks0.append(m)
    assert all(m.bit_count() == 4 for m in masks0), "each line must give 4 candidates"

    nodes = 0
    deadline = time.perf_counter() + limit_s
    timeout = [False]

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
                    if c == 2:  # line full: remaining candidates are OUT
                        while mm:
                            b = mm & -mm
                            mm ^= b
                            for L2 in inc[b.bit_length() - 1]:
                                if masks[L2] & b:
                                    masks[L2] &= ~b
                    else:  # every remaining candidate must be IN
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

    def dfs(cnts, masks, inm):
        nonlocal nodes
        nodes += 1
        if (nodes & 1023) == 0 and time.perf_counter() > deadline:
            timeout[0] = True
            return None
        inm2 = propagate(cnts, masks, inm)
        if inm2 is None:
            return None
        bestL, bestpc = -1, 99
        for L in range(NL):
            if cnts[L] < 2:
                pc = masks[L].bit_count()
                if pc < bestpc:
                    bestL, bestpc = L, pc
                    if pc == 2 - cnts[L]:
                        break
        if bestL < 0:
            return inm2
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
            r = dfs(cnts2, masks2, inm3)
            if r is not None:
                return r
            if timeout[0]:
                return None
        return None

    t = time.perf_counter()
    sol = dfs([0] * NL, masks0[:], 0)
    elapsed = time.perf_counter() - t
    if sol is None:
        return None, {"nodes": nodes, "seconds": round(elapsed, 3),
                      "timeout": timeout[0], "exhausted": not timeout[0]}
    return [comp_points[i] for i in range(n) if (sol >> i) & 1], {
        "nodes": nodes,
        "seconds": round(elapsed, 3),
        "timeout": timeout[0],
    }


comp = [p for p in range(NP) if not (S1_mask >> p) & 1]
print(f"== searching S2 inside the {len(comp)}-point complement of S1")
S2_list, dfs_info = find_S2(comp)
dfs_info["branching"] = "most-constrained line, branch over the 2-subsets of its remaining candidates"
print(f"   dfs: {dfs_info}")

S2_mask = 0
S2_found = False
if S2_list is not None:
    S2_list = sorted(S2_list)
    S2_mask = sum(1 << p for p in S2_list)
    S2_found = bool(len(S2_list) == 52 and S2_mask & S1_mask == 0 and is_2ovoid(S2_mask))
    print(f"   S2 found: {len(S2_list)} points, 2-ovoid={S2_found}, hist={line_hist(S2_mask)}")
else:
    S2_list = []

S3_list, S3_mask, S3_found = [], 0, False
if S2_found:
    rest = [p for p in range(NP) if not ((S1_mask | S2_mask) >> p) & 1]
    S3_list = sorted(rest)
    S3_mask = sum(1 << p for p in S3_list)
    S3_found = bool(len(rest) == 52 and is_2ovoid(S3_mask))
    print(f"   S3 (complement of S1 u S2): {len(rest)} points, 2-ovoid={S3_found}, "
          f"hist={line_hist(S3_mask)}")

cover = (
    S2_found
    and S3_found
    and (S1_mask & S2_mask) == 0
    and (S1_mask & S3_mask) == 0
    and (S2_mask & S3_mask) == 0
    and (S1_mask | S2_mask | S3_mask) == (1 << NP) - 1
)
print(f"== cover_verified (pairwise disjoint, 156 points covered): {cover}")

MASKS = {"S1": S1_mask, "S2": S2_mask if S2_found else 0, "S3": S3_mask if S3_found else 0}
LISTS = {"S1": S1_list, "S2": S2_list, "S3": S3_list}

line_histograms = {}
for name, m in MASKS.items():
    if name != "S1" and not m:
        line_histograms[name] = {}
        continue
    line_histograms[name] = {str(k): v for k, v in line_hist(m).items()}

# --------------------------------------------------- induced-graph invariants
import networkx as nx  # noqa: E402  (only for the WL hash helper)


def induced_stats(name, mask):
    pts = [i for i in range(NP) if (mask >> i) & 1]
    n = len(pts)
    if n == 0:
        return None
    adj = {p: [q for q in pts if q != p and (PERP[p] >> q) & 1] for p in pts}
    deg = Counter(len(adj[p]) for p in pts)
    edges = sum(len(adj[p]) for p in pts) // 2
    tri = 0
    for p in pts:
        nb = adj[p]
        for a in range(len(nb)):
            for b in range(a + 1, len(nb)):
                if (PERP[nb[a]] >> nb[b]) & 1:
                    tri += 1
    pairs = Counter()
    for u, v in combinations(pts, 2):
        pairs[(PERP[u] & PERP[v] & mask).bit_count()] += 1
    A = np.zeros((n, n), dtype=float)
    for i, p in enumerate(pts):
        for q in adj[p]:
            A[i, pts.index(q)] = 1.0
    spec = np.linalg.eigvalsh(A)
    G = nx.Graph()
    G.add_nodes_from(range(n))
    for i, p in enumerate(pts):
        for q in adj[p]:
            if p < q:
                G.add_edge(i, pts.index(q))
    wl = nx.weisfeiler_lehman_graph_hash(G, iterations=5)
    return {
        "vertices": n,
        "edges": edges,
        "triangles": tri,
        "degree_histogram": {str(k): v for k, v in sorted(deg.items())},
        "pair_common_neighbours": {str(k): v for k, v in sorted(pairs.items())},
        "spectrum": [round(float(x), 6) for x in spec],
        "wl_hash": wl,
        "is_regular": len(deg) == 1,
    }


print("== induced-graph invariants")
induced = {}
for name in ("S1", "S2", "S3"):
    if name != "S1" and not MASKS[name]:
        induced[name] = None
        continue
    induced[name] = induced_stats(name, MASKS[name])
    if induced[name]:
        st = induced[name]
        print(f"   {name}: v={st['vertices']} e={st['edges']} tri={st['triangles']} "
              f"deg={st['degree_histogram']} common-nb={st['pair_common_neighbours']}")

cmh = {}
for name in ("S1", "S2", "S3"):
    cmh[name] = induced[name]["pair_common_neighbours"] if induced[name] else {}
vertex_deg_hist = {name: (induced[name]["degree_histogram"] if induced[name] else {})
                   for name in ("S1", "S2", "S3")}

# ------------------------------------------------------ orbit comparison block
orbit = {}
names = [n for n in ("S1", "S2", "S3") if induced[n]]
if len(names) >= 2:
    base = induced[names[0]]
    same_deg = all(induced[n]["degree_histogram"] == base["degree_histogram"] for n in names)
    same_cn = all(induced[n]["pair_common_neighbours"] == base["pair_common_neighbours"] for n in names)
    same_tri = all(induced[n]["triangles"] == base["triangles"] for n in names)
    same_edges = all(induced[n]["edges"] == base["edges"] for n in names)
    maxspec = max(
        max(abs(a - b) for a, b in zip(induced[n]["spectrum"], base["spectrum"]))
        for n in names
    ) if all(len(induced[n]["spectrum"]) == len(base["spectrum"]) for n in names) else None
    same_spec = maxspec is not None and maxspec < 1e-9
    same_wl = all(induced[n]["wl_hash"] == base["wl_hash"] for n in names)
    orbit = {
        "parts_compared": names,
        "same_edges": same_edges,
        "same_degree_histogram": same_deg,
        "same_pair_common_neighbour_histogram": same_cn,
        "same_triangle_count": same_tri,
        "same_adjacency_spectrum": same_spec,
        "max_spectrum_deviation": None if maxspec is None else round(maxspec, 9),
        "same_weisfeiler_lehman_hash": same_wl,
        "invariants_all_agree": bool(same_deg and same_cn and same_tri and same_edges and same_spec and same_wl),
        "interpretation": (
            "all computed isomorphism invariants agree, so the parts are consistent with lying in "
            "one Sp(4,5)-orbit (not a proof)"
            if (same_deg and same_cn and same_tri and same_edges and same_spec)
            else "the parts are NOT all isomorphic as induced collinearity graphs (an exact "
                 "isomorphism invariant differs), hence they lie in at least two different "
                 "Sp(4,5)-orbits on 2-ovoids"
        ),
    }
    print(f"   orbit: {orbit}")

# --------------------------------------------------------------- write result
seconds = time.perf_counter() - T0
result = {
    "board": board,
    "S1": S1_list,
    "S2_found": S2_found,
    "S2": S2_list,
    "S3_found": S3_found,
    "S3": S3_list,
    "cover_verified": bool(cover),
    "line_histograms": line_histograms,
    "common_neighbour_histograms": cmh,
    "seconds": round(seconds, 3),
    # extras
    "vertex_degree_histograms": vertex_deg_hist,
    "induced_graphs": induced,
    "orbit_comparison": orbit,
    "sizes": {n: LISTS[n].__len__() if LISTS[n] else 0 for n in ("S1", "S2", "S3")},
    "pairwise_disjoint": {
        "S1_cap_S2": len(set(S1_list) & set(S2_list)),
        "S1_cap_S3": len(set(S1_list) & set(S3_list)),
        "S2_cap_S3": len(set(S2_list) & set(S3_list)),
    },
    "union_size": len(set(S1_list) | set(S2_list) | set(S3_list)),
    "dfs": dfs_info,
    "source_S1": "research/experiments/cis-constant-intersection-20261201/output/w35_ovoid.json",
}
out = HERE / "result.json"
out.write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
print(f"== wrote {out}  ({seconds:.2f}s total)")
print(json.dumps({k: result[k] for k in ("S2_found", "S3_found", "cover_verified",
                                         "line_histograms", "common_neighbour_histograms")},
                 indent=1))
