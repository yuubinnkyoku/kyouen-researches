#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_k2071_universal.py
K2071 分類完備性（1-等対枝）の全称化 — 検証スクリプト
対象: yuubinnkyoku/kyouen-researches
      research/experiments/three-row-q4-template-equation-20261210/

定理（本スクリプトが検証するもの; 証明は paper proof, 本スクリプトは機械検証）:
  3 行 (高さ 0,1,2)・各 2 点・整数列の (2,2,2) 構成 U が弦和に関して
  「ちょうど 1 対の等しい行ペア」を持つとき、U が活性（被覆トリプルを 1 つでも持つ）
  ⟺ 次のいずれか:
   (M) 等対が外側 (行 0,2): 行 0 = 行 2 = 同一対 {a,b}, 行 1 = {p, T-p},
       K = 2a-T, W = 2b-T, u = T-2p として K^2 + W^2 = 2u^2 - 8  (Σ1)
       このとき原子は弦 1 本 + (a) 原子 2 個 (交差マッチング) のみで
       per-U = (0,1,0,0) が全称成立。
   (O) 等対が隣接 (行 0,1 または 1,2): far/near の半差比 1:2,
       D = S-T, u = odd 行差, d = near 半差 として D^2 - u^2 - 8d^2 = 8  (Σ3),
       g = (4d - D - u)/2 が強制。行反転鏡映で 2 クラス/解。
       このときも per-U = (0,1,0,0) が全称成立。

導出の核（すべて Part S で記号恒等式として検証）:
  211 原子の正規形 (two = 2点行の行番号):
   two=0: 2(2x-S0)^2 - (2y-S0)^2 = d0^2 + 8   [x=行1点, y=行2点]
   two=1: (2x-S1)^2 + (2y-S1)^2 = 2*d1^2 - 8 [x=行0点, y=行2点]
   two=2: 2(2x-S2)^2 - (2y-S2)^2 = d2^2 + 8  [x=行1点, y=行0点]
  除外ケース（いずれも Δ = 等対和 S と odd 和 T の差 ≠ 0 の下で矛盾）:
   Case 2  ((a)∧(b) 共存, 外側等対):   Cauchy-Schwarz 型 4μ^2 <= 4μ^2-16 矛盾
   Case 3  ((b)∧(c), 外側等対):        両式の RHS が同一 → x_b + x_c = S = T 矛盾
   Case 4/5 ((b) 2 個異ミドル等):      同上
   Case O-a ((two=2)∧(two=0), 隣接等対): (n - ε0εn A)^2 = -4 矛盾
   Case O-b ((two=2)∧(two=1), 隣接等対): (B - ε1εn n)^2 = -4 矛盾
   Case O-c/d/e ((two=0)/(two=1) の y 組み合わせ): (o-Δ)^2 = (o+Δ)^2 → oΔ = 0 矛盾

エピステミック開示:
  - Part S は Fraction 係数多項式による厳密な恒等式検証。
  - Part N の完全列挙は有限窓 (列 0..24, 1-等対構成のみ) に限る。
    全称定理の根拠は paper proof（K2071 アメンド 2）であり、
    有限列挙はその数値的交叉確認である。
  - 0-等対枝（span-2 special）は P-G 依存のまま（本スクリプトの対象外）。
  - 11x11 空盤の勝敗は UNKNOWN。verdicts は不消費。
  - WIN/LOSS 裁定は chain owner 専限。check.py / build.py は未実行。
"""

import sys
from fractions import Fraction
from itertools import combinations, permutations

PASS = []
FAIL = []


def check(name, ok, detail=""):
    if ok:
        PASS.append(name)
        print("PASS  " + name + ("  " + detail if detail else ""))
    else:
        FAIL.append(name)
        print("FAIL  " + name + ("  " + detail if detail else ""))


# ============================================================
# 汎用多項式エンジン（Fraction 係数, dict 表現）
# ============================================================
class Poly:
    """n 変数多項式: {モノミアル(指数タプル): Fraction}"""

    def __init__(self, nvar, terms=None):
        self.nvar = nvar
        self.terms = {}
        if terms:
            for m, c in terms.items():
                c = Fraction(c)
                if c != 0:
                    self.terms[m] = c

    @staticmethod
    def var(nvar, i):
        m = tuple(1 if j == i else 0 for j in range(nvar))
        return Poly(nvar, {m: 1})

    @staticmethod
    def const(nvar, c):
        if Fraction(c) == 0:
            return Poly(nvar)
        return Poly(nvar, {tuple([0] * nvar): c})

    def _add(self, other, sign):
        r = dict(self.terms)
        for m, c in other.terms.items():
            v = r.get(m, Fraction(0)) + sign * c
            if v == 0:
                r.pop(m, None)
            else:
                r[m] = v
        p = Poly(self.nvar)
        p.terms = {m: c for m, c in r.items() if c != 0}
        return p

    def __add__(self, other):
        return self._add(other, 1)

    def __sub__(self, other):
        return self._add(other, -1)

    def __neg__(self):
        p = Poly(self.nvar)
        p.terms = {m: -c for m, c in self.terms.items()}
        return p

    def __mul__(self, other):
        r = {}
        for ma, ca in self.terms.items():
            for mb, cb in other.terms.items():
                m = tuple(x + y for x, y in zip(ma, mb))
                r[m] = r.get(m, Fraction(0)) + ca * cb
        p = Poly(self.nvar)
        p.terms = {m: c for m, c in r.items() if c != 0}
        return p

    def is_zero(self):
        return not self.terms

    def __eq__(self, other):
        if not isinstance(other, Poly):
            return NotImplemented
        return self.terms == other.terms


def pw(a, k):
    r = Poly.const(a.nvar, 1)
    for _ in range(k):
        r = r * a
    return r


def pdet4(M):
    """4x4 行列式（余因子展開, Poly 成分）"""
    def det(Mx):
        n = len(Mx)
        if n == 1:
            return Mx[0][0]
        tot = Poly(Mx[0][0].nvar)
        for j in range(n):
            if Mx[0][j].is_zero():
                continue
            minor = [[Mx[i][k] for k in range(n) if k != j] for i in range(1, n)]
            cof = det(minor)
            if j % 2:
                cof = -cof
            tot = tot + Mx[0][j] * cof
        return tot
    return det(M)


print("== Part S: 記号恒等式 ==")

# --- S1: two=1 (2点行=行1) の det4 正規形 ---
# 点: (p,1),(q,1),(x,0),(y,2); T = p+q
# 期待: det4 = ±(q-p)*G_a,  G_a = T(x+y) - 2pq - x^2 - y^2 - 2
NV = 4
p = Poly.var(NV, 0); q = Poly.var(NV, 1)
x = Poly.var(NV, 2); y = Poly.var(NV, 3)


def mat_from_pts(pts):
    M = []
    for cp, h in pts:
        M.append([pw(cp, 2) + Poly.const(NV, h * h), cp, Poly.const(NV, h),
                  Poly.const(NV, 1)])
    return M


det = pdet4(mat_from_pts([(p, 1), (q, 1), (x, 0), (y, 2)]))
T = p + q
pq = p * q
G_a = T * (x + y) - Poly.const(NV, 2) * pq - pw(x, 2) - pw(y, 2) - Poly.const(NV, 2)
cand = (q - p) * G_a
check("S1 det4(two=1) 正規形 G_a = T(x+y)-2pq-x^2-y^2-2",
      det == cand or det == -cand)

# --- S1b: G_a == -(1/4)[(2x-T)^2+(2y-T)^2-2u^2+8], u = q-p ---
u = q - p
sq = pw(Poly.const(NV, 2) * x - T, 2) + pw(Poly.const(NV, 2) * y - T, 2)
sq = sq - Poly.const(NV, 2) * pw(u, 2) + Poly.const(NV, 8)
check("S1b G_a == -(1/4)[(2x-T)^2+(2y-T)^2-2u^2+8]",
      G_a == sq * Poly.const(NV, Fraction(-1, 4)))

# --- S2: two=0 (2点行=行0) の det4 正規形 ---
# 点: (p,0),(q,0),(x,1),(y,2); S=p+q, P=pq
# 期待: det4 = ±(q-p)*G_b, G_b = 2Sx - Sy - P - 2x^2 + y^2 - 2
det = pdet4(mat_from_pts([(p, 0), (q, 0), (x, 1), (y, 2)]))
S = p + q
P = pq
G_b = Poly.const(NV, 2) * S * x - S * y - P - Poly.const(NV, 2) * pw(x, 2) \
    + pw(y, 2) + Poly.const(NV, 2)
cand = (q - p) * G_b
check("S2 det4(two=0) 正規形 G_b = 2Sx-Sy-P-2x^2+y^2-2",
      det == cand or det == -cand)

# --- S2b: 4*G_b == 2(2x-S)^2-(2y-S)^2-(p-q)^2-8 ---
sq = Poly.const(NV, 2) * pw(Poly.const(NV, 2) * x - S, 2) \
    - pw(Poly.const(NV, 2) * y - S, 2) - pw(p - q, 2) - Poly.const(NV, 8)
check("S2b 4*G_b == -[2(2x-S)^2-(2y-S)^2-(p-q)^2-8]",
      G_b * Poly.const(NV, 4) == -sq)

# --- S3: two=2 (2点行=行2) の det4 正規形 (鏡映) ---
# 点: (p,2),(q,2),(x,1),(y,0); x=中央点, y=行0点
det = pdet4(mat_from_pts([(p, 2), (q, 2), (x, 1), (y, 0)]))
G_c = Poly.const(NV, 2) * S * x - S * y - P - Poly.const(NV, 2) * pw(x, 2) \
    + pw(y, 2) + Poly.const(NV, 2)
cand = (q - p) * G_c
check("S3 det4(two=2) 正規形 G_c = 2Sx-Sy-P-2x^2+y^2-2 (鏡映)",
      det == cand or det == -cand)

# --- S4: Case 2 (外側等対: (a)∧(b) 共存) の代数チェーン ---
# E_a(ε0,ε2) = (Δ+ε0δ0)^2 + (Δ+ε2δ2)^2 - 2u^2 + 8 = 0
# E_b(σ) = 2μ^2 - δ0^2 - δ2^2 - 8 = 0  (μ = Δ+σu)
# 恒等式1: E_a + E_b == 2Δ(2Δ + ε0δ0 + ε2δ2 + 2σu)
# 恒等式2: (ε0δ0+ε2δ2)^2 - 2(δ0^2+δ2^2) + (ε0δ0-ε2δ2)^2 == 0
# 帰結: E_a=E_b=0 ∧ Δ≠0 ⟹ ε0δ0+ε2δ2 = -2μ かつ δ0^2+δ2^2 = 2μ^2-8
#        ⟹ (ε0δ0+ε2δ2)^2 = 4μ^2 <= 2(δ0^2+δ2^2) = 4μ^2-16 矛盾
NV2 = 5
Dl = Poly.var(NV2, 0); d0v = Poly.var(NV2, 1)
d2v = Poly.var(NV2, 2); uv = Poly.var(NV2, 3); muv = Poly.var(NV2, 4)
C = lambda c: Poly.const(NV2, c)
ok_s4 = True
for e0 in (1, -1):
    for e2 in (1, -1):
        for sg in (1, -1):
            E_a = pw(Dl + C(e0) * d0v, 2) + pw(Dl + C(e2) * d2v, 2) \
                - C(2) * pw(uv, 2) + C(8)
            E_b = C(2) * pw(Dl + C(sg) * uv, 2) - pw(d0v, 2) - pw(d2v, 2) - C(8)
            lhs = E_a + E_b
            rhs = C(2) * Dl * (C(2) * Dl + C(e0) * d0v + C(e2) * d2v
                                + C(2 * sg) * uv)
            if lhs != rhs:
                ok_s4 = False
            lhs2 = pw(C(e0) * d0v + C(e2) * d2v, 2) \
                - C(2) * (pw(d0v, 2) + pw(d2v, 2)) \
                + pw(C(e0) * d0v - C(e2) * d2v, 2)
            if not lhs2.is_zero():
                ok_s4 = False
check("S4 Case2 鎖: E_a+E_b==2Δ(2Δ+ε0δ0+ε2δ2+2σu) / CS恒等式", ok_s4)

# --- S5: Case 3/4 ((b) 原子のミドル一意性) ---
# (b) 条件は y によらず 2(2x-S)^2 = δ0^2+δ2^2+8。
# 2 原子が異ミドル x1≠x2 で有効 ⟹ (2x1-S)^2=(2x2-S)^2 ⟹ x1+x2=S=T 矛盾。
# 恒等式: 2[(2x1-S)^2-(2x2-S)^2] == 8(x1-x2)(x1+x2-S)
NV3 = 3
x1v = Poly.var(NV3, 0); x2v = Poly.var(NV3, 1); Sv = Poly.var(NV3, 2)
C3 = lambda c: Poly.const(NV3, c)
A1 = pw(C3(2) * x1v - Sv, 2)
A2 = pw(C3(2) * x2v - Sv, 2)
diff = C3(2) * A1 - C3(2) * A2
rhs = C3(8) * (x1v - x2v) * (x1v + x2v - Sv)
check("S5 Case3/4: 2[(2x1-S)^2-(2x2-S)^2] == 8(x1-x2)(x1+x2-S)", diff == rhs)

# --- S6: Type M ペア代数（外側等対, (a) 候補 4 頂点の矩形×円） ---
# E(x,y) = (2x-T)^2+(2y-T)^2-2u^2+8 = 0
# same-x: E(r,v)-E(r,w) == 2(v-w)(v+w-T)   → v+w=T=S 要求 (矛盾)
# same-y: E(r,v)-E(s,v) == 2(r-s)(r+s-T)   → r+s=T=S 要求 (矛盾)
# diag1:  E(r,v)-E(s,w) == 2(S-T)(r-s) + 2(S-T)(v-w)  (S=r+s=v+w)
#         → Δ≠0 なら r-s = w-v 要求
# diag2:  E(r,w)-E(s,v) == 2(S-T)(r-s) + 2(S-T)(w-v)  → r-s = v-w 要求
NV4 = 6
rv = Poly.var(NV4, 0); sv = Poly.var(NV4, 1)
vv = Poly.var(NV4, 2); wv = Poly.var(NV4, 3)
Tv = Poly.var(NV4, 4); uv4 = Poly.var(NV4, 5)
C4 = lambda c: Poly.const(NV4, c)


def E_a4(xp, yp):
    return pw(C4(2) * xp - Tv, 2) + pw(C4(2) * yp - Tv, 2) \
        - C4(2) * pw(uv4, 2) + C4(8)


d_sx = E_a4(rv, vv) - E_a4(rv, wv)
rhs_sx = C4(4) * (vv - wv) * (vv + wv - Tv)
check("S6a TypeM same-x: E(r,v)-E(r,w) == 4(v-w)(v+w-T)", d_sx == rhs_sx)
d_sy = E_a4(rv, vv) - E_a4(sv, vv)
rhs_sy = C4(4) * (rv - sv) * (rv + sv - Tv)
check("S6b TypeM same-y: E(r,v)-E(s,v) == 4(r-s)(r+s-T)", d_sy == rhs_sy)
Sv4 = rv + sv
d_d1 = E_a4(rv, vv) - E_a4(sv, wv)
rhs_d1 = C4(4) * (Sv4 - Tv) * (rv - sv) + C4(4) * (vv + wv - Tv) * (vv - wv)
check("S6c TypeM diag1: E(r,v)-E(s,w) == 4(r+s-T)(r-s)+4(v+w-T)(v-w)",
      d_d1 == rhs_d1)
d_d2 = E_a4(rv, wv) - E_a4(sv, vv)
rhs_d2 = C4(4) * (Sv4 - Tv) * (rv - sv) + C4(4) * (wv + vv - Tv) * (wv - vv)
check("S6d TypeM diag2: E(r,w)-E(s,v) == 4(r+s-T)(r-s)+4(w+v-T)(w-v)",
      d_d2 == rhs_d2)

# --- S7: Type M 構造からの Σ1 還元 ---
# 行同一 {a,b}: 交差原子 (a,b),(b,a) の式は同一:
#   (2a-T)^2 + (2b-T)^2 = 2u^2-8 ⟺ K^2+W^2 = 2u^2-8 (K=2a-T, W=2b-T)
# 対角マッチング (a,a),(b,b) 両方有効 ⟹ K^2 = W^2 ⟹ K=W (a=b 縮退)
#   または K=-W (⟺ Δ=0, 非等和で矛盾)。
# 恒等式: (2a-T)^2+(2b-T)^2 == (1/2)[(K+W)^2+(K-W)^2] は自明なので,
# ここでは K^2+W^2-2u^2+8 == 0 が (2a-T)^2+(2b-T)^2-2u^2+8 == 0 と
# 同一式であることを多項式として確認。
NV5 = 4
av = Poly.var(NV5, 0); bv = Poly.var(NV5, 1)
Tv5 = Poly.var(NV5, 2); uv5 = Poly.var(NV5, 3)
C5 = lambda c: Poly.const(NV5, c)
lhs = pw(C5(2) * av - Tv5, 2) + pw(C5(2) * bv - Tv5, 2) - C5(2) * pw(uv5, 2) + C5(8)
Kv = C5(2) * av - Tv5
Wv = C5(2) * bv - Tv5
rhs = pw(Kv, 2) + pw(Wv, 2) - C5(2) * pw(uv5, 2) + C5(8)
check("S7 Σ1 還元: (2a-T)^2+(2b-T)^2-2u^2+8 == K^2+W^2-2u^2+8", lhs == rhs)

# --- S8: Type O ペア代数（隣接等対, (two=2) 候補 4 頂点の矩形×円錐） ---
# E_2(X,Y) = 2X^2 - Y^2 - o^2 - 8 = 0, X = 2x-T ∈ {Δ±n}, Y = 2y-T ∈ {Δ±f}
# same-X ペア: 差 == -(Y1-Y2)(Y1+Y2) → Y1+Y2 = 2Δ → Δ=0 要求
# same-Y ペア: 差 == 2(X1-X2)(X1+X2) → X1+X2 = 2Δ → Δ=0 要求
# diag ペア (Δ+n,Δ+f),(Δ-n,Δ-f): 差 == 4Δ(2n-f) → f=2n 要求 (Δ≠0)
# f=2n のとき diag 差は恒等的に 0 (両原子の式が同一)。
# さらに E_2(Δ+n, Δ+2n) == Δ^2-2n^2-o^2-8 ⟺ Σ3: D^2-u^2-8d^2=8 (n=2d)
NV6 = 4
Dl6 = Poly.var(NV6, 0); n6 = Poly.var(NV6, 1)
f6 = Poly.var(NV6, 2); o6 = Poly.var(NV6, 3)
C6 = lambda c: Poly.const(NV6, c)


def E_2(Xp, Yp):
    return C6(2) * pw(Xp, 2) - pw(Yp, 2) - pw(o6, 2) - C6(8)


Xp1 = Dl6 + n6; Xp2 = Dl6 - n6
Yp1 = Dl6 + f6; Yp2 = Dl6 - f6
d_sX = E_2(Xp1, Yp1) - E_2(Xp1, Yp2)
rhs_sX = -(Yp1 - Yp2) * (Yp1 + Yp2)
check("S8a TypeO same-X: E(X,Y1)-E(X,Y2) == -(Y1-Y2)(Y1+Y2)", d_sX == rhs_sX)
d_sY = E_2(Xp1, Yp1) - E_2(Xp2, Yp1)
rhs_sY = C6(2) * (Xp1 - Xp2) * (Xp1 + Xp2)
check("S8b TypeO same-Y: E(X1,Y)-E(X2,Y) == 2(X1-X2)(X1+X2)", d_sY == rhs_sY)
d_dg = E_2(Xp1, Yp1) - E_2(Xp2, Yp2)
rhs_dg = C6(2) * (Xp1 - Xp2) * (Xp1 + Xp2) - (Yp1 - Yp2) * (Yp1 + Yp2)
check("S8c TypeO diag: E(X1,Y1)-E(X2,Y2) == 2(X1-X2)(X1+X2)-(Y1-Y2)(Y1+Y2)",
      d_dg == rhs_dg)
# f = 2n のとき diag 差 == 0
d_dg_12 = E_2(Xp1, Dl6 + C6(2) * n6) - E_2(Xp2, Dl6 - C6(2) * n6)
check("S8d TypeO f=2n のとき diag 差 == 0 (恒等)", d_dg_12.is_zero())
# Σ3 還元
red = E_2(Xp1, Dl6 + C6(2) * n6)
check("S8e TypeO Σ3 還元: E(Δ+n,Δ+2n) == Δ^2-2n^2-o^2-8",
      red == pw(Dl6, 2) - C6(2) * pw(n6, 2) - pw(o6, 2) - C6(8))

# --- S9: Case O-a / O-b の代数チェーン ---
# E_2(εn,εf) = 2(Δ+εn n)^2 - (Δ+εf f)^2 - o^2 - 8 = 0
# E_0(ε0) = 2n^2 - (o-ε0Δ)^2 - f^2 - 8 = 0     [(two=0): x∈near(±n), y∈odd]
# E_1(ε1) = f^2 + (o-ε1Δ)^2 - 2n^2 + 8 = 0      [(two=1): x∈far(±f), y∈odd]
# (O-a) E_2 - E_0 == 2Δ(Δ + 2εn n - εf f - ε0 o)
#      εf f = Δ+2εn n-ε0 o を E_0 に代入: A = o-ε0Δ とし
#      2n^2 - A^2 - (2εn n - ε0 A)^2 - 8 == -2(n-ε0εn A)^2 - 8 → 平方=-4 矛盾
# (O-b) E_2 + E_1 == 2Δ(Δ + 2εn n - εf f - ε1 o)
#      εf f = Δ+2εn n-ε1 o を E_1 に代入: B = o-ε1Δ とし
#      (2εn n - ε1 B)^2 + B^2 - 2n^2 + 8 == 2(B-ε1εn n)^2 + 8 → 平方=-4 矛盾
ok_s9a = True
ok_s9b = True
for en in (1, -1):
    for ef in (1, -1):
        for e0 in (1, -1):
            E2 = C6(2) * pw(Dl6 + C6(en) * n6, 2) \
                - pw(Dl6 + C6(ef) * f6, 2) - pw(o6, 2) - C6(8)
            E0 = C6(2) * pw(n6, 2) - pw(o6 - C6(e0) * Dl6, 2) \
                - pw(f6, 2) - C6(8)
            lhs = E2 - E0
            rhs = C6(2) * Dl6 * (Dl6 + C6(2 * en) * n6 - C6(ef) * f6
                                 - C6(e0) * o6)
            if lhs != rhs:
                ok_s9a = False
            A = o6 - C6(e0) * Dl6
            frep = Dl6 + C6(2 * en) * n6 - C6(e0) * o6
            E0v = C6(2) * pw(n6, 2) - pw(A, 2) - pw(frep, 2) - C6(8)
            target = C6(-2) * pw(n6 - C6(e0 * en) * A, 2) - C6(8)
            if E0v != target:
                ok_s9a = False
check("S9a CaseO-a 鎖: E2-E0==2Δ(...), 代入後 -2(n-ε0εnA)^2-8", ok_s9a)
for en in (1, -1):
    for ef in (1, -1):
        for e1 in (1, -1):
            E2 = C6(2) * pw(Dl6 + C6(en) * n6, 2) \
                - pw(Dl6 + C6(ef) * f6, 2) - pw(o6, 2) - C6(8)
            E1 = pw(f6, 2) + pw(o6 - C6(e1) * Dl6, 2) - C6(2) * pw(n6, 2) + C6(8)
            lhs = E2 + E1
            rhs = C6(2) * Dl6 * (Dl6 + C6(2 * en) * n6 - C6(ef) * f6
                                 - C6(e1) * o6)
            if lhs != rhs:
                ok_s9b = False
            B = o6 - C6(e1) * Dl6
            frep = Dl6 + C6(2 * en) * n6 - C6(e1) * o6
            E1v = pw(frep, 2) + pw(B, 2) - C6(2) * pw(n6, 2) + C6(8)
            target = C6(2) * pw(B - C6(e1 * en) * n6, 2) + C6(8)
            if E1v != target:
                ok_s9b = False
check("S9b CaseO-b 鎖: E2+E1==2Δ(...), 代入後 2(B-ε1εn n)^2+8", ok_s9b)

# --- S10: Case O-c/d/e (oΔ = 0 矛盾) ---
# (two=0) が y=v と y=w の両方で有効 ⟺ (o-Δ)^2 = (o+Δ)^2 ⟺ 4oΔ = 0
ok_s10 = True
for e0 in (1, -1):
    diff = pw(o6 - C6(e0) * Dl6, 2) - pw(o6 + C6(e0) * Dl6, 2)
    if diff != C6(-4 * e0) * o6 * Dl6:
        ok_s10 = False
check("S10 CaseO-c/d/e: (o-εΔ)^2-(o+εΔ)^2 == -4εoΔ", ok_s10)

# --- S11: Type M での (b) 原子不存在（行同一 {a,b} の下で） ---
# (b) 条件 (x∈行1, y∈{a,b}): (2x-S)^2 = (a-b)^2+4
# ⟺ (2x-S-(a-b))(2x-S+(a-b)) = 4 — 整数解は a=b (縮退) のみ。
# 恒等式: X^2-δ^2 == (X-δ)(X+δ)  (X=2x-S, δ=a-b)
NV7 = 2
Xv = Poly.var(NV7, 0); dv = Poly.var(NV7, 1)
C7 = lambda c: Poly.const(NV7, c)
check("S11 TypeM (b)除外の因数分解形: X^2-δ^2 == (X-δ)(X+δ)",
      pw(Xv, 2) - pw(dv, 2) == (Xv - dv) * (Xv + dv))

# ============================================================
# Part N: 有限窓完全列挙（W=24, 1-等対構成のみ）
# ============================================================
print()
print("== Part N: 1-等対構成の完全列挙 (列 0..24) ==")
W = 24
pairs = [(a, b) for a in range(W + 1) for b in range(a + 1, W + 1)]
sumof = {}
for pr in pairs:
    sumof.setdefault(pr[0] + pr[1], []).append(pr)


def atoms_and_perU(rows):
    """rows: 3 行の 2 点組 (各行ソート済み)。
    戻り値: (atoms, perU)。atoms: (kind, frozenset, extra)。
    kind 'C'=220 (extra=(i,j)), 0/1/2 = two 原子 (extra=(xcol,ycol))。"""
    S = [r[0] + r[1] for r in rows]
    d = [r[1] - r[0] for r in rows]
    pts = [[(rows[h][0], h), (rows[h][1], h)] for h in range(3)]
    atoms = []
    for i in range(3):
        for j in range(i + 1, 3):
            if S[i] == S[j]:
                atoms.append(('C', frozenset(pts[i] + pts[j]), (i, j)))
    for xc in rows[1]:            # two=0: x∈行1, y∈行2
        for yc in rows[2]:
            if 2 * (2 * xc - S[0]) ** 2 - (2 * yc - S[0]) ** 2 == d[0] ** 2 + 8:
                atoms.append((0, frozenset(pts[0] + [(xc, 1), (yc, 2)]), (xc, yc)))
    for xc in rows[0]:            # two=1: x∈行0, y∈行2
        for yc in rows[2]:
            if (2 * xc - S[1]) ** 2 + (2 * yc - S[1]) ** 2 == 2 * d[1] ** 2 - 8:
                atoms.append((1, frozenset(pts[1] + [(xc, 0), (yc, 2)]), (xc, yc)))
    for xc in rows[1]:            # two=2: x∈行1, y∈行0
        for yc in rows[0]:
            if 2 * (2 * xc - S[2]) ** 2 - (2 * yc - S[2]) ** 2 == d[2] ** 2 + 8:
                atoms.append((2, frozenset(pts[2] + [(xc, 1), (yc, 0)]), (xc, yc)))
    perU = [0, 0, 0, 0]
    for c1, c2, c3 in combinations(range(len(atoms)), 3):
        if len(atoms[c1][1] | atoms[c2][1] | atoms[c3][1]) == 6:
            nchord = sum(1 for k in (c1, c2, c3) if atoms[k][0] == 'C')
            perU[nchord] += 1
    return atoms, perU


def det4_zero(pts4):
    M = [[c * c + h * h, c, h, 1] for (c, h) in pts4]
    det = 0
    for perm in permutations(range(4)):
        inv = sum(1 for i in range(4) for j in range(i + 1, 4)
                  if perm[i] > perm[j])
        sgn = -1 if inv % 2 else 1
        det += sgn * M[0][perm[0]] * M[1][perm[1]] * M[2][perm[2]] * M[3][perm[3]]
    return det == 0


# --- N0: 正規形 vs 直接 det4 の交叉確認 ---
ok_n0 = True
cnt_n0 = 0
for r0 in [(0, 3), (1, 5), (2, 6), (0, 8), (3, 7), (1, 2)]:
    for r1 in [(1, 2), (0, 5), (3, 4), (2, 7), (5, 6), (0, 1)]:
        for r2 in [(0, 2), (4, 5), (1, 6), (3, 8), (2, 2 + 4), (7, 9)]:
            rows = [r0, r1, r2]
            atoms, perU = atoms_and_perU(rows)
            S = [r[0] + r[1] for r in rows]
            pts = [[(rows[h][0], h), (rows[h][1], h)] for h in range(3)]
            det_kinds = set()
            # 原子規約: two=0:(x∈行1,y∈行2) two=1:(x∈行0,y∈行2) two=2:(x∈行1,y∈行0)
            xyrows = {0: (1, 2), 1: (0, 2), 2: (1, 0)}
            for two in range(3):
                xr, yr = xyrows[two]
                for c1 in rows[xr]:
                    for c2 in rows[yr]:
                        if det4_zero(pts[two] + [(c1, xr), (c2, yr)]):
                            det_kinds.add((two, c1, c2))
            nf_keys = set((a[0], a[2][0], a[2][1]) for a in atoms if a[0] != 'C')
            if det_kinds != nf_keys:
                ok_n0 = False
            cnt_n0 += 1
check("N0 正規形原子検出 == 直接 det4 (216 構成サンプル)", ok_n0,
      "サンプル %d" % cnt_n0)


def canon(rows):
    mn = min(min(r) for r in rows)
    return tuple(tuple(sorted((r[0] - mn, r[1] - mn))) for r in rows)


def span_of(rows):
    return max(max(r) for r in rows) - min(min(r) for r in rows)


# --- N1: 1-等対構成の完全列挙 ---
active_set = {}
n_configs = 0
n_active = 0
coexist_ab = 0
coexist_ac = 0
coexist_bc_mid = 0
o_coexist_odd_eq = 0     # 隣接等対: (two=odd)∧(two=等対行) 共存
o_coexist_01_y = 0       # 隣接等対: 等対 2 行の原子が odd を異点で覆う
n_bonly = 0
perU_bad = []
struct_bad = []
sigma_bad = []

for (i, j, k) in [(0, 1, 2), (0, 2, 1), (1, 2, 0)]:
    for S_ in sumof:
        G = sumof[S_]
        for Pa in G:
            for Pb in G:
                for (c, e) in pairs:
                    if c + e == S_:
                        continue
                    rows = [None, None, None]
                    rows[i] = Pa
                    rows[j] = Pb
                    rows[k] = (c, e)
                    n_configs += 1
                    atoms, perU = atoms_and_perU(rows)
                    tot = sum(perU)
                    kinds = [a[0] for a in atoms]
                    if k == 1:
                        # 外側等対: odd=行1, (a)=two1, (b)=two0, (c)=two2
                        na = kinds.count(1)
                        nb = kinds.count(0)
                        nc = kinds.count(2)
                        if na > 0 and nb > 0:
                            coexist_ab += 1
                        if na > 0 and nc > 0:
                            coexist_ac += 1
                        if nb > 0 and nc > 0:
                            bm = set(a[2][0] for a in atoms if a[0] == 0)
                            cm = set(a[2][0] for a in atoms if a[0] == 2)
                            if len(bm | cm) > 1:
                                coexist_bc_mid += 1
                        if na == 0 and nb > 0 and tot == 0:
                            n_bonly += 1
                    else:
                        # 隣接等対: odd = k (0 or 2)
                        nodd = kinds.count(k)
                        h1, h2 = [h for h in range(3) if h != k]
                        ne1 = kinds.count(h1)
                        ne2 = kinds.count(h2)
                        if (nodd > 0 and ne1 > 0) or (nodd > 0 and ne2 > 0):
                            o_coexist_odd_eq += 1
                        if ne1 > 0 and ne2 > 0:
                            # 各原子の odd 行 (行 k) の点を抽出
                            xyrows = {0: (1, 2), 1: (0, 2), 2: (1, 0)}
                            def oddpt(a):
                                xr, yr = xyrows[a[0]]
                                return a[2][0] if xr == k else a[2][1]
                            ys1 = set(oddpt(a) for a in atoms if a[0] == h1)
                            ys2 = set(oddpt(a) for a in atoms if a[0] == h2)
                            if len(ys1 | ys2) > 1:
                                o_coexist_01_y += 1
                    if tot == 0:
                        continue
                    n_active += 1
                    if perU != [0, 1, 0, 0]:
                        perU_bad.append((rows, perU))
                    S = [r[0] + r[1] for r in rows]
                    d = [r[1] - r[0] for r in rows]
                    if k == 1:
                        if set(rows[0]) != set(rows[2]):
                            struct_bad.append(('M-rows', rows))
                        else:
                            a_, b_ = rows[0]
                            T_ = S[1]
                            u_ = d[1]
                            K = 2 * a_ - T_
                            Wv_ = 2 * b_ - T_
                            if K * K + Wv_ * Wv_ != 2 * u_ * u_ - 8:
                                sigma_bad.append(('M-sigma', rows))
                            active_set[canon(rows)] = ('M', span_of(rows))
                    else:
                        near = 1
                        far = 0 if k == 2 else 2
                        if abs(d[far]) != 2 * abs(d[near]):
                            struct_bad.append(('O-ratio', rows))
                        else:
                            D_ = S[near] - S[k]  # D = S - T
                            u_ = d[k]
                            dd = abs(d[near]) // 2
                            if D_ * D_ - u_ * u_ - 8 * dd * dd != 8:
                                sigma_bad.append(('O-sigma', rows))
                            active_set.setdefault(canon(rows), ('O', span_of(rows)))

print("列挙構成数(1-等対): %d, 活性: %d, 活性クラス(正規化): %d"
      % (n_configs, n_active, len(active_set)))
check("N1 全活性の per-U == (0,1,0,0)", len(perU_bad) == 0,
      "違反 %d 件%s" % (len(perU_bad),
                        " 例 %s" % perU_bad[:2] if perU_bad else ""))
check("N2 全活性が Type M / Type O 構造", len(struct_bad) == 0,
      "違反 %d 件%s" % (len(struct_bad),
                        " 例 %s" % struct_bad[:2] if struct_bad else ""))
check("N3 全活性が Σ1 / Σ3 を満たす", len(sigma_bad) == 0,
      "違反 %d 件%s" % (len(sigma_bad),
                        " 例 %s" % sigma_bad[:2] if sigma_bad else ""))
check("N4 Case2 排除の数値確認: (a)∧(b) 共存 = 0", coexist_ab == 0,
      "共存 %d" % coexist_ab)
check("N4b (a)∧(c) 共存 = 0", coexist_ac == 0, "共存 %d" % coexist_ac)
check("N5 (b)∧(c) 異ミドル共存 = 0", coexist_bc_mid == 0, "%d" % coexist_bc_mid)
check("N6 隣接等対: (two=odd)∧(two=等対行) 共存 = 0", o_coexist_odd_eq == 0,
      "%d" % o_coexist_odd_eq)
check("N7 隣接等対: 等対行原子が odd を異点で覆う共存 = 0", o_coexist_01_y == 0,
      "%d" % o_coexist_01_y)
check("N8 (b) のみ非活性構成の存在 (非空虚性)", n_bonly > 0, "%d 構成" % n_bonly)

# ============================================================
# Part X: Σ1/Σ3 曲面解 ↔ 列挙活性クラスの全単射
# ============================================================
print()
print("== Part X: 曲面解との全単射照合 ==")

# Σ1 → Type M 構成 (u ± 両方 = 列鏡映込み)
mset = {}
UR = 160
KR = 260
for u_ in range(-UR, UR + 1):
    if u_ == 0:
        continue
    rhs = 2 * u_ * u_ - 8
    if rhs < 0:
        continue
    for K in range(-KR, KR + 1):
        rem = rhs - K * K
        if rem < 0:
            continue
        w0 = int(round(rem ** 0.5))
        for W_ in (w0, w0 + 1, -w0, -(w0 + 1)):
            if W_ * W_ != rem:
                continue
            if K == W_ or K + W_ == 0:
                continue
            T_ = max(-K, -W_, u_)
            if (T_ + K) % 2 or (T_ + W_) % 2 or (T_ - u_) % 2:
                continue
            a_ = (T_ + K) // 2
            b_ = (T_ + W_) // 2
            p_ = (T_ - u_) // 2
            if a_ == b_ or p_ == T_ - p_:
                continue
            rows = (tuple(sorted((a_, b_))), tuple(sorted((p_, T_ - p_))),
                    tuple(sorted((a_, b_))))
            if span_of(rows) > W:
                continue
            mset[canon(rows)] = ('M', span_of(rows))

# Σ3 → Type O 構成 (u,d ±, 行順 2 通り)
oset = {}
for D_ in range(-UR, UR + 1):
    for u_ in range(-UR, UR + 1):
        if u_ == 0:
            continue
        v_ = D_ * D_ - u_ * u_ - 8
        if v_ % 8 or v_ <= 0:
            continue
        dd = int(round((v_ // 8) ** 0.5))
        for dd in (dd, dd + 1):
            if dd <= 0 or dd * dd != v_ // 8:
                continue
            if (4 * dd - D_ - u_) % 2:
                continue
            g_ = (4 * dd - D_ - u_) // 2
            far = (0, 4 * dd)
            near = (dd, 3 * dd)
            odd = tuple(sorted((g_, g_ + u_)))
            if odd[0] == odd[1]:
                continue
            for order in (0, 1):
                rows = (far, near, odd) if order == 0 else (odd, near, far)
                if span_of(rows) > W:
                    continue
                oset[canon(rows)] = ('O', span_of(rows))

enum_M = {kk: v for kk, v in active_set.items() if v[0] == 'M'}
enum_O = {kk: v for kk, v in active_set.items() if v[0] == 'O'}
diffM = set(mset.keys()) ^ set(enum_M.keys())
diffO = set(oset.keys()) ^ set(enum_O.keys())
check("X1 Σ1 解構成集合 == 列挙 Type M 活性集合",
      not diffM, "Σ1構成 %d / 列挙 %d / 対称差 %s"
      % (len(mset), len(enum_M), str(sorted(diffM)[:4])))
check("X2 Σ3 解構成集合 == 列挙 Type O 活性集合",
      not diffO, "Σ3構成 %d / 列挙 %d / 対称差 %s"
      % (len(oset), len(enum_O), str(sorted(diffO)[:4])))

# 既出版 span 表 (PUB_M / PUB_O, span<=24 部分) との照合
PUB_M = {3: 4, 7: 2, 8: 4, 13: 4, 17: 4, 18: 4, 21: 4}
PUB_O = {6: 4, 9: 4, 12: 4, 14: 4, 16: 4, 23: 4}
mSol = {}
for u_ in range(1, UR + 1):
    rhs = 2 * u_ * u_ - 8
    for K in range(-KR, KR + 1):
        rem = rhs - K * K
        if rem < 0:
            continue
        w0 = int(round(rem ** 0.5))
        for W_ in (w0, w0 + 1, -w0, -(w0 + 1)):
            if W_ * W_ != rem:
                continue
            if K == W_ or K + W_ == 0:
                continue
            T_ = max(-K, -W_, u_)
            if (T_ + K) % 2 or (T_ + W_) % 2 or (T_ - u_) % 2:
                continue
            a_ = (T_ + K) // 2
            b_ = (T_ + W_) // 2
            p_ = (T_ - u_) // 2
            if a_ == b_ or p_ == T_ - p_:
                continue
            rows = (tuple(sorted((a_, b_))), tuple(sorted((p_, T_ - p_))),
                    tuple(sorted((a_, b_))))
            sp = span_of(rows)
            if sp > W:
                continue
            mSol.setdefault(sp, set()).add((frozenset((K, W_)), u_))
gotM = {s: len(v) for s, v in sorted(mSol.items()) if s <= 24}
ok_x3 = all(mSol.get(s, set()) and len(mSol[s]) == c for s, c in PUB_M.items()) \
    and set(gotM.keys()) == set(PUB_M.keys())
check("X3 Σ1 解数/span == PUB_M (span<=24)", ok_x3, "得た %s" % gotM)

oSol = {}
for D_ in range(-UR, UR + 1):
    for u_ in range(1, UR + 1):
        v_ = D_ * D_ - u_ * u_ - 8
        if v_ % 8 or v_ <= 0:
            continue
        dd = int(round((v_ // 8) ** 0.5))
        for dd in (dd, dd + 1):
            if dd <= 0 or dd * dd != v_ // 8:
                continue
            if (4 * dd - D_ - u_) % 2:
                continue
            g_ = (4 * dd - D_ - u_) // 2
            odd = tuple(sorted((g_, g_ + u_)))
            if odd[0] == odd[1]:
                continue
            sp = max(4 * dd, g_ + u_) - min(0, g_)
            if sp > W:
                continue
            oSol.setdefault(sp, set()).add((D_, u_, dd))
# PUB_O はクラス数 (行反転鏡映で 2 クラス/解)。解数×2 と照合する。
gotO = {s: 2 * len(v) for s, v in sorted(oSol.items()) if s <= 24}
ok_x4 = all(oSol.get(s, set()) and 2 * len(oSol[s]) == c
            for s, c in PUB_O.items()) and set(gotO.keys()) == set(PUB_O.keys())
check("X4 Σ3 解数/span×2(鏡映クラス) == PUB_O (span<=24)", ok_x4, "得た %s" % gotO)

print()
print("=" * 60)
print("PASS: %d / FAIL: %d" % (len(PASS), len(FAIL)))
if FAIL:
    print("FAILED:", FAIL)
    sys.exit(1)
print("ALL PASS")
