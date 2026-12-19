#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""collapse_general.py -- universal classification of k-ladder collapse points.

Theorem CG (fast lane s11, 1005z session, claim 2026-12-19-1005z):
For the k-ladder model (Corollary Tka, K2649) with rungs r = 0..k,

    z_r = (t - i)^(k+r) * (t + i)^(k-r),   t = cot(theta) > 1,
    R = |z_r| = (t^2 + 1)^k (equal for all r),  arg z_r = -2 r theta,
    rung 0  -> 2 points (0, +-R),
    rung r >= 1 -> 4 points (+-x_r, +-H_r) with H_r = Re z_r, x_r = Im z_r,

the collapse set {t > 1 : W(t) = D(t) = 0} equals

    { cot(pi*a/b) : gcd(a,b) = 1, 1 <= a < b/4, 2*(b/gcd(b,2)) <= k }.

Hand proof in proof.md.  Machine part (this file, all exact integer /
Fraction arithmetic except the labelled numeric third path):

  crosscheck  exhaustive census == formula over k = 1..KMAX, b <= 4k
              (complete candidate space by Lemma 2), both directions,
              full multiset equality, total = 4k+2, closed form 2D <= k.
  published   crosscheck vs COLLAPSE6/7/8 (K2655/K2657, K2658, K2660),
              K2658 class-structure and t=1 boundary notes, exact radical
              identification of the anchor values in multiquadratic
              towers (no division: (t+i)^(2n) == (t^2+1)^n order checks).
  firstk      first-appearance k*(b) = 2D table (census-verified).
  numeric     float third path (direct point computation + clustering).
  predictions collapse sets k = 1..24 with float values and radicals.
  selftest    small internal consistency checks.
  all         everything.

Deterministic, stdlib only.
"""

import json
import math
import sys
from fractions import Fraction
from math import gcd

KMAX = 30
NUMKMAX = 12
FIRSTK_BMAX = 60

# ==========================================================================
# exact census: multiset of normalized point directions as exponents mod 4b
# ==========================================================================

def census(k, a, b):
    """Exact multiplicity census for the model at theta = pi*a/b.

    Each point occurrence, normalized to radius R, has direction
    exp(i*pi*m/(2b)) for an integer exponent m mod 4b:

      rung r >= 1: point set = {+-i z_r, +-i conj(z_r)}
          i z_r       -> m = b - 4ra
          -i z_r      -> m = b - 4ra + 2b
          i conj z_r  -> m = b + 4ra
          -i conj z_r -> m = b + 4ra + 2b           (all mod 4b)
      rung 0 (z_0 = R real, exactly 2 points (0,+-R) = +-iR)
          -> m = b once, m = 3b once.

    Returns (mult dict m -> multiplicity, max multiplicity, total).
    """
    M = 4 * b
    mult = {}

    def add(m, w=1):
        m %= M
        mult[m] = mult.get(m, 0) + w

    add(b, 1)
    add(3 * b, 1)
    for r in range(1, k + 1):
        e1 = (b - 4 * r * a) % M
        e2 = (b + 4 * r * a) % M
        add(e1, 1)
        add(e2, 1)
        add(e1 + 2 * b, 1)
        add(e2 + 2 * b, 1)
    total = sum(mult.values())
    mx = max(mult.values())
    return mult, mx, total


# ==========================================================================
# closed-form classification (the formula path)
# ==========================================================================

def formula_classes(k, a, b):
    """Closed-form class decomposition at theta = pi*a/b.

    D = b/gcd(b,2).  Rungs r != r' share their whole point set iff
    r = +- r' (mod D).  Degeneracy of rung r >= 1:
      real  (z_r = +-R, points (0,+-R) x2 each)  iff D | r
      imag  (z_r = +-iR, points (+-R,0) x2 each) iff 4|b and r = D/2 (mod D)
      generic: 4 distinct positions x1 each.
    """
    D = b // gcd(b, 2)
    real_rungs = list(range(D, k + 1, D))
    imag_rungs = []
    if b % 4 == 0:
        h = D // 2
        if h >= 1:
            imag_rungs = list(range(h, k + 1, D))
    generic_classes = []
    seen = set()
    for s in range(1, D):
        if s in seen:
            continue
        s2 = D - s
        seen.add(s)
        seen.add(s2)
        if s == s2:
            continue  # D/2 class = imaginary class (only exists when 4|b)
        members = [r for r in range(1, k + 1) if r % D in (s, s2)]
        if not members:
            continue
        for r in members:
            assert (2 * r * a) % b != 0, "real rung inside generic class"
            assert not (b % 4 == 0 and r % D == D // 2), \
                "imag rung inside generic class"
        r0 = members[0]
        base = {(b - 4 * r0 * a) % (4 * b), (b + 4 * r0 * a) % (4 * b),
                (b - 4 * r0 * a + 2 * b) % (4 * b),
                (b + 4 * r0 * a + 2 * b) % (4 * b)}
        assert len(base) == 4, "generic class positions not distinct"
        for r in members[1:]:
            other = {(b - 4 * r * a) % (4 * b), (b + 4 * r * a) % (4 * b),
                     (b - 4 * r * a + 2 * b) % (4 * b),
                     (b + 4 * r * a + 2 * b) % (4 * b)}
            assert other == base, "class members disagree on positions"
        generic_classes.append({"residues": sorted({s, s2}),
                                 "members": members,
                                 "count": len(members),
                                 "exponents": sorted(base)})
    return {"D": D, "real_rungs": real_rungs, "imag_rungs": imag_rungs,
            "generic_classes": generic_classes}


def formula_mult(k, a, b):
    """Closed-form multiset (must equal the census multiset exactly)."""
    M = 4 * b
    cl = formula_classes(k, a, b)
    mult = {}
    n_real = len(cl["real_rungs"])
    n_imag = len(cl["imag_rungs"])
    mult[b % M] = 1 + 2 * n_real
    mult[(3 * b) % M] = 1 + 2 * n_real
    if n_imag > 0:
        mult[0] = mult.get(0, 0) + 2 * n_imag
        mult[(2 * b) % M] = mult.get((2 * b) % M, 0) + 2 * n_imag
    for g in cl["generic_classes"]:
        for e in g["exponents"]:
            mult[e] = mult.get(e, 0) + g["count"]
    total = sum(mult.values())
    mx = max(mult.values())
    return mult, mx, total, cl


def formula_collapse(k, a, b):
    """Closed-form collapse predicate and best (max) class multiplicity."""
    D = b // gcd(b, 2)
    m0 = 1 + 2 * (k // D)
    best = m0
    if b % 4 == 0:
        h = D // 2
        if h >= 1:
            best = max(best, 2 * len(range(h, k + 1, D)))
    for s in range(1, (D + 1) // 2):
        if b % 4 == 0 and s == D // 2:
            continue
        c = len([r for r in range(1, k + 1) if r % D in (s, D - s)])
        best = max(best, c)
    return best >= 5, best


def candidates(k):
    """All (a,b) with gcd(a,b)=1, 1 <= a < b/4, b <= 4k (complete by
    Lemma 2: any collapse has theta = pi*a/b with b <= 4k)."""
    out = []
    for b in range(5, 4 * k + 1):
        for a in range(1, (b - 1) // 4 + 1):
            if gcd(a, b) == 1:
                out.append((a, b))
    return out


# ==========================================================================
# multiquadratic tower over Q (exact; recursive multiplication, no tables)
# ==========================================================================

class Tower:
    """Elements are dicts {frozenset(indices) -> Fraction} over commuting
    generators g_0..g_{m-1} with g_j^2 = squares[j] (an element over
    generators with indices < j).  Multiplication splits on the top
    generator: (x0 + x1 g)(y0 + y1 g) = (x0y0 + x1y1 g^2) + (x0y1+x1y0) g.
    """

    def __init__(self, squares):
        self.m = len(squares)
        self.squares = [dict(s) for s in squares]
        for j, s in enumerate(self.squares):
            for S in s:
                assert all(i < j for i in S), "square uses later generator"

    def mul(self, x, y):
        return self._mul(x, y, self.m)

    def _mul(self, x, y, m):
        if m == 0:
            return {frozenset(): x.get(frozenset(), Fraction(0)) *
                    y.get(frozenset(), Fraction(0))}
        g = m - 1
        x0, x1 = {}, {}
        y0, y1 = {}, {}
        for S, c in x.items():
            if g in S:
                x1[frozenset(S - {g})] = x1.get(frozenset(S - {g}), Fraction(0)) + c
            else:
                x0[S] = x0.get(S, Fraction(0)) + c
        for S, c in y.items():
            if g in S:
                y1[frozenset(S - {g})] = y1.get(frozenset(S - {g}), Fraction(0)) + c
            else:
                y0[S] = y0.get(S, Fraction(0)) + c
        lo = self._mul(x0, y0, m - 1)
        hi = self._mul(x1, y1, m - 1)
        sq = self._scale_to(hi, self.squares[g], m - 1)
        re = self._add(lo, sq)
        cr = self._add(self._mul(x0, y1, m - 1), self._mul(x1, y0, m - 1))
        out = dict(re)
        for S, c in cr.items():
            key = frozenset(S | {g})
            out[key] = out.get(key, Fraction(0)) + c
        return {S: c for S, c in out.items() if c != 0}

    def _scale_to(self, x, s, m):
        # multiply element x (over < m generators) by element s (over < m)
        return self._mul(x, s, m)

    def _add(self, x, y):
        out = dict(x)
        for S, c in y.items():
            out[S] = out.get(S, Fraction(0)) + c
        return {S: c for S, c in out.items() if c != 0}

    def pow(self, x, n):
        r = {frozenset(): Fraction(1)}
        base = dict(x)
        while n > 0:
            if n & 1:
                r = self.mul(r, base)
            base = self.mul(base, base)
            n >>= 1
        return r

    def is_one(self, x):
        return x == {frozenset(): Fraction(1)}

    def is_zero(self, x):
        return x == {}


ONE = {frozenset(): Fraction(1)}


def e_const(c):
    return {frozenset(): Fraction(c)}


def e_gen(*idx):
    return {frozenset(idx): Fraction(1)}


def radical_cot_check(squares, t_elem, b, minpoly=None):
    """Exact identification: the real number obtained from the explicit
    element t_elem over the multiquadratic tower generated by squares
    (g_j^2 = squares[j], each an element over the earlier generators),
    under the all-positive embedding, equals cot(pi*a/b) for the a
    pinned by the caller's float check.

    The tower Q(g_0.., i) is a field in every case used here (each
    squares[j] is a non-square in the sub-tower), so both the "== 0"
    and the "!= 0" checks transfer exactly to the embedded real number.

    Checks, all exact in the tower:
      (P) t_elem is a root of P_b = Im((t+i)^b)   [t = cot(pi*j/b)]
      (O) (t+i)^(2b) == (t^2+1)^b and for each prime p | b:
          (t+i)^(2b/p) != (t^2+1)^(b/p)           [z = (t+i)/(t-i) has
                                                   exact order b, so
                                                   gcd(j,b) = 1]
      (M) optional: minpoly (descending coefficient list) vanishes at
          t_elem.
    The float pin (caller) selects j = a; distinct cot(pi*j/b) with
    gcd(j,b)=1 are separated by >> 1e-6 for these b, so a 1e-12 float
    match is rigourous.
    """
    T = Tower(list(squares) + [e_const(-1)])
    ii = len(squares)          # index of i
    t = t_elem

    def tpow(n):
        return T.pow(T._add(t, e_gen(ii)), n)

    t2p1 = T.mul(t, t)
    t2p1 = T._add(t2p1, ONE)

    # (P): Im((t+i)^b) == 0; i^j pattern: j%4 in {0:+1,1:+i,2:-1,3:-i}
    imag_part = {}
    for j in range(1, b + 1, 2):
        c = math.comb(b, j)
        if j % 4 == 3:
            c = -c
        m = b - j
        term = ONE
        for _ in range(m):
            term = T.mul(term, t)
        term = {S: Fraction(c) * cc for S, cc in term.items()}
        imag_part = T._add(imag_part, term)
    p_ok = T.is_zero(imag_part)

    # (O): z^n = 1  <=>  (t+i)^(2n) == (t^2+1)^n   (no division needed)
    def zpow_is_one(n):
        lhs = tpow(2 * n)
        rhs = ONE
        for _ in range(n):
            rhs = T.mul(rhs, t2p1)
        return lhs == rhs

    order_ok = zpow_is_one(b)
    order_detail = {}
    for p in sorted(set(prime_factors(b))):
        order_detail["p=%d" % p] = not zpow_is_one(b // p)
        order_ok = order_ok and not zpow_is_one(b // p)

    mp_ok = None
    if minpoly is not None:
        acc = {}
        for c in minpoly:
            acc = T.mul(acc, t)
            acc = T._add(acc, {frozenset(): Fraction(c)})
        mp_ok = T.is_zero(acc)
    return {"P_b_root": p_ok, "order_exactly_b": order_ok,
            "order_detail": order_detail, "minpoly_zero": mp_ok}


def prime_factors(n):
    out = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


# ==========================================================================
# modes
# ==========================================================================

def mode_crosscheck():
    results = {}
    n_checked = 0
    for k in range(1, KMAX + 1):
        cands = candidates(k)
        collapse_set = []
        all_equal = True
        multiset_equal = True
        sum_ok = True
        closed_form_ok = True
        for (a, b) in cands:
            cm, cmx, ctotal = census(k, a, b)
            fm, fmx, ftotal, _ = formula_mult(k, a, b)
            fc, fbest = formula_collapse(k, a, b)
            if cm != fm:
                multiset_equal = False
            if (cmx >= 5) != (fmx >= 5) or (cmx >= 5) != fc:
                all_equal = False
            if ctotal != 4 * k + 2 or ftotal != 4 * k + 2:
                sum_ok = False
            D = b // gcd(b, 2)
            if fc != (2 * D <= k) or fbest != fmx:
                closed_form_ok = False
            if cmx >= 5:
                collapse_set.append([a, b])
            n_checked += 1
        results[str(k)] = {
            "collapse_set": collapse_set,
            "n_candidates": len(cands),
            "census_formula_max_equal": all_equal,
            "multiset_equal": multiset_equal,
            "total_4k2_ok": sum_ok,
            "closed_form_ok": closed_form_ok,
        }
    ok = all(v["census_formula_max_equal"] and v["multiset_equal"]
             and v["total_4k2_ok"] and v["closed_form_ok"]
             for v in results.values())
    return {"kmax": KMAX, "n_checked": n_checked, "all_ok": ok,
            "per_k": results}


def mode_published():
    out = {}
    # formula collapse sets at k = 6, 7, 8 vs published COLLAPSE6/7/8
    for k in (6, 7, 8):
        cs = []
        for (a, b) in candidates(k):
            cm, cmx, _ = census(k, a, b)
            fc, _ = formula_collapse(k, a, b)
            assert (cmx >= 5) == fc
            if cmx >= 5:
                cs.append([a, b])
        out["k=%d" % k] = {"collapse_ab": cs}
    out["published_match"] = {
        "k6_equals_sqrt3_only":
            out["k=6"]["collapse_ab"] == [[1, 6]],
        "k7_equals_sqrt3_only":
            out["k=7"]["collapse_ab"] == [[1, 6]],
        "k8_equals_sqrt3_and_1psqrt2":
            out["k=8"]["collapse_ab"] == [[1, 6], [1, 8]],
    }
    # K2658 structure note: at k=7, t=sqrt3 the 30 points collapse to 6
    # classes of multiplicity 5: (0,+-R) rungs {0,3,6}; 4 diagonal classes
    # rungs {1,2,4,5,7}.
    cl76 = formula_classes(7, 1, 6)
    m76, mx76, tot76 = census(7, 1, 6)
    out["k7_sqrt3_structure"] = {
        "real_rungs": cl76["real_rungs"],
        "rung0": [0],
        "class_0_3_6": [0] + cl76["real_rungs"],
        "generic_members": cl76["generic_classes"][0]["members"],
        "max_mult": mx76,
        "total": tot76,
        "matches_K2658": (cl76["real_rungs"] == [3, 6]
                          and cl76["generic_classes"][0]["members"]
                          == [1, 2, 4, 5, 7]
                          and mx76 == 5 and tot76 == 30),
    }
    # K2660: at k=8, t=1+sqrt2 collapse via class {0,4,8} mult 5 at (0,+-R)
    cl88 = formula_classes(8, 1, 8)
    m88, mx88, tot88 = census(8, 1, 8)
    out["k8_1psqrt2_structure"] = {
        "real_rungs": cl88["real_rungs"],
        "imag_rungs": cl88["imag_rungs"],
        "mult_at_0pmR": [m88.get(8, 0), m88.get(24, 0)],
        "max_mult": mx88,
        "total": tot88,
        "matches_expected": (cl88["real_rungs"] == [4, 8]
                             and m88.get(8, 0) == 5 and m88.get(24, 0) == 5),
    }
    # t = 1 boundary (theta = pi/4, b=4, a=1): D = 2, odd rungs imaginary
    # (positions (+-R,0), mult 2*#odd), even rungs real (positions (0,+-R),
    # mult 1 + 2*#even).  Max multiplicity = k+1.  K2658 note: k=7 -> 8
    # at (+-R,0) via rungs {1,3,5,7}.
    bnd = {}
    for k in (5, 6, 7, 8):
        mult, mx, tot = census(k, 1, 4)
        n_odd = (k + 1) // 2
        n_even = k // 2
        assert mx == k + 1 and tot == 4 * k + 2
        assert mult[0] == 2 * n_odd and mult[2 * 4] == 2 * n_odd
        assert mult[4] == 1 + 2 * n_even and mult[3 * 4] == 1 + 2 * n_even
        bnd["k=%d" % k] = {
            "max_mult": mx,
            "mult_at_pmR0": mult[0],
            "mult_at_0pmR": mult[4],
            "formula_k_plus_1": True,
        }
    out["t1_boundary"] = bnd
    # exact radical identifications
    ident = {}
    # sqrt3 = cot(pi/6): t^2 = 3
    # each t is given as an explicit element over the generators whose
    # squares are listed first; all checks run in the exact tower.
    # sqrt3 = cot(pi/6): t = g0, g0^2 = 3
    ident["sqrt3_is_cot_pi_6"] = radical_cot_check(
        [e_const(3)], e_gen(0), 6, minpoly=[1, 0, -3])
    # 1+sqrt2 = cot(pi/8): t = 1+g0, g0^2 = 2
    ident["1psqrt2_is_cot_pi_8"] = radical_cot_check(
        [e_const(2)],
        {frozenset(): Fraction(1), frozenset({0}): Fraction(1)}, 8,
        minpoly=[1, -2, -1])
    # cot(pi/10) = sqrt(5+2sqrt5): t = g1, g0^2=5, g1^2 = 5+2g0
    ident["cot_pi_10_is_sqrt_5p2sqrt5"] = radical_cot_check(
        [e_const(5), {frozenset(): Fraction(5), frozenset({0}): Fraction(2)}],
        e_gen(1), 10)
    # cot(pi/5) = sqrt(25+10sqrt5)/5: t = g1, g0^2=5, g1^2 = (5+2g0)/5
    ident["cot_pi_5_radical"] = radical_cot_check(
        [e_const(5), {frozenset(): Fraction(1), frozenset({0}): Fraction(2, 5)}],
        e_gen(1), 5)
    # cot(pi/12) = 2+sqrt3: t = 2+g0, g0^2 = 3
    ident["cot_pi_12_is_2psqrt3"] = radical_cot_check(
        [e_const(3)],
        {frozenset(): Fraction(2), frozenset({0}): Fraction(1)}, 12,
        minpoly=[1, -4, 1])
    # sigma_1 = (sqrt2-1)+sqrt(4-2sqrt2) = cot(3pi/16):
    #   the k=4/k=5 failure-map twin boundary (root of q_+ = t^4+4t^3-6t^2
    #   -4t+1, the O8 factor, K2651/K2652) is exactly the k=16 collapse
    #   point cot(3pi/16).  tower: g0^2=2, g1^2=4-2g0, t = -1+g0+g1
    ident["sigma_1_is_cot_3pi_16"] = radical_cot_check(
        [e_const(2), {frozenset(): Fraction(4), frozenset({0}): Fraction(-2)}],
        {frozenset(): Fraction(-1), frozenset({0}): Fraction(1),
         frozenset({1}): Fraction(1)},
        16, minpoly=[1, 4, -6, -4, 1])
    # tau = (1+sqrt2)+sqrt(4+2sqrt2) = cot(pi/16):
    #   the other O8 twin boundary (root of q_- = t^4-4t^3-6t^2+4t+1)
    #   is exactly the k=16 collapse point cot(pi/16).
    #   tower: g0^2=2, g1^2=4+2g0, t = 1+g0+g1
    ident["tau_is_cot_pi_16"] = radical_cot_check(
        [e_const(2), {frozenset(): Fraction(4), frozenset({0}): Fraction(2)}],
        {frozenset(): Fraction(1), frozenset({0}): Fraction(1),
         frozenset({1}): Fraction(1)},
        16, minpoly=[1, -4, -6, 4, 1])
    # float pins (j = 1): exact values are separated by >> 1e-6
    def cotd(deg):
        return 1.0 / math.tan(math.radians(deg))
    pins = {
        "sqrt3": abs(math.sqrt(3) - cotd(30)) < 1e-12,
        "1psqrt2": abs(1 + math.sqrt(2) - cotd(22.5)) < 1e-12,
        "sqrt_5p2sqrt5": abs(math.sqrt(5 + 2 * math.sqrt(5)) - cotd(18)) < 1e-12,
        "sqrt25p10sqrt5_over_5": abs(math.sqrt(25 + 10 * math.sqrt(5)) / 5
                                    - cotd(36)) < 1e-12,
        "2psqrt3": abs(2 + math.sqrt(3) - cotd(15)) < 1e-12,
        # sigma_1 pin: j=3 (cot(3pi/16) ~ 1.4966; neighbours cot(pi/16)~5.03,
        # cot(5pi/16)~0.668, cot(7pi/16)~0.199 are far away)
        "sigma_1": abs((math.sqrt(2) - 1)
                       + math.sqrt(4 - 2 * math.sqrt(2)) - cotd(33.75)) < 1e-12,
        # tau pin: j=1
        "tau": abs((1 + math.sqrt(2))
                   + math.sqrt(4 + 2 * math.sqrt(2)) - cotd(11.25)) < 1e-12,
    }
    out["radical_identifications"] = ident
    out["float_pins_j1"] = pins
    out["radical_all_ok"] = all(
        v["P_b_root"] and v["order_exactly_b"]
        and (v["minpoly_zero"] is not False) for v in ident.values()) \
        and all(pins.values())
    return out


def mode_firstk():
    rows = []
    all_ok = True
    for b in range(5, FIRSTK_BMAX + 1):
        D = b // gcd(b, 2)
        for a in range(1, (b - 1) // 4 + 1):
            if gcd(a, b) != 1:
                continue
            m_prev, mx_prev, _ = census(2 * D - 1, a, b)
            m_at, mx_at, _ = census(2 * D, a, b)
            fc_prev, _ = formula_collapse(2 * D - 1, a, b)
            fc_at, _ = formula_collapse(2 * D, a, b)
            ok = (mx_prev < 5 and mx_at == 5
                  and m_at.get(b, 0) == 5 and m_at.get(3 * b, 0) == 5
                  and not fc_prev and fc_at)
            all_ok = all_ok and ok
            rows.append({"a": a, "b": b, "D": D, "k_star": 2 * D,
                         "max_mult_at_k_star_minus_1": mx_prev,
                         "max_mult_at_k_star": mx_at,
                         "mult_at_0pmR": [m_at.get(b, 0),
                                          m_at.get(3 * b, 0)],
                         "ok": ok})
    return {"bmax": FIRSTK_BMAX, "n_rows": len(rows), "all_ok": all_ok,
            "rows": rows}


def numeric_max_mult(k, a, b):
    """Direct float computation of the model points (independent of the
    exponent machinery), normalized to the unit circle, clustered."""
    theta = math.pi * a / b
    t = 1.0 / math.tan(theta)
    pts = [(0.0, 1.0), (0.0, -1.0)]  # rung 0, normalized (0,+-R)
    for r in range(1, k + 1):
        z = (complex(t, -1.0)) ** (k + r) * (complex(t, 1.0)) ** (k - r)
        x, H, nrm = z.imag, z.real, abs(z)
        for (px, py) in ((x, H), (-x, H), (x, -H), (-x, -H)):
            pts.append((px / nrm, py / nrm))
    assert len(pts) == 4 * k + 2
    tol = 1e-6
    # representative-based clustering: coincident points sit within ~1e-13
    # of each other; distinct points are separated by >= ~pi/(2b) >> tol.
    clusters = []  # list of (rep, count)
    for p in pts:
        placed = False
        for (rep, cnt) in clusters:
            if abs(p[0] - rep[0]) + abs(p[1] - rep[1]) < tol:
                clusters[clusters.index((rep, cnt))] = (rep, cnt + 1)
                placed = True
                break
        if not placed:
            clusters.append((p, 1))
    return max(c for _, c in clusters), len(clusters)


def mode_numeric():
    out = {}
    all_ok = True
    n = 0
    for k in range(1, NUMKMAX + 1):
        agrees = True
        for (a, b) in candidates(k):
            cm, cmx, _ = census(k, a, b)
            nmx, _ = numeric_max_mult(k, a, b)
            if nmx != cmx:
                agrees = False
            n += 1
        out["k=%d" % k] = {"numeric_census_max_equal": agrees}
        all_ok = all_ok and agrees
    return {"kmax": NUMKMAX, "n_checked": n, "all_ok": all_ok,
            "per_k": out}


RADICALS = {
    (1, 6): "sqrt(3)",
    (1, 8): "1+sqrt(2)",
    (1, 10): "sqrt(5+2*sqrt(5))",
    (1, 5): "sqrt(25+10*sqrt(5))/5",
    (1, 12): "2+sqrt(3)",
    # O8 twin boundaries of the k=4/k=5 failure maps (K2651/K2652):
    # exact cot forms, collapse points of the ladder from k=16.
    (3, 16): "sigma_1=(sqrt2-1)+sqrt(4-2*sqrt2)",
    (1, 16): "tau=(1+sqrt2)+sqrt(4+2*sqrt2)",
}


def mode_qgeneral():
    """Winner-size-q generalization (finite machine support + hand proof
    in proof.md): for theta = pi*a/b (gcd 1, 1 <= a < b/4) the maximum
    position multiplicity is

        M(k) = max( 1 + 2*floor(k/D),
                    [4|b] * 2*N_{D/2},
                    max_{1<=c<D, 2c!=D} N_c ),
        D = b/gcd(b,2),
        N_{D/2} = #{r in [1,k] : r = D/2 (mod D)},
        N_c     = #{r in [1,k] : r = +-c (mod D)},

    and the first k at which some position reaches multiplicity q is

        k*_q = ceil((q-1)*D/2)      for every q >= 2

    (q odd: the class-0 position (0,+-R); q even: the D/2 class when
    4|b, else the central generic class).  Verified here against the
    exact census for all valid a with b in QB, k <= 6D+1, q <= 12.
    """
    QB = [5, 6, 7, 8, 9, 10, 12, 13, 14, 16, 18, 20, 22, 24, 26, 30]
    QMAX = 12
    rows = []
    n_mult = 0
    n_kstar = 0
    all_ok = True
    for b in QB:
        for a in range(1, (b - 1) // 4 + 1):
            if gcd(a, b) != 1:
                continue
            D = b // gcd(b, 2)
            kmax = 6 * D + 1
            for k in range(1, kmax + 1):
                _, mx, _ = census(k, a, b)
                n0 = k // D
                best = 1 + 2 * n0
                if b % 4 == 0:
                    h = D // 2
                    nh = len(range(h, k + 1, D))
                    if 2 * nh > best:
                        best = 2 * nh
                for c in range(1, D):
                    if 2 * c == D:
                        continue
                    nc = sum(1 for r in range(1, k + 1)
                             if r % D in (c, D - c))
                    if nc > best:
                        best = nc
                if mx != best:
                    all_ok = False
                    rows.append({"a": a, "b": b, "k": k,
                                 "census_max": mx, "formula_max": best,
                                 "ok": False})
                n_mult += 1
            for q in range(2, QMAX + 1):
                pred = -(-((q - 1) * D) // 2)
                found = None
                for k in range(1, kmax + 1):
                    _, mx, _ = census(k, a, b)
                    if mx >= q:
                        found = k
                        break
                if found != pred:
                    all_ok = False
                    rows.append({"a": a, "b": b, "q": q,
                                 "found_kstar": found, "pred_kstar": pred,
                                 "ok": False})
                n_kstar += 1
    return {"all_ok": all_ok, "n_mult_checks": n_mult,
            "n_kstar_checks": n_kstar, "b_list": QB, "qmax": QMAX,
            "failures": rows}


def mode_predictions():
    out = {}
    for k in range(1, 25):
        cs = []
        for (a, b) in candidates(k):
            fc, _ = formula_collapse(k, a, b)
            if fc:
                cs.append({"a": a, "b": b,
                           "value_float": 1.0 / math.tan(math.pi * a / b),
                           "radical": RADICALS.get((a, b))})
        out["k=%d" % k] = {"collapse": cs, "size": len(cs)}
    return out


def mode_selftest():
    """Internal consistency checks."""
    st = {}
    # Tower multiplication vs complex floats:
    # (sqrt3 + sqrt2*i)^5 etc. -- build Q(sqrt3, sqrt2, i) and compare.
    T = Tower([e_const(3), e_const(2), e_const(-1)])
    x = T._add(T._add(e_gen(0), e_gen(1)), e_gen(2))  # sqrt3+sqrt2+i
    p = T.pow(x, 5)
    # evaluate p numerically by embedding: basis element S -> product
    def ev(elem):
        vals = [math.sqrt(3), math.sqrt(2), 1j]
        acc = 0.0 + 0.0j
        for S, c in elem.items():
            v = 1.0 + 0.0j
            for j in sorted(S):
                v *= vals[j]
            acc += float(c) * v
        return acc
    ref = (math.sqrt(3) + math.sqrt(2) + 1j) ** 5
    st["tower_vs_float"] = abs(ev(p) - ref) < 1e-9
    # census at k=7, (1,6): 6 classes of mult 5 (K2658)
    m, mx, tot = census(7, 1, 6)
    st["k7_sqrt3_6classes_mult5"] = (
        sorted(m.values()) == [5] * 6 and mx == 5 and tot == 30)
    # census at k=8, (1,8): (0,+-R) mult 5, (+-R,0) mult 4, rest 4x4
    m, mx, tot = census(8, 1, 8)
    st["k8_1psqrt2_profile"] = (
        m.get(8, 0) == 5 and m.get(24, 0) == 5
        and m.get(0, 0) == 4 and m.get(16, 0) == 4 and mx == 5
        and tot == 34)
    # formula_collapse closed form spot checks
    st["closed_form_spots"] = (
        formula_collapse(9, 1, 6)[0] and formula_collapse(9, 1, 8)[0]
        and not formula_collapse(9, 1, 10)[0]
        and not formula_collapse(9, 1, 5)[0]
        and formula_collapse(10, 1, 10)[0] and formula_collapse(10, 1, 5)[0]
        and not formula_collapse(12, 1, 14)[0]
        and formula_collapse(14, 1, 14)[0])
    return st


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    res = {}
    if mode in ("all", "selftest"):
        r = mode_selftest()
        res["selftest"] = r
    if mode in ("all", "crosscheck"):
        r = mode_crosscheck()
        json.dump(r, open("outputs/collapse-crosscheck.json", "w"),
                  sort_keys=True, indent=1)
        res["crosscheck"] = {k: v for k, v in r.items() if k != "per_k"}
        res["crosscheck"]["collapse_sets"] = {
            k: v["collapse_set"] for k, v in r["per_k"].items()}
    if mode in ("all", "published"):
        r = mode_published()
        json.dump(r, open("outputs/collapse-published.json", "w"),
                  sort_keys=True, indent=1)
        res["published"] = r
    if mode in ("all", "firstk"):
        r = mode_firstk()
        json.dump(r, open("outputs/collapse-firstk.json", "w"),
                  sort_keys=True, indent=1)
        res["firstk"] = {k: v for k, v in r.items() if k != "rows"}
    if mode in ("all", "numeric"):
        r = mode_numeric()
        json.dump(r, open("outputs/collapse-numeric.json", "w"),
                  sort_keys=True, indent=1)
        res["numeric"] = r
    if mode in ("all", "qgeneral"):
        r = mode_qgeneral()
        json.dump(r, open("outputs/collapse-qgeneral.json", "w"),
                  sort_keys=True, indent=1)
        res["qgeneral"] = {k: v for k, v in r.items() if k != "failures"}
    if mode in ("all", "report"):
        pred = mode_predictions()
        json.dump(pred, open("outputs/collapse-predictions.json", "w"),
                  sort_keys=True, indent=1)
        res["predictions_sizes"] = {k: v["size"] for k, v in pred.items()}
    json.dump(res, open("outputs/collapse-report.json", "w"),
              sort_keys=True, indent=1)
    print(json.dumps(res, sort_keys=True, indent=1))


if __name__ == "__main__":
    main()
