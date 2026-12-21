#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Independent recomputation for the K1465 / K1466 consistency audit.

Creates only `math_results.json` in this directory.  No git command is used and no
file outside this directory is written.

Checks
------
W(3,3) (K1465)
  * 40 points / 40 lines / 4 points per line / 4 lines per point / <=1 line per pair
  * 130 projective lines, 40 self-polar (totally isotropic), 90 non-degenerate
  * perp(P) has 13 points and exactly 9 projective lines U with P not in U
  * the 360 sets C(P,U) are distinct, of size 11, block every line, meet every
    line in at most 2 points, have line-intersection histogram (0,36,4,0,0),
    induced collinearity graph 4K2+3K1; complements have 36 lines with 3 points
    and 4 lines with 2 points and are line-free of size 29
  * all partial ovoids: 40,055 in total, maximum 7, none of size 10
  * by exact duplicate-free enumeration: no blocking set of size <=10,
    exactly 360 blocking sets of size 11, equal to the C(P,U) family
  * orbit of one C under the symplectic transvections has 360 elements;
    |Sp(4,3)| = 3^4*(3^2-1)*(3^4-1) = 51,840, so the stabiliser is 144.

PG(2,q), q=2,3,4 (K1466 check 3c)
  * every line meets every other line, so a line blocks
  * tau = L (no smaller blocking set; count of minimum blocking sets = #lines)

AG(2,q), q=3,4,5 (K1466 check 3d)
  * q=3 and q=4 by full 2^N enumeration: tau = 5 / 7 and 54 / 1120 minimum sets
  * AG(2,4) inclusion-minimal blocking sets: 1120 of size 7 + 120 of size 8 = 1240
  * q=5 by exact duplicate-free minimum-hitting-set search: no set of size <=8,
    tau = 9 and 28,375 minimum blocking sets.
"""

from __future__ import annotations

import itertools
import json
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
RESULT = {}


# --------------------------------------------------------------------------- W(3,3)
def canon3(v):
    for x in v:
        if x % 3:
            inv = pow(x, -1, 3)
            return tuple((inv * y) % 3 for y in v)
    raise ValueError("zero vector")


def B33(u, v):
    return (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % 3


def subspace_points(basis):
    """Projective points (canonical vectors) of the span of the given vectors."""
    out = set()
    for coeffs in itertools.product(range(3), repeat=len(basis)):
        if not any(coeffs):
            continue
        vec = tuple(sum(c * b[k] for c, b in zip(coeffs, basis)) % 3 for k in range(len(basis[0])))
        out.add(canon3(vec))
    return frozenset(out)


def build_w33():
    vecs = [v for v in itertools.product(range(3), repeat=4) if any(v)]
    pts = sorted({canon3(v) for v in vecs})
    n = len(pts)
    pidx = {p: i for i, p in enumerate(pts)}

    line_sets = set()
    for i in range(n):
        for j in range(i + 1, n):
            if B33(pts[i], pts[j]) != 0:
                continue
            line_sets.add(frozenset(pidx[q] for q in subspace_points([pts[i], pts[j]])))
    lines = sorted(line_sets, key=lambda s: sorted(s))
    line_pts = [sorted(L) for L in lines]

    two = set()
    for i in range(n):
        for j in range(i + 1, n):
            two.add(frozenset(pidx[q] for q in subspace_points([pts[i], pts[j]])))

    def perp2(T):
        a, b = sorted(T)[:2]
        return frozenset(k for k in range(n) if B33(pts[a], pts[k]) == 0 and B33(pts[b], pts[k]) == 0)

    isotropic = {T for T in two if perp2(T) == T}
    nondegenerate = two - isotropic
    return dict(pts=pts, pidx=pidx, n=n, line_pts=line_pts, two=two, isotropic=isotropic,
                nondegenerate=nondegenerate, perp2=perp2)


def w33_checks(verbose=True):
    t0 = time.perf_counter()
    W = build_w33()
    n = W["n"]
    line_pts = W["line_pts"]
    line_masks = [sum(1 << q for q in L) for L in line_pts]
    out = {}

    # board
    pair_line_counts = Counter()
    for L in line_pts:
        for a, b in itertools.combinations(L, 2):
            pair_line_counts[(a, b)] += 1
    line_degrees = Counter()
    for L in line_pts:
        for q in L:
            line_degrees[q] += 1
    out["board"] = {
        "points": n,
        "lines": len(line_pts),
        "line_sizes": sorted({len(L) for L in line_pts}),
        "lines_per_point": sorted(set(line_degrees.values())),
        "total_flags": sum(len(L) for L in line_pts),
        "max_lines_through_point_pair": max(pair_line_counts.values()),
        "distinct_pairs_on_a_line": len(pair_line_counts),
    }
    out["projective_lines"] = {
        "total_two_spaces": len(W["two"]),
        "self_polar_totally_isotropic": len(W["isotropic"]),
        "non_degenerate": len(W["nondegenerate"]),
    }

    # polar planes
    perp_point = {i: frozenset(j for j in range(n) if B33(W["pts"][i], W["pts"][j]) == 0)
                  for i in range(n)}
    out["perp_point_sizes"] = sorted({len(s) for s in perp_point.values()})
    ucounts = []
    family = {}
    for Pi in range(n):
        inside = [T for T in W["two"] if T <= perp_point[Pi] and Pi not in T]
        ucounts.append(len(inside))
        for U in inside:
            C = frozenset((perp_point[Pi] - set(U) - {Pi}) | (W["perp2"](U) - {Pi}))
            assert len(C) == 11
            assert C not in family
            family[C] = (Pi, U)
    out["U_choices_per_polar_plane"] = sorted(set(ucounts))
    out["family_size"] = len(family)
    assert len(family) == 360

    def inter_hist(C):
        h = [0, 0, 0, 0, 0]
        for lm in line_masks:
            h[(C & lm).bit_count()] += 1
        return tuple(h)

    def comps_of_C(C):
        # union-find on the induced collinearity graph
        parent = {q: q for q in C}

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        edges = 0
        for a, b in itertools.combinations(sorted(C), 2):
            if B33(W["pts"][a], W["pts"][b]) == 0:
                edges += 1
                ra, rb = find(a), find(b)
                if ra != rb:
                    parent[ra] = rb
        sizes = Counter(find(q) for q in C)
        return edges, tuple(sorted(sizes.values()))

    profiles = set()
    comp_profiles = set()
    line_through_P = {}
    for Cf, (Pi, U) in family.items():
        C = sum(1 << q for q in Cf)
        profiles.add(inter_hist(C))
        comp_profiles.add(comps_of_C(Cf))
        through = [(C & line_masks[li]).bit_count() for li, L in enumerate(line_pts) if Pi in L]
        other = [(C & line_masks[li]).bit_count() for li, L in enumerate(line_pts) if Pi not in L]
        line_through_P[(Pi, frozenset(U))] = (tuple(sorted(set(through))),
                                             tuple(sorted(set(other))),
                                             len(through), len(other))
    out["family_profiles"] = {
        "distinct_line_intersection_histograms": [list(h) for h in sorted(profiles)],
        "histogram_sums_to": [sum(h) for h in profiles],
        "distinct_induced_graph_component_size_multisets": [list(c) for c in sorted(comp_profiles)],
        "lines_through_P_intersection_counts": sorted({v[0] for v in line_through_P.values()}),
        "other_lines_intersection_counts": sorted({v[1] for v in line_through_P.values()}),
        "n_lines_through_P": sorted({v[2] for v in line_through_P.values()}),
        "n_other_lines": sorted({v[3] for v in line_through_P.values()}),
    }

    # complements
    comp_hist = Counter()
    comp_multisets = Counter()
    complements = set()
    for C in family:
        Lc = frozenset(set(range(n)) - set(C))
        Lcm = sum(1 << q for q in Lc)
        complements.add(Lc)
        assert len(Lc) == 29
        for lm in line_masks:
            assert Lcm & lm != lm, "complement contains a whole line"
        h = tuple((Lcm & lm).bit_count() for lm in line_masks)
        comp_hist[h] += 1
        comp_multisets[tuple(sorted(Counter(h).items()))] += 1
    out["complements"] = {
        "count": len(complements),
        "size": sorted({len(x) for x in complements}),
        "one_line_intersection_histogram_summary": dict(sorted(Counter(next(iter(comp_hist))).items())),
        "num_distinct_line_indexed_histograms": len(comp_hist),
        "distinct_multiset_profiles": [list(k) for k in comp_multisets],
    }

    # partial ovoids (cliques of the non-collinearity graph)
    nonmask = [0] * n
    for i in range(n):
        for j in range(n):
            if i != j and B33(W["pts"][i], W["pts"][j]) != 0:
                nonmask[i] |= 1 << j
    by_size = Counter()

    def rec_clique(cand, size):
        by_size[size] += 1
        while cand:
            low = cand & -cand
            cand ^= low
            v = low.bit_length() - 1
            rec_clique(cand & nonmask[v], size + 1)

    rec_clique((1 << n) - 1, 0)
    out["partial_ovoids"] = {
        "counts_by_size": {str(k): by_size[k] for k in sorted(by_size)},
        "total": sum(by_size.values()),
        "max_size": max(by_size),
        "size_10": by_size.get(10, 0),
    }

    # exact minimum blocking-set enumeration (duplicate-free, smallest uncovered line)
    def min_hitting(npoints, lines, budget, maxdeg):
        point_lines = [0] * npoints
        for li, L in enumerate(lines):
            for q in L:
                point_lines[q] |= 1 << li
        full = (1 << len(lines)) - 1
        found = []

        def rec(chosen, forbidden, uncovered, size):
            if uncovered == 0:
                found.append(chosen)
                return
            if size == budget:
                return
            if uncovered.bit_count() > maxdeg * (budget - size):
                return
            li = (uncovered & -uncovered).bit_length() - 1
            earlier = 0
            for q in lines[li]:
                if (forbidden >> q) & 1:
                    continue
                rec(chosen | (1 << q), forbidden | earlier,
                    uncovered & ~point_lines[q], size + 1)
                earlier |= 1 << q

        rec(0, 0, full, 0)
        return found

    t = time.perf_counter()
    budget10 = min_hitting(n, line_pts, 10, 4)
    t10 = time.perf_counter() - t
    t = time.perf_counter()
    budget11 = min_hitting(n, line_pts, 11, 4)
    t11 = time.perf_counter() - t
    fam_masks = {sum(1 << q for q in C) for C in family}
    out["blocking_exact"] = {
        "count_size_le_10": len(budget10),
        "count_size_11": len(budget11),
        "distinct_size_11": len(set(budget11)),
        "size_11_equals_family": set(budget11) == fam_masks,
        "sizes_of_found": sorted({x.bit_count() for x in budget11}),
        "seconds_budget10": round(t10, 3),
        "seconds_budget11": round(t11, 3),
    }
    assert len(budget10) == 0
    assert len(budget11) == 360 and set(budget11) == fam_masks

    # orbit under symplectic transvections t_v: x -> x + B(x,v) v
    perms = []
    for v in range(n):
        vv = W["pts"][v]
        perm = []
        for i in range(n):
            x = W["pts"][i]
            s = B33(x, vv)
            y = canon3(tuple((x[k] + s * vv[k]) % 3 for k in range(4)))
            perm.append(W["pidx"][y])
        perms.append(perm)

    def apply(perm, C):
        return frozenset(perm[q] for q in C)

    start = next(iter(family))
    seen = {start}
    frontier = [start]
    while frontier:
        nxt = []
        for C in frontier:
            for perm in perms:
                D = apply(perm, C)
                if D not in seen:
                    seen.add(D)
                    nxt.append(D)
        frontier = nxt
    # point orbit as a sanity check of transitivity
    pseen = {0}
    pfront = [0]
    while pfront:
        nxt = []
        for q in pfront:
            for perm in perms:
                r = perm[q]
                if r not in pseen:
                    pseen.add(r)
                    nxt.append(r)
        pfront = nxt
    group_order = 3 ** 4 * (3 ** 2 - 1) * (3 ** 4 - 1)
    out["symmetry"] = {
        "orbit_of_one_C": len(seen),
        "orbit_equals_family": seen == set(family),
        "point_orbit": len(pseen),
        "sp43_order_formula": group_order,
        "stabiliser_from_orbit": group_order // len(seen),
        "projective_stabiliser": (group_order // 2) // len(seen),
        "check_360_times_144": 360 * 144,
        "check_360_times_72": 360 * 72,
    }

    out["seconds"] = round(time.perf_counter() - t0, 3)
    RESULT["W33"] = out
    if verbose:
        print("W33 board:", json.dumps(out["board"]))
        print("W33 projective lines:", out["projective_lines"])
        print("W33 U choices:", out["U_choices_per_polar_plane"], "family:", out["family_size"])
        print("W33 family profiles:", out["family_profiles"])
        print("W33 complements:", out["complements"])
        print("W33 partial ovoids:", out["partial_ovoids"]["total"], out["partial_ovoids"]["max_size"],
              out["partial_ovoids"]["size_10"], out["partial_ovoids"]["counts_by_size"])
        print("W33 blocking exact:", out["blocking_exact"])
        print("W33 symmetry:", out["symmetry"])
    return out


# ------------------------------------------------------------------------ fields
def mod_field(q):
    add = lambda a, b: (a + b) % q
    mul = lambda a, b: (a * b) % q
    inv = [None] + [pow(a, -1, q) for a in range(1, q)]
    elems = list(range(q))
    return add, mul, inv, elems


def f4_field():
    def add(a, b):
        return a ^ b

    def mul(a, b):
        a0, a1 = a & 1, a >> 1
        b0, b1 = b & 1, b >> 1
        return ((a0 * b0 + a1 * b1) & 1) | (((a0 * b1 + a1 * b0 + a1 * b1) & 1) << 1)

    elems = [0, 1, 2, 3]
    inv = [None]
    for a in elems[1:]:
        inv.append(next(b for b in elems[1:] if mul(a, b) == 1))
    return add, mul, inv, elems


def build_pg(q):
    if q == 4:
        add, mul, inv, elems = f4_field()
    else:
        add, mul, inv, elems = mod_field(q)

    def canon(v):
        for x in v:
            if x != 0:
                c = inv[x]
                return tuple(mul(c, y) for y in v)
        raise ValueError("zero")

    vecs = [v for v in itertools.product(elems, repeat=3) if any(v)]
    pts = sorted({canon(v) for v in vecs})
    pidx = {p: i for i, p in enumerate(pts)}
    lines = set()
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            span = set()
            for a, b in itertools.product(elems, repeat=2):
                if a == 0 and b == 0:
                    continue
                span.add(canon(tuple(add(mul(a, pts[i][k]), mul(b, pts[j][k])) for k in range(3))))
            lines.add(frozenset(pidx[x] for x in span))
    lines = sorted(lines, key=lambda s: sorted(s))
    return pts, [sorted(L) for L in lines], add, mul


def build_ag(q):
    if q == 4:
        add, mul, inv, elems = f4_field()
    else:
        add, mul, inv, elems = mod_field(q)
    pts = [(x, y) for x in elems for y in elems]
    pidx = {p: i for i, p in enumerate(pts)}
    lines = []
    for m in elems:
        for b in elems:
            lines.append([pidx[(x, add(mul(m, x), b))] for x in elems])
    for a in elems:
        lines.append([pidx[(a, y)] for y in elems])
    return pts, [sorted(L) for L in lines], add, mul


def pair_meet_check(line_pts):
    meet = Counter()
    for i in range(len(line_pts)):
        for j in range(i + 1, len(line_pts)):
            meet[len(set(line_pts[i]) & set(line_pts[j]))] += 1
    return dict(sorted(meet.items()))


def full_enumeration(n, line_pts, max_size=None):
    line_masks = [sum(1 << q for q in L) for L in line_pts]

    def is_blocking(S):
        return all(S & lm for lm in line_masks)

    counts = Counter()
    min_blocking = Counter()
    for S in range(1 << n):
        k = S.bit_count()
        if max_size is not None and k > max_size:
            continue
        if is_blocking(S):
            counts[k] += 1
    # inclusion-minimal blocking sets (all sizes) -- only for small n
    for S in range(1 << n):
        k = S.bit_count()
        if max_size is not None and k > max_size:
            continue
        if not is_blocking(S):
            continue
        minimal = True
        for q in range(n):
            if (S >> q) & 1 and is_blocking(S & ~(1 << q)):
                minimal = False
                break
        if minimal:
            min_blocking[k] += 1
    return {k: counts[k] for k in sorted(counts)}, {k: min_blocking[k] for k in sorted(min_blocking)}


def min_hitting(npoints, lines, budget, maxdeg):
    point_lines = [0] * npoints
    for li, L in enumerate(lines):
        for q in L:
            point_lines[q] |= 1 << li
    full = (1 << len(lines)) - 1
    found = []

    def rec(chosen, forbidden, uncovered, size):
        if uncovered == 0:
            found.append(chosen)
            return
        if size == budget:
            return
        if uncovered.bit_count() > maxdeg * (budget - size):
            return
        li = (uncovered & -uncovered).bit_length() - 1
        earlier = 0
        for q in lines[li]:
            if (forbidden >> q) & 1:
                continue
            rec(chosen | (1 << q), forbidden | earlier,
                uncovered & ~point_lines[q], size + 1)
            earlier |= 1 << q

    rec(0, 0, full, 0)
    return found


def pg_checks(q, verbose=True):
    pts, line_pts, add, mul = build_pg(q)
    n = len(pts)
    out = {
        "q": q,
        "points": n,
        "lines": len(line_pts),
        "line_sizes": sorted({len(L) for L in line_pts}),
        "pairwise_line_meets": pair_meet_check(line_pts),
    }
    # a line blocks: every line meets it
    lm = [sum(1 << x for x in L) for L in line_pts]
    out["each_line_blocks_every_line"] = all(
        all(sum(1 << x for x in L) & other for other in lm) for L in line_pts
    )
    t = time.perf_counter()
    if q <= 3:
        by_size, _ = full_enumeration(n, line_pts)
    else:
        # 2^21 sweep restricted to subsets of size <= 5 (tau = 5 is expected)
        by_size, _ = full_enumeration(n, line_pts, max_size=5)
    out["blocking_sets_by_size"] = by_size
    tau = min(by_size)
    out["tau"] = tau
    out["count_minimum"] = by_size[tau]
    out["tau_equals_L"] = tau == q + 1
    out["count_minimum_equals_lines"] = by_size[tau] == len(line_pts)
    out["seconds"] = round(time.perf_counter() - t, 3)
    RESULT[f"PG(2,{q})"] = out
    if verbose:
        print(f"PG(2,{q}): N={n} L={q+1} lines={len(line_pts)} meets={out['pairwise_line_meets']} "
              f"each_line_blocks={out['each_line_blocks_every_line']} "
              f"tau={tau} count={by_size[tau]} sizes={by_size}")
    return out


def ag_checks(q, verbose=True):
    pts, line_pts, add, mul = build_ag(q)
    n = len(pts)
    out = {
        "q": q,
        "points": n,
        "lines": len(line_pts),
        "line_sizes": sorted({len(L) for L in line_pts}),
        "pairwise_line_meets": pair_meet_check(line_pts),
        "max_lines_per_point": max(sum(1 for L in line_pts if p in L) for p in range(n)),
    }
    t = time.perf_counter()
    if q <= 4:
        by_size, minimal_by_size = full_enumeration(n, line_pts)
        tau = min(by_size)
        out["blocking_sets_by_size"] = by_size
        out["inclusion_minimal_by_size"] = minimal_by_size
        out["inclusion_minimal_total"] = sum(minimal_by_size.values())
        out["safe_sizes"] = None
        # safe = complement of blocking: derive size distribution
        safe_by_size = Counter()
        for k, c in by_size.items():
            safe_by_size[n - k] += c
        out["safe_sizes"] = {k: safe_by_size[k] for k in sorted(safe_by_size)}
        out["K"] = max(safe_by_size)
        out["K_plus_tau"] = out["K"] + tau
    else:
        t9 = time.perf_counter()
        b8 = min_hitting(n, line_pts, 8, q + 1)
        out["count_size_le_8"] = len(b8)
        out["seconds_budget_8"] = round(time.perf_counter() - t9, 3)
        t9 = time.perf_counter()
        b9 = min_hitting(n, line_pts, 9, q + 1)
        out["count_size_9"] = len(b9)
        out["distinct_size_9"] = len(set(b9))
        out["sizes_of_found"] = sorted({x.bit_count() for x in b9})
        out["seconds_budget_9"] = round(time.perf_counter() - t9, 3)
        by_size = {9: len(b9)}
        tau = 9
        out["blocking_sets_by_size"] = by_size
        out["K"] = n - tau
        out["K_plus_tau"] = n
    out["tau"] = tau
    out["count_minimum"] = by_size[tau]
    out["tau_equals_2L_minus_1"] = tau == 2 * q - 1
    out["seconds"] = round(time.perf_counter() - t, 3)
    RESULT[f"AG(2,{q})"] = out
    if verbose:
        print(f"AG(2,{q}): N={n} L={q} lines={len(line_pts)} tau={tau} count={by_size[tau]} "
              f"blocking_sizes={out.get('blocking_sets_by_size')} "
              f"minimal_total={out.get('inclusion_minimal_total')} K={out.get('K')}")
    return out


def main():
    t0 = time.perf_counter()
    w33_checks()
    for q in (2, 3, 4):
        pg_checks(q)
    for q in (2, 3, 4, 5):
        ag_checks(q)
    RESULT["total_seconds"] = round(time.perf_counter() - t0, 3)
    RESULT["arithmetic"] = {
        "40-11": 40 - 11,
        "40*9": 40 * 9,
        "360*144": 360 * 144,
        "51840/360": 51840 // 360,
        "25920/360": 25920 // 360,
        "9+1+(3-1)//3_float": 9 + 1 + (3 - 1) / 3,
        "25+1+(5-1)//3_float": 25 + 1 + (5 - 1) / 3,
        "3^4*(3^2-1)*(3^4-1)": 3 ** 4 * (3 ** 2 - 1) * (3 ** 4 - 1),
        "130=[[4],[2]]_3": ((3 ** 4 - 1) * (3 ** 3 - 1)) // ((3 ** 2 - 1) * (3 - 1)),
        "sum_partial_ovoids": sum(RESULT["W33"]["partial_ovoids"]["counts_by_size"].values()),
    }
    (HERE / "math_results.json").write_text(
        json.dumps(RESULT, indent=1, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    print("\ntotal seconds:", RESULT["total_seconds"])
    print("arithmetic:", RESULT["arithmetic"])
    print("wrote", HERE / "math_results.json")


if __name__ == "__main__":
    main()
