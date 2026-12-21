#!/usr/bin/env python3
"""Fourth-moment plane-intersection sieve for m-ovoids of W(3,q).

Exact arithmetic only (fractions.Fraction / integers).  Writes result.json
next to this script.  No git, no network, no writes outside this directory.

Geometry used
-------------
W(3,q) = symplectic polar space of rank 2 in PG(3,q).  All points of
PG(3,q) are points of W(3,q); the lines of W(3,q) are the totally
isotropic (Lagrangian) PG-lines.  Hence

    #points = #lines = #planes = Pi = (q^2+1)(q+1),
    #lines through a point = q+1,  #planes through a point = q^2+q+1,
    #planes through a PG-line = q+1.

Planes of PG(3,q) are the polars H = P^perp of points P, and H is
partitioned by the q+1 lines of W(3,q) through P.  For an m-ovoid S
(every line of W(3,q) meets S in exactly m points, |S| = m(q^2+1)):

    P in S  ->  |S cap H| = 1 + (q+1)(m-1) =: k1   (|S| such planes)
    P not in S -> |S cap H| = m(q+1)        =: k2   (Pi-|S| such planes)

Moments  M_j = sum_H C(|S cap H|, j) = a*C(k1,j) + (Pi-a)*C(k2,j).
Double counting j-subsets T of S by the number of planes containing T:

    j=1: q^2+q+1            -> M_1 = |S|(q^2+q+1)
    j=2: q+1                -> M_2 = C(|S|,2)(q+1)
    j=3: q+1 if collinear (PG sense), else 1
                            -> M_3 = C(|S|,3) + q*t3,  t3 = #PG-collinear triples
    j=4: q+1 if all 4 collinear, 1 if coplanar spanning a plane, 0 else
                            -> M_4 = N4 + q*C4
       with N4 = # coplanar 4-subsets, C4 = # 4-collinear 4-subsets.
"""

from fractions import Fraction
from itertools import combinations, product
from math import comb
import json
import os
import random

OUT = os.path.dirname(os.path.abspath(__file__))
QS = [3, 5, 7, 9, 11]


def C(n, k):
    if n < 0 or k < 0 or k > n:
        return 0
    return comb(n, k)


# --------------------------------------------------------------------------
# Part A: exact moment table for the (q,m) grid
# --------------------------------------------------------------------------

def sieve_record(q, m):
    t = q * q + 1
    Pi = (q + 1) * t
    n = m * t                      # |S|
    a = n                          # planes tangent at a point of S
    k1 = 1 + (q + 1) * (m - 1)     # |S cap H| for P in S
    k2 = m * (q + 1)               # |S cap H| for P not in S
    b = Pi - a
    assert 0 <= k1 <= q * q + q + 1
    assert b == 0 or 0 <= k2 <= q * q + q + 1

    M = {j: a * C(k1, j) + b * C(k2, j) for j in range(1, 5)}

    # ---- j = 1, 2 : identities are forced for ANY point set -------------
    M1_rhs = n * (q * q + q + 1)
    M2_rhs = C(n, 2) * (q + 1)

    # ---- j = 3 : t3 = (M3 - C(n,3))/q ----------------------------------
    tri = C(n, 3)
    t3_num = M[3] - tri
    t3_frac = Fraction(t3_num, q)
    t3_integral = t3_frac.denominator == 1
    t3 = int(t3_frac) if t3_integral else None
    lb3 = Pi * C(m, 3)             # = sum over W-lines of C(m,3)
    ub3 = tri                      # t3 counts triples, so <= C(n,3)
    t3_lb_ok = (t3_frac >= lb3)
    t3_ub_ok = (t3_frac <= ub3)

    # ---- j = 4 : coplanar 4-subsets ------------------------------------
    M4 = M[4]
    lb4 = Pi * (C(m, 3) * (n - m) + C(m, 4))
    # refined: W-line 4-collinear subsets are counted q+1 times, not once
    lb4_refined = Pi * (C(m, 3) * (n - m) + (q + 1) * C(m, 4))
    qC4_forced = q * Pi * C(m, 4)
    n4_upper = M4 - qC4_forced
    slack_naive = M4 - lb4
    slack_refined = M4 - lb4_refined

    reasons = []
    if M[1] != M1_rhs:
        reasons.append("M1 identity mismatch")
    if M[2] != M2_rhs:
        reasons.append("M2 identity mismatch")
    if not t3_integral:
        reasons.append("t3 not integral")
    if not t3_lb_ok:
        reasons.append("t3 < Pi*C(m,3) (too few collinear triples)")
    if not t3_ub_ok:
        reasons.append("t3 > C(|S|,3)")
    if lb4 > M4:
        reasons.append("coplanar-4 lower bound > M4")
    if lb4_refined > M4:
        reasons.append("refined coplanar-4 lower bound > M4")

    return {
        "q": q, "m": m,
        "n": n, "Pi": Pi, "a": a, "b": b, "k1": k1, "k2": k2,
        "M1": M[1], "M1_rhs": M1_rhs, "M1_ok": M[1] == M1_rhs,
        "M2": M[2], "M2_rhs": M2_rhs, "M2_ok": M[2] == M2_rhs,
        "M3": M[3], "C_n_3": tri,
        "t3": t3, "t3_exact": str(t3_frac), "t3_integral": t3_integral,
        "t3_lower_bound": lb3, "t3_upper_bound": ub3,
        "t3_lower_ok": bool(t3_lb_ok), "t3_upper_ok": bool(t3_ub_ok),
        "t3_excess_over_isotropic": int(t3_frac - lb3),
        "M4": M4,
        "lb4": lb4, "lb4_refined": lb4_refined,
        "M4_minus_lb4": slack_naive,
        "M4_minus_lb4_refined": slack_refined,
        "q_times_forced_4collinear": qC4_forced,
        "N4_upper": n4_upper,
        "flag": bool(reasons), "flag_reasons": reasons,
    }


records = [sieve_record(q, m) for q in QS for m in range(1, q + 2)]
flags = [r for r in records if r["flag"]]

integrality_all = all(r["t3_integral"] for r in records)
m1m2_all = all(r["M1_ok"] and r["M2_ok"] for r in records)
t3_bounds_all = all(r["t3_lower_ok"] and r["t3_upper_ok"] for r in records)


# --------------------------------------------------------------------------
# Part B: concrete W(3,3) verification (m = 1, 2, 3, 4)
# --------------------------------------------------------------------------

def norm(v):
    for x in v:
        if x % 3:
            inv = 1 if x % 3 == 1 else 2
            return tuple((y * inv) % 3 for y in v)
    return None


def sym(x, y):
    return (x[0] * y[2] - x[2] * y[0] + x[1] * y[3] - x[3] * y[1]) % 3


def rank_mod3(rows):
    M = [[x % 3 for x in r] for r in rows]
    rank = 0
    for c in range(4):
        piv = next((r for r in range(rank, len(M)) if M[r][c] % 3), None)
        if piv is None:
            continue
        M[rank], M[piv] = M[piv], M[rank]
        inv = 1 if M[rank][c] % 3 == 1 else 2
        M[rank] = [(x * inv) % 3 for x in M[rank]]
        for r in range(len(M)):
            if r != rank and M[r][c] % 3:
                f = M[r][c] % 3
                M[r] = [(u - f * w) % 3 for u, w in zip(M[r], M[rank])]
        rank += 1
    return rank


def span2(P, Q):
    pts = set()
    for a in range(3):
        for b in range(3):
            if a or b:
                w = tuple((a * P[i] + b * Q[i]) % 3 for i in range(4))
                nw = norm(w)
                if nw:
                    pts.add(nw)
    return frozenset(pts)


def build_w33():
    pts = sorted({norm(v) for v in product(range(3), repeat=4) if any(v)})
    idx = {p: i for i, p in enumerate(pts)}
    assert len(pts) == 40
    # W-lines (isotropic PG-lines)
    wlines = set()
    for P, Q in combinations(pts, 2):
        if sym(P, Q) == 0:
            wlines.add(span2(P, Q))
    wlines = sorted(wlines, key=lambda s: sorted(idx[p] for p in s))
    # all PG-lines
    pglines = sorted({span2(P, Q) for P, Q in combinations(pts, 2)},
                     key=lambda s: sorted(idx[p] for p in s))
    # planes = polars of points
    planes = []
    for P in pts:
        H = frozenset(Q for Q in pts if sym(Q, P) == 0)
        planes.append(H)
    return pts, idx, wlines, pglines, planes


def find_ovoid(pts, idx, wlines):
    """exact cover: pick points so every W-line gets exactly one."""
    point_lines = {i: [] for i in range(len(pts))}
    for li, L in enumerate(wlines):
        for p in L:
            point_lines[idx[p]].append(li)
    chosen, covered = [], set()

    def rec():
        best, best_c = None, None
        for li, L in enumerate(wlines):
            if li in covered:
                continue
            cands = [idx[p] for p in L
                     if all(l not in covered for l in point_lines[idx[p]])]
            if best_c is None or len(cands) < len(best_c):
                best, best_c = li, cands
            if not cands:
                return None
        if best is None:
            return list(chosen)
        for i in best_c:
            nl = point_lines[i]
            for l in nl:
                covered.add(l)
            chosen.append(i)
            r = rec()
            if r is not None:
                return r
            chosen.pop()
            for l in nl:
                covered.discard(l)
        return None

    return rec()


def find_2ovoid(pts, idx, wlines, tries=30, steps=1500, seed=12345):
    """local search for a 2-ovoid of W(3,3) (20 points, 2 per W-line)."""
    rng = random.Random(seed)
    rlines = [[idx[p] for p in L] for L in wlines]
    for _ in range(tries):
        S = set(rng.sample(range(len(pts)), 20))
        s = [sum(1 for i in L if i in S) for L in rlines]
        cost = sum((x - 2) ** 2 for x in s)
        for _ in range(steps):
            if cost == 0:
                return sorted(S)
            out = rng.choice(sorted(S))
            inn = rng.choice([i for i in range(len(pts)) if i not in S])
            delta = 0
            for li in range(len(rlines)):
                old = s[li]
                new = old - ((out in rlines[li]) - (inn in rlines[li]))
                delta += (new - 2) ** 2 - (old - 2) ** 2
            if delta <= 0 or rng.random() < 0.02:
                for li in range(len(rlines)):
                    s[li] = s[li] - ((out in rlines[li]) - (inn in rlines[li]))
                cost += delta
                S.discard(out)
                S.add(inn)
    return None


def concrete_check(m, S, pts, idx, wlines, pglines, planes):
    q = 3
    t, Pi = q * q + 1, (q + 1) * (q * q + 1)
    n = len(S)
    assert n == m * t
    Sidx = set(idx[p] for p in S)
    vec = [pts[i] for i in range(len(pts))]

    Sset = set(S)
    sizes = sorted(len(H & Sset) for H in planes)
    k1 = 1 + (q + 1) * (m - 1)
    k2 = m * (q + 1)
    expected = sorted([k1] * n + [k2] * (Pi - n))

    Ms = {j: sum(C(len(H & Sset), j) for H in planes) for j in range(1, 5)}
    s_of_line = {L: sum(1 for p in L if p in Sset) for L in pglines}
    t3 = sum(C(s, 3) for s in s_of_line.values())
    M4 = Ms[4]
    N4 = C4 = B0 = 0
    A_actual = 0
    wline_sets = [set(idx[p] for p in L) for L in wlines]
    for T in combinations(sorted(Sidx), 4):
        Tset = set(T)
        r = rank_mod3([vec[i] for i in T])
        if r <= 3:
            N4 += 1
            if r == 2:
                C4 += 1
            else:
                tri_ranks = [rank_mod3([vec[i] for i in U]) for U in combinations(T, 3)]
                if all(x == 3 for x in tri_ranks):
                    B0 += 1
        # does T have >= 3 on some W-line?
        if any(len(Tset & WL) >= 3 for WL in wline_sets):
            A_actual += 1

    E3 = N4 - C4 - B0
    E3_N = sum(C(s, 3) * (n - s) for L, s in s_of_line.items()
               if L not in set(wlines))
    C4_N = sum(C(s, 4) for L, s in s_of_line.items()
               if L not in set(wlines))
    lb4 = Pi * (C(m, 3) * (n - m) + C(m, 4))

    return {
        "m": m,
        "n": n,
        "plane_size_distribution": sorted(set(sizes)),
        "plane_size_ok": sizes == expected,
        "M1..M4": [Ms[j] for j in range(1, 5)],
        "moment_formula_ok": [Ms[j] ==
                              (n * C(k1, j) + (Pi - n) * C(k2, j))
                              for j in range(1, 5)],
        "t3_actual": t3,
        "t3_formula": (Ms[3] - C(n, 3)) // q,
        "t3_ok": t3 == (Ms[3] - C(n, 3)) // q,
        "N4_coplanar": N4,
        "C4_four_collinear": C4,
        "E3_exactly_three_collinear": E3,
        "B0_coplanar_no_three_collinear": B0,
        "identity_M4_eq_N4_plus_qC4": M4 == N4 + q * C4,
        "LB4_exact_count_ge3_on_Wline": A_actual,
        "LB4_formula": lb4,
        "LB4_ok": A_actual == lb4,
        "M4_minus_LB4": M4 - lb4,
        "decomposition_ok": (M4 - lb4) ==
                            B0 + E3_N + q * Pi * C(m, 4) + (q + 1) * C4_N,
        "E3_nonisotropic": E3_N,
        "C4_nonisotropic": C4_N,
        "slack_refined": M4 - lb4 - q * Pi * C(m, 4),
    }


concrete = {}
try:
    pts, idx, wlines, pglines, planes = build_w33()
    assert len(wlines) == 40 and len(pglines) == 130 and len(planes) == 40
    assert all(len(L) == 4 for L in wlines) and all(len(H) == 13 for H in planes)

    allpts = list(pts)
    checks = {}

    # ---- m = 1 : exhaustive exact-cover search (W(3,q), q odd, has no ovoid)
    ovoid = find_ovoid(pts, idx, wlines)
    checks["m1"] = {
        "search": "exhaustive exact-cover over the 40 W-lines (each line exactly 1 point)",
        "ovoid_found": ovoid is not None,
        "note": "no 10-point set meets all 40 lines exactly once; matches the classical "
                "fact that W(3,q) has no ovoids for q odd",
    }
    if ovoid is not None:  # would only fire if the search premise were wrong
        checks["m1"]["structure"] = concrete_check(
            1, [pts[i] for i in ovoid], pts, idx, wlines, pglines, planes)

    # ---- m = 3 : equivalent to m = 1 by complementation (line size q+1 = 4)
    checks["m3"] = {
        "equivalent_to_m1_by_complement": True,
        "note": "a 3-ovoid of W(3,3) has exactly the complement of a 1-ovoid; "
                "since no 1-ovoid exists, no 3-ovoid exists",
    }

    # ---- m = 2 : 432 hemisystems exist; local search for one and check moments
    h2 = find_2ovoid(pts, idx, wlines)
    checks["m2"] = {
        "search": "stochastic local search (swap moves, cost = sum_L (|S cap L|-2)^2)",
        "two_ovoid_found": h2 is not None,
    }
    if h2 is not None:
        S2 = [pts[i] for i in h2]
        checks["m2"]["structure"] = concrete_check(
            2, S2, pts, idx, wlines, pglines, planes)

    # ---- m = 4 : the whole point set is trivially a 4-ovoid
    checks["m4"] = concrete_check(4, allpts, pts, idx, wlines, pglines, planes)

    concrete = {
        "constructed": True,
        "n_points": len(pts), "n_wlines": len(wlines),
        "n_pglines": len(pglines), "n_planes": len(planes),
        "checks": checks,
        "summary": {
            "m1_exists": ovoid is not None,
            "m2_exists": h2 is not None,
            "m3_exists": False,
            "m4_exists": True,
        },
    }
except Exception as exc:  # pragma: no cover
    concrete = {"constructed": False, "error": repr(exc)}


# --------------------------------------------------------------------------
# Part C: output
# --------------------------------------------------------------------------

result = {
    "experiment": "independent_moment4",
    "date": "2026-12-01",
    "grid": {"q": QS, "m": "1..q+1"},
    "definitions": {
        "Pi": "(q^4-1)/(q-1) = (q+1)(q^2+1)",
        "n": "|S| = m(q^2+1)",
        "a": "number of planes with k1 points of S = |S|",
        "k1": "1+(q+1)(m-1)",
        "k2": "m(q+1)",
        "M_j": "a*C(k1,j)+(Pi-a)*C(k2,j)",
        "t3": "(M3-C(n,3))/q  (# PG-collinear triples of S)",
        "lb4": "Pi*(C(m,3)*(n-m)+C(m,4))  (# 4-subsets with >=3 points on a W-line)",
        "lb4_refined": "Pi*(C(m,3)*(n-m)+(q+1)*C(m,4))  (adds q*Pi*C(m,4) for the q+1-fold counting of 4-collinear subsets)",
        "M4_structure": "M4 = N4 + q*C4, N4=#coplanar 4-subsets, C4=#4-collinear 4-subsets",
    },
    "checks": {
        "M1_M2_identities_all_ok": m1m2_all,
        "t3_integral_all": integrality_all,
        "t3_bounds_all_ok": t3_bounds_all,
        "lb4_le_M4_all": all(r["lb4"] <= r["M4"] for r in records),
        "lb4_refined_le_M4_all": all(r["lb4_refined"] <= r["M4"] for r in records),
        "any_flag": bool(flags),
    },
    "flags": [
        {"q": r["q"], "m": r["m"], "reasons": r["flag_reasons"]}
        for r in flags
    ],
    "proved_nonexistent": sorted({(r["q"], r["m"]) for r in flags}),
    "records": records,
    "concrete_w33": concrete,
}

with open(os.path.join(OUT, "result.json"), "w", encoding="utf-8") as fh:
    json.dump(result, fh, indent=1, ensure_ascii=False)

# ---- console report -------------------------------------------------------
hdr = ("| q | m | |S| | t3 | t3 int | t3>=Pi*C(m,3) | t3<=C(|S|,3) | M4 | "
       "LB4 | LB4<=M4 | slack M4-LB4 | flag |")
print(hdr)
print("|---" * 13 + "|")
for r in records:
    print(f"| {r['q']} | {r['m']} | {r['n']} | {r['t3']} | "
          f"{'yes' if r['t3_integral'] else 'NO'} | "
          f"{'yes' if r['t3_lower_ok'] else 'NO'} ({r['t3_lower_bound']}) | "
          f"{'yes' if r['t3_upper_ok'] else 'NO'} | {r['M4']} | {r['lb4']} | "
          f"{'yes' if r['lb4'] <= r['M4'] else 'NO'} | {r['M4_minus_lb4']} | "
          f"{','.join(r['flag_reasons']) if r['flag'] else '-'} |")
print()
print("flags:", result["flags"])
print("M1/M2 identities ok:", m1m2_all, "| t3 integral:", integrality_all,
      "| t3 bounds ok:", t3_bounds_all)
print("concrete W(3,3):", json.dumps(concrete, indent=1)[:4000])
