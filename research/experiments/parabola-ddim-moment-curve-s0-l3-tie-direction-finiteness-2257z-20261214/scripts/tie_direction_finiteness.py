#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
tie_direction_finiteness.py  (K2363 verifier, fast lane session 2257z)

Setup (K2362 conventions): phi_s(x) = -(x-s)^T A (x-s) with A = I. The argmax
of phi_s over D is the set of lattice points of D nearest to s. t1 != t2 in D
form a tie if both belong to the argmax set (multi-tie allowed); d = t2 - t1
is the tie direction. TIEDIR(D)  = realized directions up to sign (multi-tie OK).
TIEDIR2(D) = directions realizable with an exactly-2-point argmax.

Rational domains (COMPLETE decision, A = I, 2D):
  soundness+completeness = Lemma G (primitivity) + reduction lemma (canonical
  t1 per domain) + witness-window lemma (V != empty => V meets
  |lambda| <= |d|^2/8 + 1) + ball-box lemma (points outside
  |p-m| <= |d|(2Lam+1/2) are automatically non-interfering).
Irrational-slope instances (REALIZABILITY only): fixed witness
lambda0 = -(|d|^2/8 + 2), verified with strip exclusion (exact rational
bounds on the depth/width of the interfering strip). Non-enumerated points are
PROVEN non-interfering by the necessity chain (A),(B) below.

All arithmetic is exact: Fraction + integers + Q(sqrt D) sign tests.
No floats, no randomness, no timestamps. Stdlib only. Deterministic.
Expected: 3 runs byte-identical, final line TIEDIRFIN_OK checks=N failures=0.
"""
from fractions import Fraction
from math import gcd, isqrt
import json
import sys

F = Fraction
CHECKS = {"n": 0, "fail": 0}


def ck(cond, label):
    CHECKS["n"] += 1
    if not cond:
        CHECKS["fail"] += 1
        print("CHECK FAILED:", label)
    return bool(cond)


# --------------------------------------------------------------------------
# Q(sqrt D) helpers: exact sign of a + b*sqrt(D) with INTEGER a, b (fast path)
# and Fraction a, b (slow path, used once per instance for the bounds).
# --------------------------------------------------------------------------
def qs_sign_int(a, b, D):
    """Exact sign of a + b*sqrt(D), a,b ints, D non-square positive."""
    if b == 0:
        return (a > 0) - (a < 0)
    if a == 0:
        return (b > 0) - (b < 0)
    if a > 0 and b > 0:
        return 1
    if a < 0 and b < 0:
        return -1
    l, r = a * a, b * b * D
    if a > 0:  # b < 0
        return 1 if l > r else (-1 if l < r else 0)
    # a < 0, b > 0
    return 1 if r > l else (-1 if r < l else 0)


def qs_sign(a, b, D):
    """Exact sign of a + b*sqrt(D) with Fraction (or int) a, b."""
    if isinstance(a, Fraction) or isinstance(b, Fraction):
        af, bf = F(a), F(b)
        return qs_sign_int(af.numerator * bf.denominator,
                           bf.numerator * af.denominator, D)
    return qs_sign_int(a, b, D)


# --------------------------------------------------------------------------
# Rational-domain exact decision (ball box + witness window)
# --------------------------------------------------------------------------
def decide(t1, t2, in_domain, strict):
    """Exact realizability decision for FIXED (t1,t2).

    Constraint set: for all p in D, p not in {t1,t2}:  A_p - 2*lam*B_p >= 0 (or > 0),
      A_p = (p-t1).(p-t2),  B_p = v.(p-t1),  v = (-dy,dx),  s = m + lam*v.
    Window: |lam| <= Lam = |d|^2/8 + 1 (witness-window lemma).
    Box: |p - m| <= |d|(2*Lam + 1/2)  (ball-box lemma), i.e.
      b^2 * |2p - M|^2 <= |d|^2 (4a+b)^2   with Lam = a/b, M = t1 + t2.
    Returns dict with feasible flag and witness lambda (Fraction or None).
    """
    t1x, t1y = t1
    t2x, t2y = t2
    dx, dy = t2x - t1x, t2y - t1y
    d2 = dx * dx + dy * dy
    vx, vy = -dy, dx
    Mx, My = t1x + t2x, t1y + t2y
    Lam = F(d2, 8) + 1
    aL, bL = Lam.numerator, Lam.denominator
    K = (4 * aL + bL) ** 2 * d2
    Bsq = bL * bL
    W = isqrt(K // Bsq)
    lo_x = -((-(Mx - W)) // 2)
    hi_x = (Mx + W) // 2
    lo_y = -((-(My - W)) // 2)
    hi_y = (My + W) // 2
    best_low = None  # (A,B), B<0, maximize A/(2B)
    best_up = None   # (A,B), B>0, minimize A/(2B)
    bp0_fail = False
    n_pts = 0
    for px in range(lo_x, hi_x + 1):
        ex = 2 * px - Mx
        e2x = ex * ex
        for py in range(lo_y, hi_y + 1):
            ey = 2 * py - My
            if Bsq * (e2x + ey * ey) > K:
                continue
            if (px, py) == t1 or (px, py) == t2:
                continue
            if not in_domain(px, py):
                continue
            rx, ry = px - t1x, py - t1y
            sx_, sy_ = px - t2x, py - t2y
            A = rx * sx_ + ry * sy_
            B = vx * rx + vy * ry
            n_pts += 1
            if B == 0:
                if (A < 0) if not strict else (A <= 0):
                    bp0_fail = True
            elif B > 0:
                if best_up is None:
                    best_up = (A, B)
                else:
                    A0, B0 = best_up
                    if A * B0 <= A0 * B:
                        best_up = (A, B)
            else:
                if best_low is None:
                    best_low = (A, B)
                else:
                    A0, B0 = best_low
                    if A * B0 >= A0 * B:
                        best_low = (A, B)
    L = -Lam
    U = Lam
    if best_low is not None:
        L = max(L, F(best_low[0], 2 * best_low[1]))
    if best_up is not None:
        U = min(U, F(best_up[0], 2 * best_up[1]))
    feas = (not bp0_fail) and ((L <= U) if not strict else (L < U))
    lam = None
    if feas:
        lam = (L + U) / 2 if L < U else L
    return {"feasible": feas, "lam": lam, "L": L, "U": U,
            "n_pts": n_pts, "bp0_fail": bp0_fail, "box_W": W}


def crosscheck(t1, t2, lam, in_domain, strict):
    """Independent re-verification: explicit s, direct integer-scaled
    distances, plus the algebra identity val == 4b^2*A_p - 8ab*B_p.
    Returns (ok, n_equal) where n_equal counts other argmax members."""
    t1x, t1y = t1
    t2x, t2y = t2
    dx, dy = t2x - t1x, t2y - t1y
    vx, vy = -dy, dx
    Mx, My = t1x + t2x, t1y + t2y
    a, b = lam.numerator, lam.denominator
    Sx = b * Mx + 2 * a * vx      # s = (Sx, Sy) / (2b)
    Sy = b * My + 2 * a * vy
    Tx = 2 * b * t1x - Sx
    Ty = 2 * b * t1y - Sy
    Ux = 2 * b * t2x - Sx
    Uy = 2 * b * t2y - Sy
    ok = True
    ok &= ck(Tx * Tx + Ty * Ty == Ux * Ux + Uy * Uy, "bisector")
    ok &= ck(in_domain(t1x, t1y), "t1 in D")
    ok &= ck(in_domain(t2x, t2y), "t2 in D")
    R2s = Tx * Tx + Ty * Ty       # R^2 * (2b)^2
    d2 = dx * dx + dy * dy
    Lam = F(d2, 8) + 1
    aL, bL = Lam.numerator, Lam.denominator
    K = (4 * aL + bL) ** 2 * d2
    Bsq = bL * bL
    W = isqrt(K // Bsq)
    lo_x = -((-(Mx - W)) // 2)
    hi_x = (Mx + W) // 2
    lo_y = -((-(My - W)) // 2)
    hi_y = (My + W) // 2
    n_equal = 0
    for px in range(lo_x, hi_x + 1):
        ex = 2 * px - Mx
        e2x = ex * ex
        for py in range(lo_y, hi_y + 1):
            ey = 2 * py - My
            if Bsq * (e2x + ey * ey) > K:
                continue
            if (px, py) == t1 or (px, py) == t2:
                continue
            if not in_domain(px, py):
                continue
            Px = 2 * b * px - Sx
            Py = 2 * b * py - Sy
            val = Px * Px + Py * Py - R2s
            if strict:
                ok &= ck(val > 0, "cross strict p=(%d,%d)" % (px, py))
            else:
                ok &= ck(val >= 0, "cross p=(%d,%d)" % (px, py))
                if val == 0:
                    n_equal += 1
            A = (px - t1x) * (px - t2x) + (py - t1y) * (py - t2y)
            Bp = vx * (px - t1x) + vy * (py - t1y)
            ok &= ck(val == 4 * b * b * A - 8 * a * b * Bp, "identity")
    return ok, n_equal


# --------------------------------------------------------------------------
# Domain drivers (rational)
# --------------------------------------------------------------------------
def egcd(a, b):
    if b == 0:
        return (a, 1, 0)
    g, x, y = egcd(b, a % b)
    return (g, y, x - (a // b) * y)


def solve_halfspace(name, nx, ny, c):
    """H = {p in Z^2 : nx*px + ny*py >= c}, n primitive, c rational.
    Complete TIEDIR via RAT-HS bound; canonical config t1 = x0 (L_0)."""
    c = F(c)
    g0 = -((-c.numerator) // c.denominator)  # ceil(c) = gamma_0
    g, gx, gy = egcd(nx, ny)
    assert g == 1
    x0 = (gx * g0, gy * g0)

    def in_domain(px, py):
        return nx * px + ny * py >= c

    N = nx * nx + ny * ny
    B2 = max(F(N) + F(4, N), F(N * (N + 4) ** 2, 16))
    amax = isqrt(B2.numerator * B2.denominator) // B2.denominator + 1
    cands = []
    for a in range(-amax, amax + 1):
        for b in range(-amax, amax + 1):
            if a == 0 and b == 0:
                continue
            if a * a + b * b > B2:
                continue
            if gcd(abs(a), abs(b)) != 1:
                continue
            nd = nx * a + ny * b
            if nd < 0:
                continue
            if nd == 0 and not (a > 0 or (a == 0 and b > 0)):
                continue
            cands.append((a, b))
    cands.sort()
    results = []
    for (a, b) in cands:
        t1 = x0
        t2 = (x0[0] + a, x0[1] + b)
        r_ns = decide(t1, t2, in_domain, False)
        r_st = decide(t1, t2, in_domain, True)
        entry = {"d": [a, b], "feas": r_ns["feasible"],
                 "strict": r_st["feasible"]}
        if r_ns["feasible"]:
            ok, neq = crosscheck(t1, t2, r_ns["lam"], in_domain, False)
            ck(ok, "crosscheck %s d=(%d,%d)" % (name, a, b))
            entry["n_equal"] = neq
            entry["lam"] = r_ns["lam"]
            entry["L"] = r_ns["L"]
            entry["U"] = r_ns["U"]
        if r_st["feasible"]:
            ok2, _ = crosscheck(t1, t2, r_st["lam"], in_domain, True)
            ck(ok2, "crosscheck strict %s d=(%d,%d)" % (name, a, b))
        results.append(entry)
    tiedir = sorted([tuple(e["d"]) for e in results if e["feas"]])
    tiedir2 = sorted([tuple(e["d"]) for e in results if e["strict"]])
    return {"name": name, "bound_B2": B2, "n_candidates": len(cands),
            "x0": list(x0), "candidates": results,
            "tiedir": [list(d) for d in tiedir],
            "tiedir2": [list(d) for d in tiedir2]}


def solve_slab():
    """D = {0 <= y <= 1}. WLOG t1 = (0,y1) (x-translation), y in {0,1}."""

    def in_domain(px, py):
        return 0 <= py <= 1

    cands = [(1, 0), (0, 1), (1, 1), (1, -1)]
    results = []
    for (a, b) in cands:
        feas = False
        strict = False
        best = None
        for y1 in (0, 1):
            y2 = y1 + b
            if y2 not in (0, 1):
                continue
            t1 = (0, y1)
            t2 = (a, y2)
            r_ns = decide(t1, t2, in_domain, False)
            if r_ns["feasible"]:
                feas = True
                ok, neq = crosscheck(t1, t2, r_ns["lam"], in_domain, False)
                ck(ok, "crosscheck slab d=(%d,%d) y1=%d" % (a, b, y1))
                if best is None or neq < best[0]:
                    best = (neq, r_ns["lam"], y1)
            r_st = decide(t1, t2, in_domain, True)
            if r_st["feasible"]:
                strict = True
                ok2, _ = crosscheck(t1, t2, r_st["lam"], in_domain, True)
                ck(ok2, "crosscheck strict slab d=(%d,%d)" % (a, b))
        entry = {"d": [a, b], "feas": feas, "strict": strict}
        if feas:
            entry["n_equal"] = best[0]
            entry["lam"] = best[1]
        results.append(entry)
    tiedir = sorted([tuple(e["d"]) for e in results if e["feas"]])
    tiedir2 = sorted([tuple(e["d"]) for e in results if e["strict"]])
    return {"name": "SLAB_0y1", "n_candidates": len(cands),
            "candidates": results,
            "tiedir": [list(d) for d in tiedir],
            "tiedir2": [list(d) for d in tiedir2]}


def solve_quad():
    """D = N_0^2. WLOG min(x1,x2)=0, min(y1,y2)=0: 4 configs per d."""

    def in_domain(px, py):
        return px >= 0 and py >= 0

    cands = [(1, 0), (0, 1), (1, 1), (1, -1)]
    results = []
    for (a, b) in cands:
        cfgs = []
        if a >= 0 and b >= 0:
            cfgs.append(((0, 0), (a, b)))
        if a >= 0 and b <= 0:
            cfgs.append(((0, -b), (a, 0)))
        if a <= 0 and b >= 0:
            cfgs.append(((-a, 0), (0, b)))
        if a <= 0 and b <= 0:
            cfgs.append(((-a, -b), (0, 0)))
        feas = False
        strict = False
        best = None
        for (t1, t2) in cfgs:
            if not (in_domain(*t1) and in_domain(*t2)):
                continue
            r_ns = decide(t1, t2, in_domain, False)
            if r_ns["feasible"]:
                feas = True
                ok, neq = crosscheck(t1, t2, r_ns["lam"], in_domain, False)
                ck(ok, "crosscheck quad d=(%d,%d)" % (a, b))
                if best is None or neq < best[0]:
                    best = (neq, r_ns["lam"])
            r_st = decide(t1, t2, in_domain, True)
            if r_st["feasible"]:
                strict = True
                ok2, _ = crosscheck(t1, t2, r_st["lam"], in_domain, True)
                ck(ok2, "crosscheck strict quad d=(%d,%d)" % (a, b))
        entry = {"d": [a, b], "feas": feas, "strict": strict}
        if feas:
            entry["n_equal"] = best[0]
            entry["lam"] = best[1]
        results.append(entry)
    tiedir = sorted([tuple(e["d"]) for e in results if e["feas"]])
    tiedir2 = sorted([tuple(e["d"]) for e in results if e["strict"]])
    return {"name": "QUAD_N0N0", "n_candidates": len(cands),
            "candidates": results,
            "tiedir": [list(d) for d in tiedir],
            "tiedir2": [list(d) for d in tiedir2]}


# --------------------------------------------------------------------------
# Irrational-slope instances (realizability): strip exclusion
# --------------------------------------------------------------------------
# golden: alpha = (sqrt5-1)/2;  sqrt2: alpha' = sqrt2-1
GOLD = {"D": 5, "SQ11_UB": F(11757, 10000), "ALPHA_UB": F(6181, 10000),
        "ONE_A2_LB": F(13819, 10000),
        "SQRTD_LB": F(22360679, 10000000), "SQRTD_UB": F(22360680, 10000000)}
SQ2 = {"D": 2, "SQ11_UB": F(10825, 10000), "ALPHA_UB": F(4143, 10000),
       "ONE_A2_LB": F(11715, 10000),
       "SQRTD_LB": F(14142135, 10000000), "SQRTD_UB": F(14142136, 10000000)}


def bounds_selftest():
    """Verify the rational bounds used by the strip exclusion are valid."""
    ok = True
    # golden: alpha = (sqrt5-1)/2, 1+alpha^2 = (5-sqrt5)/2
    ok &= ck(qs_sign(2 * GOLD["SQ11_UB"] ** 2 - 5, 1, 5) > 0,
             "golden SQ11_UB^2 > 1+alpha^2")
    ok &= ck(qs_sign(2 * GOLD["ALPHA_UB"] + 1, -1, 5) > 0,
             "golden ALPHA_UB > alpha")
    ok &= ck(qs_sign(5 - 2 * GOLD["ONE_A2_LB"], -1, 5) > 0,
             "golden ONE_A2_LB < 1+alpha^2")
    ok &= ck(qs_sign(-GOLD["SQRTD_LB"], 1, 5) > 0, "golden sqrt5 LB < sqrt5")
    ok &= ck(qs_sign(-GOLD["SQRTD_UB"], 1, 5) < 0, "golden sqrt5 UB > sqrt5")
    # sqrt2: alpha' = sqrt2-1, 1+alpha'^2 = 4-2*sqrt2
    ok &= ck(qs_sign(SQ2["SQ11_UB"] ** 2 - 4, 2, 2) > 0,
             "sqrt2 SQ11_UB^2 > 1+alpha'^2")
    ok &= ck(qs_sign(1 + SQ2["ALPHA_UB"], -1, 2) > 0,
             "sqrt2 ALPHA_UB > alpha'")
    ok &= ck(qs_sign(4 - SQ2["ONE_A2_LB"], -2, 2) > 0,
             "sqrt2 ONE_A2_LB < 1+alpha'^2")
    ok &= ck(qs_sign(-SQ2["SQRTD_LB"], 1, 2) > 0, "sqrt2 LB < sqrt2")
    ok &= ck(qs_sign(-SQ2["SQRTD_UB"], 1, 2) < 0, "sqrt2 UB > sqrt2")
    return ok


def y_min_of(x, kind):
    """Minimal y with y >= alpha*x (exact, via isqrt)."""
    if kind == "golden":
        if x == 0:
            return 0
        if x > 0:
            a = isqrt(5 * x * x) + 1 - x
            return -((-a) // 2)
        a = -isqrt(5 * x * x) - x
        return -((-a) // 2)
    else:
        if x == 0:
            return 0
        if x > 0:
            return isqrt(2 * x * x) + 1 - x
        return -isqrt(2 * x * x) - x


        B_ = F(y) - sy
        D = 2
    # -Hub <= A_ + B_*sqrt(D) <= Hub
    return (qs_sign(A_ + Hub, B_, D) >= 0) and (qs_sign(A_ - Hub, B_, D) <= 0)


def strip_bounds(t1, t2, lam, kind):
    """Exact rational bounds for the interfering strip at fixed lam.
    Returns dict or None if the witness is not strictly below the line."""
    C = GOLD if kind == "golden" else SQ2
    t1x, t1y = t1
    t2x, t2y = t2
    dx, dy = t2x - t1x, t2y - t1y
    d2 = dx * dx + dy * dy
    vx, vy = -dy, dx
    Mx, My = t1x + t2x, t1y + t2y
    sx = F(Mx, 2) + lam * vx
    sy = F(My, 2) + lam * vy
    # N = alpha*sx - sy > 0 (depth numerator); depth = N/sqrt(1+alpha^2)
    # golden: alpha = (sqrt5-1)/2:  N = -(sx/2 + sy) + (sx/2)*sqrt5
    # sqrt2:  alpha' = sqrt2-1:     N = -(sx + sy) + sx*sqrt2
    if kind == "golden":
        Na, Nb = -sx / 2 - sy, sx / 2
    else:
        Na, Nb = -sx - sy, sx
    N_lb = Na + Nb * (C["SQRTD_LB"] if Nb >= 0 else C["SQRTD_UB"])
    if N_lb <= 0:
        return None
    depth_lb = N_lb / C["SQ11_UB"]
    # W = (t1-s).(1,alpha);  w^2 = W^2/(1+alpha^2)
    if kind == "golden":
        Wa = (t1x - sx) - (t1y - sy) / 2
        Wb = (t1y - sy) / 2
    else:
        Wa = (t1x - sx) - (t1y - sy)
        Wb = (t1y - sy)
    W2c = Wa * Wa + C["D"] * Wb * Wb
    W2e = 2 * Wa * Wb
    W2_ub = W2c + W2e * (C["SQRTD_UB"] if W2e >= 0 else C["SQRTD_LB"])
    w2_ub = W2_ub / C["ONE_A2_LB"]
    G_ub = w2_ub / (2 * depth_lb)
    Yub = G_ub * C["SQ11_UB"]
    R_ub = F(isqrt(d2) + 1) * (abs(lam) + F(1, 2))
    Hub = R_ub * C["SQ11_UB"]
    X_ub = (abs(sx) + C["ALPHA_UB"] * abs(sy) + Hub
            + C["ALPHA_UB"] * Yub) / C["ONE_A2_LB"]
    X_max = X_ub.numerator // X_ub.denominator + 1
    # integer fast-path constants: round the windows UP to denominator 10^4
    # (a larger window only enlarges the enumerated superset: sound)
    def ceil_frac(f):
        return -((-f.numerator) // f.denominator)
    Yub_r = F(ceil_frac(Yub * 10000), 10000)
    Hub_r = F(ceil_frac(Hub * 10000), 10000)
    ck(Yub_r >= Yub, "Yub round-up")
    ck(Hub_r >= Hub, "Hub round-up")
    b = lam.denominator
    Sx = sx.numerator * (2 * b) // sx.denominator      # s = (Sx,Sy)/(2b)
    Sy = sy.numerator * (2 * b) // sy.denominator
    assert F(Sx, 2 * b) == sx and F(Sy, 2 * b) == sy
    YP, YQ = Yub_r.numerator, Yub_r.denominator        # Yub_r = YP/YQ
    # gap test (golden): 2y + x - sqrt5*x <= 2*Yub_r
    #   <=> YQ*(2y+x) - 2*YP <= YQ*x*sqrt5
    # gap test (sqrt2):  y + x - sqrt2*x <= Yub_r
    #   <=> YQ*(y+x) - YP <= YQ*x*sqrt2
    if kind == "golden":
        GP, GQ = 2 * YP, YQ
    else:
        GP, GQ = YP, YQ
    HP, HQ = Hub_r.numerator, Hub_r.denominator
    return {"sx": sx, "sy": sy, "depth_lb": depth_lb, "G_ub": G_ub,
            "Yub": Yub, "Hub": Hub, "X_max": X_max,
            "b": b, "Sx": Sx, "Sy": Sy, "GP": GP, "GQ": GQ,
            "HP": HP, "HQ": HQ}


def gen_strip_points(t1, t2, lam, kind, sb):
    """Yield all p in H_alpha passing the necessity filters (A),(B).
    Superset of every potentially-interfering point. Integer hot path."""
    D = 5 if kind == "golden" else 2
    b = sb["b"]
    Sx = sb["Sx"]
    Sy = sb["Sy"]
    GP, GQ = sb["GP"], sb["GQ"]
    HP, HQ = sb["HP"], sb["HQ"]
    X_max = sb["X_max"]
    golden = (kind == "golden")
    for x in range(-X_max, X_max + 1):
        if golden:
            if x == 0:
                ymin = 0
            elif x > 0:
                a = isqrt(5 * x * x) + 1 - x
                ymin = -((-a) // 2)
            else:
                a = -isqrt(5 * x * x) - x
                ymin = -((-a) // 2)
        else:
            if x == 0:
                ymin = 0
            elif x > 0:
                ymin = isqrt(2 * x * x) + 1 - x
            else:
                ymin = -isqrt(2 * x * x) - x
        y = ymin
        while True:
            # filter (A): y - alpha*x <= Yub  (exact, integers)
            if golden:
                A = GQ * (2 * y + x) - GP
            else:
                A = GQ * (y + x) - GP
            if qs_sign_int(A, -GQ * x, D) > 0:
                break
            # filter (B): |(x-sx) + alpha*(y-sy)| <= Hub  (exact, integers)
            # golden: 4b*V = (4bx-2Sx-2by+Sy) + (2by-Sy)*sqrt5
            # sqrt2:  4b*V = (4bx-2Sx-4by+2Sy) + (4by-2Sy)*sqrt2
            if golden:
                Cc = 4 * b * x - 2 * Sx - 2 * b * y + Sy
                E = 2 * b * y - Sy
            else:
                Cc = 4 * b * x - 2 * Sx - 4 * b * y + 2 * Sy
                E = 4 * b * y - 2 * Sy
            # -Hub <= V <= Hub  <=>  HQ*Cc +/- 4b*HP + HQ*E*sqrtD
            if (qs_sign_int(HQ * Cc + 4 * b * HP, HQ * E, D) >= 0
                    and qs_sign_int(HQ * Cc - 4 * b * HP, HQ * E, D) <= 0):
                yield (x, y)
            y += 1


def verify_fixed(t1, t2, lam, kind):
    """Full verification of the fixed witness lam for (t1,t2) in H_alpha.
    Returns (ok, info)."""
    t1x, t1y = t1
    t2x, t2y = t2
    dx, dy = t2x - t1x, t2y - t1y
    vx, vy = -dy, dx
    Mx, My = t1x + t2x, t1y + t2y
    a, b = lam.numerator, lam.denominator
    sb = strip_bounds(t1, t2, lam, kind)
    if sb is None:
        return False, {"reason": "witness not below the line"}
    # membership of t1, t2 (exact)
    ok = True
    ok &= ck(t1y >= y_min_of(t1x, kind), "irr t1 in H")
    ok &= ck(t2y >= y_min_of(t2x, kind), "irr t2 in H")
    viol = []
    n_pts = 0
    for (px, py) in gen_strip_points(t1, t2, lam, kind, sb):
        if (px, py) == t1 or (px, py) == t2:
            continue
        A = (px - t1x) * (px - t2x) + (py - t1y) * (py - t2y)
        Bp = vx * (px - t1x) + vy * (py - t1y)
        n_pts += 1
        if b * A - 2 * a * Bp < 0:
            viol.append((px, py))
    if viol:
        return False, {"reason": "constraint violations",
                       "n_viol": len(viol),
                       "first_viol": [viol[0][0], viol[0][1]],
                       "n_pts": n_pts}
    # crosscheck: explicit s, direct distances, identity, multi-tie count
    Sx = b * Mx + 2 * a * vx
    Sy = b * My + 2 * a * vy
    Tx = 2 * b * t1x - Sx
    Ty = 2 * b * t1y - Sy
    Ux = 2 * b * t2x - Sx
    Uy = 2 * b * t2y - Sy
    ok &= ck(Tx * Tx + Ty * Ty == Ux * Ux + Uy * Uy, "irr bisector")
    R2s = Tx * Tx + Ty * Ty
    n_equal = 0
    for (px, py) in gen_strip_points(t1, t2, lam, kind, sb):
        if (px, py) == t1 or (px, py) == t2:
            continue
        Px = 2 * b * px - Sx
        Py = 2 * b * py - Sy
        val = Px * Px + Py * Py - R2s
        ok &= ck(val >= 0, "irr cross p=(%d,%d)" % (px, py))
        if val == 0:
            n_equal += 1
        A = (px - t1x) * (px - t2x) + (py - t1y) * (py - t2y)
        Bp = vx * (px - t1x) + vy * (py - t1y)
        ok &= ck(val == 4 * b * b * A - 8 * a * b * Bp, "irr identity")
    s = (F(Mx, 2) + lam * vx, F(My, 2) + lam * vy)
    R2 = (F(t1x) - s[0]) ** 2 + (F(t1y) - s[1]) ** 2
    info = {"lam": lam, "s": [s[0], s[1]], "R2": R2, "n_equal": n_equal,
            "n_strip_pts": n_pts, "X_max": sb["X_max"], "Yub": sb["Yub"],
            "Hub": sb["Hub"], "depth_lb": sb["depth_lb"]}
    return ok, info


def verify_irr(name, t1, t2, kind):
    d2 = (t2[0] - t1[0]) ** 2 + (t2[1] - t1[1]) ** 2
    ladder = [F(1), F(2), F(4), F(1, 2), F(8), F(1, 4)]
    for scale in ladder:
        lam = -(F(d2, 8) + 2) * scale
        ok, info = verify_fixed(t1, t2, lam, kind)
        if ok:
            return {"name": name, "t1": list(t1), "t2": list(t2),
                    "d": [t2[0] - t1[0], t2[1] - t1[1]],
                    "verified": True, "scale": scale, **info}
    return {"name": name, "t1": list(t1), "t2": list(t2),
            "d": [t2[0] - t1[0], t2[1] - t1[1]], "verified": False}


# --------------------------------------------------------------------------
# Extra instances (cross-links to K2362)
# --------------------------------------------------------------------------
def instance_k2362():
    """K2362 V3(ii): s = (25/2, 0), 2-tie {(2,4),(3,6)} in H2 = {y>=2x}.
    Re-verify independently by direct enumeration."""
    sx, sy = F(25, 2), F(0)

    def in_H2(px, py):
        return -2 * px + py >= 0

    ok = True
    ok &= ck(in_H2(2, 4), "k2362 t1 in H2")
    ok &= ck(in_H2(3, 6), "k2362 t2 in H2")
    R2 = (2 - sx) ** 2 + (4 - sy) ** 2
    ok &= ck(R2 == (3 - sx) ** 2 + (6 - sy) ** 2, "k2362 bisector")
    ok &= ck(R2 == F(505, 4), "k2362 R2")
    # box: (2px-25)^2 + (2py)^2 <= 505
    n_equal = 0
    for px in range(0, 25):
        for py in range(-12, 13):
            if (px, py) in ((2, 4), (3, 6)):
                continue
            if not in_H2(px, py):
                continue
            val = (2 * px - 25) ** 2 + (2 * py) ** 2 - 505
            ok &= ck(val > 0, "k2362 strict p=(%d,%d)" % (px, py))
            if val == 0:
                n_equal += 1
    ok &= ck(n_equal == 0, "k2362 exactly 2-tie")
    return {"name": "k2362_V3ii_recheck", "verified": ok,
            "R2": R2, "n_equal": n_equal}


def instance_h1_4tie():
    """H1 = {y>=0}, s = (1/2,1/2): argmax should be exactly the 4 points
    {(0,0),(1,0),(0,1),(1,1)} at R^2 = 1/2."""
    sx, sy = F(1, 2), F(1, 2)
    ok = True
    members = []
    for px in range(-2, 4):
        for py in range(-2, 4):
            if py < 0:
                continue
            d2 = (px - sx) ** 2 + (py - sy) ** 2
            if d2 == F(1, 2):
                members.append((px, py))
            else:
                ok &= ck(d2 > F(1, 2), "h1_4tie p=(%d,%d)" % (px, py))
    ok &= ck(sorted(members) == [(0, 0), (0, 1), (1, 0), (1, 1)],
             "h1_4tie members")
    return {"name": "h1_4tie_s_half", "verified": ok,
            "members": [list(m) for m in sorted(members)]}


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------
def frac_str(x):
    if isinstance(x, Fraction):
        return str(x)
    return x


def jsonify(obj):
    if isinstance(obj, Fraction):
        return str(obj)
    if isinstance(obj, dict):
        return {k: jsonify(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [jsonify(v) for v in obj]
    return obj


def main():
    out = {}
    print("=== tie_direction_finiteness (K2363) ===")
    ok = bounds_selftest()
    print("bounds selftest:", "OK" if ok else "FAIL")

    # --- rational domains (complete) ---
    H1 = solve_halfspace("H1_yge0", 0, 1, F(0))
    H2 = solve_halfspace("H2_yge2x", -2, 1, F(0))
    SL = solve_slab()
    QD = solve_quad()
    for r in (H1, H2, SL, QD):
        print("%s: B2=%s cands=%d TIEDIR=%s TIEDIR2=%s" %
              (r["name"], r.get("bound_B2", "-"), r["n_candidates"],
               r["tiedir"], r["tiedir2"]))
        for e in r["candidates"]:
            if e["feas"]:
                print("  d=%s feas=1 strict=%s lam=%s n_equal=%s" %
                      (e["d"], 1 if e["strict"] else 0, e.get("lam"),
                       e.get("n_equal")))
    # expected results (hand-proved): H1 / slab / quad
    # H1 reps: pair {(1,-1),(-1,1)} is represented by (-1,1) (n.d = 1 > 0)
    exp_h1 = [[-1, 1], [0, 1], [1, 0], [1, 1]]
    exp4 = [[0, 1], [1, -1], [1, 0], [1, 1]]
    exp2 = [[0, 1], [1, 0]]
    for r in (H1, SL, QD):
        exp = exp_h1 if r is H1 else exp4
        ck(r["tiedir"] == exp, "expected TIEDIR %s" % r["name"])
        ck(r["tiedir2"] == exp2, "expected TIEDIR2 %s" % r["name"])
    out["domains"] = {"H1_yge0": H1, "H2_yge2x": H2,
                      "SLAB_0y1": SL, "QUAD_N0N0": QD}

    # --- instances ---
    i1 = instance_k2362()
    i2 = instance_h1_4tie()
    print("instance %s: verified=%s" % (i1["name"], i1["verified"]))
    print("instance %s: verified=%s members=%s" %
          (i2["name"], i2["verified"], i2["members"]))
    ck(i1["verified"], "k2362 instance")
    ck(i2["verified"], "h1 4tie instance")
    out["instances"] = [i1, i2]

    # --- irrational instances ---
    fib = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377]
    irr = []
    for j in (5, 7, 9, 11):
        t1 = (fib[j + 1], fib[j])
        t2 = (fib[j + 3], fib[j + 2])
        irr.append(verify_irr("golden_j%d" % j, t1, t2, "golden"))
    for (t1, t2) in (((2, 1), (7, 3)), ((12, 5), (41, 17)),
                     ((70, 29), (239, 99))):
        irr.append(verify_irr("sqrt2_%d_%d" % (t2[0] - t1[0], t2[1] - t1[1]),
                              t1, t2, "sqrt2"))
    for e in irr:
        if e["verified"]:
            print("IRR %s: d=%s VERIFIED lam=%s R2=%s n_equal=%d strip_pts=%d"
                  % (e["name"], e["d"], e["lam"], e["R2"], e["n_equal"],
                     e["n_strip_pts"]))
        else:
            print("IRR %s: d=%s NOT VERIFIED (%s)" %
                  (e["name"], e["d"], e.get("reason", "?")))
        ck(e["verified"], "irr instance %s" % e["name"])
    out["irr"] = irr

    out["checks"] = {"n": CHECKS["n"], "failures": CHECKS["fail"]}
    out["verdict"] = ("TIEDIRFIN_OK" if CHECKS["fail"] == 0
                      else "TIEDIRFIN_FAIL")
    print("checks=%d failures=%d" % (CHECKS["n"], CHECKS["fail"]))
    print(out["verdict"] + " checks=%d failures=%d"
          % (CHECKS["n"], CHECKS["fail"]))
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w") as f:
            json.dump(jsonify(out), f, sort_keys=True, indent=1)
    return 0 if CHECKS["fail"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())