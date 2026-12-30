#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_t4_slice.py — K8185 (CAPS j=4 スライスの完全決定) の機械検証。

fail-closed: 例外・不一致・違反はすべて即時 exit 1。
観察ゲート (G9c, G11) は ok 判定から除外 (違反があれば報告するが落とさない)。
標準ライブラリのみ。実行: python3 verify_t4_slice.py

内容:
  G1  engine 回帰 (D_gen/Fgen/Delta 定義、D4 = F4star(t) - 11、Delta4 Vandermonde 閉形式)
  G2  恒等式 (**) の j=4 インスタンス (Fgen = F4star, k=0..t)
  G3  正規化レベル g4(k) の交叉乗算恒等式 (k=1..t-1)
  G4  補題M (g4 の w 単調減少): A(m) 多項式恒等式・頂点不等式・離散掃引
  G5  補題A (境界 N=t(t-2) で g4<=0): S(k) 閉形式・S(t-1)・D(k) 端点・掃引
  G6  補題B (g4(t)|_{w=t} < 0): 閉形式・掃引
  G7  補題C (gamma(t) > 0 と C(3t-3,t-1)*gamma(t) > 11): 閉形式・有限直接・crude bound 定数
  G8  補題D (w=t-2 で g4(t-1) > 0): 閉形式・掃引
  G9  定理直接掃引: T4A (D4<0 <=> w>=t), T4B (LN <=> w>=t-1),
      T4C-forward (w>=t-1 => Delta4<0), 系T4D
  G9c [観察] T4C-converse (w<=t-2 => Delta4>=0)
  G10 K8184 (旧K8179) 回帰: D_t 行 w 単調減少・減少量>=4 / K8181 回帰: レベル恒等式
  G11 [観察] j=5 ティア帯構造 w_tier(5,t)=w for t in [w^2-5w+12, w^2-3w+7]
"""
import json
import sys
import time
from datetime import datetime, timezone
from fractions import Fraction
from math import comb

FAILURES = []
GATES = []


def gate(name, checks, failed, observation=False):
    status = "pass" if failed == 0 else ("observation-violation" if observation else "FAIL")
    GATES.append({"gate": name, "checks": checks, "failed": failed,
                  "status": status, "observation": observation})
    if failed > 0 and not observation:
        FAILURES.append(f"{name}: {failed} failures / {checks} checks")


def C(n, k):
    if k < 0 or n < 0 or k > n:
        return 0
    return comb(n, k)


# ---- engine (repo 規約: K8069/K8169) ----
def Fgen(j, t, w, k):
    N = t * (w - 1)
    return (2 * C(N - j, k) + (t - 1) * C(N - j, k - 1) + 2 * C(N - 1, k)
            - 4 * C(N - 3, k) + (t - j) * C(N - 1, k - 1) - 2 * (t - 1) * C(N - 3, k - 1))


def D_gen(j, t, w):
    N = t * (w - 1)
    return (2 * C(N - j, t) + (t - 1) * C(N - j, t - 1) + 2 * C(N - 1, t)
            - 4 * C(N - 3, t) + (t - j) * C(N - 1, t - 1)
            - 2 * (t - 1) * C(N - 3, t - 1) - j - 7)


def Delta(j, t, w):
    return sum(C(t, k) * Fgen(j, t, w, k) for k in range(0, t))


# ---- j=4 閉形式群 ----
def F4star(t, w, k):
    """恒等式 (**) の j=4 インスタンス。N = t(w-1)。"""
    N = t * (w - 1)
    return ((t - 3) * C(N - 4, k - 1) - (t - 2) * C(N - 3, k - 1)
            + (2 * t - 6) * C(N - 3, k - 2) + (t - 4) * C(N - 3, k - 3))


def D4_closed(t, w):
    """D4 = F4star(t) - 11 (K8181 定理LI: F(t) = D_j + j + 7 の j=4)。"""
    return F4star(t, w, t) - 11


def Delta4_vdm(t, w):
    """Delta4 の Vandermonde 閉形式。"""
    N = t * (w - 1)
    return ((t - 3) * (C(N + t - 4, t - 1) - C(N - 4, t - 1))
            - (t - 2) * (C(N + t - 3, t - 1) - C(N - 3, t - 1))
            + (2 * t - 6) * (C(N + t - 3, t - 2) - C(N - 3, t - 2))
            + (t - 4) * (C(N + t - 3, t - 3) - C(N - 3, t - 3)))


def g4(t, w, k):
    """正規化レベル g4(k) = F4(k)/C(N-3,k-1) (Fraction)。"""
    N = t * (w - 1)
    return (-1
            + Fraction((t - 3) * (k - 1) * (N + k - 5), (N - 3) * (N - k - 1))
            + Fraction((t - 4) * (k - 1) * (k - 2), (N - k - 1) * (N - k)))


# ---- 境界多項式 ----
def S(t_, k_):
    """補題A: g4(k)|_{N=t(t-2)} = -S(k)/[(t+1)(t^2-2t-k)(t^2-2t-k-1)]。"""
    return (k_**3 - k_**2 * t_**2 + 4 * k_**2 * t_ - k_**2 - k_ * t_**4
            + 2 * k_ * t_**3 + 6 * k_ * t_**2 - 14 * k_ * t_ - 6 * k_
            + t_**5 - 2 * t_**4 - 5 * t_**3 + 2 * t_**2 + 18 * t_ + 8)


def pC(t_):
    """補題C: gamma(t) = p(t)/(t(t-3)(t+1)(t^2-3t-1)) の分子。"""
    return t_**4 - 6 * t_**3 + 13 * t_**2 - 12 * t_ - 8


def hD(t_):
    """補題D: g4(t-1)|_{N=t(t-3)} = hD(t)/[(t^2-4t+1)(t^2-3t-3)(t^2-4t)] の分子。"""
    return t_**5 - 11 * t_**4 + 52 * t_**3 - 134 * t_**2 + 144 * t_ + 36


def main():
    t0 = time.time()
    # ---------- G1: engine 回帰 ----------
    n = f = 0
    for t in range(4, 31):
        for w in range(4, 35):
            n += 2
            if D_gen(4, t, w) != D4_closed(t, w):
                f += 1
            if Delta(4, t, w) != Delta4_vdm(t, w):
                f += 1
    gate("G1_engine_regression", n, f)

    # ---------- G2: 恒等式 (**) j=4 ----------
    n = f = 0
    for t in range(4, 31):
        for w in range(4, 35):
            for k in range(0, t + 1):
                n += 1
                if Fgen(4, t, w, k) != F4star(t, w, k):
                    f += 1
    gate("G2_identity_star_j4", n, f)

    # ---------- G3: g4 正規化恒等式 (交叉乗算) ----------
    n = f = 0
    for t in range(4, 26):
        for w in range(4, 28):
            N = t * (w - 1)
            for k in range(1, t):
                n += 1
                lhs = F4star(t, w, k) * (N - 3) * (N - k - 1) * (N - k)
                rhs = (C(N - 3, k - 1) * (-(N - 3) * (N - k - 1) * (N - k)
                                           + (t - 3) * (k - 1) * (N + k - 5) * (N - k)
                                           + (t - 4) * (k - 1) * (k - 2) * (N - 3)))
                if lhs != rhs:
                    f += 1
    gate("G3_g4_normalization", n, f)

    # ---------- G4: 補題M ----------
    n = f = 0
    # A(m) 恒等式: (m-3)(m-k-1) - (m+k-5)(2m-k-4) = -m^2+(10-2k)m+k^2+2k-17
    for t in range(4, 30):
        for k in range(2, t + 1):
            for m in range(3 * t, 3 * t + 40, 7):
                n += 1
                lhs = (m - 3) * (m - k - 1) - (m + k - 5) * (2 * m - k - 4)
                rhs = -m * m + (10 - 2 * k) * m + k * k + 2 * k - 17
                if lhs != rhs:
                    f += 1
    # 頂点の不等式: 5-k <= 3 <= 3t (m 軸), 3t-1 >= t (k 軸), A(3t)|k=t = -14t^2+32t-17 < 0
    for t in range(4, 60):
        n += 3
        if not (5 - 2 <= 3 <= 3 * t):
            f += 1
        if not (3 * t - 1 >= t):
            f += 1
        if not (-14 * t * t + 32 * t - 17 < 0):
            f += 1
    # T2 微分分子: -(2m-2k+1) < 0 for m-k >= 1
    for t in range(4, 20):
        for k in range(2, t + 1):
            n += 1
            if not (-(2 * (3 * t) - 2 * k + 1) < 0):
                f += 1
    # 離散単調性: g4(k, w+1) < g4(k, w) for k in [2,t]
    for t in range(4, 26):
        for k in range(2, t + 1):
            for w in range(4, 30):
                n += 1
                if not (g4(t, w + 1, k) < g4(t, w, k)):
                    f += 1
    gate("G4_lemma_M_monotone", n, f)

    # ---------- G5: 補題A ----------
    n = f = 0
    for t in range(4, 40):
        for k in range(2, t):
            n += 1
            # g4(k)|_{w=t-1} == -S(k)/[(t+1)(t^2-2t-k)(t^2-2t-k-1)]
            lhs = g4(t, t - 1, k)
            den = (t + 1) * (t * t - 2 * t - k) * (t * t - 2 * t - k - 1)
            if lhs != Fraction(-S(t, k), den):
                f += 1
    # S(t-1) = (t-3)(6t^2-13t-4) >= 0
    for t in range(4, 80):
        n += 2
        if S(t, t - 1) != (t - 3) * (6 * t * t - 13 * t - 4):
            f += 1
        if (t - 3) * (6 * t * t - 13 * t - 4) < 0:
            f += 1
    # D(k) = S(k+1)-S(k) は 3k^2 主係数の上に凸放物線、端点で <= 0
    for t in range(4, 80):
        for k in (2, t - 2):
            if k < 2 or k > t - 2:
                continue
            n += 1
            D = S(t, k + 1) - S(t, k)
            if D > 0:
                f += 1
    # D(2) = -(t+1)(t^3-3t^2+2t-8), D(t-2) = -t^4+20t^2-37t+4
    for t in range(4, 80):
        n += 2
        if S(t, 3) - S(t, 2) != -(t + 1) * (t**3 - 3 * t * t + 2 * t - 8):
            f += 1
        if S(t, t - 1) - S(t, t - 2) != -(t**4) + 20 * t * t - 37 * t + 4:
            f += 1
    # 直接掃引: S(k) >= 0 for 2<=k<=t-1
    for t in range(4, 60):
        for k in range(2, t):
            n += 1
            if S(t, k) < 0:
                f += 1
    gate("G5_lemma_A_boundary", n, f)

    # ---------- G6: 補題B ----------
    n = f = 0
    for t in range(4, 80):
        n += 2
        lhs = g4(t, t, t)
        rhs = Fraction(-(2 * t - 3) * (3 * t * t - 5 * t - 4),
                       t * (t * t - 2 * t - 1) * (t * t - t - 3))
        if lhs != rhs:
            f += 1
        if lhs >= 0:
            f += 1
    gate("G6_lemma_B", n, f)

    # ---------- G7: 補題C ----------
    n = f = 0
    for t in range(5, 80):
        n += 2
        lhs = g4(t, t - 1, t)
        rhs = Fraction(pC(t), t * (t - 3) * (t + 1) * (t * t - 3 * t - 1))
        if lhs != rhs:
            f += 1
        if lhs <= 0:
            f += 1
    # 有限直接: C(3t-3,t-1)*gamma(t) > 11 for t=5..11
    for t in range(5, 12):
        n += 1
        gam = Fraction(pC(t), t * (t - 3) * (t + 1) * (t * t - 3 * t - 1))
        if comb(3 * t - 3, t - 1) * gam <= 11:
            f += 1
    # crude bound 定数: p(12)/12^4 > 29/50, p/t^4 単調増加 (t>=5),
    # 分母 <= (13/12)t^5, 3^(t-1)*(348/650)/t > 11 at t=12
    n += 3
    if Fraction(pC(12), 12**4) <= Fraction(29, 50):
        f += 1
    mono_ok = all(pC(t) * (t + 1)**4 <= pC(t + 1) * t**4 for t in range(5, 200))
    if not mono_ok:
        f += 1
    if 3**11 * Fraction(348, 650) / 12 <= 11:
        f += 1
    # 補助: 有限差分 p(t+1)-p(t) = 4(t-1)^3 > 0 for t>=2 (p 単調増加)
    for t in range(5, 100):
        n += 1
        if pC(t + 1) - pC(t) != 4 * (t - 1) ** 3:
            f += 1
    gate("G7_lemma_C", n, f)

    # ---------- G8: 補題D ----------
    n = f = 0
    for t in range(6, 80):
        n += 2
        lhs = g4(t, t - 2, t - 1)
        rhs = Fraction(hD(t), (t * t - 4 * t + 1) * (t * t - 3 * t - 3) * (t * t - 4 * t))
        if lhs != rhs:
            f += 1
        if lhs <= 0:
            f += 1
    # hD(t) > 0: t=6..11 直接、t>=12 は hD(t) = t^4(t-11) + t^2(52t-134) + 144t + 36
    # (t>=12 で t^4(t-11) >= 20736 > 0 かつ t^2(52t-134) > 0 かつ 144t+36 > 0)
    for t in range(6, 120):
        n += 1
        if hD(t) <= 0:
            f += 1
    for t in range(6, 60):
        n += 1
        if hD(t) != t**4 * (t - 11) + t * t * (52 * t - 134) + 144 * t + 36:
            f += 1
    gate("G8_lemma_D", n, f)

    # ---------- G9: 定理直接掃引 ----------
    n = f = 0
    # T4A: D4 < 0 <=> w >= t
    for t in range(4, 60):
        for w in range(4, 120):
            n += 1
            if (D_gen(4, t, w) < 0) != (w >= t):
                f += 1
    # T4B: LN <=> w >= t-1
    for t in range(4, 60):
        for w in range(4, 120):
            n += 1
            ln = all(F4star(t, w, k) <= 0 for k in range(1, t))
            if ln != (w >= t - 1):
                f += 1
    # T4C-forward: w >= t-1 => Delta4 < 0
    for t in range(4, 50):
        for w in range(4, 100):
            n += 1
            if w >= t - 1 and Delta4_vdm(t, w) >= 0:
                f += 1
    # 系T4D: w >= t => D4 < 0 and Delta4 < 0
    for t in range(4, 50):
        for w in range(t, min(100, t + 50)):
            n += 1
            if not (D_gen(4, t, w) < 0 and Delta4_vdm(t, w) < 0):
                f += 1
    gate("G9_theorems_direct", n, f)

    # ---------- G9c [観察] T4C-converse ----------
    n = f = 0
    for t in range(4, 50):
        for w in range(4, 100):
            n += 1
            if w <= t - 2 and Delta4_vdm(t, w) < 0:
                f += 1
    gate("G9c_obs_T4C_converse", n, f, observation=True)

    # ---------- G10: K8184 (旧K8179) / K8181 回帰 ----------
    n = f = 0
    # 定理DM: D_t(w+1) < D_t(w), 減少量 >= 4
    for t in range(4, 26):
        for w in range(4, 40):
            n += 2
            d1, d0 = D_gen(t, t, w + 1), D_gen(t, t, w)
            if not (d1 < d0):
                f += 1
            if not (d0 - d1 >= 4):
                f += 1
    # K8181 定理LI: F(0)=0, F(1)=11-3j, F(t)=D_j+j+7, D_j(w+1) = sum C(t,k)F(k) - j - 7
    for t in range(4, 21):
        for j in range(4, min(t, 12) + 1):
            for w in range(4, 16):
                n += 4
                if Fgen(j, t, w, 0) != 0:
                    f += 1
                if Fgen(j, t, w, 1) != 11 - 3 * j:
                    f += 1
                if Fgen(j, t, w, t) != D_gen(j, t, w) + j + 7:
                    f += 1
                s = sum(C(t, k) * Fgen(j, t, w, k) for k in range(0, t + 1)) - j - 7
                if D_gen(j, t, w + 1) != s:
                    f += 1
    gate("G10_regressions_K8184_K8181", n, f)

    # ---------- G11 [観察] j=5 ティア帯構造 ----------
    n = f = 0
    for w in range(4, 12):
        lo, hi = w * w - 5 * w + 12, w * w - 3 * w + 7
        for t in range(8, 46):
            n += 1
            # w_tier(5,t) = min w' with D_gen(5,t,w')<0
            wt = next((x for x in range(4, 60) if D_gen(5, t, x) < 0), None)
            expect = w if lo <= t <= hi else None
            # 带外は別の値になるので、带内のみ厳密検証
            if lo <= t <= hi and wt != w:
                f += 1
    gate("G11_obs_j5_band", n, f, observation=True)

    elapsed = time.time() - t0
    ok = len(FAILURES) == 0
    report = {
        "status": "pass" if ok else "fail",
        "item": "K8185",
        "title": "CAPS j=4 slice complete determination (T4A/T4B/T4C-forward/T4D)",
        "verified_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "elapsed_seconds": round(elapsed, 1),
        "gates": GATES,
        "epistemic": {
            "universal": ["T4A (D4<0 iff w>=t)", "T4B (LN iff w>=t-1)",
                          "T4C-forward (w>=t-1 => Delta4<0)", "T4D corollary",
                          "lemmas M/A/B/C/D (hand proofs, machine cross-checked)"],
            "conjecture": ["T4C-converse (w<=t-2 => Delta4>=0): finite scan only, G9c observation gate"],
            "observation": ["j=5 tier band structure (G11)"],
            "disclosure": "11x11 empty-board status UNKNOWN (verdicts not consumed). "
                          "WIN/LOSS judgments are chain-owner's prerogative. "
                          "check.py/build.py not run (PC unreachable, scheduled task). "
                          "No claims on game outcomes or w=3.",
        },
    }
    print(json.dumps(report, ensure_ascii=False, indent=1))
    if not ok:
        print("FAILURES:", FAILURES, file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
