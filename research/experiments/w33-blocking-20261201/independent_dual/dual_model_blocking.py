#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Independent computation of the blocking number tau(W(3,3)) and of *all*
minimum blocking sets, in the dual parabolic-quadric model.

Model
-----
Ambient space V = F_3^5, PG(4,3).  Parabolic quadric

    Q(x) = x0*x1 + x2*x3 + x4^2 ,
    B_Q(u,v) = Q(u+v) - Q(u) - Q(v)            (polar form)

Q(4,3) has 40 isotropic points and 40 lines (2-dimensional totally singular
subspaces of V).  W(3,3) is the dual of Q(4,3):

    W-points  = the 40 lines of Q(4,3)
    W-lines   = the 40 pencils (all Q-lines through one Q-point)
    W-point ~ W-point  <=>  the two Q-lines meet.

A blocking set of W(3,3) is a set of W-points meeting every W-line, i.e. a
set of Q-lines such that every Q-point lies on a chosen line.  This is the
"board" used below: universe = 40 Q-points, candidate sets = 40 Q-lines
(4 Q-points each).

Algorithm
---------
Iterative deepening exact set-cover search in the *dual* model (not the
naive F_3^4 / smallest-uncovered-line DFS):

  * branch on the uncovered Q-point with the fewest available Q-lines
    ("most constrained point" heuristic, Algorithm-X flavoured),
  * forced-line propagation,
  * lower bound = max( ceil(|uncovered|/4), greedy partial-ovoid packing ),
    where a partial ovoid is a set of pairwise non-collinear uncovered
    Q-points; every Q-line covers at most one of them,
  * canonical exclusion of earlier candidates at each branching point, so
    every minimum blocking set is generated exactly once,
  * iterative deepening k = 11, 12, ... .  tau >= 11 is proved first by
    incidence counting plus an exhaustive max-partial-spread computation.

The result is cross-checked with an independent scipy/HiGHS ILP solve.

No file outside research/experiments/w33-blocking-20261201/independent_dual/
is touched.
"""

import itertools
import json
import sys
import time
from collections import defaultdict
from pathlib import Path

T_START = time.perf_counter()

# ---------------------------------------------------------------------------
# F_3 arithmetic
# ---------------------------------------------------------------------------

def qform(v):
    """Q(v) = v0 v1 + v2 v3 + v4^2 over F_3."""
    return (v[0] * v[1] + v[2] * v[3] + v[4] * v[4]) % 3


def bform(u, v):
    """B_Q(u,v) = u0 v1 + u1 v0 + u2 v3 + u3 v2 + 2 u4 v4 over F_3."""
    return (u[0] * v[1] + u[1] * v[0] + u[2] * v[3] + u[3] * v[2]
            + 2 * u[4] * v[4]) % 3


def normalize(v):
    """Normalize a nonzero vector over F_3 so its first nonzero entry is 1."""
    for x in v:
        x %= 3
        if x:
            inv = 1 if x == 1 else 2
            return tuple((inv * (y % 3)) % 3 for y in v)
    raise ValueError("zero vector")


# ---------------------------------------------------------------------------
# Build Q(4,3)
# ---------------------------------------------------------------------------

def build_quadric():
    points = sorted({
        normalize(a)
        for a in itertools.product(range(3), repeat=5)
        if a != (0, 0, 0, 0, 0) and qform(a) == 0
    })
    assert len(points) == 40, len(points)
    pidx = {p: i for i, p in enumerate(points)}

    line_sets = set()
    for i in range(len(points)):
        u = points[i]
        for j in range(i + 1, len(points)):
            v = points[j]
            if bform(u, v) != 0:
                continue
            span = set()
            for a, b in itertools.product(range(3), repeat=2):
                if a == 0 and b == 0:
                    continue
                w = tuple((a * u[k] + b * v[k]) % 3 for k in range(5))
                span.add(normalize(w))
            assert len(span) == 4
            line_sets.add(frozenset(span))
    lines = sorted(line_sets, key=lambda s: tuple(sorted(pidx[x] for x in s)))
    line_points = [sorted(pidx[x] for x in s) for s in lines]
    return points, line_points


# ---------------------------------------------------------------------------
# Verification helpers
# ---------------------------------------------------------------------------

def graph_profile(adj, n):
    degs = sorted({adj[i].bit_count() for i in range(n)})
    lam = set()
    mu = set()
    for i in range(n):
        for j in range(i + 1, n):
            common = (adj[i] & adj[j]).bit_count()
            if (adj[i] >> j) & 1:
                lam.add(common)
            else:
                mu.add(common)
    return degs, sorted(lam), sorted(mu)


def make_adjacency(line_points, n=40):
    adj = [0] * n
    for lp in line_points:
        m = 0
        for p in lp:
            m |= 1 << p
        for p in lp:
            adj[p] |= m ^ (1 << p)
    return adj


def make_line_intersection(line_points, n=40):
    linc = [0] * n
    sets = [set(lp) for lp in line_points]
    for i in range(n):
        for j in range(i + 1, n):
            if sets[i] & sets[j]:
                linc[i] |= 1 << j
                linc[j] |= 1 << i
    return linc


# ---------------------------------------------------------------------------
# Maximum clique (Tomita-style branch and bound with greedy colouring)
# ---------------------------------------------------------------------------

def max_clique_tomita(adj, n):
    """Return (omega, example_vertex_tuple, nodes).  adj are bitmasks."""
    best = 0
    best_example = ()
    nodes = 0

    def colour_sort(P):
        order = []
        colours = []
        colour = 0
        rem = P
        while rem:
            colour += 1
            avail = rem
            while avail:
                lsb = avail & -avail
                v = lsb.bit_length() - 1
                order.append(v)
                colours.append(colour)
                rem ^= lsb
                avail ^= lsb
                avail &= ~adj[v]
        return order, colours

    def expand(Rset, P):
        nonlocal best, best_example, nodes
        nodes += 1
        order, colours = colour_sort(P)
        for idx in range(len(order) - 1, -1, -1):
            if len(Rset) + colours[idx] <= best:
                return
            v = order[idx]
            if len(Rset) + 1 > best:
                best = len(Rset) + 1
                best_example = Rset + (v,)
            expand(Rset + (v,), P & adj[v])
            P &= ~(1 << v)
            if P == 0:
                break

    expand((), (1 << n) - 1)
    return best, best_example, nodes


# ---------------------------------------------------------------------------
# Exact set-cover search (iterative deepening, duplicate-free enumeration)
# ---------------------------------------------------------------------------

class CoverSearch:
    def __init__(self, k, line_masks, point_line_masks, point_adj, full):
        self.k = int(k)
        self.line_masks = line_masks
        self.point_line_masks = point_line_masks
        self.point_adj = point_adj
        self.full = full
        self.solutions = []
        self.nodes = 0
        self.forced = 0
        self.bound_prunes = 0
        self.dead_prunes = 0
        self.depth_reached = 0

    def greedy_independent_lower_bound(self, uncovered):
        """Size of a greedily built set of pairwise non-collinear uncovered points.

        Any Q-line contains at most one point of such a set, so at least this
        many further Q-lines are needed to cover the uncovered points.
        """
        adj = self.point_adj
        count = 0
        rem = uncovered
        while rem:
            x = rem
            bd = 1 << 30
            bp = -1
            while x:
                lsb = x & -x
                p = lsb.bit_length() - 1
                x ^= lsb
                d = (adj[p] & rem).bit_count()
                if d < bd:
                    bd = d
                    bp = p
                    if d == 0:
                        break
            count += 1
            rem &= ~(1 << bp)
            rem &= ~adj[bp]
        return count

    def rec(self, chosen, forbidden, covered):
        self.nodes += 1
        depth = chosen.bit_count()
        if depth > self.depth_reached:
            self.depth_reached = depth

        # ---- propagation: force a line that is the only cover of a point ----
        while True:
            if covered == self.full:
                if chosen.bit_count() == self.k:
                    self.solutions.append(tuple(
                        i for i in range(40) if (chosen >> i) & 1))
                return
            cc = chosen.bit_count()
            if cc >= self.k:
                self.dead_prunes += 1
                return
            uncovered = self.full ^ covered
            best_p = -1
            best_c = 1 << 30
            best_avail = 0
            x = uncovered
            while x:
                lsb = x & -x
                p = lsb.bit_length() - 1
                x ^= lsb
                avail = self.point_line_masks[p] & ~forbidden
                c = avail.bit_count()
                if c == 0:
                    self.dead_prunes += 1
                    return
                if c < best_c:
                    best_c = c
                    best_p = p
                    best_avail = avail
                    if c == 1:
                        break
            if best_c == 1:
                li = (best_avail & -best_avail).bit_length() - 1
                chosen |= 1 << li
                forbidden |= 1 << li
                covered |= self.line_masks[li]
                self.forced += 1
                continue
            break

        # ---- lower bound ----
        cc = chosen.bit_count()
        uncovered = self.full ^ covered
        lb_incidence = (uncovered.bit_count() + 3) // 4
        lb_ovoid = self.greedy_independent_lower_bound(uncovered)
        lb = max(lb_incidence, lb_ovoid)
        if cc + lb > self.k:
            self.bound_prunes += 1
            return

        # ---- branch on the most constrained uncovered point ----
        cands = []
        bits = best_avail
        while bits:
            lsb = bits & -bits
            cands.append(lsb.bit_length() - 1)
            bits ^= lsb

        earlier = 0
        for li in cands:
            # Include li and forbid every earlier candidate covering best_p:
            # every cover is generated exactly once, at its smallest chosen
            # candidate for the branching point.
            self.rec(chosen | (1 << li),
                     forbidden | earlier | (1 << li),
                     covered | self.line_masks[li])
            earlier |= 1 << li


# ---------------------------------------------------------------------------
# Independent ILP cross-checks with scipy / HiGHS
# ---------------------------------------------------------------------------

def ilp_checks(line_points):
    import numpy as np
    from scipy.optimize import milp, LinearConstraint, Bounds
    from scipy.sparse import csr_matrix

    n = 40
    out = {}

    # (a) minimum set cover: min sum x_j, s.t. every point covered
    rows, cols = [], []
    for p in range(n):
        for li in range(n):
            if p in line_points[li]:
                rows.append(p)
                cols.append(li)
    A = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(n, n))
    res = milp(c=np.ones(n),
               constraints=LinearConstraint(A, lb=np.ones(n),
                                            ub=np.full(n, np.inf)),
               integrality=np.ones(n), bounds=Bounds(0, 1))
    out["set_cover"] = {
        "status": int(res.status),
        "success": bool(res.success),
        "optimum": float(res.fun) if res.fun is not None else None,
        "x": [int(round(v)) for v in res.x] if res.x is not None else None,
    }

    # (b) maximum partial spread / partial ovoid: independent set in the
    #     line-intersection graph
    linc = make_line_intersection(line_points, n)
    rows2, cols2 = [], []
    k = 0
    for i in range(n):
        for j in range(i + 1, n):
            if (linc[i] >> j) & 1:
                rows2 += [k, k]
                cols2 += [i, j]
                k += 1
    A2 = csr_matrix((np.ones(2 * k), (rows2, cols2)), shape=(k, n))
    res2 = milp(c=-np.ones(n),
                constraints=LinearConstraint(A2, lb=np.full(k, -np.inf),
                                             ub=np.ones(k)),
                integrality=np.ones(n), bounds=Bounds(0, 1))
    out["max_partial_spread"] = {
        "status": int(res2.status),
        "success": bool(res2.success),
        "optimum": float(-res2.fun) if res2.fun is not None else None,
        "y": [int(round(v)) for v in res2.x] if res2.x is not None else None,
    }
    return out


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    write_json = "--write" in sys.argv
    out_dir = Path(__file__).resolve().parent

    print("=" * 78)
    print("DUAL MODEL: parabolic quadric Q(4,3) in PG(4,3), Q(x)=x0*x1+x2*x3+x4^2")
    print("W(3,3) = dual of Q(4,3): W-points = Q-lines, W-lines = pencils")
    print("=" * 78)

    points, line_points = build_quadric()
    n = 40
    assert len(points) == 40
    assert len(line_points) == 40
    line_sets = [set(lp) for lp in line_points]

    # ---------------- Q(4,3) verification ----------------
    p2lines = [[] for _ in range(n)]
    for li, lp in enumerate(line_points):
        for p in lp:
            p2lines[p].append(li)

    pair_count = defaultdict(int)
    for lp in line_points:
        for a, b in itertools.combinations(lp, 2):
            pair_count[(a, b)] += 1

    line_sizes = sorted({len(lp) for lp in line_points})
    point_degrees = sorted({len(p2lines[p]) for p in range(n)})
    pair_multiplicities = sorted(set(pair_count.values()))
    collinear_pairs = len(pair_count)

    point_adj = make_adjacency(line_points, n)
    linc = make_line_intersection(line_points, n)
    p_deg, p_lam, p_mu = graph_profile(point_adj, n)
    l_deg, l_lam, l_mu = graph_profile(linc, n)

    # generalized-quadrangle axiom: for P not on l, exactly one line through
    # P meets l
    gq_meet = set()
    for p in range(n):
        for li, lp in enumerate(line_points):
            if p in lp:
                continue
            cnt = sum(1 for lj in p2lines[p] if line_sets[lj] & line_sets[li])
            gq_meet.add(cnt)

    # dual / W(3,3) incidence structure
    pencils = [sorted(p2lines[p]) for p in range(n)]  # W-lines (indices of W-points)
    wline_sizes = sorted({len(w) for w in pencils})
    wpoint_degrees = sorted({
        sum(1 for w in pencils if li in w) for li in range(n)
    })
    pencil_pair_max = 0
    for i in range(n):
        for j in range(i + 1, n):
            inter = len(set(pencils[i]) & set(pencils[j]))
            pencil_pair_max = max(pencil_pair_max, inter)

    print("\nVERIFICATION TABLE")
    print("-" * 78)
    rows = [
        ("isotropic projective points of Q(4,3)", "40", len(points)),
        ("Q-lines (totally singular 2-spaces)", "40", len(line_points)),
        ("points per Q-line", "4", line_sizes),
        ("Q-lines through a Q-point", "4", point_degrees),
        ("pairs of Q-points on how many Q-lines", "<=1", pair_multiplicities),
        ("number of collinear pairs (=40*12/2)", "240", collinear_pairs),
        ("Q-point collinearity graph", "srg(40,12,2,4)",
         f"deg={p_deg}, lambda={p_lam}, mu={p_mu}"),
        ("Q-line intersection graph (dual point graph)", "srg(40,12,2,4)",
         f"deg={l_deg}, lambda={l_lam}, mu={l_mu}"),
        ("GQ(3,3) axiom: lines thru P meeting l (P not in l)", "1", sorted(gq_meet)),
        ("W-points (= Q-lines)", "40", n),
        ("W-lines (pencils)", "40", len(pencils)),
        ("W-points per W-line", "4", wline_sizes),
        ("W-lines through a W-point", "4", wpoint_degrees),
        ("W-points shared by two W-lines", "<=1", [0, 1] if pencil_pair_max <= 1 else [pencil_pair_max]),
        ("W(3,3) point graph", "srg(40,12,2,4)",
         f"deg={l_deg}, lambda={l_lam}, mu={l_mu}"),
    ]
    for name, expected, got in rows:
        print(f"  {name:52s} expected {str(expected):20s} got {got}")
    print("-" * 78)

    # ---------------- maximum partial spread / partial ovoid ----------------
    full = (1 << n) - 1
    disjoint_adj = [full ^ linc[i] ^ (1 << i) for i in range(n)]
    max_ps, ps_example, clique_nodes = max_clique_tomita(disjoint_adj, n)
    print("\nMAX PARTIAL SPREAD / PARTIAL OVOID (exhaustive branch and bound)")
    print(f"  maximum number of pairwise disjoint Q-lines = {max_ps}")
    print(f"  example (Q-line indices) = {list(ps_example)}")
    print(f"  search nodes = {clique_nodes}")

    print("\nLOWER BOUND ARGUMENTS")
    print("-" * 78)
    print("  (1) Incidence count: every Q-line covers 4 Q-points, so a blocking")
    print("      set of size 10 has at most 10*4 = 40 incidences.  Covering all")
    print("      40 Q-points with 40 incidences forces the 10 lines to be")
    print("      pairwise disjoint (any shared point would lower the union).")
    print("      Thus tau >= 10, with equality only for a spread of Q(4,3),")
    print("      equivalently an ovoid of W(3,3) (10 pairwise non-collinear")
    print("      W-points).")
    print(f"  (2) No ovoid: the exhaustive computation above gives max partial")
    print(f"      spread = {max_ps} < 10, so there is no spread of Q(4,3) and no")
    print("      ovoid of W(3,3).  Hence no blocking set of size 10 exists:")
    print("      tau >= 11.")
    print("-" * 78)

    # cross-check with ILP (HiGHS)
    print("\nILP CROSS-CHECK (scipy.optimize.milp / HiGHS)")
    try:
        ilp = ilp_checks(line_points)
        print("  set-cover ILP optimum        :", ilp["set_cover"]["optimum"],
              "success =", ilp["set_cover"]["success"])
        print("  max partial spread ILP optimum:", ilp["max_partial_spread"]["optimum"],
              "success =", ilp["max_partial_spread"]["success"])
    except Exception as exc:  # pragma: no cover
        ilp = {"error": repr(exc)}
        print("  ILP cross-check unavailable:", repr(exc))

    # ---------------- exact cover search / enumeration ----------------
    line_masks = []
    for lp in line_points:
        m = 0
        for p in lp:
            m |= 1 << p
        line_masks.append(m)
    point_line_masks = [0] * n
    for li, lp in enumerate(line_points):
        for p in lp:
            point_line_masks[p] |= 1 << li

    print("\nEXACT SET-COVER SEARCH (iterative deepening, most constrained point)")
    print("-" * 78)
    k_start = 10 if max_ps >= 10 else 11
    print(f"  lower bound from incidence + no-ovoid argument: {k_start}")

    tau = None
    minimum_sets = []
    search_stats = {}
    total_search_nodes = 0
    for k in range(k_start, 21):
        t0 = time.perf_counter()
        cs = CoverSearch(k, line_masks, point_line_masks, point_adj, full)
        cs.rec(0, 0, 0)
        dt = time.perf_counter() - t0
        total_search_nodes += cs.nodes
        search_stats[k] = {
            "nodes": cs.nodes,
            "forced_assignments": cs.forced,
            "bound_prunes": cs.bound_prunes,
            "dead_prunes": cs.dead_prunes,
            "solutions": len(cs.solutions),
            "seconds": round(dt, 6),
        }
        print(f"  k = {k:2d}: {len(cs.solutions):8d} minimum cover(s), "
              f"{cs.nodes:10d} nodes, {cs.forced:10d} forced, "
              f"{cs.bound_prunes:10d} bound-prunes, {dt:8.3f} s")
        if cs.solutions:
            tau = k
            minimum_sets = cs.solutions
            break

    assert tau is not None
    assert len(minimum_sets) == len(set(minimum_sets))

    # validate every reported set
    for sol in minimum_sets:
        assert len(sol) == tau
        cov = 0
        for li in sol:
            cov |= line_masks[li]
        assert cov == full

    minimum_sets = sorted(minimum_sets)  # canonical ordering for the report
    count_minimum = len(minimum_sets)

    # descriptive statistics of the minimum blocking sets
    line_occurrences = [0] * n
    overlap_profiles = defaultdict(int)
    pair_intersection_hist = defaultdict(int)
    for sol in minimum_sets:
        for li in sol:
            line_occurrences[li] += 1
        mult = [0] * n
        for li in sol:
            for p in line_points[li]:
                mult[p] += 1
        prof = tuple(sorted((m for m in mult if m > 1), reverse=True))
        overlap_profiles[prof] += 1
        pair_intersection_hist[sum(m * (m - 1) // 2 for m in mult)] += 1

    compute_seconds = time.perf_counter() - T_START

    print("-" * 78)
    print(f"  tau(W(3,3)) = {tau}")
    print(f"  number of minimum blocking sets = {count_minimum}")
    print("  overlap profiles (multiplicities > 1 of covered Q-points):")
    for prof, cnt in sorted(overlap_profiles.items()):
        print(f"    {prof}: {cnt} sets")
    print(f"  pairwise line-intersection histogram: {dict(sorted(pair_intersection_hist.items()))}")
    print(f"  occurrences of a single Q-line over all minimum sets: "
          f"min={min(line_occurrences)}, max={max(line_occurrences)}")

    # ---------------- explicit point / line tables ----------------
    print("\nQ-POINTS (index : coordinate vector [x0,x1,x2,x3,x4])")
    print("-" * 78)
    for i, p in enumerate(points):
        print(f"  p{i:2d} = {list(p)}")

    print("\nQ-LINES (index : Q-point indices -> coordinates)")
    print("-" * 78)
    for li, lp in enumerate(line_points):
        coords = "; ".join(str(list(points[p])) for p in lp)
        print(f"  L{li:2d} = {lp}  ->  {coords}")

    # ---------------- blocking sets ----------------
    print("\nALL MINIMUM BLOCKING SETS (as sets of Q-line indices;")
    print("each Q-line L_i is the 4-set of Q-points listed above)")
    print("-" * 78)
    for si, sol in enumerate(minimum_sets):
        print(f"  #{si:4d}: {list(sol)}")
        print("          Q-point sets: " + " | ".join(
            str(line_points[li]) for li in sol))

    # ---------------- timing ----------------
    seconds = time.perf_counter() - T_START
    print("\nTIMING / NODES")
    print("-" * 78)
    print(f"  total wall-clock seconds = {seconds:.3f}")
    print(f"  max-clique search nodes  = {clique_nodes}")
    print(f"  set-cover search nodes   = {total_search_nodes}")
    for k, st in sorted(search_stats.items()):
        print(f"    k={k}: {st}")

    # ---------------- JSON ----------------
    result = {
        "model": {
            "name": "dual parabolic quadric Q(4,3) <-> W(3,3)",
            "ambient": "PG(4,3), V = F_3^5",
            "quadratic_form": "Q(x) = x0*x1 + x2*x3 + x4^2",
            "polar_form": "B_Q(u,v) = u0*v1 + u1*v0 + u2*v3 + u3*v2 + 2*u4*v4",
            "q_points": [
                {"index": i, "vector": list(p)} for i, p in enumerate(points)
            ],
            "q_lines": [
                {"index": li, "q_points": lp,
                 "q_point_vectors": [list(points[p]) for p in lp]}
                for li, lp in enumerate(line_points)
            ],
            "duality": (
                "W-points = the 40 Q-lines (indexed 0..39); "
                "W-lines = the 40 pencils (all Q-lines through one Q-point); "
                "two W-points are collinear iff the corresponding Q-lines meet. "
                "A blocking set of W(3,3) is a set of Q-lines covering every "
                "Q-point (every pencil contains a chosen Q-line)."
            ),
            "point_graph": "srg(40,12,2,4)",
            "line_graph": "srg(40,12,2,4)",
        },
        "board": {
            "universe": "40 Q-points (equivalently the 40 W-lines = pencils)",
            "candidate_sets": "40 Q-lines (equivalently the 40 W-points)",
            "q_point_coordinates": [list(p) for p in points],
            "q_line_point_indices": line_points,
            "incidence": "point p is covered by line L iff p is in L's 4-set",
            "checks": {
                "num_points": len(points),
                "num_lines": len(line_points),
                "points_per_line": line_sizes,
                "lines_per_point": point_degrees,
                "pair_multiplicities": pair_multiplicities,
                "point_graph_srg": {"degree": p_deg, "lambda": p_lam, "mu": p_mu},
                "line_graph_srg": {"degree": l_deg, "lambda": l_lam, "mu": l_mu},
                "gq_axiom_counts": sorted(gq_meet),
                "w_lines_per_point": wline_sizes,
                "w_points_per_line": wpoint_degrees,
            },
        },
        "lower_bound_arguments": [
            {
                "bound": 10,
                "argument": (
                    "Each Q-line covers 4 Q-points.  A blocking set of size 10 "
                    "has at most 40 incidences; covering all 40 Q-points with "
                    "40 incidences forces the 10 Q-lines to be pairwise "
                    "disjoint (any intersection would make the union smaller "
                    "than 40).  Hence tau >= 10, with equality only for a "
                    "spread of Q(4,3), equivalently an ovoid of W(3,3)."
                ),
            },
            {
                "bound": int(k_start),
                "argument": (
                    f"Exhaustive max-clique computation on the disjointness "
                    f"graph of the 40 Q-lines gives maximum partial spread = "
                    f"{max_ps} (< 10).  Thus Q(4,3) has no spread and W(3,3) "
                    f"has no ovoid, so no blocking set of size 10 exists and "
                    f"tau >= 11.  The exact search then finds tau = {tau}."
                ),
            },
        ],
        "tau": tau,
        "count_minimum": count_minimum,
        "minimum_sets": [list(sol) for sol in minimum_sets],
        "minimum_sets_encoding": (
            "minimum_sets[i] is the 11-element set of W-point indices, i.e. "
            "of the chosen Q-lines.  minimum_sets_q_point_form[i] expands "
            "each of those Q-lines into its 4 Q-point indices; explicit "
            "Q-point coordinates are in model.q_points / "
            "board.q_point_coordinates, and every Q-line is given by "
            "board.q_line_point_indices."
        ),
        "seconds": round(compute_seconds, 3),
        "minimum_set_stats": {
            "overlap_profiles": {
                ",".join(str(x) for x in prof): cnt
                for prof, cnt in sorted(overlap_profiles.items())
            },
            "pairwise_line_intersection_histogram": {
                str(k): v for k, v in sorted(pair_intersection_hist.items())
            },
            "line_occurrences": line_occurrences,
            "line_occurrences_min": min(line_occurrences),
            "line_occurrences_max": max(line_occurrences),
        },
        "total_script_seconds": round(time.perf_counter() - T_START, 3),
        "algorithm": {
            "name": "dual exact set cover, iterative deepening, most constrained point",
            "features": [
                "universe = 40 Q-points, sets = 40 Q-lines (4 points each)",
                "branch on uncovered Q-point with fewest available lines",
                "forced-line propagation",
                "lower bound = max(ceil(|uncovered|/4), greedy partial ovoid)",
                "exclusion of earlier candidates -> duplicate-free enumeration",
            ],
            "independent_cross_check": "scipy.optimize.milp (HiGHS) ILP",
        },
        "verification": {
            "q_points": len(points),
            "q_lines": len(line_points),
            "w_points": len(line_points),
            "w_lines": len(pencils),
            "point_graph_srg(40,12,2,4)": {"degree": p_deg, "lambda": p_lam, "mu": p_mu},
            "line_graph_srg(40,12,2,4)": {"degree": l_deg, "lambda": l_lam, "mu": l_mu},
            "gq_axiom_lines_meeting_a_line_from_off_point": sorted(gq_meet),
        },
        "max_partial_ovoid": max_ps,
        "max_partial_ovoid_example": list(ps_example),
        "node_counts": {
            "max_clique": clique_nodes,
            "set_cover_total": total_search_nodes,
            "per_k": {str(k): v for k, v in search_stats.items()},
        },
        "ilp_cross_check": ilp,
    }
    # fill the explicit q-point form of every minimum blocking set
    result["minimum_sets_q_point_form"] = [
        [line_points[li] for li in sol] for sol in minimum_sets
    ]

    if write_json:
        path = out_dir / "result.json"
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(result, fh, indent=1)
        print(f"\nwrote {path}")

    print("\nDONE")


if __name__ == "__main__":
    main()
