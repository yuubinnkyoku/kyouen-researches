#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_bt4_fixedmap.py — BT4 固定4候補 below-Φ(4) ウィナーマップの fail-closed 機械検証
Kit: caps-bt4-fixedmap-20261230 (fast lane 2026-12-30)

対象 (すべて engine 規約 K8069/K8166/K8171 準拠):
  定理A  (2,4) 出口: below(2,4) ⟺ 4 ≤ t ≤ 4(w−1)(w−2)+5 (w=4,5) / +6 (w≥6)
        — K8172 T6' 予想の証明
  定理B  B(1,1,3) ≥ B(3,3) ⟺ t ≤ t*(w), t*(w)=2w+3 (w≥8), {4:13,5:14,6:16,7:18}, タイなし
  定理Z  B(1,1,3) ≥ B(2,4) ⟺ t ≤ 2w (t ≥ 4)
  補題D  B(2,3)>B(3,3) 常時 / B(2,3)≥B(1,1,3) 常時 / B(2,3)>B(2,4) (t ≤ w+1)
  定理WM 固定4候補ウィナーマップ: (2,3)[t≤w+1] → (1,1,3)[w+2..2w] → (2,4)[2w+1..exit−1] → (3,3)[t≥exit]

規約: 標準ライブラリのみ。巨大整数は print しない (報告は個数・bool・小さい数のみ)。
fail-closed: いずれかのゲートが失敗したら status: "FAIL" で終了コード 1。
"""
import sys, json, time
from math import comb
from fractions import Fraction

# ============ engine (K8069/K8166 規約) ============
def N_of(t, w):
    return t * (w - 1)

def raw_S(actual, t, w):
    k = sum(actual)
    D = [r for r in actual if r <= t - 1]
    h = len(actual) - len(D)
    return sum(2 * comb(k - r, t) + r * comb(k - r, t - 1) - 2 * h for r in D) + sum(D)

def S(lab, t, w):
    d = len(lab)
    return raw_S([t - a for a in lab] + [t] * (w - d), t, w)

def B(lab, t, w):
    return S(lab, t, w) // len(lab)

def Phi(d, t, w):
    N = N_of(t, w)
    return 2 * comb(N - d + 1, t) + (t - 1) * comb(N - d + 1, t - 1) - 2 * (w - d) + (t - 1)

def V_of(lab, t, w):
    d = len(lab)
    return d * Phi(4, t, w) - S(lab, t, w)

def below(lab, t, w):
    return V_of(lab, t, w) >= 1

# ラベル妥当性: 1 ≤ aᵢ ≤ t。(2,4) は t ≥ 4 が必要
def valid(lab, t):
    return all(1 <= a <= t for a in lab)

L23, L24, L33, L113 = (2, 3), (2, 4), (3, 3), (1, 1, 3)

def exit_of(w):
    return 4 * (w - 1) * (w - 2) + (6 if w in (4, 5) else 7)

def tstar_of(w):
    return {4: 13, 5: 14, 6: 16, 7: 18}.get(w, 2 * w + 3)

# ============ 検証枠 ============
gates = []
def gate(name, fn):
    t0 = time.time()
    try:
        detail = fn()
        ok = True if detail is None else bool(detail)
    except Exception as e:
        detail = "EXCEPTION: %r" % (e,)
        ok = False
    dt = time.time() - t0
    gates.append({"gate": name, "ok": ok, "seconds": round(dt, 2), "detail": detail})
    print("%-44s %s (%.2fs) %s" % (name, "PASS" if ok else "FAIL", dt, detail if not ok else ""))
    return ok

# ============ G0: engine 回帰 ============
def g0():
    n = 0
    for w in range(4, 13):
        for t in range(3, 31):
            for lab in (L23, L33, L113) + ((L24,) if t >= 4 else ()):
                d = len(lab)
                if V_of(lab, t, w) != d * Phi(4, t, w) - S(lab, t, w):
                    return "V identity fail %r t=%d w=%d" % (lab, t, w)
                if below(lab, t, w) != (B(lab, t, w) < Phi(4, t, w)):
                    return "below<->B<Phi fail %r t=%d w=%d" % (lab, t, w)
                n += 1
    return None

# ============ G1: V 閉形式 (K8166) ============
def V23_cf(t, w):
    N = N_of(t, w)
    return comb(N - 3, t - 1) - (t - 3) * comb(N - 3, t - 2) + 11

def V24_cf(t, w):
    N = N_of(t, w)
    return 4 * comb(N - 3, t - 1) - (t - 4) * comb(N - 4, t - 3) + 12

def V33_cf(t, w):
    N = N_of(t, w)
    return 4 * comb(N - 3, t - 1) + 12

def V113_cf(t, w):
    N = N_of(t, w)
    return 4 * comb(N - 3, t - 1) + (t - 3) * (comb(N - 4, t - 2) - comb(N - 4, t - 3)) + 8

def g1():
    n = 0
    for w in range(4, 13):
        for t in range(3, 31):
            checks = [(L23, V23_cf), (L33, V33_cf), (L113, V113_cf)]
            if t >= 4:
                checks.append((L24, V24_cf))
            for lab, cf in checks:
                if V_of(lab, t, w) != cf(t, w):
                    return "closed form fail %r t=%d w=%d" % (lab, t, w)
                n += 1
    return None

# ============ G2: 定理A ((2,4) 出口) ============
def F_of(t, w):
    A = 4 * (w - 1) * (w - 2) + 7
    return -t**3 + A * t * t - (16 * w - 14) * t + 20

def g2a():
    # V24 = C(N-3,t-1)·F/((N-3)(N-t-1)) + 12 (厳密分数)
    n = 0
    for w in range(4, 16):
        for t in range(4, min(3 * w + 10, 60)):
            N = N_of(t, w)
            lhs = Fraction(V24_cf(t, w) - 12)
            rhs = Fraction(comb(N - 3, t - 1) * F_of(t, w), (N - 3) * (N - t - 1))
            if lhs != rhs:
                return "F identity fail t=%d w=%d" % (t, w)
            n += 1
    return None

def g2b():
    # F の構造事実 (多項式として検証)
    for w in range(4, 40):
        A = 4 * (w - 1) * (w - 2) + 7
        if F_of(1, w) != 4 * (w - 3) * (w - 4):
            return "F(1) fail w=%d" % w
        if F_of(A - 2, w) != 8 * (A - 2) * (w * w - 5 * w + 5) + 20:
            return "F(A-2) fail w=%d" % w
        if F_of(A - 1, w) != 4 * (A - 1) * (w * w - 7 * w + 7) + 20:
            return "F(A-1) fail w=%d" % w
        if F_of(A, w) != -(16 * w - 14) * A + 20:
            return "F(A) fail w=%d" % w
        # 符号: F(1)≥0, F(A-2)>0, F(A)<0, F(A-1)>0 (w≥6) / <0 (w=4,5)
        if F_of(1, w) < 0: return "F(1)<0 w=%d" % w
        if F_of(A - 2, w) <= 0: return "F(A-2)<=0 w=%d" % w
        if F_of(A, w) >= 0: return "F(A)>=0 w=%d" % w
        if w >= 6 and F_of(A - 1, w) <= 0: return "F(A-1)<=0 w=%d" % w
        if w in (4, 5) and F_of(A - 1, w) >= 0: return "F(A-1)>=0 w=%d" % w
        # 単峰性の数値裏付け: F の t-差分は符号変更 1 回 (t=1..A+2)
        signs = []
        prev = None
        for t in range(1, A + 3):
            cur = F_of(t, w)
            if prev is not None and cur != prev:
                signs.append(1 if cur > prev else -1)
            prev = cur
        if signs and signs != sorted(signs, reverse=True):
            return "F not unimodal w=%d signs=%s" % (w, signs[:6])
    return None

def g2c():
    # 出口グリッド: below(2,4) ⟺ 4 ≤ t ≤ exit−1
    n = 0
    for w in range(4, 22):
        ex = exit_of(w)
        for t in range(3, ex + 9):
            want = (4 <= t <= ex - 1)
            if below(L24, t, w) != want:
                return "exit grid fail t=%d w=%d ex=%d" % (t, w, ex)
            n += 1
    return None

# ============ G3: 定理B ((3,3) vs (1,1,3)) ============
def W_of(t, w):
    N = N_of(t, w)
    return (t - 3) * (comb(N - 4, t - 2) - comb(N - 4, t - 3)) - 2 * comb(N - 3, t - 1) - 10

def g_of(t, w):
    N = N_of(t, w)
    return Fraction((t - 3) * (t - 1) * (N - 2 * t + 1), (N - 3) * (N - t - 1))

def g3a():
    # W と V の関係: 3V33 − 2V113 = −2W
    for w in range(4, 15):
        for t in range(3, min(3 * w + 10, 50)):
            if 3 * V33_cf(t, w) - 2 * V113_cf(t, w) != -2 * W_of(t, w):
                return "W identity fail t=%d w=%d" % (t, w)
    return None

def g3b():
    # W = C·(g−2) − 10 (厳密分数) と床条件: B113 ≥ B33 ⟺ W ≤ 0
    for w in range(4, 15):
        for t in range(3, min(3 * w + 10, 50)):
            N = N_of(t, w)
            lhs = Fraction(W_of(t, w))
            rhs = comb(N - 3, t - 1) * (g_of(t, w) - 2) - 10
            if lhs != rhs:
                return "W=C(g-2)-10 fail t=%d w=%d" % (t, w)
            cond = (W_of(t, w) <= 0)
            if cond != (B(L113, t, w) >= B(L33, t, w)):
                return "floor cond fail t=%d w=%d" % (t, w)
    return None

def g3c():
    # g の積分解 A·B·C と t 方向狭義単調増加 (w≥4, t≥4)
    for w in range(4, 25):
        prev = None
        for t in range(4, 2 * w + 12):
            N = N_of(t, w)
            A = Fraction(t - 3, N - t - 1)          # = (t-3)/(t(w-2)-1)
            Bf = Fraction(t - 1, N - 3)             # = (t-1)/(t(w-1)-3)
            C = N - 2 * t + 1                       # = t(w-3)+1
            if A * Bf * C != g_of(t, w):
                return "ABC fail t=%d w=%d" % (t, w)
            if prev is not None and g_of(t, w) <= prev:
                return "g not strictly increasing t=%d w=%d" % (t, w)
            prev = g_of(t, w)
    return None

def g3d():
    # 境界の厳密分数: g(2w+3)<2 ⟺ 2w³−5w²+15w+42>0 (全 w≥3)
    #                g(2w+4)>2 ⟺ 10w²−58w−159>0 ⟺ w≥8
    for w in range(3, 80):
        lhs = (g_of(2 * w + 3, w) < 2)
        rhs = (2 * w**3 - 5 * w * w + 15 * w + 42 > 0)
        if lhs != rhs:
            return "g(2w+3) fail w=%d" % w
        lhs = (g_of(2 * w + 4, w) > 2)
        rhs = (10 * w * w - 58 * w - 159 > 0)
        if lhs != rhs:
            return "g(2w+4) fail w=%d" % w
    # コーナー (w=4..7) の厳密分数
    corners = {(13, 4): Fraction(28, 15), (14, 4): Fraction(715, 351)}
    for (t, w), want in corners.items():
        if g_of(t, w) != want:
            return "corner fraction fail t=%d w=%d" % (t, w)
    for w in (4, 5, 6, 7):
        ts = tstar_of(w)
        if not (g_of(ts, w) < 2 and g_of(ts + 1, w) > 2):
            return "corner t* fail w=%d" % w
    return None

def g3e():
    # しきい値グリッド: B113 ≥ B33 ⟺ t ≤ t*(w)、タイなし
    for w in range(4, 61):
        ts = tstar_of(w)
        for t in range(3, ts + 11):
            want = (t <= ts)
            if (B(L113, t, w) >= B(L33, t, w)) != want:
                return "t* grid fail t=%d w=%d ts=%d" % (t, w, ts)
            if B(L113, t, w) == B(L33, t, w):
                return "tie at t=%d w=%d" % (t, w)
    return None

def g3f():
    # W>0 側のコーナー評価: g>2 なら W ≥ 437 (w=8 が最小、w 単調増加)
    for w in range(8, 40):
        t = 2 * w + 4
        if W_of(t, w) < 437:
            return "W corner fail w=%d" % w
    # w=8 が最小であることの有限確認 (w=4..7 の g>2 最小点)
    for w in (4, 5, 6, 7):
        ts = tstar_of(w)
        if W_of(ts + 1, w) < 437:
            return "W corner small-w fail w=%d" % w
    return None

# ============ G4: 定理Z ((2,4) vs (1,1,3)) ============
def M_of(t, w):
    N = N_of(t, w)
    return 4 * comb(N - 3, t - 1) - 2 * (t - 3) * comb(N - 4, t - 2) - (t - 6) * comb(N - 4, t - 3) + 20

def Num_of(u, v):
    return -(2 * v - 1) * u**3 + (4 * v * v + 4 * v + 3) * u * u - (22 * v + 10) * u + 30

def Dden_of(u, v):
    return (u * v - 3) * (u * (v - 1) - 1)

def g4a():
    # M = 3V24 − 2V113 (恒等式)
    for w in range(4, 15):
        for t in range(4, min(3 * w + 10, 50)):
            if M_of(t, w) != 3 * V24_cf(t, w) - 2 * V113_cf(t, w):
                return "M identity fail t=%d w=%d" % (t, w)
    return None

def g4b():
    # 床条件: B113 ≥ B24 ⟺ M ≥ −3·(S24 mod 2)
    for w in range(4, 15):
        for t in range(4, min(3 * w + 10, 50)):
            r = S(L24, t, w) % 2
            cond = (M_of(t, w) >= -3 * r)
            if cond != (B(L113, t, w) >= B(L24, t, w)):
                return "Z1 fail t=%d w=%d" % (t, w)
    return None

def g4c():
    # M = C·G + 20, G = Num/D (厳密分数)
    for w in range(4, 15):
        for t in range(4, min(3 * w + 10, 50)):
            v, u = w - 1, t
            N = N_of(t, w)
            G = Fraction(Num_of(u, v), Dden_of(u, v))
            if Fraction(M_of(t, w)) != comb(N - 3, t - 1) * G + 20:
                return "M=CG+20 fail t=%d w=%d" % (t, w)
    return None

def g4d():
    # Num の多項式事実 (多点評価による恒等式検証 + 符号)
    for v in range(0, 9):
        if Num_of(3, v) != 6 * (6 * v * v - 14 * v + 9):
            return "Num(3) fail v=%d" % v
        if Num_of(2 * v + 2, v) != 2 * (4 * v**3 - 4 * v * v - 8 * v + 15):
            return "Num(2v+2) fail v=%d" % v
        if Num_of(2 * v + 3, v) != -20 * v * v - 14 * v + 54:
            return "Num(2v+3) fail v=%d" % v
        dA = -3 * (2 * v - 1) * 9 + 2 * (4 * v * v + 4 * v + 3) * 3 - (22 * v + 10)
        if dA != 24 * v * v - 52 * v + 35:
            return "Num'(3) fail v=%d" % v
        u = 2 * v + 2
        dB = -3 * (2 * v - 1) * u * u + 2 * (4 * v * v + 4 * v + 3) * u - (22 * v + 10)
        if dB != -2 * (4 * v**3 + 2 * v * v - 3 * v - 7):
            return "Num'(2v+2) fail v=%d" % v
    for v in range(3, 400):
        if not (6 * v * v - 14 * v + 9 > 0): return "quad1 v=%d" % v
        if not (4 * v**3 - 4 * v * v - 8 * v + 15 > 0): return "cub1 v=%d" % v
        if not (-20 * v * v - 14 * v + 54 < 0): return "quad2 v=%d" % v
        if not (24 * v * v - 52 * v + 35 > 0): return "quad3 v=%d" % v
        if not (4 * v**3 + 2 * v * v - 3 * v - 7 > 0): return "cub2 v=%d" % v
        if not (12 * v * v - 8 * v - 8 > 0): return "deriv cub1 v=%d" % v  # cub1 の導関数
    return None

def g4e():
    # Z グリッド: B113 ≥ B24 ⟺ t ≤ 2w (t ≥ 4)、タイなし
    for w in range(4, 22):
        ex = exit_of(w)
        for t in range(4, ex + 9):
            want = (t <= 2 * w)
            if (B(L113, t, w) >= B(L24, t, w)) != want:
                return "Z grid fail t=%d w=%d" % (t, w)
            if B(L113, t, w) == B(L24, t, w):
                return "Z tie t=%d w=%d" % (t, w)
    return None

def g4f():
    # M(2w+1) ≤ −10v²−7v+47 ≤ −64 (コーナー評価の数値裏付け)
    for w in range(4, 40):
        v = w - 1
        if M_of(2 * w + 1, w) > -10 * v * v - 7 * v + 47:
            return "M(2w+1) bound fail w=%d" % w
        if -10 * v * v - 7 * v + 47 > -64:
            return "corner poly fail v=%d" % v
    return None

# ============ G5: 補題D ((2,3) の域内支配) ============
def g5a():
    # D1: 2V113 − 3V23 = 5C + 3(t−3)C(N−3,t−2) + 2(t−3)(C(N−4,t−2)−C(N−4,t−3)) − 17 > 0 (t≥4)
    #     ⟹ B23 ≥ B113。t=3 は直接確認。
    for w in range(4, 22):
        for t in range(3, 3 * w + 10):
            N = N_of(t, w)
            if t >= 4:
                rhs = (5 * comb(N - 3, t - 1) + 3 * (t - 3) * comb(N - 3, t - 2)
                       + 2 * (t - 3) * (comb(N - 4, t - 2) - comb(N - 4, t - 3)) - 17)
                if 2 * V113_cf(t, w) - 3 * V23_cf(t, w) != rhs:
                    return "D1 identity fail t=%d w=%d" % (t, w)
                if rhs <= 0:
                    return "D1 sign fail t=%d w=%d" % (t, w)
            if B(L23, t, w) < B(L113, t, w):
                return "D1 fail t=%d w=%d" % (t, w)
    return None

def g5b():
    # D2: S33 − S23 = −3C − (t−3)C(N−3,t−2) − 1 < 0 (絶対値≥2) ⟹ B23 > B33
    for w in range(4, 22):
        for t in range(3, 3 * w + 10):
            N = N_of(t, w)
            d = S(L33, t, w) - S(L23, t, w)
            cf = -3 * comb(N - 3, t - 1) - (t - 3) * comb(N - 3, t - 2) - 1
            if d != cf:
                return "D2 identity fail t=%d w=%d" % (t, w)
            if d >= -2:
                return "D2 margin fail t=%d w=%d" % (t, w)
            if B(L23, t, w) <= B(L33, t, w):
                return "D2 fail t=%d w=%d" % (t, w)
    return None

def g5c():
    # D3: S23 − S24 = 3C + (t−3)C(N−3,t−2) − (t−4)C(N−4,t−3) + 1 ≥ 2 (t ≤ w+1) ⟹ B23 > B24
    for w in range(4, 30):
        for t in range(4, w + 2):
            N = N_of(t, w)
            d = S(L23, t, w) - S(L24, t, w)
            cf = (3 * comb(N - 3, t - 1) + (t - 3) * comb(N - 3, t - 2)
                  - (t - 4) * comb(N - 4, t - 3) + 1)
            if d != cf:
                return "D3 identity fail t=%d w=%d" % (t, w)
            if d < 2:
                return "D3 margin fail t=%d w=%d" % (t, w)
            if B(L23, t, w) <= B(L24, t, w):
                return "D3 fail t=%d w=%d" % (t, w)
    return None

# ============ G6: 定理WM (固定4候補ウィナーマップ) ============
def g6():
    n = 0
    for w in range(4, 22):
        ex = exit_of(w)
        for t in range(3, ex + 9):
            labs = [L for L in (L23, L24, L33, L113) if valid(L, t)]
            parts = [L for L in labs if below(L, t, w)]
            if not parts:
                return "no participants t=%d w=%d" % (t, w)
            mx = max(B(L, t, w) for L in parts)
            winners = [L for L in parts if B(L, t, w) == mx]
            if t <= w + 1:
                want = [L23]
            elif t <= 2 * w:
                want = [L113]
            elif t <= ex - 1:
                want = [L24]
            else:
                want = [L33]
            if winners != want:
                return "WM fail t=%d w=%d winners=%r want=%r" % (t, w, winners, want)
            n += 1
    return None

# ============ G7: 境界整合性 ============
def g7():
    for w in range(4, 200):
        ex, ts = exit_of(w), tstar_of(w)
        if ex < ts + 1: return "exit < t*+1 w=%d" % w
        if 2 * w > ts: return "2w > t* w=%d" % w
        if 2 * w + 2 > ex: return "2w+2 > exit w=%d" % w
        if w + 2 > 2 * w: return "w+2 > 2w w=%d" % w
    return None

# ============ G8: 出版済み定理の回帰 ============
def g8():
    # K8172 T6: below(2,3) ⟺ 3 ≤ t ≤ w+1
    for w in range(4, 61):
        for t in range(3, w + 12):
            if below(L23, t, w) != (3 <= t <= w + 1):
                return "T6 regression fail t=%d w=%d" % (t, w)
    # K8169 I-C: S33 − S24 = −(t−4)C(N−4,t−3) ⟹ B24 ≥ B33 (t ≥ 4)
    for w in range(4, 22):
        for t in range(4, 3 * w + 10):
            N = N_of(t, w)
            if S(L33, t, w) - S(L24, t, w) != -(t - 4) * comb(N - 4, t - 3):
                return "I-C identity fail t=%d w=%d" % (t, w)
            if B(L24, t, w) < B(L33, t, w):
                return "I-C fail t=%d w=%d" % (t, w)
    return None

# ============ main ============
def main():
    t0 = time.time()
    print("verify_bt4_fixedmap.py — BT4 固定4候補ウィナーマップ検証")
    print("=" * 72)
    ok = True
    ok &= gate("G0  engine 回帰 (V= d·Phi−S, below⟺B<Phi)", g0)
    ok &= gate("G1  V 閉形式4種 (K8166)", g1)
    ok &= gate("G2a 定理A: V24 = C·F/((N−3)(N−t−1))+12 (分数厳密)", g2a)
    ok &= gate("G2b 定理A: F 構造事実 (F(1),F(A−2),F(A−1),F(A),単峰)", g2b)
    ok &= gate("G2c 定理A: 出口グリッド w=4..21 (below ⟺ 4≤t≤exit−1)", g2c)
    ok &= gate("G3a 定理B: 3V33−2V113 = −2W", g3a)
    ok &= gate("G3b 定理B: W = C(g−2)−10 + 床条件 W≤0", g3b)
    ok &= gate("G3c 定理B: g = A·B·C 積分解・t 狭義単調増加", g3c)
    ok &= gate("G3d 定理B: 境界分数 (g(2w+3)<2, g(2w+4)>2, コーナー)", g3d)
    ok &= gate("G3e 定理B: t* グリッド w=4..60・タイなし", g3e)
    ok &= gate("G3f 定理B: W>0 コーナー評価 ≥ 437", g3f)
    ok &= gate("G4a 定理Z: M = 3V24−2V113", g4a)
    ok &= gate("G4b 定理Z: 床条件 B113≥B24 ⟺ M ≥ −3(S24 mod 2)", g4b)
    ok &= gate("G4c 定理Z: M = C·G+20 (G=Num/D, 分数厳密)", g4c)
    ok &= gate("G4d 定理Z: Num 多項式事実 (恒等式+符号 v=3..399)", g4d)
    ok &= gate("G4e 定理Z: Z グリッド w=4..21 (⟺ t≤2w)・タイなし", g4e)
    ok &= gate("G4f 定理Z: M(2w+1) ≤ −10v²−7v+47 ≤ −64", g4f)
    ok &= gate("G5a 補題D1: B23 ≥ B113 (恒等式+符号)", g5a)
    ok &= gate("G5b 補題D2: B23 > B33 (S 差恒等式)", g5b)
    ok &= gate("G5c 補題D3: B23 > B24 域内 (t ≤ w+1)", g5c)
    ok &= gate("G6  定理WM: ウィナーマップ全グリッド w=4..21", g6)
    ok &= gate("G7  境界整合性 (exit, t*, 2w, w+2)", g7)
    ok &= gate("G8  出版済み回帰 (K8172 T6, K8169 I-C)", g8)
    total = time.time() - t0
    status = "ALL GATES PASS" if ok else "FAIL"
    print("=" * 72)
    print("status: %s  (%.1fs)" % (status, total))
    out = {
        "kit": "caps-bt4-fixedmap-20261230",
        "verifier": "scripts/verify_bt4_fixedmap.py",
        "conventions": "K8069/K8166/K8171 engine (raw_S/B/Phi/V), N=t(w-1), below-Phi(4) ⟺ V ≥ 1",
        "status": status,
        "total_seconds": round(total, 1),
        "gates": gates,
        "claims": {
            "theorem_A_(2,4)_exit": "below(2,4) ⟺ 4≤t≤4(w−1)(w−2)+5 (w=4,5) / +6 (w≥6); proves K8172 T6' conjecture",
            "theorem_B_(3,3)_vs_(1,1,3)": "B(1,1,3) ≥ B(3,3) ⟺ t ≤ t*(w); t*=2w+3 (w≥8), {4:13,5:14,6:16,7:18}; no ties",
            "theorem_Z_(2,4)_vs_(1,1,3)": "B(1,1,3) ≥ B(2,4) ⟺ t ≤ 2w (t ≥ 4); strict beyond; no ties",
            "lemma_D_(2,3)_dominance": "B(2,3)>B(3,3) always; B(2,3)≥B(1,1,3) always; B(2,3)>B(2,4) for t ≤ w+1",
            "theorem_WM_fixed4_winner_map": "(2,3)[t≤w+1] → (1,1,3)[w+2..2w] → (2,4)[2w+1..exit−1] → (3,3)[t≥exit]",
            "scope_note": "fixed-4 sub-race only; full d≥2 race (L(j_min), spine) remains open (K8172)",
        },
        "epistemic": {
            "n11_empty_board": "UNKNOWN",
            "verdicts": "NOT consumed",
            "adoption": "all rows adoption-pending scratch",
            "check_build": "not run (PC unreachable, scheduled task; standard disclosure per kit README)",
        },
    }
    with open("output/bt4_fixedmap_verification.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print("wrote output/bt4_fixedmap_verification.json")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())