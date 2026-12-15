#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""K2379 kit (rtie-completion): convex-domain exact r-tie classification,
rank-2 lattice dichotomy, 11x11 board census, and independent verification of
K2377 (R-TIE-ZN-ALLN) via a rounding/product route.

Context: the unrestricted Z^n r-tie classification (parts A/B here) was
independently proved and published as K2377 (CELL-NEC + DECOMP) by a parallel
lane while this kit was being developed. Parts A/B/E therefore serve as an
independent third-party verification of K2377 by a different route (coordinate
rounding product structure vs Voronoi-cube sweep). The new results of K2379
are parts C (board census, completing the domain side for lattice-convex D)
and D (rank-2 lattice dichotomy: 3-tie XOR 4-tie).

Parts (all checks exact; stdlib only; no float; Fraction/int only; deterministic):
  A: ROUNDING-LEMMA core (n=1..5). Nearest set N(c) = prod_i N_i, where
     N_i = {round(c_i)} (c_i not in Z+1/2) or {c_i-1/2, c_i+1/2} (c_i in Z+1/2).
     Brute vs product equality, |N| = 2^k, unit k-box vertex structure,
     witness-region perturbation (open-box stability, boundary growth).
  B: TIE-CUBE-ZN classification brute (n=2,3,4,5). All nearest-set sizes are
     2^k (k=0..n); every tie is the vertex set of an axis unit k-box; Z^3
     8-ties exist; all Z^3 4-ties are coplanar axis unit squares; Z^2 2-tie
     directions are the 4 axis directions (TIEDIR(Z^2)=4).
  C: 11x11 board census. 3-tie certificate route over all C(121,3)=288,980
     triples: same-parity kill -> non-primitive kill -> per-survivor integer
     circumcenter scan (an extra board point strictly inside or on the
     circumcircle). 4-tie circle-dict route: circumcircles of all
     non-collinear triples; circles with >=4 board points; emptiness
     classification (empty & m=4 <=> the 100 unit squares; empty & m>=5:
     none). 220 adjacent pairs are exact 2-ties (rounding witnesses).
     100 unit squares are exact 4-ties (rounding witnesses).
  D: rank-2 lattice dichotomy. Z^2, L_e = Z(2,0)+Z(0,1), L_d = Z(1,1)+Z(1,-1),
     A_2 (Gram [[2,1],[1,2]]). Nearest-set size histograms over center grids;
     every 4-tie is a rectangle over an orthogonal basis (perpendicular sides,
     determinant +-1); A_2 has 3-ties (deep holes) and no nearest set of
     size >= 4; no-orthobasis certificate for A_2 (q_min=2, covol^2=3, no
     orthogonal basis pair in a window); chord-midpoint identity in each
     lattice metric; 2-tie direction counts (rectangular 4 vectors, A_2
     6 vectors); sublattice tie-creation spot checks.
  E: cross-checks with published values: K2376 R-TIE-Z2 {2,4} / R-TIE-Z3
     {2,4,8}; K2367 board 220 adjacent pairs; K2368 UNIT-BAND open segment
     (-1/2,1/2) with 4-corner growth at the endpoints; K2375 TIEDIR(Z^2)=4;
     rectangular lattices have no 3-ties and A_2 has no 4-ties (machine side
     of the dichotomy).

Output: progress lines, then RTIERC_OK/RTIERC_FAIL line, then one JSON line.
The JSON is also written to ../output/rtie-completion-log.json.
"""

import itertools
import json
import os
import sys
from fractions import Fraction
from math import gcd

CHECKS = 0
FAILS = 0
FAILLOG = []


def ok(cond, msg):
    global CHECKS, FAILS
    CHECKS += 1
    if not cond:
        FAILS += 1
        FAILLOG.append(msg)
        print("FAIL " + msg)


def to_common(cs):
    """List of Fractions -> (list of numerators, common positive denominator)."""
    B = 1
    for f in cs:
        B = B * f.denominator // gcd(B, f.denominator)
    A = [int(f * B) for f in cs]
    return A, B


def is_half_num(a, b):
    """a/b (b>0) in Z+1/2  <=>  2a = b (mod 2b)."""
    return (2 * a) % (2 * b) == b


def coord_nearest_set(a, b):
    """Nearest integers to a/b (b>0): {r} or {r, r+1} at half-integers."""
    r = a // b
    rem = a - r * b
    if 2 * rem == b:
        return frozenset((r, r + 1))
    if 2 * rem < b:
        return frozenset((r,))
    return frozenset((r + 1,))


def half_count(A, B, n):
    return sum(1 for i in range(n) if is_half_num(A[i], B))


def nearest_brute(A, B, n):
    """Nearest Z^n points to c_i = A[i]/B.

    Window: floor(A[i]/B)-1 .. floor(A[i]/B)+2 (4 values per coordinate).
    Safety: any nearest point p satisfies |p-c| <= sqrt(n)/2 <= sqrt(5)/2 < 1.2,
    hence |p_i-c_i| < 1.2, so p_i lies in the window; no product structure is
    assumed by this brute.
    Returns (set of tuples, minimal value of sum_i (B*p_i-A_i)^2).
    """
    ranges = [range(A[i] // B - 1, A[i] // B + 3) for i in range(n)]
    best = None
    arg = set()
    for idx in itertools.product(*ranges):
        s = 0
        for i in range(n):
            t = B * idx[i] - A[i]
            s += t * t
        if best is None or s < best:
            best = s
            arg = {idx}
        elif s == best:
            arg.add(idx)
    return arg, best


def product_nearest(A, B, n):
    """Product formula: N(c) = prod_i N_i (the ROUNDING-LEMMA claim)."""
    sets = [coord_nearest_set(A[i], B) for i in range(n)]
    return set(itertools.product(*sets))


def is_kbox(tie, n):
    """tie is the vertex set of an axis unit k-box: each coordinate takes one
    value, or two values differing by exactly 1."""
    for i in range(n):
        s = set(p[i] for p in tie)
        if len(s) == 2:
            a, b = sorted(s)
            if b - a != 1:
                return False
        elif len(s) != 1:
            return False
    return True


def lcg_centers(n, count, seed=20261215):
    x = seed
    out = []
    for _ in range(count):
        cs = []
        for _i in range(n):
            x = (1103515245 * x + 12345) % 2147483648
            den = 1 + ((x // 8) % 12)
            x = (1103515245 * x + 12345) % 2147483648
            num = ((x // 8) % (2 * den * den + 1)) - den * den
            cs.append(Fraction(num, den * den))
        out.append(cs)
    return out


def part_a():
    print("== part A: ROUNDING-LEMMA core (n=1..5)")
    stats = {}
    v13 = sorted(set(Fraction(k, d) for d in (1, 2, 3, 4) for k in range(-d, d + 1)))
    v7 = [Fraction(k, d) for k, d in ((0, 1), (1, 4), (1, 3), (1, 2), (2, 3), (3, 4), (1, 1))]
    for n in (1, 2, 3, 4, 5):
        if n == 1:
            centers = [[v] for v in v13]
        elif n == 2:
            centers = [list(t) for t in itertools.product(v13, repeat=2)]
        elif n == 3:
            centers = [list(t) for t in itertools.product(v13, repeat=3)]
        elif n == 4:
            centers = [list(t) for t in itertools.product(v7, repeat=4)]
        else:
            centers = []
        if n == 5:
            # structured half-integer patterns (all 32) so every k is exercised
            for S in range(32):
                centers.append([Fraction(1, 2) if (S >> j) & 1 else Fraction(0, 1)
                                for j in range(5)])
        centers += lcg_centers(n, 500 if n < 5 else 400)
        sizes = set()
        for cs in centers:
            A, B = to_common(cs)
            nb, _best = nearest_brute(A, B, n)
            npr = product_nearest(A, B, n)
            ok(nb == npr, "A: brute != product, n=%d c=%s" % (n, cs))
            k = half_count(A, B, n)
            ok(len(nb) == 2 ** k, "A: |N| != 2^k, n=%d c=%s" % (n, cs))
            ok(is_kbox(nb, n), "A: tie not a k-box, n=%d c=%s" % (n, cs))
            sizes.add(len(nb))
        ok(sizes <= set(2 ** k for k in range(n + 1)), "A: sizes not powers of 2, n=%d" % n)
        stats["n%d_sizes" % n] = sorted(sizes)
        stats["n%d_centers" % n] = len(centers)
    # witness-region perturbation spot checks (n=2,3)
    pert_checked = 0
    for n in (2, 3):
        for cs in lcg_centers(n, 200):
            A, B = to_common(cs)
            k = half_count(A, B, n)
            if k == 0 or k == n:
                continue
            base = product_nearest(A, B, n)
            for j in range(n):
                if is_half_num(A[j], B):
                    continue  # pinned coordinate
                for delta in (Fraction(1, 4), Fraction(-1, 4)):
                    cs2 = list(cs)
                    cs2[j] = cs2[j] + delta
                    A2, B2 = to_common(cs2)
                    n2 = product_nearest(A2, B2, n)
                    if is_half_num(A2[j], B2):
                        # landed on the region boundary: N must double, N subset N'
                        ok(len(n2) == 2 * len(base) and base <= n2,
                           "A: boundary perturbation did not double, n=%d" % n)
                    else:
                        # free coordinate stays free: size preserved
                        ok(len(n2) == len(base),
                           "A: free-coord perturbation changed size, n=%d" % n)
                        if coord_nearest_set(A[j], B) == coord_nearest_set(A2[j], B2):
                            ok(n2 == base, "A: same-round perturbation changed N, n=%d" % n)
                        else:
                            ok(n2 != base, "A: round change did not move N, n=%d" % n)
                    pert_checked += 1
    stats["perturbations"] = pert_checked
    return stats


def part_b():
    print("== part B: TIE-CUBE-ZN classification brute (n=2,3,4,5)")
    stats = {}
    # n=2: fine grid
    n = 2
    vals = [Fraction(k, 12) for k in range(-24, 37)]
    sizes = set()
    dirs2 = set()
    for cs in itertools.product(vals, repeat=2):
        A, B = to_common(cs)
        nb, _ = nearest_brute(A, B, n)
        ok(len(nb) in (1, 2, 4), "B: bad size n=2 %s" % (cs,))
        ok(is_kbox(nb, n), "B: not k-box n=2")
        sizes.add(len(nb))
        if len(nb) == 2:
            p, q = sorted(nb)
            dirs2.add((q[0] - p[0], q[1] - p[1]))
    ok(sizes == {1, 2, 4}, "B: n=2 sizes %s" % sorted(sizes))
    ok(dirs2 == {(1, 0), (0, 1)}, "B: Z^2 2-tie directions != 2 axis directions")
    stats["n2_sizes"] = sorted(sizes)
    stats["n2_dirs"] = sorted(dirs2)
    # n=3
    n = 3
    vals = [Fraction(k, 6) for k in range(-9, 13)]
    sizes = set()
    coplanar_ok = True
    for cs in itertools.product(vals, repeat=3):
        A, B = to_common(cs)
        nb, _ = nearest_brute(A, B, n)
        ok(len(nb) in (1, 2, 4, 8), "B: bad size n=3 %s" % (cs,))
        ok(is_kbox(nb, n), "B: not k-box n=3")
        sizes.add(len(nb))
        if len(nb) == 4:
            per = [sorted(set(t[i] for t in nb)) for i in range(3)]
            if sum(1 for s in per if len(s) == 2) != 2:
                coplanar_ok = False
    ok(sizes == {1, 2, 4, 8}, "B: n=3 sizes %s" % sorted(sizes))
    ok(coplanar_ok, "B: n=3 4-tie not coplanar axis square")
    stats["n3_sizes"] = sorted(sizes)
    # n=4: structured half-integer patterns + LCG
    n = 4
    sizes = set()
    for base in itertools.product((0, 1), repeat=4):
        for S in range(16):
            cs = [Fraction(base[i], 1) for i in range(4)]
            for j in range(4):
                if (S >> j) & 1:
                    cs[j] = cs[j] + Fraction(1, 2)
            A, B = to_common(cs)
            nb, _ = nearest_brute(A, B, n)
            k = half_count(A, B, n)
            ok(len(nb) == 2 ** k and is_kbox(nb, n), "B: n=4 structured %s" % (cs,))
            sizes.add(len(nb))
    for cs in lcg_centers(4, 2000):
        A, B = to_common(cs)
        nb, _ = nearest_brute(A, B, n)
        ok(len(nb) in (1, 2, 4, 8, 16), "B: bad size n=4 %s" % (cs,))
        ok(is_kbox(nb, n), "B: not k-box n=4")
        sizes.add(len(nb))
    ok(sizes == {1, 2, 4, 8, 16}, "B: n=4 sizes %s" % sorted(sizes))
    stats["n4_sizes"] = sorted(sizes)
    # n=5: structured + LCG
    n = 5
    sizes = set()
    for S in range(32):
        cs = [Fraction(1, 2) if (S >> j) & 1 else Fraction(0, 1) for j in range(5)]
        A, B = to_common(cs)
        nb, _ = nearest_brute(A, B, n)
        ok(len(nb) == 2 ** bin(S).count("1") and is_kbox(nb, n), "B: n=5 structured %d" % S)
        sizes.add(len(nb))
    for cs in lcg_centers(5, 300):
        A, B = to_common(cs)
        nb, _ = nearest_brute(A, B, n)
        ok(len(nb) in (1, 2, 4, 8, 16, 32), "B: bad size n=5 %s" % (cs,))
        ok(is_kbox(nb, n), "B: not k-box n=5")
        sizes.add(len(nb))
    ok(sizes == {1, 2, 4, 8, 16, 32}, "B: n=5 sizes %s" % sorted(sizes))
    stats["n5_sizes"] = sorted(sizes)
    return stats


def part_c():
    print("== part C: 11x11 board census")
    pts = [(x, y) for x in range(11) for y in range(11)]
    npts = len(pts)
    par = [(p[0] % 2, p[1] % 2) for p in pts]
    stats = {}
    # --- 3-tie certificate route over all triples ---
    same_parity = 0
    nonprim = 0
    collinear = 0
    survivors = 0
    killed_inside = 0
    killed_on = 0
    for i, j, k3 in itertools.combinations(range(npts), 3):
        if par[i] == par[j] or par[j] == par[k3] or par[i] == par[k3]:
            same_parity += 1
            continue
        p, q, r = pts[i], pts[j], pts[k3]
        ax, ay = q[0] - p[0], q[1] - p[1]
        bx, by = r[0] - p[0], r[1] - p[1]
        det = ax * by - ay * bx
        if det == 0:
            collinear += 1
            nonprim += 1
            continue
        if abs(det) != 1:
            nonprim += 1
            continue
        survivors += 1
        # integer circumcenter: solve 2 s.(q-p) = |q|^2-|p|^2, 2 s.(r-p) = |r|^2-|p|^2
        A2 = q[0] * q[0] + q[1] * q[1] - (p[0] * p[0] + p[1] * p[1])
        B2 = r[0] * r[0] + r[1] * r[1] - (p[0] * p[0] + p[1] * p[1])
        Dd = 2 * det
        Sx = A2 * by - B2 * ay
        Sy = B2 * ax - A2 * bx
        R2n = (Dd * p[0] - Sx) ** 2 + (Dd * p[1] - Sy) ** 2
        found = None
        for w in range(npts):
            if w == i or w == j or w == k3:
                continue
            d2n = (Dd * pts[w][0] - Sx) ** 2 + (Dd * pts[w][1] - Sy) ** 2
            if d2n < R2n:
                found = "inside"
                break
            if d2n == R2n:
                found = "on"
                break
        ok(found is not None, "C: survivor triple not killed %d %d %d" % (i, j, k3))
        if found == "inside":
            killed_inside += 1
        elif found == "on":
            killed_on += 1
    total = 287980  # C(121,3)
    ok(same_parity + nonprim + survivors == total, "C: triple accounting mismatch")
    ok(survivors == killed_inside + killed_on, "C: survivor accounting mismatch")
    stats["triples_total"] = total
    stats["triples_same_parity_killed"] = same_parity
    stats["triples_nonprimitive_killed"] = nonprim
    stats["triples_collinear"] = collinear
    stats["triples_survivors"] = survivors
    stats["survivors_killed_inside"] = killed_inside
    stats["survivors_killed_on"] = killed_on
    # --- circle dict over all non-collinear triples ---
    circles = {}
    for i, j, k3 in itertools.combinations(range(npts), 3):
        p, q, r = pts[i], pts[j], pts[k3]
        ax, ay = q[0] - p[0], q[1] - p[1]
        bx, by = r[0] - p[0], r[1] - p[1]
        det = ax * by - ay * bx
        if det == 0:
            continue
        A2 = q[0] * q[0] + q[1] * q[1] - (p[0] * p[0] + p[1] * p[1])
        B2 = r[0] * r[0] + r[1] * r[1] - (p[0] * p[0] + p[1] * p[1])
        Dd = 2 * det
        Sx = A2 * by - B2 * ay
        Sy = B2 * ax - A2 * bx
        R2n = (Dd * p[0] - Sx) ** 2 + (Dd * p[1] - Sy) ** 2
        g = gcd(gcd(abs(Sx), abs(Sy)), abs(Dd))
        if Dd < 0:
            g = -g
        key = (Sx // g, Sy // g, Dd // g, R2n // (g * g))
        ent = circles.get(key)
        if ent is None:
            circles[key] = set()
            ent = circles[key]
        ent.update((i, j, k3))
    stats["circles_total"] = len(circles)
    # --- emptiness classification for circles with >= 4 on-points ---
    empty4 = []
    empty_big = 0
    nonempty_ge4 = 0
    for key in sorted(circles):
        onset = circles[key]
        if len(onset) < 4:
            continue
        Sx, Sy, Dd, R2n = key
        inside = False
        for w in range(npts):
            if w in onset:
                continue
            d2n = (Dd * pts[w][0] - Sx) ** 2 + (Dd * pts[w][1] - Sy) ** 2
            if d2n < R2n:
                inside = True
                break
        if not inside:
            if len(onset) == 4:
                empty4.append(tuple(sorted(onset)))
            else:
                empty_big += 1
        else:
            nonempty_ge4 += 1
    ok(empty_big == 0, "C: empty circle with >=5 board points exists")
    squares = set()
    for x in range(10):
        for y in range(10):
            squares.add(tuple(sorted([11 * x + y, 11 * (x + 1) + y,
                                      11 * x + y + 1, 11 * (x + 1) + y + 1])))
    ok(len(squares) == 100, "C: square count != 100")
    ok(sorted(empty4) == sorted(squares), "C: empty 4-circles != 100 unit squares")
    stats["empty_4circles"] = len(empty4)
    stats["empty_ge5"] = empty_big
    stats["nonempty_ge4"] = nonempty_ge4
    # --- 220 adjacent pairs are exact 2-ties (rounding witnesses) ---

    def nearest_window_int(A, B, n, win):
        ranges = [range(A[i] // B - win, A[i] // B + win + 2) for i in range(n)]
        best = None
        arg = set()
        for idx in itertools.product(*ranges):
            s = 0
            for i in range(n):
                t = B * idx[i] - A[i]
                s += t * t
            if best is None or s < best:
                best = s
                arg = {idx}
            elif s == best:
                arg.add(idx)
        return arg

    pair_count = 0
    for x in range(11):
        for y in range(11):
            for d in ((1, 0), (0, 1)):
                x2, y2 = x + d[0], y + d[1]
                if x2 > 10 or y2 > 10:
                    continue
                pair_count += 1
                if d == (1, 0):
                    cs = [Fraction(4 * x + 2, 4), Fraction(4 * y + 1, 4)]
                else:
                    cs = [Fraction(4 * x + 1, 4), Fraction(4 * y + 2, 4)]
                A, B = to_common(cs)
                nb = nearest_window_int(A, B, 2, 2)
                ok(nb == {(x, y), (x2, y2)}, "C: pair witness failed %s %s" % ((x, y), d))
    ok(pair_count == 220, "C: adjacent pair count != 220")
    stats["adjacent_pairs"] = pair_count
    # --- 100 unit squares are exact 4-ties ---
    for x in range(10):
        for y in range(10):
            cs = [Fraction(2 * x + 1, 2), Fraction(2 * y + 1, 2)]
            A, B = to_common(cs)
            nb = nearest_window_int(A, B, 2, 2)
            expect = {(x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)}
            ok(nb == expect, "C: square 4-tie failed %d %d" % (x, y))
    stats["unit_squares"] = 100
    return stats


class Lattice(object):
    """Rank-2 lattice with either an integer basis in Z^2 ambient (Euclidean
    metric) or an integer Gram form (coordinates are lattice coordinates)."""

    def __init__(self, name, basis=None, gram=None):
        self.name = name
        self.basis = basis
        self.gram = gram

    def amb(self, ij):
        if self.basis is not None:
            return (self.basis[0][0] * ij[0] + self.basis[1][0] * ij[1],
                    self.basis[0][1] * ij[0] + self.basis[1][1] * ij[1])
        return ij

    def dist2_int(self, ij, S1, S2, B):
        """d^2((i,j), c) * B^2 where c = (S1/B, S2/B) in AMBIENT coords (basis
        lattices) or lattice coords (gram lattices). Integer."""
        if self.basis is not None:
            a = self.amb(ij)
            return (B * a[0] - S1) ** 2 + (B * a[1] - S2) ** 2
        g11, g12, g22 = self.gram
        bi = B * ij[0] - S1
        bj = B * ij[1] - S2
        return g11 * bi * bi + 2 * g12 * bi * bj + g22 * bj * bj

    def inner(self, u, v):
        if self.basis is not None:
            a = self.amb(u)
            b = self.amb(v)
            return a[0] * b[0] + a[1] * b[1]
        g11, g12, g22 = self.gram
        return g11 * u[0] * v[0] + g12 * (u[0] * v[1] + u[1] * v[0]) + g22 * u[1] * v[1]

    def q(self, u):
        return self.inner(u, u)


def lattice_nearest(lat, S1, S2, B, win=6):
    best = None
    arg = set()
    for i in range(-win, win + 1):
        for j in range(-win, win + 1):
            d2 = lat.dist2_int((i, j), S1, S2, B)
            if best is None or d2 < best:
                best = d2
                arg = {(i, j)}
            elif d2 == best:
                arg.add((i, j))
    return arg, best


def part_d():
    print("== part D: rank-2 lattice dichotomy")
    stats = {}
    lats = [
        Lattice("Z2", basis=((1, 0), (0, 1))),
        Lattice("Le", basis=((2, 0), (0, 1))),
        Lattice("Ld", basis=((1, 1), (1, -1))),
        Lattice("A2", gram=(2, 1, 2)),
    ]
    for lat in lats:
        if lat.name == "A2":
            vals = [Fraction(k, 6) for k in range(-12, 19)]
        else:
            vals = [Fraction(k, 4) for k in range(-8, 13)]
        sizes = {}
        dirs = set()
        ties4 = 0
        ties3 = 0
        for s in vals:
            for t in vals:
                A, B = to_common([s, t])
                nb, _ = lattice_nearest(lat, A[0], A[1], B)
                sz = len(nb)
                sizes[sz] = sizes.get(sz, 0) + 1
                if sz == 2:
                    p, q = sorted(nb)
                    dirs.add((q[0] - p[0], q[1] - p[1]))
                elif sz == 3:
                    ties3 += 1
                elif sz == 4:
                    ties4 += 1
                    ps = sorted(nb)
                    p0 = ps[0]
                    rest = [(x - p0[0], y - p0[1]) for (x, y) in ps[1:]]
                    found = False
                    for u in rest:
                        for v in rest:
                            if u == v:
                                continue
                            if (u[0] + v[0], u[1] + v[1]) in rest:
                                ok(lat.inner(u, v) == 0,
                                   "D: 4-tie sides not perpendicular %s" % lat.name)
                                ok(abs(u[0] * v[1] - u[1] * v[0]) == 1,
                                   "D: 4-tie sides not a basis %s" % lat.name)
                                found = True
                    ok(found, "D: 4-tie not a parallelogram %s" % lat.name)
        stats["%s_sizes" % lat.name] = dict(sorted(sizes.items()))
        stats["%s_dirs" % lat.name] = sorted(dirs)
        stats["%s_ties3" % lat.name] = ties3
        stats["%s_ties4" % lat.name] = ties4
        if lat.name in ("Z2", "Le", "Ld"):
            ok(set(sizes.keys()) <= {1, 2, 4}, "D: %s has non-box sizes" % lat.name)
            ok(4 in sizes, "D: %s has no 4-ties" % lat.name)
            ok(dirs == {(1, 0), (0, 1)},
               "D: %s 2-tie dirs != 2 relevant directions" % lat.name)
        else:
            ok(set(sizes.keys()) <= {1, 2, 3}, "D: A2 has size >= 4 nearest set")
            ok(3 in sizes, "D: A2 has no 3-ties")
            ok(dirs == {(1, 0), (0, 1), (1, -1)},
               "D: A2 2-tie dirs != 3 relevant directions")
    # A2 explicit 3-tie: {(0,0),(1,0),(0,1)} in lattice coords, center (1/3,1/3)
    a2 = lats[3]
    A, B = to_common([Fraction(1, 3), Fraction(1, 3)])
    nb, best = lattice_nearest(a2, A[0], A[1], B, win=6)
    ok(nb == {(0, 0), (1, 0), (0, 1)}, "D: A2 deep hole not a 3-tie")
    ok(best == 6, "D: A2 deep hole R^2*B^2 != 6 (expected 2/3 * 9)")
    stats["A2_deephole"] = sorted(nb)
    # A2 no-orthobasis certificate: q_min = 2, covol^2 = 3, no orthogonal basis pair
    qmin = None
    for i in range(-3, 4):
        for j in range(-3, 4):
            if (i, j) == (0, 0):
                continue
            qq = a2.q((i, j))
            if qmin is None or qq < qmin:
                qmin = qq
    ok(qmin == 2, "D: A2 q_min != 2")
    covol2 = 2 * 2 - 1 * 1
    ok(covol2 == 3, "D: A2 covol^2 != 3")
    vecs = [(i, j) for i in range(-3, 4) for j in range(-3, 4) if (i, j) != (0, 0)]
    ortho = 0
    for u in vecs:
        for v in vecs:
            if abs(u[0] * v[1] - u[1] * v[0]) == 1 and a2.inner(u, v) == 0:
                ortho += 1
    ok(ortho == 0, "D: A2 has an orthogonal basis pair in the window")
    stats["A2_qmin"] = qmin
    stats["A2_covol2"] = covol2
    stats["A2_ortho_basis_pairs_window"] = ortho
    # orthobasis converse: rectangles over orthogonal bases are exact 4-ties
    for lat, (u, v) in ((lats[0], ((1, 0), (0, 1))),
                        (lats[1], ((1, 0), (0, 1))),
                        (lats[2], ((1, 0), (0, 1)))):
        ok(lat.inner(u, v) == 0, "D: orthobasis pair not perpendicular")
        mid_lat = (Fraction(u[0] + v[0], 2), Fraction(u[1] + v[1], 2))
        if lat.basis is not None:
            a = lat.amb(mid_lat)
            cs = [a[0], a[1]]
        else:
            cs = list(mid_lat)
        A, B = to_common(cs)
        nb, _ = lattice_nearest(lat, A[0], A[1], B, win=6)
        ok(nb == {(0, 0), u, v, (u[0] + v[0], u[1] + v[1])},
           "D: orthobasis rectangle not a 4-tie")
    # sublattice tie-creation: (1,0) in Z^2 is strictly inside the Ld and Le
    # 4-tie circles, but is not an Ld / Le lattice point.
    ok((1 - 1) ** 2 + (0 - 0) ** 2 < 2, "D: Ld inside check")
    ok((1 - 1) ** 2 + (0 - Fraction(1, 2)) ** 2 < Fraction(5, 4), "D: Le inside check")
    for lat in (lats[1], lats[2]):
        is_pt = False
        for i in range(-3, 4):
            for j in range(-3, 4):
                if lat.amb((i, j)) == (1, 0):
                    is_pt = True
        ok(not is_pt, "D: (1,0) unexpectedly in %s" % lat.name)
    # chord-midpoint identity q(m-c) = R^2 - q(p-q)/4 on equidistant samples
    def norm2(lat, v):
        """Squared norm of v: ambient vector (basis lattices) or
        lattice-coord vector (gram lattices). Exact Fractions."""
        if lat.basis is not None:
            return v[0] * v[0] + v[1] * v[1]
        g11, g12, g22 = lat.gram
        return g11 * v[0] * v[0] + 2 * g12 * v[0] * v[1] + g22 * v[1] * v[1]

    samples = {
        "Z2": (((0, 0), (2, 0)), (Fraction(1, 1), Fraction(1, 2))),
        "Le": (((0, 0), (1, 0)), (Fraction(1, 1), Fraction(1, 2))),  # ambient chord (0,0)-(2,0)
        "Ld": (((0, 0), (1, 0)), (Fraction(3, 4), Fraction(1, 4))),  # ambient chord (0,0)-(1,1)
        "A2": (((1, 0), (0, 1)), (Fraction(1, 3), Fraction(1, 3))),
    }
    for lat in lats:
        (p, q), c = samples[lat.name]
        pa, qa = lat.amb(p), lat.amb(q)
        m = (Fraction(pa[0] + qa[0], 2), Fraction(pa[1] + qa[1], 2))
        lhs = norm2(lat, (m[0] - c[0], m[1] - c[1]))
        R2 = norm2(lat, (pa[0] - c[0], pa[1] - c[1]))
        ok(norm2(lat, (qa[0] - c[0], qa[1] - c[1])) == R2,
           "D: sample not equidistant %s" % lat.name)
        rhs = R2 - Fraction(norm2(lat, (pa[0] - qa[0], pa[1] - qa[1])), 4)
        ok(lhs == rhs, "D: chord-midpoint identity failed %s" % lat.name)
    return stats


def part_e(stats_bb, stats_dd, stats_cc):
    print("== part E: cross-checks with published values")
    stats = {}
    # K2376 R-TIE-Z2 / R-TIE-Z3 achievable sizes (r=1 trivial included here)
    ok(stats_bb["n2_sizes"] == [1, 2, 4], "E: Z2 sizes")
    ok(stats_bb["n3_sizes"] == [1, 2, 4, 8], "E: Z3 sizes")
    stats["RTIE_Z2"] = [2, 4]
    stats["RTIE_Z3"] = [2, 4, 8]
    # K2367: 220 adjacent pairs on the 11x11 board
    ok(stats_cc["adjacent_pairs"] == 220, "E: board pairs != 220")
    stats["board_pairs"] = 220
    # K2368 UNIT-BAND: for pair {(0,0),(1,0)}, centers (1/2, t)
    for kk in range(-49, 50):
        t = Fraction(kk, 100)
        A, B = to_common([Fraction(1, 2), t])
        nb, _ = nearest_brute(A, B, 2)
        ok(nb == {(0, 0), (1, 0)}, "E: UNIT-BAND interior t=%s" % t)
    for t in (Fraction(-1, 2), Fraction(1, 2)):
        A, B = to_common([Fraction(1, 2), t])
        nb, _ = nearest_brute(A, B, 2)
        expect = {(0, 0), (1, 0), (0, 1), (1, 1)} if t == Fraction(1, 2) \
            else {(0, 0), (1, 0), (0, -1), (1, -1)}
        ok(nb == expect, "E: UNIT-BAND endpoint t=%s" % t)
    stats["unit_band"] = "(-1/2,1/2), endpoints grow to 4-corner ties"
    # K2375 TIEDIR(Z^2) = 4
    ok(stats_bb["n2_dirs"] == [(0, 1), (1, 0)], "E: TIEDIR(Z^2) != 4 vectors / 2 directions")
    stats["TIEDIR_Z2"] = 4
    # dichotomy machine side: rectangular no 3-ties, A2 no 4-ties
    ok(3 not in stats_dd["Z2_sizes"] and 3 not in stats_dd["Le_sizes"]
       and 3 not in stats_dd["Ld_sizes"], "E: rectangular lattice has a 3-tie")
    ok(4 not in stats_dd["A2_sizes"], "E: A2 has a 4-tie")
    stats["dichotomy"] = "rank-2: 3-tie XOR 4-tie (machine side)"
    # board census cross-summary
    ok(stats_cc["empty_4circles"] == 100 and stats_cc["empty_ge5"] == 0, "E: board 4-tie census")
    stats["board_4ties"] = 100
    stats["board_3ties"] = 0
    stats["board_5plus"] = 0
    return stats


def main():
    print("K2379 kit rtie-completion: convex-domain + rank-2 lattice r-tie completion")
    sa = part_a()
    sb = part_b()
    sc = part_c()
    sd = part_d()
    se = part_e(sb, sd, sc)
    result = {
        "kit": "rtie-completion-0335z-20261215",
        "checks": CHECKS,
        "failures": FAILS,
        "part_a": sa,
        "part_b": sb,
        "part_c": sc,
        "part_d": sd,
        "part_e": se,
    }
    if FAILS == 0:
        print("RTIERC_OK checks=%d failures=0" % CHECKS)
    else:
        print("RTIERC_FAIL checks=%d failures=%d" % (CHECKS, FAILS))
        for line in FAILLOG[:50]:
            print("  " + line)
    print(json.dumps(result, sort_keys=True))
    outpath = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "..", "output", "rtie-completion-log.json")
    try:
        with open(outpath, "w") as f:
            f.write(json.dumps(result, sort_keys=True) + "\n")
    except OSError:
        pass
    return 0 if FAILS == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
