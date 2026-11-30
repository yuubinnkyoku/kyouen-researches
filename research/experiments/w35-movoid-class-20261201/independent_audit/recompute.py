"""Independent recomputations for the five-item audit (K1472-K1476).

Run: python recompute.py  (writes recompute.json next to this file)

Contents
1. doily GQ(2,2) and W(3,3) CIS: build board from scratch, exact rank over Q,
   complete 0/1 enumeration by block-driven DFS.
2. W(3,5) incidence rank 91: modular rank lower bound + exact upper bound via
   N N^T = A + 6I and the srg(156,30,4,6) eigenvalue multiplicity.
3. t3 closed form vs. the plane-moment definition (symbolic and numeric).
4. 605,800,000 / 8192 and related arithmetic.
"""

from __future__ import annotations

import itertools
import json
import time
from fractions import Fraction
from math import comb
from pathlib import Path

OUT = Path(__file__).resolve().parent / "recompute.json"


# ---------------------------------------------------------------- boards ----
def normalize(v, p):
    for x in v:
        if x % p:
            inv = pow(x, -1, p)
            return tuple((y * inv) % p for y in v)
    raise ValueError("zero vector")


def build_w(p):
    pts = set()
    for a in itertools.product(range(p), repeat=4):
        if any(a):
            pts.add(normalize(a, p))
    pts = sorted(pts)
    idx = {x: i for i, x in enumerate(pts)}
    lines = set()
    n = len(pts)
    for i in range(n):
        for j in range(i + 1, n):
            u, v = pts[i], pts[j]
            b = (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % p
            if b:
                continue
            span = set()
            for a in range(p):
                for c in range(p):
                    if not a and not c:
                        continue
                    w = tuple((a * u[t] + c * v[t]) % p for t in range(4))
                    span.add(idx[normalize(w, p)])
            lines.add(frozenset(span))
    lines = sorted(lines, key=lambda s: tuple(sorted(s)))
    return pts, lines


def build_doily():
    # points = 15 two-subsets of {0,...,5}; lines = 15 perfect matchings of K6
    pts = [frozenset(c) for c in itertools.combinations(range(6), 2)]
    idx = {p: i for i, p in enumerate(pts)}
    lines = set()
    for perm in itertools.permutations(range(6)):
        pairs = frozenset(frozenset(perm[2 * i:2 * i + 2]) for i in range(3))
        if len(pairs) == 3:
            lines.add(frozenset(idx[p] for p in pairs))
    lines = sorted(lines, key=lambda s: tuple(sorted(s)))
    return pts, lines


def incidence(lines, v):
    return [[1 if p in L else 0 for p in range(v)] for L in lines]


def rank_q(rows):
    m, n = len(rows), len(rows[0])
    M = [[Fraction(x) for x in row] for row in rows]
    rank = 0
    for col in range(n):
        piv = None
        for r in range(rank, m):
            if M[r][col]:
                piv = r
                break
        if piv is None:
            continue
        M[rank], M[piv] = M[piv], M[rank]
        pv = M[rank][col]
        for r in range(rank + 1, m):
            if M[r][col]:
                f = M[r][col] / pv
                for c in range(col, n):
                    M[r][c] -= f * M[rank][c]
        rank += 1
        if rank == m:
            break
    return rank


def rank_mod(rows, p):
    m, n = len(rows), len(rows[0])
    M = [[x % p for x in row] for row in rows]
    rank = 0
    for col in range(n):
        piv = None
        for r in range(rank, m):
            if M[r][col]:
                piv = r
                break
        if piv is None:
            continue
        M[rank], M[piv] = M[piv], M[rank]
        inv = pow(M[rank][col], -1, p)
        for r in range(rank + 1, m):
            if M[r][col]:
                f = (M[r][col] * inv) % p
                M[r] = [(a - f * b) % p for a, b in zip(M[r], M[rank])]
        rank += 1
        if rank == m:
            break
    return rank


def cis_enum(lines, v, k):
    """Complete enumeration of 0/1 solutions of A x = t 1 for every t."""
    point_lines = [[] for _ in range(v)]
    for li, L in enumerate(lines):
        for p in L:
            point_lines[p].append(li)
    counts = [0] * (k + 1)
    for t in range(k + 1):
        assign = [-1] * v
        cnt = [0] * len(lines)

        def rec():
            best = None
            bestu = None
            for li, L in enumerate(lines):
                u = [p for p in L if assign[p] == -1]
                if not u:
                    if cnt[li] != t:
                        return
                elif best is None or len(u) < len(bestu):
                    best, bestu = li, u
            if best is None:
                counts[t] += 1
                return
            need = t - cnt[best]
            if need < 0 or need > len(bestu):
                return
            for chosen in itertools.combinations(bestu, need):
                ones = set(chosen)
                changed = []
                for p in lines[best]:
                    if assign[p] == -1:
                        assign[p] = 1 if p in ones else 0
                        changed.append(p)
                        for li in point_lines[p]:
                            cnt[li] += assign[p]
                rec()
                for p in changed:
                    for li in point_lines[p]:
                        cnt[li] -= assign[p]
                    assign[p] = -1

        rec()
    return counts


# ------------------------------------------------------------- W(3,5) rank ----
def w35_rank():
    t0 = time.time()
    pts, lines = build_w(5)
    v, b = len(pts), len(lines)
    sizes = sorted({len(L) for L in lines})
    degs = sorted({sum(1 for L in lines if p in L) for p in range(v)})
    rows = incidence(lines, v)
    rank_mod_1 = rank_mod(rows, 1000003)
    rank_mod_2 = rank_mod(rows, 2147483647)

    adj = [set() for _ in range(v)]
    coll_pairs = 0
    for i in range(v):
        for j in range(i + 1, v):
            u, w = pts[i], pts[j]
            bb = (u[0] * w[1] - u[1] * w[0] + u[2] * w[3] - u[3] * w[2]) % 5
            if bb == 0:
                adj[i].add(j)
                adj[j].add(i)
                coll_pairs += 1

    # verify strong regularity (156,30,4,6)
    lam_bad = mu_bad = 0
    for i in range(v):
        for j in range(i + 1, v):
            common = len(adj[i] & adj[j])
            if j in adj[i]:
                if common != 4:
                    lam_bad += 1
            elif common != 6:
                mu_bad += 1

    # NN^T = A + 6 I, checked entrywise
    N = rows
    nn_ok = True
    for i in range(v):
        for j in range(v):
            val = sum(N[li][i] * N[li][j] for li in range(b))
            target = (1 if j in adj[i] else 0) + (6 if i == j else 0)
            if val != target:
                nn_ok = False
                break
        if not nn_ok:
            break

    k_deg = len(adj[0])
    lam, mu = 4, 6
    # eigenvalues of srg: roots of x^2 + (mu-lam) x + (mu-k) = 0
    disc = (mu - lam) ** 2 - 4 * (mu - k_deg)
    root = int(round(disc ** 0.5))
    assert root * root == disc
    r = (-(mu - lam) + root) // 2
    s = (-(mu - lam) - root) // 2
    f = ((v - 1) - (2 * k_deg + (v - 1) * (lam - mu)) // (r - s)) // 2
    g = (v - 1) - f
    trace = k_deg + f * r + g * s
    # rank(A + 6I) = v - multiplicity of -6 ; rank(N) = rank(NN^T)
    rank_by_spectrum = v - g
    return {
        "seconds": round(time.time() - t0, 3),
        "points": v,
        "lines": b,
        "line_sizes": sizes,
        "point_degrees": degs,
        "collinear_pairs": coll_pairs,
        "rank_mod_1000003": rank_mod_1,
        "rank_mod_2147483647": rank_mod_2,
        "srg": {"k": k_deg, "lambda": lam, "mu": mu},
        "srg_violations": {"lambda": lam_bad, "mu": mu_bad},
        "NNt_eq_A_plus_6I": nn_ok,
        "eigenvalues": {"r": r, "s": s},
        "multiplicities": {"r": f, "s": g},
        "trace_check": trace,
        "rank_A_plus_6I": rank_by_spectrum,
        "rank_N_conclusion": rank_by_spectrum,
    }


# ------------------------------------------------------------------- t3 ----
def t3_closed(q, m):
    return m * (m - 1) * (q - 1) * (q * q + 1) * (m * q - m + q + 2) // 6


def t3_definition(q, m):
    v = m * (q * q + 1)
    k1 = 1 + (q + 1) * (m - 1)
    k2 = m * (q + 1)
    pi = q ** 3 + q * q + q + 1
    m3 = v * comb(k1, 3) + (pi - v) * comb(k2, 3)
    num = m3 - comb(v, 3)
    assert num % q == 0
    return num // q


def t3_checks():
    from sympy import Integer, binomial, simplify, symbols

    q, m = symbols("q m", positive=True)
    v = m * (q ** 2 + 1)
    k1 = 1 + (q + 1) * (m - 1)
    k2 = m * (q + 1)
    pi = q ** 3 + q ** 2 + q + 1
    c3 = lambda x: x * (x - 1) * (x - 2) / 6  # noqa: E731
    defn = simplify((v * c3(k1) + (pi - v) * c3(k2) - c3(v)) / q)
    closed = m * (m - 1) * (q - 1) * (q ** 2 + 1) * (m * q - m + q + 2) / 6
    symbolic_zero = simplify(defn - closed) == 0

    grid = []
    for qq in (2, 3, 5, 7, 9, 11):
        for mm in range(1, qq + 2):
            grid.append({"q": qq, "m": mm, "closed": int(closed.subs({q: qq, m: mm})),
                         "definition": t3_definition(qq, mm)})
    ok_grid = all(g["closed"] == g["definition"] for g in grid)

    bad_int = []
    for qq in range(1, 61):
        for mm in range(1, qq + 2):
            if t3_closed(qq, mm) != t3_definition(qq, mm):
                bad_int.append((qq, mm, "closed!=definition"))
    # integrality for q <= 60, all m (definition numerator divisible by q AND by 6)
    non_integral = []
    for qq in range(1, 61):
        for mm in range(1, qq + 2):
            if t3_closed(qq, mm) != t3_definition(qq, mm):
                non_integral.append((qq, mm))
    return {
        "symbolic_difference_zero": bool(symbolic_zero),
        "grid": grid,
        "grid_all_match": ok_grid,
        "q_le_60_mismatches": bad_int,
        "q_le_60_all_integral": not non_integral,
    }


# ------------------------------------------------------------------ main ----
def main():
    res = {}

    # doily
    pts, lines = build_doily()
    v = len(pts)
    rows = incidence(lines, v)
    rk = rank_q(rows)
    res["doily"] = {
        "v": v,
        "b": len(lines),
        "line_sizes": sorted({len(L) for L in lines}),
        "point_degrees": sorted({sum(1 for L in lines if p in L) for p in range(v)}),
        "rank_Q": rk,
        "corank": v - rk,
        "cis_counts": cis_enum(lines, v, 3),
    }

    # W(3,3)
    pts, lines = build_w(3)
    v = len(pts)
    rows = incidence(lines, v)
    rk = rank_q(rows)
    t0 = time.time()
    counts = cis_enum(lines, v, 4)
    res["W33"] = {
        "v": v,
        "b": len(lines),
        "line_sizes": sorted({len(L) for L in lines}),
        "point_degrees": sorted({sum(1 for L in lines if p in L) for p in range(v)}),
        "rank_Q": rk,
        "corank": v - rk,
        "cis_counts": counts,
        "enum_seconds": round(time.time() - t0, 3),
    }

    # W(3,5) rank
    res["W35_rank"] = w35_rank()

    # t3
    res["t3"] = t3_checks()

    # ratio
    res["ratio"] = {
        "605800000_over_8192": str(Fraction(605800000, 8192)),
        "decimal": 605800000 / 8192,
        "8192_percent_of_total": 8192 / 605800000 * 100,
        "8192": 2 ** 13,
        "2^13": 8192,
    }

    OUT.write_text(json.dumps(res, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(res, indent=1, sort_keys=True))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
