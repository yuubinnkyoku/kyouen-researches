#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_front_xcheck_degen.py — 1820z fast lane (2026-12-31).

独立交叉検証 (K8331 SEED-T / BFP / FRONT-DEPTH) + 全称定理 DEGEN-T
(退化域成長則) の機械検証器。

ルート (1815z レーンの5項恒等式+オフセット優越とは独立):
  (X-route) G1 の u 線形性 + 両端点の shift-positivity (F: 14係数正,
  H: 25係数正) + Case II 優越連鎖 (625/1024 則) による窓の逆。
  (D-route) D* = t·prod_{i=0}^{a-2}(tv-i) = 0 ⟺ tv <= a-2 の軌跡として
  退化域 D_a = {(t,v): t>=4, v>=2, tv<=a-2} の成長 D_a = D_{a-1} ⊔ N_a,
  N_a = {(t,v): tv = a-2} (a-2 の約数対)。

fail-closed・標準ライブラリのみ・全て厳密整数 (浮動小数点なし)。
"""
import json
import sys
import time
from math import comb, factorial

# ----------------------------------------------------------------------
# 構成子 (repo scan_ladder_fronts.py / K8303 G6 lineage と同一)
# ----------------------------------------------------------------------

def _vadd(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0)
            for i in range(n)]


def _vscale(p, c):
    return [c * x for x in p]


def _vmul(p, q):
    new = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            new[i + j] += x * y
    return new


def build_NumL_a(a):
    """NumL_a を t-多項式 (v-係数昇冪) として構成。L(a)=(a,1), a>=6。
    ベースレベル N-a, D*_a = t * prod_{i=0}^{a-2}(tv-i), 定数 a+11。"""
    def lin(c1, c0, j):
        return [[-j], [c1, c0]]

    def NL(j):
        return lin(1, 1, j)

    def TV(i):
        return lin(0, 1, i)

    T1 = [[0], [1]]
    Tm1 = [[-1], [1]]
    Tma = [[-a], [1]]

    def prod(factors):
        r = [[1]]
        for f in factors:
            new = [[0]] * (len(r) + len(f) - 1)
            for i in range(len(new)):
                new[i] = [0]
            for i, x in enumerate(r):
                for jj, y in enumerate(f):
                    new[i + jj] = _vadd(new[i + jj], _vmul(x, y))
            r = new
        return r

    t1 = prod([NL(j) for j in range(4, a)] + [TV(i) for i in range(0, 4)])
    t2 = prod([Tm1, T1] + [NL(j) for j in range(4, a)] + [TV(i) for i in range(0, 3)])
    t3 = prod([TV(0)] + [NL(j) for j in range(1, a)])
    t4 = prod([Tma, T1] + [NL(j) for j in range(1, a)])
    t5 = prod([TV(a - 1)] + [TV(i) for i in range(0, a - 1)])
    t6 = prod([Tm1, T1] + [TV(i) for i in range(0, a - 1)])

    def tadd(p, q):
        n = max(len(p), len(q))
        r = []
        for i in range(n):
            r.append(_vadd(p[i] if i < len(p) else [0],
                           q[i] if i < len(q) else [0]))
        return r

    def tscale(p, c):
        return [_vscale(x, c) for x in p]

    num = tadd(tadd(tscale(t1, 4), tscale(t2, 2)),
               tadd(tadd(tscale(t3, -2), tscale(t4, -1)),
                    tadd(tscale(t5, -2), tscale(t6, -1))))
    while len(num) > 1 and all(c == 0 for c in num[-1]):
        num.pop()
    return num


def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r


def tpoly_at(cs, t, v):
    r = 0
    for c in reversed(cs):
        r = r * t + pval(c, v)
    return r


# ----------------------------------------------------------------------
# 6項積形式 (独立直接評価)
# ----------------------------------------------------------------------

def Num_terms(a, t, v):
    """(t1..t6, Num) を積形式で直接評価 (全て厳密整数)。"""
    A = t * v
    B = t * (v + 1)
    R4 = 1
    for j in range(4, a):
        R4 *= (B - j)
    R1 = 1
    for j in range(1, a):
        R1 *= (B - j)
    S3 = A * (A - 1) * (A - 2) * (A - 3)
    S2 = A * (A - 1) * (A - 2)
    PA = 1
    for i in range(0, a - 1):
        PA *= (A - i)
    t1 = R4 * S3
    t2 = (t - 1) * t * R4 * S2
    t3 = A * R1
    t4 = (t - a) * t * R1
    t5 = (A - (a - 1)) * PA
    t6 = (t - 1) * t * PA
    Num = 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6
    return (t1, t2, t3, t4, t5, t6), Num


def Num_direct(a, t, v):
    return Num_terms(a, t, v)[1]


# ----------------------------------------------------------------------
# 閉形式・分解の部品
# ----------------------------------------------------------------------

def F_closed(a, x):
    """F_a(x): NumL_a(4,v) = P4(a,v) * F_a(4v) の F (x = 4v)。"""
    return (12 * (a - 5) * x ** 3 - 12 * (a * a - 10 * a + 27) * x ** 2
            + 8 * (a - 4) * (a * a - 8 * a + 18) * x
            - 2 * (a ** 4 - 16 * a ** 3 + 89 * a * a - 218 * a + 216))


def P4(a, v):
    """P4 = prod_{j=4}^{a-1}(4v+4-j) (t=4 での共通因数)。"""
    r = 1
    N = 4 * v + 4
    for j in range(4, a):
        r *= (N - j)
    return r


def G1(A, t, u):
    """窓分解 Num = R4*G1 - PiA*W の G1 (A=tv, u=B-a)。"""
    S0 = A * (A - 1) * (A - 2) * (A - 3)
    S1 = A * (A - 1) * (A - 2)
    Bm = (A + t - 1) * (A + t - 2) * (A + t - 3)
    return 4 * S0 + 2 * (t - 1) * t * S1 - Bm * (A * (2 - t) + t * u)


def G1v(A, t, v):
    """G1(v) の3項正値形: 4S0 + 2(t-1)t S1 + (B-1)(B-2)(B-3) A (t-3)。"""
    S0 = A * (A - 1) * (A - 2) * (A - 3)
    S1 = A * (A - 1) * (A - 2)
    Bm = (A + t - 1) * (A + t - 2) * (A + t - 3)
    return 4 * S0 + 2 * (t - 1) * t * S1 + Bm * A * (t - 3)


def H_of(t, v):
    """G1(t-2) = t * H(t,v)。"""
    A = t * v
    return G1(A, t, t - 2) // t


def W_of(t, u):
    return (t - 1) * (t - 2) + 2 * u


def N_of(A, t):
    r = 1
    for i in range(1, t - 3):
        r *= (A + i)
    return r


def D_of(u, t):
    r = 1
    for m in range(u - t + 2, u + 1):
        r *= m
    return r


# ----------------------------------------------------------------------
# 2変数多項式エンジン (標準ライブラリのみ・厳密整数)
# key = (i, j) → s^i * w^j の係数
# ----------------------------------------------------------------------

def pmul(p, q):
    r = {}
    for (i, j), c in p.items():
        for (i2, j2), c2 in q.items():
            k = (i + i2, j + j2)
            r[k] = r.get(k, 0) + c * c2
    return {k: c for k, c in r.items() if c != 0}


def padd(*ps):
    r = {}
    for p in ps:
        for k, c in p.items():
            r[k] = r.get(k, 0) + c
    return {k: c for k, c in r.items() if c != 0}


def pscale(p, s):
    return {k: c * s for k, c in p.items() if c * s != 0}


def plin(c1, c0, var):
    """c1*var + c0 (var=0 → 第1変数 s, 1 → 第2変数 w)。key=(i,j) は s^i w^j。"""
    if c1 == 0:
        return {(0, 0): c0} if c0 != 0 else {}
    d = {(1, 0): c1} if var == 0 else {(0, 1): c1}
    if c0 != 0:
        d[(0, 0)] = c0
    return d


def F_shift_expansion():
    """F_a(x) を a=s+6, x=s+2+r として (s,r) で展開 (閉形式から直接)。"""
    a = plin(1, 6, 0)
    x = padd(plin(1, 2, 0), plin(1, 0, 1))   # x = (a-4) + r = s+2+r
    a2 = pmul(a, a)
    a3 = pmul(a2, a)
    a4 = pmul(a3, a)
    x2 = pmul(x, x)
    x3 = pmul(x2, x)
    term1 = pscale(pmul(padd(a, plin(0, -5, 0)), x3), 12)
    # term2: -12 (a^2 - 10a + 27) x^2
    term2 = pscale(padd(a2, padd(pscale(a, -10), plin(0, 27, 0))), -12)
    term2 = pmul(term2, x2)
    # term3: +8 (a-4)(a^2-8a+18) x
    q = padd(a, plin(0, -4, 0))
    q2 = padd(a2, padd(pscale(a, -8), plin(0, 18, 0)))
    term3 = pscale(pmul(pmul(q, q2), x), 8)
    # term4: -2 (a^4 - 16a^3 + 89a^2 - 218a + 216)
    term4 = pscale(padd(a4, padd(pscale(a3, -16),
                                 padd(pscale(a2, 89),
                                      padd(pscale(a, -218), plin(0, 216, 0))))), -2)
    return padd(term1, padd(term2, padd(term3, term4)))


F_SHIFT_HARDCODE = {   # key (i, j) = s^i r^j, s = a-6, r = x-(a-4)
    (1, 3): 12, (0, 3): 12, (2, 2): 24, (1, 2): 84, (0, 2): 36,
    (3, 1): 20, (2, 1): 132, (1, 1): 232, (0, 1): 96,
    (4, 0): 6, (3, 0): 60, (2, 0): 210, (1, 0): 348, (0, 0): 240,
}


def H_shift_expansion_check():
    """H(t,v) を t=4+s, v=2+w とした Hardy 展開の 25 係数を検証:
    H_hard * (s+4) == G1(t-2) の (s,w) 多項式恒等式。"""
    s_poly = plin(1, 4, 0)   # t = s+4
    w_poly = plin(1, 2, 1)   # v = w+2
    A = pmul(s_poly, w_poly)             # A = tv
    B = padd(A, s_poly)                  # B = A + t
    S0 = pmul(pmul(A, padd(A, plin(0, -1, 0))),
              pmul(padd(A, plin(0, -2, 0)), padd(A, plin(0, -3, 0))))
    S1 = pmul(pmul(A, padd(A, plin(0, -1, 0))), padd(A, plin(0, -2, 0)))
    Bm = pmul(pmul(padd(B, plin(0, -1, 0)), padd(B, plin(0, -2, 0))),
              padd(B, plin(0, -3, 0)))
    tminus = padd(s_poly, plin(0, -1, 0))    # t-1
    tminus2 = padd(s_poly, plin(0, -2, 0))  # t-2
    AminusT = padd(A, pscale(s_poly, -1))    # A - t
    G1m2 = padd(pscale(S0, 4),
                padd(pscale(pmul(pmul(tminus, s_poly), S1), 2),
                     pmul(pmul(Bm, tminus2), AminusT)))
    H_hard = dict(H_SHIFT_HARDCODE)
    lhs = pmul(H_hard, s_poly)
    return lhs == G1m2, G1m2


H_SHIFT_HARDCODE = {
    (4, 4): 1, (4, 3): 12, (4, 2): 48, (4, 1): 78, (4, 0): 43,
    (3, 4): 18, (3, 3): 196, (3, 2): 732, (3, 1): 1130, (3, 0): 604,
    (2, 4): 120, (2, 3): 1188, (2, 2): 4133, (2, 1): 6036, (2, 0): 3101,
    (1, 4): 352, (1, 3): 3168, (1, 2): 10238, (1, 1): 14094, (1, 0): 6920,
    (0, 4): 384, (0, 3): 3136, (0, 2): 9384, (0, 1): 12140, (0, 0): 5676,
}


# ----------------------------------------------------------------------
# 退化域 (DEGEN-T)
# ----------------------------------------------------------------------

def D_set(a):
    """D_a = {(t,v): t>=4, v>=2, tv <= a-2}。"""
    n = a - 2
    s = set()
    for t in range(4, n + 1):
        vmax = n // t
        for v in range(2, vmax + 1):
            s.add((t, v))
    return s


def N_set(a):
    """N_a = {(t,v): tv = a-2, t>=4, v>=2}。"""
    n = a - 2
    s = set()
    for t in range(4, n // 2 + 1):
        if n % t == 0 and n // t >= 2:
            s.add((t, n // t))
    return s


def divisor_count(n):
    return sum(1 for d in range(1, n + 1) if n % d == 0)


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


# ----------------------------------------------------------------------
# ゲート群
# ----------------------------------------------------------------------

GATES = []


def gate(name, description):
    def deco(fn):
        GATES.append((name, description, fn))
        return fn
    return deco


@gate("X1", "構成子 vs 6項積形式の恒等性 (独立評価系の相互照合)")
def g_x1():
    checks = 0
    fails = 0
    for a in range(6, 41):
        num = build_NumL_a(a)
        for v in range(2, 13):
            for t in range(4, 13):
                checks += 1
                if tpoly_at(num, t, v) != Num_direct(a, t, v):
                    fails += 1
    for a in range(41, 61):
        num = build_NumL_a(a)
        for v in range(2, 9):
            for t in range(4, 9):
                checks += 1
                if tpoly_at(num, t, v) != Num_direct(a, t, v):
                    fails += 1
    return checks, fails


@gate("X2", "F 閉形式: Num(4,v) == P4(a,v)*F_a(4v) (積形式+構成子)")
def g_x2():
    checks = 0
    fails = 0
    for a in range(6, 81):
        num = build_NumL_a(a) if a <= 40 else None
        for v in range(2, 31):
            checks += 1
            pred = P4(a, v) * F_closed(a, 4 * v)
            if pred != Num_direct(a, 4, v):
                fails += 1
            if num is not None and v <= 12:
                checks += 1
                if pred != tpoly_at(num, 4, v):
                    fails += 1
    return checks, fails


@gate("X3", "F shift-positivity: (s,r)=(a-6, x-a+4) 展開 14係数全正・定数240")
def g_x3():
    fails = 0
    checks = 0
    exp = F_shift_expansion()
    checks += 1
    if exp != F_SHIFT_HARDCODE:
        fails += 1
    checks += 1
    if not all(c > 0 for c in exp.values()) or len(exp) != 14:
        fails += 1
    # グリッド: F > 0 for a>=6, x>=a-4 (x=4v は a<=4v+4 でこの条件に入る)
    for a in range(6, 201):
        for x in range(a - 4, 4 * 30 + 1, 4):
            checks += 1
            if F_closed(a, x) <= 0:
                fails += 1
    return checks, fails


@gate("X4", "P4 ゼロ則: P4(a,v)==0 ⟺ a>=4v+5")
def g_x4():
    checks = 0
    fails = 0
    for a in range(6, 201):
        for v in range(2, 51):
            checks += 1
            z = (P4(a, v) == 0)
            if z != (a >= 4 * v + 5):
                fails += 1
    return checks, fails


@gate("X5", "SEED-T end-to-end: Num(4,v)==0 ⟺ a>=4v+5")
def g_x5():
    checks = 0
    fails = 0
    for a in range(6, 121):
        num = build_NumL_a(a) if a <= 40 else None
        for v in range(2, 31):
            checks += 1
            z = (Num_direct(a, 4, v) == 0)
            if z != (a >= 4 * v + 5):
                fails += 1
            if num is not None and v <= 10:
                checks += 1
                if (tpoly_at(num, 4, v) == 0) != (a >= 4 * v + 5):
                    fails += 1
    return checks, fails


@gate("X6", "Z-ROW: m∈[4,M] で6項すべてが個別に消滅 (mv<=a-1-m<=a-5 補題込み)")
def g_x6():
    checks = 0
    fails = 0
    for a in range(6, 61):
        for v in range(2, 26):
            M = (a - 1) // (v + 1)
            for m in range(4, M + 1):
                checks += 1
                # 補題: m(v+1) <= a-1 ⟹ mv <= a-1-m <= a-5
                if m * v > a - 1 - m or a - 1 - m > a - 5:
                    fails += 1
                terms, Num = Num_terms(a, m, v)
                if any(x != 0 for x in terms) or Num != 0:
                    fails += 1
    return checks, fails


@gate("X7a", "窓分解恒等式: Num == R4*G1 - PiA*W (全窓 u∈[0,v])")
def g_x7a():
    checks = 0
    fails = 0
    for t in range(4, 16):
        for v in range(2, 16):
            B = t * (v + 1)
            for u in range(0, v + 1):
                a = B - u
                if a < 6:
                    continue
                checks += 1
                A = t * v
                R4 = 1
                for j in range(4, a):
                    R4 *= (B - j)
                PA = 1
                for i in range(0, a - 1):
                    PA *= (A - i)
                pred = R4 * G1(A, t, u) - PA * W_of(t, u)
                if pred != Num_direct(a, t, v):
                    fails += 1
    return checks, fails


@gate("X7b", "G1 の u 線形性: G1(u)-G1(u-1) == -t(B-1)(B-2)(B-3)")
def g_x7b():
    checks = 0
    fails = 0
    for t in range(4, 40):
        for v in range(2, 60):
            A = t * v
            B = A + t
            slope = -t * (B - 1) * (B - 2) * (B - 3)
            for u in range(1, min(v, t - 2) + 1):
                checks += 1
                if G1(A, t, u) - G1(A, t, u - 1) != slope:
                    fails += 1
    return checks, fails


@gate("X7c", "Case I 端点: G1(v) 3項恒等式・G1(t-2)==t*H・H 25係数全正・G1>0 センサス")
def g_x7c():
    checks = 0
    fails = 0
    ok, _ = H_shift_expansion_check()
    checks += 1
    if not ok:
        fails += 1
    checks += 1
    if not all(c > 0 for c in H_SHIFT_HARDCODE.values()) or len(H_SHIFT_HARDCODE) != 25:
        fails += 1
    for t in range(4, 61):
        for v in range(2, 121):
            A = t * v
            checks += 1
            if G1(A, t, v) != G1v(A, t, v):
                fails += 1
            checks += 1
            if t * H_of(t, v) != G1(A, t, t - 2):
                fails += 1
            for u in range(0, min(v, t - 2) + 1):
                checks += 1
                if G1(A, t, u) <= 0:
                    fails += 1
    return checks, fails


@gate("X7d", "Case II 恒等式: Num == (A!/u!)*J, J == N*G1 - W*D")
def g_x7d():
    checks = 0
    fails = 0
    for t in range(4, 26):
        for v in range(2, 41):
            if v < t - 1:
                continue
            B = t * (v + 1)
            A = t * v
            for u in range(t - 1, v + 1):
                a = B - u
                if a < 6:
                    continue
                checks += 1
                J = N_of(A, t) * G1(A, t, u) - W_of(t, u) * D_of(u, t)
                lhs = (factorial(A) // factorial(u)) * J
                if lhs != Num_direct(a, t, v):
                    fails += 1
    return checks, fails


@gate("X7e", "Case II 優越連鎖: 各不等式の厳密成立 (A>=t(t-1), 625則込み)")
def g_x7e():
    checks = 0
    fails = 0
    for t in range(4, 41):
        # スカラー則: (625*4^(t-1)-512)*t*(t-1) > 1024*t^2 (t>=4)
        checks += 1
        if (625 * 4 ** (t - 1) - 512) * t * (t - 1) <= 1024 * t * t:
            fails += 1
        for v in range(2, 81):
            if v < t - 1:
                continue
            B = t * (v + 1)
            A = t * v
            for u in range(t - 1, v + 1):
                a = B - u
                if a < 6:
                    continue
                checks += 1
                if A < t * (t - 1):
                    fails += 1
                g1u, g1v = G1(A, t, u), G1(A, t, v)
                S0 = A * (A - 1) * (A - 2) * (A - 3)
                N = N_of(A, t)
                W = W_of(t, u)
                D = D_of(u, t)
                checks += 1
                if g1u < g1v or g1v < 4 * S0:
                    fails += 1
                checks += 1
                if N < A ** (t - 4):
                    fails += 1
                checks += 1
                if 4096 * S0 < 625 * A ** 4:      # S0 >= (625/4096)A^4 (A>=8)
                    fails += 1
                checks += 1
                if 2 * W > 2 * t * t + A:          # W <= t^2 + A/2
                    fails += 1
                checks += 1
                if D * 4 ** (t - 1) > A ** (t - 1):  # D <= (A/4)^(t-1)
                    fails += 1
                checks += 1
                # (625/1024)A^t > (t^2+A/2)(A/4)^(t-1) ⟺ 625*4^(t-1)*A > 1024t^2+512A
                if 625 * 4 ** (t - 1) * A <= 1024 * t * t + 512 * A:
                    fails += 1
                checks += 1
                J = N * g1u - W * D
                if J <= 0 or Num_direct(a, t, v) <= 0:
                    fails += 1
    return checks, fails


@gate("X8", "BFP end-to-end: M>=4 ⟹ Num(M+1,v) > 0")
def g_x8():
    checks = 0
    fails = 0
    for a in range(6, 121):
        num = build_NumL_a(a) if a <= 40 else None
        for v in range(2, 31):
            M = (a - 1) // (v + 1)
            if M < 4:
                continue
            checks += 1
            if Num_direct(a, M + 1, v) <= 0:
                fails += 1
            if num is not None and v <= 10:
                checks += 1
                if tpoly_at(num, M + 1, v) <= 0:
                    fails += 1
    return checks, fails


@gate("X9", "FRONT-DEPTH end-to-end: 差分表 d_k(4,v), 崩壊恒等式, Newton 形")
def g_x9():
    checks = 0
    fails = 0
    for a in range(6, 61):
        for v in range(2, 21):
            M = (a - 1) // (v + 1)
            if M <= 3:
                checks += 1
                if Num_direct(a, 4, v) <= 0:
                    fails += 1
                continue
            vals = [Num_direct(a, 4 + i, v) for i in range(0, M - 2)]
            # d_k = sum_{i=0}^{k} (-1)^(k-i) C(k,i) Num(4+i,v)
            for k in range(0, M - 2):
                checks += 1
                dk = sum((-1) ** (k - i) * comb(k, i) * vals[i]
                         for i in range(0, k + 1))
                if k <= M - 4 and dk != 0:
                    fails += 1
                if k == M - 3:
                    checks += 1
                    if dk != Num_direct(a, M + 1, v) or dk <= 0:
                        fails += 1
    # Newton 形のスポット照合 (a<=18): Num(t,v) == sum_{k=0}^{a+1} d_k C(t-4,k)
    # (Num は t について次数 a+1 — t2 = (t-1)t*R4*S2 のため)
    for a in range(6, 19):
        for v in range(2, 8):
            vals = [Num_direct(a, 4 + i, v) for i in range(0, a + 2)]
            dks = []
            for k in range(0, a + 2):
                dks.append(sum((-1) ** (k - i) * comb(k, i) * vals[i]
                               for i in range(0, k + 1)))
            for t in range(4, 13):
                checks += 1
                newton = sum(dks[k] * comb(t - 4, k) for k in range(0, a + 2)
                             if t - 4 >= k)
                if newton != Num_direct(a, t, v):
                    fails += 1
    return checks, fails


@gate("D1", "退化軌跡: D* = t·prod_{i=0}^{a-2}(tv-i) == 0 ⟺ tv <= a-2 (t>=4)")
def g_d1():
    checks = 0
    fails = 0
    for a in range(6, 41):
        for t in range(4, 31):
            for v in range(2, 21):
                checks += 1
                Dstar = t
                A = t * v
                for i in range(0, a - 1):
                    Dstar *= (A - i)
                if (Dstar == 0) != (A <= a - 2):
                    fails += 1
    return checks, fails


@gate("D2", "成長則: D_a == D_{a-1} ⊔ N_a (集合としての等号)")
def g_d2():
    checks = 0
    fails = 0
    prev = D_set(6)
    for a in range(7, 201):
        checks += 1
        cur = D_set(a)
        if cur != prev | N_set(a):
            fails += 1
        prev = cur
    return checks, fails


@gate("D3", "新点個数: |N_a| == d(a-2) - 2 - [2|(a-2)] - [3|(a-2)]")
def g_d3():
    checks = 0
    fails = 0
    for a in range(6, 501):
        checks += 1
        n = a - 2
        pred = divisor_count(n) - 2 - (1 if n % 2 == 0 else 0) - (1 if n % 3 == 0 else 0)
        if len(N_set(a)) != pred:
            fails += 1
    return checks, fails


@gate("D4", "総数公式: |D_a| == sum_{t=4}^{a-2} (floor((a-2)/t) - 1)")
def g_d4():
    checks = 0
    fails = 0
    for a in range(6, 301):
        checks += 1
        n = a - 2
        pred = sum(n // t - 1 for t in range(4, n + 1))
        if len(D_set(a)) != pred:
            fails += 1
    return checks, fails


@gate("D5", "リトロディクション a=28..31 (K8328/K8329 出版値) + a=32 予測")
def g_d5():
    checks = 0
    fails = 0
    expected = {
        28: (21, {(13, 2)}),
        29: (22, {(9, 3)}),
        30: (25, {(14, 2), (7, 4), (4, 7)}),
        31: (25, set()),
    }
    for a, (size, newpts) in expected.items():
        checks += 1
        if len(D_set(a)) != size or N_set(a) != newpts:
            fails += 1
    checks += 1
    # 予測 (falsifiable): a=32 の新点
    if N_set(32) != {(15, 2), (10, 3), (6, 5), (5, 6)} or len(D_set(32)) != 29:
        fails += 1
    return checks, fails


@gate("D6", "停滞則: |N_a|==0 ⟺ (a-2 素数 or a-2 ∈ {4,6,9})")
def g_d6():
    checks = 0
    fails = 0
    for a in range(6, 501):
        checks += 1
        n = a - 2
        pred = is_prime(n) or n in (4, 6, 9)
        if (len(N_set(a)) == 0) != pred:
            fails += 1
    return checks, fails


@gate("D7", "約数対構造: N_a == {(d, n/d): d|n, 4 <= d <= n/2}")
def g_d7():
    checks = 0
    fails = 0
    for a in range(6, 301):
        checks += 1
        n = a - 2
        pred = {(d, n // d) for d in range(4, n // 2 + 1) if n % d == 0}
        if N_set(a) != pred:
            fails += 1
    return checks, fails


# ----------------------------------------------------------------------
# main
# ----------------------------------------------------------------------

def main():
    t0 = time.time()
    results = []
    total_checks = 0
    total_fails = 0
    for name, desc, fn in GATES:
        tg = time.time()
        checks, fails = fn()
        dt = time.time() - tg
        status = "PASS" if fails == 0 else "FAIL"
        results.append({
            "gate": name,
            "description": desc,
            "checks": checks,
            "failures": fails,
            "status": status,
            "seconds": round(dt, 2),
        })
        total_checks += checks
        total_fails += fails
        print(f"[{status}] {name}: {checks} checks, {fails} failures ({dt:.1f}s)",
              file=sys.stderr)
    all_pass = total_fails == 0
    report = {
        "experiment": "caps-m4row-front-xcheck-degen-20261231",
        "lane": "1820z fast lane",
        "date": "2026-12-31",
        "verifier": "scripts/verify_front_xcheck_degen.py",
        "claims": {
            "X1..X10": ("independent cross-verification of K8331 "
                        "(SEED-T / BFP / FRONT-DEPTH) via G1-linearity route"),
            "D1..D7": ("universal theorem DEGEN-T: degenerate-region growth "
                       "D_a = D_{a-1} disjoint_union N_a, "
                       "N_a = {(t,v): tv = a-2, t>=4, v>=2}"),
        },
        "gates": results,
        "total_checks": total_checks,
        "total_failures": total_fails,
        "all_pass": all_pass,
        "elapsed_seconds": round(time.time() - t0, 2),
        "note": ("fail-closed; standard library only; exact integer arithmetic; "
                 "no floating point in any claim check"),
    }
    out = json.dumps(report, ensure_ascii=False, indent=2)
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w", encoding="utf-8") as f:
            f.write(out + "\n")
    print(out)
    if not all_pass:
        sys.exit(1)


if __name__ == "__main__":
    main()
