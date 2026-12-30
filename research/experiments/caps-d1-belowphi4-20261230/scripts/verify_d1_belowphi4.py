#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
K8165 verifier: the d=1 side of the below-Phi(4) tier (m=3 cross-divisor problem).

Engine conventions identical to K8069/K8086/K8091 (caps row-profile model):
  raw_S(profile, t) = sum_{r in D} [2*C(k-r, t) + r*C(k-r, t-1) - 2*h] + sum(D)
      k = sum(profile), D = {rows <= t-1}, h = #{rows == t}
  B(profile) = raw_S // |D|          (None when D is empty, i.e. d=0)
  Phi(d) = 2*C(N-d+1, t) + (t-1)*C(N-d+1, t-1) - 2*(w-d) + (t-1),  N = t*(w-1), t = q-1
  B1(x)  = B(x, t^{w-1}) = 2*C(N,t) + x*C(N,t-1) - 2*(w-1) + x
  step s = C(N, t-1) + 1,  B1(x) = Phi(1) - (t-1-x)*s   (arithmetic progression)

This kit (m=3, tier below Phi(4), w >= 4):
  G3  = Phi(1) - Phi(4)
  I4  = B1(0) - Phi(4)     (K8092 Lemma I_d, d=4 instance)
  g_t(n) = 2*C(n+2,t-1) + 2*C(n+1,t-1) + (3-t)*C(n,t-1) - t - 5,  n = N-3
  n4  = #{j in [0,t-1] : j*s < G3},  intrusion <=> n4 <= t-1 <=> B1(0) < Phi(4)
  x0  = t-1-n4,  rho4 = n4*s - G3 in [0, s-1],  B1(x0) = Phi(4) - rho4

Gates (all fail-closed):
  H1  engine + champion regression on a small grid
  H2  G3 closed form (Pascal)
  H3  I4 identity (three forms)
  H4  intrusion criterion  B1(0) < Phi(4)  <=>  n4 <= t-1
  H5  THEOREM I4-map: prediction == actual on a grid, plus the full
      hand-proof chain machine-checked piece by piece
  H6  NT4: no tie rho4 == 0 on the intrusion grid; B1(x0) == Phi(4)-rho4 == engine
  H7  full enumeration on a small grid: all-class below-Phi(4) tier decomposition
  H8  candidate sweep on a larger grid (d=2,3,4 enumeration + Phi(5)) + cross-check
  H9  structural notes: B(2,2) >= Phi(4)+1 (K8067 G5), n4 >= n3, B(1,1,2) data

Standard library only.  --max-seconds enables checkpoint/resume for the
enumeration gates (H7/H8/H8b).
"""
import argparse
import json
import os
import sys
import time
from fractions import Fraction
from itertools import combinations_with_replacement
from math import comb

T0 = time.time()
MAX_SECONDS = None
CHECKPOINT = None


class TimeBudgetExceeded(Exception):
    pass


def tick():
    if MAX_SECONDS is not None and (time.time() - T0) > MAX_SECONDS:
        raise TimeBudgetExceeded()


# ----------------------------------------------------------------------------
# engine
# ----------------------------------------------------------------------------

def raw_S(profile, t):
    k = sum(profile)
    D = [r for r in profile if r <= t - 1]
    if not D:
        return None
    h = sum(1 for r in profile if r == t)
    total = 0
    for r in D:
        total += 2 * comb(k - r, t) + r * comb(k - r, t - 1) - 2 * h
    total += sum(D)
    return total


def B(profile, t):
    D = [r for r in profile if r <= t - 1]
    if not D:
        return None
    s = raw_S(profile, t)
    return s // len(D)


def N_of(t, w):
    return t * (w - 1)


def Phi(d, t, w):
    N = N_of(t, w)
    return 2 * comb(N - d + 1, t) + (t - 1) * comb(N - d + 1, t - 1) \
        - 2 * (w - d) + (t - 1)


def B1_closed(x, t, w):
    N = N_of(t, w)
    return 2 * comb(N, t) + x * comb(N, t - 1) - 2 * (w - 1) + x


def step_s(t, w):
    N = N_of(t, w)
    return comb(N, t - 1) + 1


def G_of(d, t, w):
    """G(d) = Phi(d) - Phi(d+1) = 2*C(N-d,t-1) + (t-1)*C(N-d,t-2) - 2 (Pascal).
    Verified: Phi(d)-Phi(d+1) telescopes the -2(w-d) constant to -2."""
    N = N_of(t, w)
    return 2 * comb(N - d, t - 1) + (t - 1) * comb(N - d, t - 2) - 2


def G3_closed(t, w):
    return G_of(1, t, w) + G_of(2, t, w) + G_of(3, t, w)


def I4_closed(t, w):
    """K8092 Lemma I_d, d=4 instance (n = N-3 form)."""
    N = N_of(t, w)
    return 2 * comb(N - 1, t - 1) + 2 * comb(N - 2, t - 1) \
        + (3 - t) * comb(N - 3, t - 1) - t - 5


def I4_k8092_form(t, w):
    """K8092 generic form: 2*sum_{k=1}^{d-1} C(N-k,t-1) - (t-1)C(N-d+1,t-1) - 2d - t + 3."""
    N = N_of(t, w)
    d = 4
    return 2 * sum(comb(N - k, t - 1) for k in range(1, d)) \
        - (t - 1) * comb(N - d + 1, t - 1) - 2 * d - t + 3


def g_tn(t, n):
    return 2 * comb(n + 2, t - 1) + 2 * comb(n + 1, t - 1) \
        + (3 - t) * comb(n, t - 1) - t - 5


def delta_g(t, n):
    """g_t(n+1) - g_t(n) = 2C(n+2,t-2) + 2C(n+1,t-2) + (3-t)C(n,t-2)."""
    return 2 * comb(n + 2, t - 2) + 2 * comb(n + 1, t - 2) \
        + (3 - t) * comb(n, t - 2)


def N_poly_val(t, n):
    """Numerator of delta_g / C(n,t-2):  2(n+2)(n+1) + 2(n+1)(n-t+4) - (t-3)(n-t+3)(n-t+4).
    delta_g(t,n) < 0  <=>  N_poly_val(t,n) < 0  (for n >= t-2, denominator > 0)."""
    return 2 * (n + 2) * (n + 1) + 2 * (n + 1) * (n - t + 4) \
        - (t - 3) * (n - t + 3) * (n - t + 4)


def n_of_G(G, s, t):
    """n_m = #{j in [0,t-1] : j*s < G}."""
    return sum(1 for j in range(t) if j * s < G)


def rho_of(G, s, n_m):
    return n_m * s - G


def map_predict(t, w):
    """THEOREM I4-map prediction: d=1 intrusion below Phi(4), for w >= 4."""
    if w < 4:
        return False
    if t >= 11:
        return True
    if t == 10:
        return w >= 5
    if t == 9:
        return w >= 6
    if t == 8:
        return w >= 8
    return False


def actual_intrusion(t, w):
    return B1_closed(0, t, w) < Phi(4, t, w)


# ----------------------------------------------------------------------------
# exact polynomial helpers (ascending coefficient lists)
# ----------------------------------------------------------------------------

def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def padd(a, b):
    n = max(len(a), len(b))
    r = [0] * n
    for i, x in enumerate(a):
        r[i] += x
    for j, y in enumerate(b):
        r[j] += y
    return r


def pscale(a, c):
    return [x * c for x in a]


def pneg(a):
    return [-x for x in a]


# ----------------------------------------------------------------------------
# gate results
# ----------------------------------------------------------------------------

RESULTS = {"gates": {}, "env": {"python": sys.version.split()[0]}}


def gate(name):
    def deco(fn):
        def wrapper(*args, **kwargs):
            tick()
            t_start = time.time()
            out = fn(*args, **kwargs)
            out["elapsed_s"] = round(time.time() - t_start, 3)
            RESULTS["gates"][name] = out
            print("[PASS] %s (%.2fs) %s" % (name, out["elapsed_s"],
                                            out.get("summary", "")))
        return wrapper
    return deco


def require(cond, msg):
    if not cond:
        raise AssertionError(msg)


# ----------------------------------------------------------------------------
# H1: engine + champion regression (small grid)
# ----------------------------------------------------------------------------

def profiles_all(t, w):
    for prof in combinations_with_replacement(range(t + 1), w):
        yield prof


def defect_of(profile, t):
    return sum(1 for r in profile if r <= t - 1)


@gate("H1_engine_champion_regression")
def h1():
    grid_t = range(3, 9)
    grid_w = range(4, 8)
    races = 0
    b1_checks = 0
    for t in grid_t:
        for w in grid_w:
            N = N_of(t, w)
            best = {}
            for prof in profiles_all(t, w):
                d = defect_of(prof, t)
                if d == 0:
                    continue
                b = B(prof, t)
                if b is None:
                    continue
                if d not in best or b > best[d]:
                    best[d] = b
            for d in range(1, w + 1):
                require(d in best, "H1: no profiles for d=%d t=%d w=%d" % (d, t, w))
                require(best[d] == Phi(d, t, w),
                        "H1: champion mismatch t=%d w=%d d=%d: enum=%d Phi=%d"
                        % (t, w, d, best[d], Phi(d, t, w)))
            # B1(x) closed form vs engine, and AP identity
            s = step_s(t, w)
            for x in range(t):
                prof = (x,) + (t,) * (w - 1)
                require(B(prof, t) == B1_closed(x, t, w),
                        "H1: B1 engine/closed mismatch t=%d w=%d x=%d" % (t, w, x))
                require(B1_closed(x, t, w) == Phi(1, t, w) - (t - 1 - x) * s,
                        "H1: AP identity mismatch t=%d w=%d x=%d" % (t, w, x))
                b1_checks += 1
            # ladder values: B(a, t-1, t^{w-2})
            for a in range(t):
                prof = (a, t - 1) + (t,) * (w - 2)
                b = B(prof, t)
                require(b is not None, "H1: ladder None")
            races += 1
    return {"summary": "races=%d b1_checks=%d" % (races, b1_checks),
            "races": races, "b1_checks": b1_checks}


# ----------------------------------------------------------------------------
# H2: G3 closed form
# ----------------------------------------------------------------------------

@gate("H2_G3_closed_form")
def h2():
    cnt = 0
    for t in range(3, 46):
        for w in range(4, 31):
            g3 = Phi(1, t, w) - Phi(4, t, w)
            require(g3 == G3_closed(t, w),
                    "H2: G3 mismatch t=%d w=%d" % (t, w))
            for d in (1, 2, 3):
                require(Phi(d, t, w) - Phi(d + 1, t, w) == G_of(d, t, w),
                        "H2: G(d) mismatch t=%d w=%d d=%d" % (t, w, d))
            require(Phi(1, t, w) > Phi(2, t, w) > Phi(3, t, w) > Phi(4, t, w),
                    "H2: spine not decreasing t=%d w=%d" % (t, w))
            cnt += 1
    return {"summary": "races=%d" % cnt, "races": cnt}


# ----------------------------------------------------------------------------
# H3: I4 identity (three forms)
# ----------------------------------------------------------------------------

@gate("H3_I4_identity")
def h3():
    cnt = 0
    for t in range(3, 46):
        for w in range(4, 31):
            N = N_of(t, w)
            i_engine = B1_closed(0, t, w) - Phi(4, t, w)
            require(i_engine == I4_closed(t, w), "H3: I4 form1 t=%d w=%d" % (t, w))
            require(i_engine == I4_k8092_form(t, w), "H3: I4 K8092 form t=%d w=%d" % (t, w))
            require(i_engine == g_tn(t, N - 3), "H3: I4 g_t form t=%d w=%d" % (t, w))
            cnt += 1
    return {"summary": "races=%d" % cnt, "races": cnt}


# ----------------------------------------------------------------------------
# H4: intrusion criterion
# ----------------------------------------------------------------------------

@gate("H4_intrusion_criterion")
def h4():
    cnt = 0
    intr = 0
    for t in range(3, 46):
        for w in range(4, 31):
            s = step_s(t, w)
            G3 = Phi(1, t, w) - Phi(4, t, w)
            n4 = n_of_G(G3, s, t)
            require(1 <= n4 <= t, "H4: n4 range t=%d w=%d n4=%d" % (t, w, n4))
            require((B1_closed(0, t, w) < Phi(4, t, w)) == (n4 <= t - 1),
                    "H4: criterion mismatch t=%d w=%d" % (t, w))
            if n4 <= t - 1:
                intr += 1
            cnt += 1
    return {"summary": "races=%d intrusions=%d" % (cnt, intr),
            "races": cnt, "intrusions": intr}


# ----------------------------------------------------------------------------
# H5: THEOREM I4-map
# ----------------------------------------------------------------------------

@gate("H5_theorem_i4_map")
def h5():
    out = {}

    # (a) prediction == actual on the grid
    cnt = 0
    mism = 0
    first_intr = {}
    for t in range(3, 46):
        for w in range(4, 31):
            pred = map_predict(t, w)
            act = actual_intrusion(t, w)
            require(pred == act,
                    "H5a: map mismatch t=%d w=%d pred=%s act=%s" % (t, w, pred, act))
            if act and t not in first_intr:
                first_intr[t] = w
            cnt += 1
    out["grid_races"] = cnt
    out["first_intruding_w_per_t"] = {str(t): first_intr[t] for t in sorted(first_intr)}

    # (b) t <= 6: coefficient domination
    for t in range(3, 7):
        n0 = 3 * t - 3
        require(g_tn(t, n0) > 0, "H5b: g_%d(3t-3) must be > 0, got %d" % (t, g_tn(t, n0)))
        for n in range(n0, n0 + 31):
            dg = delta_g(t, n)
            require(dg >= (7 - t) * comb(n, t - 2),
                    "H5b: domination t=%d n=%d" % (t, n))
            require(dg > 0, "H5b: delta_g>0 t=%d n=%d" % (t, n))
            # C(n+2,k) >= C(n+1,k) >= C(n,k) monotonicity fact
            k = t - 2
            require(comb(n + 2, k) >= comb(n + 1, k) >= comb(n, k),
                    "H5b: comb mono t=%d n=%d" % (t, n))
    out["t_le_6"] = "no intrusion (g increasing on domain, g(3t-3) > 0)"

    # (c) t = 7: Pascal identity
    require(g_tn(7, 18) > 0, "H5c: g_7(18) must be > 0, got %d" % g_tn(7, 18))
    for n in range(18, 81):
        lhs = delta_g(7, n)
        rhs = 2 * comb(n + 1, 4) + 4 * comb(n, 4)
        require(lhs == rhs, "H5c: Pascal identity n=%d" % n)
        require(lhs > 0, "H5c: delta_g_7 > 0 n=%d" % n)
    out["t7"] = {"g7_18": g_tn(7, 18),
                 "identity": "delta_g_7(n) = 2C(n+1,4) + 4C(n,4) > 0",
                 "conclusion": "no intrusion"}

    # (d) t = 8, 9, 10: quadratic sign analysis of N_t
    boundary = {}
    for t in (8, 9, 10):
        # coefficient identity: N_t(n) == (7-t)n^2 + (2t^2-15t+37)n + 12-2t-(t-3)^2(t-4)
        for tt in range(t, 81):
            # build the polynomial exactly by expansion
            term1 = pscale(pmul([2, 1], [1, 1]), 2)          # 2(n+2)(n+1)
            term2 = pscale(pmul([1, 1], [4 - tt, 1]), 2)      # 2(n+1)(n-t+4)
            t3a = pmul([3 - tt, 1], [4 - tt, 1])             # (n-t+3)(n-t+4)
            term3 = pscale(t3a, tt - 3)
            poly = padd(padd(term1, term2), pneg(term3))
            expect = [12 - 2 * tt - (tt - 3) ** 2 * (tt - 4),
                      2 * tt * tt - 15 * tt + 37,
                      7 - tt]
            require(poly == expect, "H5d: N_t coeff identity t=%d" % tt)
        # exact threshold n0(t) = first n >= t-2 with N_t(n) < 0
        # (for t=10 this lies below the domain start 3t-3, i.e. g_10 is
        #  strictly decreasing on the whole domain)
        nstart = t - 2
        n0 = None
        for n in range(nstart, 400):
            if N_poly_val(t, n) < 0:
                n0 = n
                break
        require(n0 is not None, "H5d: no threshold found t=%d" % t)
        require(N_poly_val(t, n0) < 0, "H5d: threshold sign t=%d" % t)
        if n0 > nstart:
            require(N_poly_val(t, n0 - 1) >= 0,
                    "H5d: threshold not tight t=%d" % t)
        # vertex: N_t is a downward... (7-t) < 0 so N_t decreasing beyond vertex;
        # N_t(n) < 0 for all n >= n0 (quadratic, negative leading, n0 past vertex)
        A = 7 - t
        Bc = 2 * t * t - 15 * t + 37
        vertex = Fraction(-Bc, 2 * A)
        require(vertex <= n0, "H5d: vertex past threshold t=%d" % t)
        for n in range(n0, n0 + 61):
            require(N_poly_val(t, n) < 0, "H5d: N<0 tail t=%d n=%d" % (t, n))
        boundary[t] = {"n0": n0, "vertex": str(vertex),
                        "domain_start": 3 * t - 3,
                        "N_at_n0": N_poly_val(t, n0),
                        "N_at_n0_minus1": N_poly_val(t, n0 - 1)}
    out["boundary_quadratics"] = boundary
    # (d0) sign equivalence: delta_g(t,n) < 0  <=>  N_t(n) < 0  on the domain
    #      (exact transformation: delta_g = C(n,t-2) * N_t(n) / ((n-t+3)(n-t+4)))
    for t in range(8, 31):
        for n in range(3 * t - 3, 3 * t - 3 + 41):
            dg = delta_g(t, n)
            nv = N_poly_val(t, n)
            require((dg < 0) == (nv < 0) and (dg == 0) == (nv == 0),
                    "H5d0: sign equivalence t=%d n=%d" % (t, n))
            require((n - t + 3) > 0 and (n - t + 4) > 0, "H5d0: denominator t=%d n=%d" % (t, n))
            # exact rational identity
            require(dg * (n - t + 3) * (n - t + 4)
                    == comb(n, t - 2) * nv,
                    "H5d0: exact identity t=%d n=%d" % (t, n))
    # t=8: lattice values n = 8w-11: 21,29,37,45 (w=4..7) > 0 ; 53 (w=8) < 0
    require(g_tn(8, 21) > 0, "H5d: g_8(21)")
    require(g_tn(8, 29) > 0, "H5d: g_8(29)")
    require(g_tn(8, 37) > 0, "H5d: g_8(37)")
    require(g_tn(8, 45) > 0, "H5d: g_8(45)")
    require(g_tn(8, 53) < 0, "H5d: g_8(53)")
    for n in range(53, 101):
        require(g_tn(8, n) < 0, "H5d: g_8 tail n=%d" % n)
    for n in range(21, 43):
        require(delta_g(8, n) > 0, "H5d: g_8 increasing region n=%d" % n)
    # t=9: lattice n = 9w-12: 24 (w=4), 33 (w=5), 42 (w=6)
    require(g_tn(9, 24) > 0, "H5d: g_9(24)")
    require(g_tn(9, 33) > 0, "H5d: g_9(33)")
    require(g_tn(9, 42) < 0, "H5d: g_9(42)")
    for n in range(42, 101):
        require(g_tn(9, n) < 0, "H5d: g_9 tail n=%d" % n)
    # t=10: lattice n = 10w-13: 27 (w=4), 37 (w=5)
    require(g_tn(10, 27) > 0, "H5d: g_10(27)")
    require(g_tn(10, 37) < 0, "H5d: g_10(37)")
    for n in range(37, 101):
        require(g_tn(10, n) < 0, "H5d: g_10 tail n=%d" % n)
    for n in range(27, 121):
        require(N_poly_val(10, n) < 0, "H5d: N_10 < 0 on domain n=%d" % n)

    # (e) t >= 11: universal negativity of N_t on [3t-3, inf) and g_t(3t-3) < 0
    #  (i) N_t(3t-3+m) coefficients in m: [const, m, m^2] =
    #      [-2t(2t^2-20t+7), -4t^2+33t-5, 7-t], all < 0 for t >= 11
    for t in range(11, 301):
        c0 = -2 * t * (2 * t * t - 20 * t + 7)
        c1 = -4 * t * t + 33 * t - 5
        c2 = 7 - t
        require(c2 < 0, "H5e: m^2 coeff t=%d" % t)
        require(c1 < 0, "H5e: m coeff t=%d" % t)
        require(c0 < 0, "H5e: const t=%d" % t)
        for m in range(0, 6):
            require(N_poly_val(t, 3 * t - 3 + m) == c2 * m * m + c1 * m + c0,
                    "H5e: composition identity t=%d m=%d" % (t, m))
    # monotonicity justifications (polynomials in t):
    #   c1(t) = -4t^2+33t-5: vertex at 33/8 < 11, decreasing for t >= 5, c1(11) < 0
    require(-4 * 121 + 33 * 11 - 5 < 0, "H5e: c1(11)")
    for t in range(5, 51):
        require(-8 * t + 33 < 0, "H5e: c1' < 0 t=%d" % t)
    #   2t^2-20t+7: vertex at 5, increasing for t >= 5, value at t=10 is 7 > 0
    require(2 * 100 - 200 + 7 > 0, "H5e: cubic factor at t=10")
    for t in range(5, 51):
        require(4 * t - 20 >= 0, "H5e: factor' >= 0 t=%d" % t)
    for t in range(10, 301):
        require(2 * t * t - 20 * t + 7 > 0, "H5e: factor > 0 t=%d" % t)
    #  (ii) g_t(3t-3) < 0 via exact fraction identity + rational bounds
    #      C(3t-1,t-1)/C(3t-3,t-1) = (3t-1)(3t-2)/((2t)(2t-1))
    #      C(3t-2,t-1)/C(3t-3,t-1) = (3t-2)/(2t-1)
    #      R(t) := 2(3t-1)(3t-2)/(2t(2t-1)) + 2(3t-2)/(2t-1)
    #            = (3t-2)(5t-1)/(t(2t-1)) < 15/2  <=>  11t > 4
    for t in range(11, 121):
        n = 3 * t - 3
        gv = g_tn(t, n)
        C0 = comb(n, t - 1)
        R = Fraction(2 * (3 * t - 1) * (3 * t - 2), 2 * t * (2 * t - 1)) \
            + Fraction(2 * (3 * t - 2), 2 * t - 1)
        require(R == Fraction((3 * t - 2) * (5 * t - 1), t * (2 * t - 1)),
                "H5e: R combined form t=%d" % t)
        F = R - (t - 3)
        require(gv == C0 * F - t - 5, "H5e: fraction identity t=%d" % t)
        require(R < Fraction(15, 2), "H5e: R < 15/2 t=%d" % t)
        require(F < Fraction(21, 2) - t, "H5e: F bound t=%d" % t)
        require(gv < 0, "H5e: g_t(3t-3) < 0 t=%d" % t)
    # the rational bound as a polynomial identity:
    #   R < 15/2  <=>  2(15t^2-13t+2) < 15(2t^2-t)  <=>  11t - 4 > 0
    for t in range(1, 60):
        lhs = 15 * (2 * t * t - t) - 2 * (15 * t * t - 13 * t + 2)
        require(lhs == 11 * t - 4 and lhs > 0, "H5e: bound t=%d" % t)
    out["t_ge_11"] = {
        "N_coeffs_in_m": "const=-2t(2t^2-20t+7), m=-4t^2+33t-5, m^2=7-t (all < 0 for t>=11)",
        "g_at_3t_minus_3": "g_t(3t-3) = C(3t-3,t-1)*(R(t)-(t-3)) - t - 5, R(t) < 15/2, so < C*(21/2-t) - t - 5 < 0",
        "conclusion": "intrusion for all w >= 4"}

    # (f) lattice identity: n = t(w-1)-3 >= 3t-3 for w >= 4
    for t in range(3, 60):
        for w in range(4, 30):
            require(t * (w - 1) - 3 >= 3 * t - 3, "H5f: lattice t=%d w=%d" % (t, w))

    out["summary"] = "map: t>=11 all w>=4; t=10 w>=5; t=9 w>=6; t=8 w>=8; t<=7 never"
    return out


# ----------------------------------------------------------------------------
# H6: NT4 (no tie) + formula check on the intrusion grid
# ----------------------------------------------------------------------------

@gate("H6_NT4")
def h6():
    cnt = 0
    ties = 0
    for t in range(8, 46):
        for w in range(4, 27):
            if not actual_intrusion(t, w):
                continue
            s = step_s(t, w)
            G3 = Phi(1, t, w) - Phi(4, t, w)
            G2 = Phi(1, t, w) - Phi(3, t, w)
            n4 = n_of_G(G3, s, t)
            n3 = n_of_G(G2, s, t)
            require(n4 <= t - 1, "H6: n4 <= t-1 t=%d w=%d" % (t, w))
            require(n4 >= n3, "H6: n4 >= n3 t=%d w=%d" % (t, w))
            require(n4 >= 1, "H6: n4 >= 1")
            x0 = t - 1 - n4
            require(0 <= x0 <= t - 2, "H6: x0 range t=%d w=%d" % (t, w))
            rho4 = rho_of(G3, s, n4)
            require(0 <= rho4 <= s - 1, "H6: rho4 range t=%d w=%d" % (t, w))
            require(rho4 >= 1, "H6: NT4 tie! t=%d w=%d rho4=0" % (t, w))
            val = B1_closed(x0, t, w)
            require(val == Phi(4, t, w) - rho4, "H6: B1(x0) formula t=%d w=%d" % (t, w))
            prof = (x0,) + (t,) * (w - 1)
            require(B(prof, t) == val, "H6: engine check t=%d w=%d" % (t, w))
            # x0 is the argmax: B1(x0) < Phi(4) <= B1(x0+1)
            require(val < Phi(4, t, w), "H6: val < Phi4")
            if x0 + 1 <= t - 1:
                require(B1_closed(x0 + 1, t, w) >= Phi(4, t, w),
                        "H6: x0 argmax t=%d w=%d" % (t, w))
            if rho4 == 0:
                ties += 1
            cnt += 1
    require(ties == 0, "H6: ties observed")
    return {"summary": "intruding_races=%d ties=0" % cnt, "races": cnt, "ties": ties}


# ----------------------------------------------------------------------------
# family classification
# ----------------------------------------------------------------------------

def family_of(profile, t, w):
    d = defect_of(profile, t)
    if d == 1:
        return "d1-chain"
    if d == 2:
        low = sorted([r for r in profile if r <= t - 1])
        if low[1] == t - 1:
            return "ladder" if low[0] < t - 1 else "d2-champion(Phi2)"
        return "d2-nonladder"
    if d == 3:
        low = [r for r in profile if r <= t - 1]
        return "d3-champion(Phi3)" if all(r == t - 1 for r in low) else "d3-nonchamp"
    if d == 4:
        low = [r for r in profile if r <= t - 1]
        return "d4-champion(Phi4)" if all(r == t - 1 for r in low) else "d4-nonchamp"
    if d >= 5:
        low = [r for r in profile if r <= t - 1]
        if all(r == t - 1 for r in low):
            return "d%d-champion(Phi%d)" % (d, d)
        return "d%d-nonchamp" % d
    return "d0"


# ----------------------------------------------------------------------------
# race computation with checkpoint support
# ----------------------------------------------------------------------------

def load_checkpoint():
    if CHECKPOINT and os.path.exists(CHECKPOINT):
        with open(CHECKPOINT) as f:
            return json.load(f)
    return {}


def save_checkpoint(data):
    if CHECKPOINT:
        tmp = CHECKPOINT + ".tmp"
        with open(tmp, "w") as f:
            json.dump(data, f)
        os.replace(tmp, CHECKPOINT)


def run_races(key, races, compute, done):
    """Run compute(t,w) over races, checkpointing into done[key]."""
    if key not in done:
        done[key] = {}
    store = done[key]
    out = []
    for (t, w) in races:
        tk = "%d-%d" % (t, w)
        if tk not in store:
            tick()
            store[tk] = compute(t, w)
            tick()  # save periodically
            save_checkpoint(done)
        out.append(store[tk])
    return out


# ----------------------------------------------------------------------------
# H7: full enumeration, small grid
# ----------------------------------------------------------------------------

def full_race(t, w):
    """Full enumeration below-Phi(4) decomposition for (t, w)."""
    P4 = Phi(4, t, w)
    tier = None
    tier_family = None
    d1_side = None
    dge2_side = None
    dge2_family = None
    dge2_profile = None
    dge5_side = None
    tier_profile = None
    spine_ok = True
    for prof in profiles_all(t, w):
        d = defect_of(prof, t)
        if d == 0:
            continue
        b = B(prof, t)
        if b is None or b >= P4:
            continue
        if tier is None or b > tier:
            tier = b
            tier_family = family_of(prof, t, w)
            tier_profile = prof
        if d == 1:
            if d1_side is None or b > d1_side:
                d1_side = b
        else:
            if dge2_side is None or b > dge2_side:
                dge2_side = b
                dge2_family = family_of(prof, t, w)
                dge2_profile = prof
            if d >= 5:
                if dge5_side is None or b > dge5_side:
                    dge5_side = b
    # d=1 formula side (tie-safe: if rho4 == 0, B1(x0) == Phi(4) is not below,
    # and the true d=1 side is B1(x0-1) = Phi(4) - s when x0 >= 1)
    s = step_s(t, w)
    G3 = Phi(1, t, w) - Phi(4, t, w)
    n4 = n_of_G(G3, s, t)
    intr = n4 <= t - 1
    d1_formula = None
    if intr:
        rho4 = rho_of(G3, s, n4)
        x0 = t - 1 - n4
        if rho4 >= 1:
            d1_formula = P4 - rho4
        elif x0 >= 1:
            d1_formula = P4 - s
    return {"t": t, "w": w, "Phi4": P4,
            "tier": tier, "tier_family": tier_family, "tier_profile": tier_profile,
            "d1_side": d1_side, "d1_formula": d1_formula,
            "dge2_side": dge2_side, "dge2_family": dge2_family,
            "dge2_profile": dge2_profile, "dge5_side": dge5_side,
            "intrusion": intr,
            "spine_Phi5": Phi(5, t, w) if w >= 5 else None}


@gate("H7_full_enum_small")
def h7(done):
    races = [(t, w) for t in range(3, 10) for w in range(4, 9)]
    res = run_races("H7", races, full_race, done)
    cnt = 0
    winners = {}
    for r in res:
        t, w = r["t"], r["w"]
        # tier == max(d1_side, dge2_side)
        sides = [x for x in (r["d1_side"], r["dge2_side"]) if x is not None]
        require(r["tier"] == (max(sides) if sides else None),
                "H7: tier decomposition t=%d w=%d" % (t, w))
        # d=1 enumerated == formula
        require(r["d1_side"] == r["d1_formula"],
                "H7: d1 formula t=%d w=%d enum=%s formula=%s"
                % (t, w, r["d1_side"], r["d1_formula"]))
        # d>=5 side == Phi(5) (spine) when w >= 5
        if w >= 5:
            require(r["dge5_side"] == r["spine_Phi5"],
                    "H7: d>=5 side == Phi(5) t=%d w=%d" % (t, w))
        else:
            require(r["dge5_side"] is None, "H7: w=4 has no d>=5")
        winners[r["tier_family"]] = winners.get(r["tier_family"], 0) + 1
        cnt += 1
    return {"summary": "races=%d winners=%s" % (cnt, winners),
            "races": cnt, "tier_winners": winners,
            "details": res}


# ----------------------------------------------------------------------------
# H8: candidate sweep, larger grid
# ----------------------------------------------------------------------------

def cand_race(t, w):
    """Candidate-based below-Phi(4) decomposition: d=2,3,4 full enum + Phi(5)."""
    P4 = Phi(4, t, w)
    tier = None
    tier_family = None
    d1_side = None
    dge2_side = None
    dge2_family = None
    dge2_profile = None
    cands = []
    # d=2
    for a in range(t - 1, -1, -1):
        for b in range(a, -1, -1):
            cands.append(((a, b) + (t,) * (w - 2), "d2"))
    # d=3
    for prof in combinations_with_replacement(range(t), 3):
        cands.append((prof + (t,) * (w - 3), "d3"))
    # d=4
    for prof in combinations_with_replacement(range(t), 4):
        cands.append((prof + (t,) * (w - 4), "d4"))
    for prof, _tag in cands:
        d = defect_of(prof, t)
        if d == 0:
            continue
        b = B(prof, t)
        if b is None or b >= P4:
            continue
        if d == 1:
            continue
        if dge2_side is None or b > dge2_side:
            dge2_side = b
            dge2_family = family_of(prof, t, w)
            dge2_profile = prof
    # d>=5 side = Phi(5) if w >= 5
    dge5 = Phi(5, t, w) if w >= 5 else None
    if dge5 is not None and dge5 < P4:
        if dge2_side is None or dge5 > dge2_side:
            dge2_side = dge5
            dge2_family = "d5-champion(Phi5)"
            dge2_profile = (t - 1,) * 5 + (t,) * (w - 5)
    # d=1 side (tie-safe, same as full_race)
    s = step_s(t, w)
    G3 = Phi(1, t, w) - Phi(4, t, w)
    n4 = n_of_G(G3, s, t)
    intr = n4 <= t - 1
    d1_formula = None
    rho4 = None
    if intr:
        rho4 = rho_of(G3, s, n4)
        x0 = t - 1 - n4
        if rho4 >= 1:
            d1_formula = P4 - rho4
        elif x0 >= 1:
            d1_formula = P4 - s
    sides = [x for x in (d1_formula, dge2_side) if x is not None]
    tier = max(sides) if sides else None
    if tier is not None:
        if d1_formula is not None and tier == d1_formula and \
                (dge2_side is None or d1_formula >= dge2_side):
            tier_family = "d1-chain"
        else:
            tier_family = dge2_family
    delta4 = (P4 - dge2_side) if dge2_side is not None else None
    rho4 = rho_of(G3, s, n4) if intr else None
    return {"t": t, "w": w, "Phi4": P4,
            "tier": tier, "tier_family": tier_family,
            "d1_formula": d1_formula, "dge2_side": dge2_side,
            "dge2_family": dge2_family, "dge2_profile": dge2_profile,
            "intrusion": intr, "rho4": rho4, "delta4": delta4,
            "d1_wins": bool(intr and delta4 is not None and rho4 < delta4)}


@gate("H8_candidate_sweep")
def h8(done):
    races = [(t, w) for t in range(10, 23) for w in range(4, 11)]
    res = run_races("H8", races, cand_race, done)
    winners = {}
    d1wins = 0
    for r in res:
        winners[r["tier_family"]] = winners.get(r["tier_family"], 0) + 1
        if r["d1_wins"]:
            d1wins += 1
    # spine check on the sweep grid (needed for the d>=5 -> Phi(5) reduction)
    for t in range(10, 23):
        for w in range(4, 11):
            dmax = min(w, 12)
            for d in range(2, dmax + 1):
                require(Phi(d, t, w) < Phi(d - 1, t, w),
                        "H8: spine t=%d w=%d d=%d" % (t, w, d))
    return {"summary": "races=%d d1wins=%d winners=%s" % (len(res), d1wins, winners),
            "races": len(res), "tier_winners": winners, "d1_wins": d1wins,
            "details": res}


@gate("H8b_candidate_crosscheck")
def h8b(done):
    """Full enumeration vs candidate-based on t=10..12, w=4..7."""
    races = [(t, w) for t in range(10, 13) for w in range(4, 8)]
    full = run_races("H8b_full", races, full_race, done)
    cand = run_races("H8b_cand", races, cand_race, done)
    for fr, cr in zip(full, cand):
        t, w = fr["t"], fr["w"]
        # d>=2 side must agree
        f2 = fr["dge2_side"]
        c2 = cr["dge2_side"]
        # full d>=2 side includes d>=5 (== Phi(5)); candidate too. Compare.
        require(f2 == c2,
                "H8b: d>=2 side mismatch t=%d w=%d full=%s cand=%s" % (t, w, f2, c2))
        require(fr["tier"] == cr["tier"], "H8b: tier mismatch t=%d w=%d" % (t, w))
    return {"summary": "races=%d" % len(races), "races": len(races)}


@gate("H8c_bt4_candidate_set")
def h8c(done):
    """Empirical BT4-side candidate set: on the sweep grid the d>=2 side below
    Phi(4) is always achieved by one of {ladder entries, B(2,3), B(2,4),
    B(1,1,3), Phi(5)}; record which deficits bind."""
    def candset_race(t, w):
        P4 = Phi(4, t, w)
        vals = []
        for a in range(0, t - 1):                       # ladder (deficit (1, t-a))
            prof = (a, t - 1) + (t,) * (w - 2)
            b = B(prof, t)
            if b is not None and b < P4:
                vals.append((b, ("ladder", (1, t - a))))
        for label, prof in [
                ((2, 3), (t - 2, t - 3) + (t,) * (w - 2)),
                ((2, 4), (t - 2, t - 4) + (t,) * (w - 2)),
                ((1, 1, 3), (t - 1, t - 1, t - 3) + (t,) * (w - 3))]:
            b = B(prof, t)
            if b is not None and b < P4:
                vals.append((b, ("fixed", label)))
        if w >= 5 and Phi(5, t, w) < P4:
            vals.append((Phi(5, t, w), ("spine", (5,))))
        best = max(vals) if vals else None
        return {"t": t, "w": w, "best": best[0] if best else None,
                "label": best[1] if best else None}

    races = [(t, w) for t in range(4, 23) for w in range(4, 11)]
    res = run_races("H8c", races, candset_race, done)
    h8res = run_races("H8", [(t, w) for t in range(10, 23) for w in range(4, 11)],
                      cand_race, done)
    h7res = run_races("H7", [(t, w) for t in range(3, 10) for w in range(4, 9)],
                      full_race, done)
    checked = 0
    labels = {}
    for r in res:
        t, w = r["t"], r["w"]
        # compare against the exact d>=2 side (enumerated in H8/H7)
        exact = None
        for q in h8res:
            if q["t"] == t and q["w"] == w:
                exact = q["dge2_side"]
                break
        if exact is None:
            for q in h7res:
                if q["t"] == t and q["w"] == w:
                    exact = q["dge2_side"]
                    break
        if exact is None:
            continue
        require(r["best"] == exact,
                "H8c: candidate set misses d>=2 side t=%d w=%d exact=%s cand=%s"
                % (t, w, exact, r["best"]))
        key = "%s%s" % (r["label"][0], r["label"][1])
        labels[key] = labels.get(key, 0) + 1
        checked += 1
    return {"summary": "races=%d labels=%s" % (checked, labels),
            "races": checked, "labels": labels}


# ----------------------------------------------------------------------------
# H9: structural notes
# ----------------------------------------------------------------------------

@gate("H9_structural_notes")
def h9():
    out = {}
    # (a) B(2,2) >= Phi(4)+1 on the grid  (K8067 G5 consequence)
    cnt = 0
    for t in range(3, 46):
        for w in range(4, 31):
            prof = (t - 2, t - 2) + (t,) * (w - 2)
            b22 = B(prof, t)
            require(b22 >= Phi(4, t, w) + 1,
                    "H9: B(2,2) >= Phi4+1 t=%d w=%d" % (t, w))
            # G5 identity regression: S(2,2) - 2*Phi(4) =
            #   2*C(N-3,t-1) + 2*(t-2)*C(N-3,t-2) - 10
            N = N_of(t, w)
            S22 = raw_S(prof, t)
            ident = 2 * comb(N - 3, t - 1) + 2 * (t - 2) * comb(N - 3, t - 2) - 10
            require(S22 - 2 * Phi(4, t, w) == ident,
                    "H9: G5 identity t=%d w=%d" % (t, w))
            require(ident >= 2, "H9: G5 >= 2 t=%d w=%d" % (t, w))
            cnt += 1
    out["B22_never_below_Phi4"] = {"races": cnt,
                                   "identity": "S(2,2)-2*Phi(4) = 2C(N-3,t-1)+2(t-2)C(N-3,t-2)-10 >= 2"}
    # (a2) NEW LEMMA (G5-analog, d=3 non-champion maximum):
    #   S(1,1,2) - 3*Phi(4) = C(N-3,t-1) + (t-2)*C(N-3,t-2) - 7  >= 14  on the domain
    #   =>  B(1,1,2) = S(1,1,2)//3 >= Phi(4) + 4  (never a below-Phi(4) candidate)
    cnt2 = 0
    minD = None
    for t in range(3, 46):
        for w in range(4, 31):
            prof = (t - 1, t - 1, t - 2) + (t,) * (w - 3)
            S112 = raw_S(prof, t)
            N = N_of(t, w)
            D = S112 - 3 * Phi(4, t, w)
            ident = comb(N - 3, t - 1) + (t - 2) * comb(N - 3, t - 2) - 7
            require(D == ident, "H9: S112 identity t=%d w=%d" % (t, w))
            require(D >= 14, "H9: S112 D >= 14 t=%d w=%d" % (t, w))
            require(B(prof, t) >= Phi(4, t, w) + 4,
                    "H9: B(1,1,2) >= Phi4+4 t=%d w=%d" % (t, w))
            if minD is None or D < minD:
                minD = D
            cnt2 += 1
    out["B112_never_below_Phi4"] = {
        "races": cnt2, "min_D": minD,
        "identity": "S(1,1,2)-3*Phi(4) = C(N-3,t-1)+(t-2)*C(N-3,t-2)-7 >= 14",
        "conclusion": "B(1,1,2) >= Phi(4)+4 (universal; d=3 non-champion max never below Phi(4))"}
    # (b) B(1,1,2) vs Phi(4): empirical
    below = 0
    above = 0
    for t in range(3, 46):
        for w in range(4, 31):
            prof = (t - 1, t - 1, t - 2) + (t,) * (w - 3)
            b112 = B(prof, t)
            if b112 < Phi(4, t, w):
                below += 1
            else:
                above += 1
    out["B112_vs_Phi4"] = {"below": below, "above_eq": above}
    # (c) ladder max below Phi(4): L4 exists whenever w>=4? record
    l4_exists = 0
    l4_missing = []
    for t in range(3, 46):
        for w in range(4, 31):
            P4 = Phi(4, t, w)
            L4 = None
            for a in range(0, t - 1):
                prof = (a, t - 1) + (t,) * (w - 2)
                b = B(prof, t)
                if b < P4 and (L4 is None or b > L4):
                    L4 = b
            if L4 is not None:
                l4_exists += 1
            else:
                l4_missing.append([t, w])
    out["L4"] = {"exists": l4_exists, "missing": l4_missing[:20],
                 "missing_count": len(l4_missing)}
    return out


# ----------------------------------------------------------------------------
# main
# ----------------------------------------------------------------------------

def main():
    global MAX_SECONDS, CHECKPOINT
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-seconds", type=float, default=None)
    ap.add_argument("--checkpoint", default=None)
    ap.add_argument("--output", required=True)
    args = ap.parse_args()
    MAX_SECONDS = args.max_seconds
    CHECKPOINT = args.checkpoint

    done = load_checkpoint()
    all_pass = True
    try:
        h1()
        h2()
        h3()
        h4()
        h5()
        h6()
        h7(done)
        h8(done)
        h8b(done)
        h8c(done)
        h9()
    except TimeBudgetExceeded:
        save_checkpoint(done)
        RESULTS["status"] = "TIMEOUT"
        RESULTS["elapsed_s"] = round(time.time() - T0, 1)
        with open(args.output, "w") as f:
            json.dump(RESULTS, f, indent=1)
        print("TIMEOUT after %.1fs; checkpoint saved, rerun to resume" % RESULTS["elapsed_s"])
        return 2
    except AssertionError as e:
        save_checkpoint(done)
        RESULTS["status"] = "FAIL"
        RESULTS["error"] = str(e)
        RESULTS["elapsed_s"] = round(time.time() - T0, 1)
        with open(args.output, "w") as f:
            json.dump(RESULTS, f, indent=1)
        print("FAIL: %s" % e)
        return 1

    RESULTS["status"] = "ALL GATES PASS"
    RESULTS["elapsed_s"] = round(time.time() - T0, 1)
    with open(args.output, "w") as f:
        json.dump(RESULTS, f, indent=1)
    print("ALL GATES PASS (%.1fs)" % RESULTS["elapsed_s"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
