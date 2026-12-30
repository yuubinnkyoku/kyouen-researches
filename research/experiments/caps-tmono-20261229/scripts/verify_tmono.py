#!/usr/bin/env python3
"""verify_tmono.py — 定理RM (Φ_d/B₁(0) の t 厳密単調増加) の fail-closed 機械検証。

K8098 (caps-tmono-20261229): K8093 予想T (d* の t 単調性) の全称解決。
記法は K8069/K8086/K8090-K8093 と同一:
  t >= 3, w >= 3, u = w-1 >= 2, d in [2, u+1] (= [2,w]),
  N = t*u, Z_t = C(N,t), B1(0)(t) = 2*C(N,t) - 2u,
  Phi_d(t) = 2*C(N-d+1,t) + (t-1)*C(N-d+1,t-1) - 2*(u+1-d) + (t-1),
  I_d = B1(0) - Phi_d, d*(t,w) = max{d <= w : I_d < 0}.

証明アーキテクチャ (README.md 参照):
  補題A  Phi_d = M_d*Z + q,  M_d = R_d*kappa_d
  補題B  R_d(t+1) >= R_d(t)
  補題C  dkappa_d > 0, kappa_d <= t+2
  補題G  lambda0 = Z(t+1)/Z(t) >= u*(2t+1)/(t+1) >= 7/2
  補題D  E_d := (Z-u)*dkappa_d - u*kappa_d > 0   (J帰納: Pos比 >= 7/2 vs Neg比 <= 8/3)
  補題F  q > 0 => R_d*E_d >= q*(1 - 1/lambda0)   (レジーム: u=2 / t=3 / t=4 / t>=5)
  定理RM D := Phi_d(t+1)*B(t) - Phi_d(t)*B(t+1) > 0  (全称)
  系T   I_d(t) < 0 => I_d(t+1) < 0  (K8093 予想T の解決)
  系d*  d*(t+1,w) >= d*(t,w)

全ゲート fail-closed: 1つでも違反があれば exit 1。
"""
import sys, json, time
from math import comb, factorial
from fractions import Fraction as F

def R(d, t, u):
    """R_d(t) = Prod_{j=0}^{d-2} (t(u-1)-j)/(tu-j)。d=2 は空積 = 1/2 倍... 実際は j=0 のみ。"""
    p = F(1)
    for j in range(d - 1):
        p *= F(t * (u - 1) - j, t * u - j)
    return p

def kap(d, t, u):
    """kappa_d(t) = 2 + t(t-1)/(t(u-1)-d+2)。d=1 が K8093 まで使われていた旧 kappa。"""
    return 2 + F(t * (t - 1), t * (u - 1) - d + 2)

def dkap(d, t, u):
    """dkappa_d(t) = kappa_d(t+1) - kappa_d(t) の閉形式 (補題C)。"""
    a = t * (u - 1) - d + 2
    return F(t * ((t + 1) * (u - 1) - 2 * d + 4), a * (a + u - 1))

def M(d, t, u):
    return R(d, t, u) * kap(d, t, u)

def q_(t, d, u):
    return t + 2 * d - 2 * u - 3

def Z(t, u):
    return comb(t * u, t)

def Phi(d, t, u):
    N = t * u
    return (2 * comb(N - d + 1, t) + (t - 1) * comb(N - d + 1, t - 1)
            - 2 * (u + 1 - d) + (t - 1))

def B1(t, u):
    return 2 * comb(t * u, t) - 2 * u

def E(d, t, u):
    return (Z(t, u) - u) * dkap(d, t, u) - u * kap(d, t, u)

def lam(t, u):
    return F(Z(t + 1, u), Z(t, u))

def Pos(d, t, u):
    return (Z(t, u) - u) * t * ((t + 1) * (u - 1) - 2 * d + 4)

def Neg(d, t, u):
    a = t * (u - 1) - d + 2
    return u * (a + u - 1) * (2 * a + t * (t - 1))

def denJ(d, t, u):
    a = t * (u - 1) - d + 2
    return a * (a + u - 1)

# ---- t=3 / t=4 レジームの多項式 (sympy 展開済み、埋め込み) ----
# P3(u) = den3(u) * [R_{u+1}(3)*E_{u+1}(3,u) - 2*(1-1/lam3)] の分子。
# v = u - 4 として全係数正 (u >= 4 で P3 > 0)。係数は v^10..v^0 の順。
P3_VCOEFFS = [13824, 463872, 6966432, 61671180, 356426316, 1405291296,
              3827923848, 7112795868, 8627275980, 6166999800, 1972382400]
P3_SHIFT = 4
# P4a(u): t=4, d=u の分子。v = u-5、v^15..v^0。
P4A_VCOEFFS = [699840000, 47880720000, 1528098696000, 30177453879000,
               412405224965262, 4131175040811306, 31336547837950974,
               183283092296182554, 833380604626859082, 2945849741886466638,
               8028989915993010378, 16569965898099981270, 25064851794920731248,
               26235325539065480448, 16990565148683371440, 5132269237214703168]
# P4b(u): t=4, d=u+1 の分子。v = u-5、v^13..v^0。
P4B_VCOEFFS = [19440000, 1117800000, 29648376000, 480282966000,
               5301285240384, 42101556832224, 247493980748448,
               1090334461357296, 3599720040794976, 8795953885984128,
               15461656655304960, 18514513935203328, 13536066529677312,
               4563247384018944]
P4_SHIFT = 5

def poly_eval_v(coeffs, v):
    """埋め込み係数 (v^high..v^0) の多項式を整数 v で評価。"""
    acc = 0
    for c in coeffs:
        acc = acc * v + c
    return acc

def R_closed_u1_3(uu):
    """R_{u+1}(3) の閉形式 (u >= 4 で有効、打ち消し後)。"""
    return F(4 * (uu - 1) * (2 * uu - 1), 3 * (3 * uu - 1) * (3 * uu - 2))

def R_closed_u_4(uu):
    return F((3 * uu - 2) * (3 * uu - 1) * (3 * uu) * (3 * uu + 1),
             (4 * uu - 3) * (4 * uu - 2) * (4 * uu - 1) * (4 * uu))

def R_closed_u1_4(uu):
    return F((3 * uu - 3) * (3 * uu - 2) * (3 * uu - 1) * (3 * uu),
             (4 * uu - 3) * (4 * uu - 2) * (4 * uu - 1) * (4 * uu))

def lam_closed_3(uu):
    """lambda0(3,u) = C(4u,4)/C(3u,3) の閉形式。"""
    return F(2 * (2 * uu - 1) * (4 * uu - 3) * (4 * uu - 1),
             3 * (3 * uu - 2) * (3 * uu - 1))

def lam_closed_4(uu):
    return F((5 * uu - 4) * (5 * uu - 3) * (5 * uu - 2) * (5 * uu - 1),
             8 * (2 * uu - 1) * (4 * uu - 3) * (4 * uu - 1))

def den3(uu):
    return 36 * (uu - 1) ** 3 * (2 * uu - 1) * (3 * uu - 2) * (3 * uu - 1) * (4 * uu - 3) * (4 * uu - 1)

def den4a(uu):
    return (24 * (2 * uu - 1) * (3 * uu - 2) ** 3 * (4 * uu - 3) ** 3 * (4 * uu - 1)
            * (5 * uu - 4) * (5 * uu - 3) * (5 * uu - 2) * (5 * uu - 1))

def den4b(uu):
    return (288 * (uu - 1) ** 3 * (2 * uu - 1) * (4 * uu - 3) * (4 * uu - 1)
            * (5 * uu - 4) * (5 * uu - 3) * (5 * uu - 2) * (5 * uu - 1))

def dstar(t, u):
    best = 1
    for d in range(2, u + 2):
        if B1(t, u) - Phi(d, t, u) < 0:
            best = d
    return best

# ============================================================ gates
results = {}
def gate(name):
    """decorator: gate(name)(count_points_fn) -> runs and records."""
    def deco(fn):
        def run():
            t0 = time.time()
            pts, bad, extra = fn()
            results[name] = {"points": pts, "bad": bad, "sec": round(time.time() - t0, 2),
                            "pass": bad == 0, "extra": extra}
            return bad == 0
        return run
    return deco

@gate("T1_lemmaA_identity")
def t1():
    pts = bad = 0
    for t in range(3, 13):
        for u in range(2, 21):
            for d in range(2, min(u + 2, 11)):
                pts += 1
                if Phi(d, t, u) != M(d, t, u) * Z(t, u) + q_(t, d, u):
                    bad += 1
    return pts, bad, {}

@gate("T2_D_identity")
def t2():
    pts = bad = 0
    for t in range(3, 11):
        for u in range(2, 16):
            Zt, Zp = Z(t, u), Z(t + 1, u)
            for d in range(2, min(u + 2, 9)):
                pts += 1
                D = Phi(d, t + 1, u) * B1(t, u) - Phi(d, t, u) * B1(t + 1, u)
                m, mp = M(d, t, u), M(d, t + 1, u)
                rhs = 2 * ((Zt - u) * Zp * (mp - m) - (u * m + q_(t, d, u)) * (Zp - Zt) + (Zt - u))
                if D != rhs:
                    bad += 1
    return pts, bad, {}

@gate("T3_lemmaB_R_monotone")
def t3():
    pts = bad = 0
    for t in range(3, 26):
        for u in range(2, 36):
            for d in range(2, min(u + 2, 9)):
                pts += 1
                if R(d, t + 1, u) < R(d, t, u):
                    bad += 1
    # 因子ごとの差分恒等式 f_j(t+1)-f_j(t) = j/((tu-j)(tu-j+u))
    for t in range(3, 16):
        for u in range(2, 21):
            for d in range(2, min(u + 2, 9)):
                for j in range(d - 1):
                    pts += 1
                    f_t = F(t * (u - 1) - j, t * u - j)
                    f_tp = F((t + 1) * (u - 1) - j, (t + 1) * u - j)
                    if f_tp - f_t != F(j, (t * u - j) * (t * u - j + u)):
                        bad += 1
    return pts, bad, {}

@gate("T4_lemmaC_dkappa")
def t4():
    pts = bad = 0
    for t in range(3, 16):
        for u in range(2, 26):
            for d in range(2, min(u + 2, 9)):
                pts += 1
                if dkap(d, t, u) != kap(d, t + 1, u) - kap(d, t, u):
                    bad += 1
    for t in range(3, 26):
        for u in range(2, 36):
            for d in range(2, u + 2):
                pts += 1
                if dkap(d, t, u) <= 0 or kap(d, t, u) > t + 2:
                    bad += 1
    return pts, bad, {}

@gate("T5_lemmaG_lambda0")
def t5():
    pts = bad = 0
    # 積形式恒等式: lambda0 = u * Prod_{i=1}^{u-1} (1 + t/(t(u-1)+i))
    for t in range(3, 13):
        for u in range(2, 16):
            pts += 1
            prod = F(1)
            for i in range(1, u):
                prod *= F(1) + F(t, t * (u - 1) + i)
            if lam(t, u) != u * prod:
                bad += 1
    # 下界 u*(2t+1)/(t+1) >= 7/2
    for t in range(3, 31):
        for u in range(2, 41):
            pts += 1
            if not (lam(t, u) >= F(u * (2 * t + 1), t + 1) >= F(7, 2)):
                bad += 1
    return pts, bad, {}

@gate("T6_lemmaD_E_positive")
def t6():
    pts = bad = 0
    # E_d > 0 (広域)
    for t in range(3, 26):
        for u in range(2, 36):
            for d in range(2, u + 2):
                pts += 1
                if E(d, t, u) <= 0:
                    bad += 1
    # J 恒等式 E*den = Pos - Neg
    for t in range(3, 21):
        for u in range(2, 31):
            for d in range(2, u + 2):
                pts += 1
                if E(d, t, u) * denJ(d, t, u) != Pos(d, t, u) - Neg(d, t, u):
                    bad += 1
    # 帰納ステップ: Pos比 >= 7/2, Neg比 <= 8/3
    for t in range(4, 21):
        for u in range(2, 31):
            for d in range(2, u + 2):
                pts += 1
                if Pos(d, t, u) * 2 < 7 * Pos(d, t - 1, u):
                    bad += 1
                if Neg(d, t, u) * 3 > 8 * Neg(d, t - 1, u):
                    bad += 1
    # 基底 t=3: d について凹 (端点最小) + 端点閉形式 + 端点正値性
    for u in range(2, 41):
        js = [Pos(d, 3, u) - Neg(d, 3, u) for d in range(2, u + 2)]
        pts += 1
        if min(js) < min(js[0], js[-1]) - 0:
            bad += 1
        if js[0] != 12 * (u - 1) * (comb(3 * u, 3) - 2 * u * u - u):
            bad += 1
        if js[-1] != 6 * (u - 1) * (comb(3 * u, 3) - 2 * u * u - 2 * u):
            bad += 1
        # 端点正値性 <=> 9u^2-13u >= 0 および 9u^2-13u-2 >= 0 (u>=2)
        if (9 * u * u - 13 * u < 0) or (9 * u * u - 13 * u - 2 < 0):
            bad += 1
        pts += 1
    return pts, bad, {}

@gate("T7_lemmaF_u2")
def t7():
    pts = bad = 0
    # u=2 の閉形式: E_2 = Z-2t-4, E_3 = Z-2t-6, R_2 = 1/2, R_3 = (t-1)/(2(2t-1))
    for t in range(3, 41):
        pts += 1
        if E(2, t, 2) != Z(t, 2) - 2 * t - 4:
            bad += 1
        if E(3, t, 2) != Z(t, 2) - 2 * t - 6:
            bad += 1
        if R(3, t, 2) != F(t - 1, 2 * (2 * t - 1)):
            bad += 1
        if lam(t, 2) != F(2 * (2 * t + 1), t + 1):
            bad += 1
    # C(2t,t) >= 5t+5 (帰納の全称成分: 基底 t=3 は等号、ステップ比 >= 3)
    for t in range(3, 201):
        pts += 1
        if comb(2 * t, t) < 5 * t + 5:
            bad += 1
    for t in range(3, 200):
        pts += 1
        if comb(2 * t + 2, t + 1) < 3 * comb(2 * t, t):
            bad += 1
    # u=2 レジームの最終要求 (t 全域, d in {2,3}, q>0)
    for t in range(3, 41):
        lm = lam(t, 2)
        for d in (2, 3):
            q = q_(t, d, 2)
            if q <= 0:
                continue
            pts += 1
            if R(d, t, 2) * E(d, t, 2) < q * (1 - 1 / lm):
                bad += 1
    return pts, bad, {}

@gate("T8_lemmaF_t3")
def t8():
    pts = bad = 0
    # 埋め込み係数が全て正であること
    pts += 1
    if any(c <= 0 for c in P3_VCOEFFS):
        bad += 1
    # 恒等式: P3(u)/den3(u) = R_{u+1}(3)*E_{u+1}(3,u) - 2*(1-1/lam3)
    # 41 点 (u=4..44) > 次数和 (10+7=17) なので有理関数としての恒等式が確定する。
    for uu in range(4, 45):
        pts += 1
        lhs = R_closed_u1_3(uu) * E(uu + 1, 3, uu) - 2 * (1 - 1 / lam_closed_3(uu))
        if F(poly_eval_v(P3_VCOEFFS, uu - P3_SHIFT), den3(uu)) != lhs:
            bad += 1
        if den3(uu) <= 0:
            bad += 1
    # 閉形式と実 R/lambda0 の一致 (u >= 4)
    for uu in range(4, 30):
        pts += 1
        if R_closed_u1_3(uu) != R(uu + 1, 3, uu):
            bad += 1
        if lam_closed_3(uu) != lam(3, uu):
            bad += 1
    # 有限残り: u=3 (d=u+1=4, q=2) の直接確認
    pts += 1
    if R(4, 3, 3) * E(4, 3, 3) < 2 * (1 - 1 / lam(3, 3)):
        bad += 1
    return pts, bad, {}

@gate("T9_lemmaF_t4")
def t9():
    pts = bad = 0
    if any(c <= 0 for c in P4A_VCOEFFS) or any(c <= 0 for c in P4B_VCOEFFS):
        bad += 1
    pts += 1
    # 恒等式 (u=5..44, 40点 > 次数和 15+13=28 / 13+12=25)
    for uu in range(5, 45):
        pts += 2
        lhs_a = R_closed_u_4(uu) * E(uu, 4, uu) - 1 * (1 - 1 / lam_closed_4(uu))
        if F(poly_eval_v(P4A_VCOEFFS, uu - P4_SHIFT), den4a(uu)) != lhs_a:
            bad += 1
        lhs_b = R_closed_u1_4(uu) * E(uu + 1, 4, uu) - 3 * (1 - 1 / lam_closed_4(uu))
        if F(poly_eval_v(P4B_VCOEFFS, uu - P4_SHIFT), den4b(uu)) != lhs_b:
            bad += 1
        if den4a(uu) <= 0 or den4b(uu) <= 0:
            bad += 1
    for uu in range(5, 25):
        pts += 2
        if R_closed_u_4(uu) != R(uu, 4, uu) or R_closed_u1_4(uu) != R(uu + 1, 4, uu):
            bad += 1
        if lam_closed_4(uu) != lam(4, uu):
            bad += 1
    # 有限残り: u in {3,4}, d in {u, u+1}
    for uu in (3, 4):
        lm = lam(4, uu)
        for d in (uu, uu + 1):
            q = q_(4, d, uu)
            if q <= 0:
                continue
            pts += 1
            if R(d, 4, uu) * E(d, 4, uu) < q * (1 - 1 / lm):
                bad += 1
    return pts, bad, {}

@gate("T10_lemmaF_t5plus")
def t10():
    pts = bad = 0
    # (a) R_{u+1}(t) >= rho^u, rho = (t-1)(u-1)/((t-1)u+1)  (因子単調減少)
    for t in range(5, 16):
        for u in range(3, 26):
            pts += 1
            rho = F((t - 1) * (u - 1), (t - 1) * u + 1)
            if R(u + 1, t, u) < rho ** u:
                bad += 1
    # (b) rho^u >= 343/1728 = (7/12)^3  (rho >= 1-5/(4u), (1-5/(4u))^u 单调増加)
    for t in range(5, 16):
        for u in range(3, 61):
            pts += 1
            rho = F((t - 1) * (u - 1), (t - 1) * u + 1)
            if rho ** u < F(343, 1728):
                bad += 1
    # (c) E_d >= s^t(t-1)/((t+1)(u-1)t!) - u(t+3), s = t(u-1)+1
    #     (成分: Z >= s^t/t!, dkappa_d >= (t-1)/((t+1)(u-1)), kappa_d <= t+2)
    for t in range(5, 13):
        for u in range(3, 21):
            s = t * (u - 1) + 1
            for d in range(2, u + 2):
                pts += 1
                bound = F(s ** t * (t - 1), (t + 1) * (u - 1) * factorial(t)) - u * (t + 3)
                if E(d, t, u) < bound:
                    bad += 1
                if Z(t, u) < F(s ** t, factorial(t)):
                    bad += 1
                if dkap(d, t, u) < F(t - 1, (t + 1) * (u - 1)):
                    bad += 1
    # (d) AM-GM: t! <= ((t+1)/2)^t
    for t in range(3, 31):
        pts += 1
        if factorial(t) > F((t + 1) ** t, 2 ** t):
            bad += 1
    # (e) LHS_pos >= 2u(t+3)+6(t-1) (t>=5, u>=3) — 帰納の対象不等式
    for t in range(5, 16):
        for u in range(3, 41):
            pts += 1
            s = t * (u - 1) + 1
            lhs = F(s ** t * (t - 1), (t + 1) * (u - 1) * factorial(t))
            if lhs < 2 * u * (t + 3) + 6 * (t - 1):
                bad += 1
    # (f) レジームA下界 (t-1)(10/3)^t/(2(t+1)) >= 2t^2+12t-6 (5<=u<=t)
    for t in range(5, 31):
        pts += 1
        lhs = F((t - 1) * 10 ** t, 3 ** t * 2 * (t + 1))
        if lhs < 2 * t * t + 12 * t - 6:
            bad += 1
    # (g) レジームB下界 4(5/3)^5(u-1)^4/6 >= 2u^2+10u (u>=t+1>=6)
    c57 = F(4 * 5 ** 5, 3 ** 5 * 6)
    for u in range(6, 101):
        pts += 1
        if c57 * (u - 1) ** 4 < 2 * u * u + 10 * u:
            bad += 1
    # (h) 最終要求: t>=5 では R_d*E_d >= q (q>0) が単独で成立
    for t in range(5, 21):
        for u in range(2, 31):
            for d in range(2, u + 2):
                q = q_(t, d, u)
                if q <= 0:
                    continue
                pts += 1
                if R(d, t, u) * E(d, t, u) < q:
                    bad += 1
    return pts, bad, {}

@gate("T11_theoremRM_direct")
def t11():
    pts = bad = 0
    for t in range(3, 21):
        for u in range(2, 26):
            for d in range(2, u + 2):
                pts += 1
                if Phi(d, t + 1, u) * B1(t, u) - Phi(d, t, u) * B1(t + 1, u) <= 0:
                    bad += 1
    return pts, bad, {}

@gate("T12_corollaryT")
def t12():
    pts = bad = 0
    # 系T: I_d(t) < 0 => I_d(t+1) < 0
    for t in range(3, 36):
        for u in range(2, 26):
            for d in range(2, u + 2):
                pts += 1
                I0 = B1(t, u) - Phi(d, t, u)
                I1 = B1(t + 1, u) - Phi(d, t + 1, u)
                if I0 < 0 and I1 >= 0:
                    bad += 1
    # 系d*: d*(t+1,w) >= d*(t,w)
    for t in range(3, 31):
        for u in range(2, 21):
            pts += 1
            if dstar(t + 1, u) < dstar(t, u):
                bad += 1
    # K8093 回帰: d* の w 単調性 (系W)
    for t in range(3, 26):
        for u in range(2, 21):
            pts += 1
            if dstar(t, u + 1) < dstar(t, u):
                bad += 1
    # 強形 (観測): I_d(t) < 0 => I_d(t+1) <= I_d(t)
    for t in range(3, 26):
        for u in range(2, 16):
            for d in range(2, u + 2):
                pts += 1
                I0 = B1(t, u) - Phi(d, t, u)
                I1 = B1(t + 1, u) - Phi(d, t + 1, u)
                if I0 < 0 and I1 > I0:
                    bad += 1
    return pts, bad, {}

@gate("T13_k8092_regression")
def t13():
    pts = bad = 0
    # K8092 定理U 回帰: I_d < 0 <=> d <= d* (下閉包性)
    for t in range(3, 21):
        for u in range(2, 16):
            ds = dstar(t, u)
            for d in range(2, u + 2):
                pts += 1
                Ineg = B1(t, u) - Phi(d, t, u) < 0
                if Ineg != (d <= ds):
                    bad += 1
    # 比形式: Phi(t+1)/B(t+1) > Phi(t)/B(t) (交差積 = T11 と同値、独立実装)
    for t in range(3, 21):
        for u in range(2, 26):
            for d in range(2, u + 2):
                pts += 1
                lhs = Phi(d, t + 1, u) * B1(t, u)
                rhs = Phi(d, t, u) * B1(t + 1, u)
                if lhs <= rhs:
                    bad += 1
    return pts, bad, {}

def main():
    t0 = time.time()
    all_pass = True
    for name, fn in [("T1", t1), ("T2", t2), ("T3", t3), ("T4", t4), ("T5", t5),
                     ("T6", t6), ("T7", t7), ("T8", t8), ("T9", t9), ("T10", t10),
                     ("T11", t11), ("T12", t12), ("T13", t13)]:
        ok = fn()
        r = results.get(f"{fn.__name__}_x")  # unused; results keyed by gate name
        all_pass = all_pass and ok
        print(f"{name}: {'PASS' if ok else 'FAIL'}")
    # results は gate デコレータが "T1_lemmaA_identity" 等のキーで記録
    total_pts = sum(r["points"] for r in results.values())
    total_bad = sum(r["bad"] for r in results.values())
    out = {
        "experiment": "caps-tmono-20261229",
        "claim": "K8098 theorem RM: Phi_d(t+1,w)*B1(0)(t,w) > Phi_d(t,w)*B1(0)(t+1,w) for all t>=3, w>=3 (u=w-1>=2), 2<=d<=w; corollary T resolves K8093 conjecture T",
        "all_pass": all_pass,
        "total_points": total_pts,
        "total_bad": total_bad,
        "gates": results,
        "elapsed_sec": round(time.time() - t0, 2),
    }
    import os
    out_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "..", "output", "tmono_verification.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps({k: {"points": v["points"], "bad": v["bad"], "sec": v["sec"], "pass": v["pass"]}
                      for k, v in results.items()}, indent=1))
    print(f"TOTAL: {total_pts} points, {total_bad} bad, all_pass={all_pass}, {out['elapsed_sec']}s")
    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()
