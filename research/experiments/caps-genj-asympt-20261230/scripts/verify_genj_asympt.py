#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
K8186 検証器: 正規化レベル g_j(k) の漸近展開と j>=6 での w 単調性崩壊

対象 (K8186-caps-genj-asympt.md):
  補題N0  正規化積比恒等式 (g_j(k) の積比形式、Fgen と独立実装)
  定理N1  漸近展開 g_j(k) = (11-3j) + (5-j)(k-1)(t-j+1)/N + O(1/N^2)
  定理N2  j>=6 で g_j(k) は w について単調非増でない (有限証人)
  定理N3  j=5: g_5(1)=g_5(2)=-4 (恒等)、k>=3 は c2=4(k-2)(k-1)(t-4)>0 で上から接近
  系N4    任意の j>=4, t>=j で十分大きな w において D_j(t,w) < 0
  予想N5  D_5(t,w) < 0 <=> t <= w^2-3w+7+[w>=8]  (有限掃引)
  観察N6  j=6,7 の楔構造: D_j(t,w) >= 0 <=> t >= tau_j(w) (有限掃引)
  観察N7  j=5 の w 単調性: 掃引範囲で違反 0

前提: Fgen は K8185 で総当たりゲーム値と照合済みのレベル公式
       F^{(j)}(k) = 2C(N-j,k)+(t-1)C(N-j,k-1)+2C(N-1,k)-4C(N-3,k)
                    +(t-j)C(N-1,k-1)-2(t-1)C(N-3,k-1),  N=t(w-1)
全チェック厳密 (標準ライブラリのみ、Fraction/整数演算、丸めなし)。
"""
import json
import sys
import time
from fractions import Fraction
from math import comb

def C(n, r):
    if r < 0 or n < 0 or r > n:
        return 0
    return comb(n, r)

def Fgen(j, t, w, k):
    """K8185 で総当たり照合済みのレベル公式 F^{(j)}(k)。"""
    N = t * (w - 1)
    return (2 * C(N - j, k) + (t - 1) * C(N - j, k - 1) + 2 * C(N - 1, k)
            - 4 * C(N - 3, k) + (t - j) * C(N - 1, k - 1)
            - 2 * (t - 1) * C(N - 3, k - 1))

def g_dir(j, t, w, k):
    """定義どおりの正規化レベル g_j(k) = F^{(j)}(k)/C(N-3,k-1)。"""
    N = t * (w - 1)
    assert N - 3 >= k - 1, (j, t, w, k)
    return Fraction(Fgen(j, t, w, k), C(N - 3, k - 1))

def gsymN(j, t, N, k):
    """補題N0: 積比形式 (Fgen と独立な実装)。任意の N で評価可。

    C(a,r)/C(b,r) = prod_{i=0}^{b-a-1} (a-r+1+i)/(a+1+i) を使用:
      s_j  = C(N-j,k-1)/C(N-3,k-1)   (j-3 因子)
      r_jk = C(N-j,k)/C(N-3,k-1)     = (N-j-k+1)/k * s_j
      s2   = C(N-1,k-1)/C(N-3,k-1)   = (N-1)(N-2)/((N-k-1)(N-k))
      r_t  = C(N-1,k)/C(N-3,k-1)     = (N-k)/k * s2
      q3   = C(N-3,k)/C(N-3,k-1)     = (N-k-2)/k
    """
    s_j = Fraction(1)
    for i in range(j - 3):
        s_j *= Fraction(N - j - k + 2 + i, N - j + 1 + i)
    r_jk = Fraction(N - j - k + 1, k) * s_j
    s2 = Fraction((N - 1) * (N - 2), (N - k - 1) * (N - k))
    r_t = Fraction(N - k, k) * s2
    q3 = Fraction(N - k - 2, k)
    return 2 * r_jk + (t - 1) * s_j + 2 * r_t - 4 * q3 + (t - j) * s2 - 2 * (t - 1)

def D(j, t, w):
    """D_j(t,w) = F^{(j)}(t) - (j+7)  (K8185 と同じ定義)。"""
    return Fgen(j, t, w, t) - (j + 7)

results = []
def record(cid, desc, n, failures, details=None):
    results.append({
        "id": cid, "desc": desc, "n_checks": n,
        "failures": failures, "pass": failures == 0,
        **({"details": details} if details else {}),
    })
    print(f"[{cid}] {'PASS' if failures == 0 else 'FAIL'} n={n} failures={failures} {desc}")

def main():
    t0 = time.time()
    random_state = None  # 決定的グリッドのみ使用

    # ---- G1: 補題N0 恒等式: gsymN(N=t(w-1)) == g_dir, 厳密一致 ----
    n = 0; fails = 0
    for j in range(4, 13):
        for t in range(j, 26):
            for w in range(4, 13):
                N = t * (w - 1)
                for k in range(1, t + 1):
                    if N - 3 < k - 1 or N - j < k:
                        continue
                    n += 1
                    if gsymN(j, t, N, k) != g_dir(j, t, w, k):
                        fails += 1
    record("G1", "補題N0: gsymN == Fgen/C(N-3,k-1) (j=4..12)", n, fails)

    # ---- G2: 定理N1: c1 = (5-j)(k-1)(t-j+1) (大Nで O(1/N) 残差) ----
    n = 0; fails = 0
    for j in range(4, 13):
        for t in range(j, 31):
            for k in set([1, 2, 3, t // 2, t - 1, t]):
                if k < 1 or k > t:
                    continue
                c1 = (5 - j) * (k - 1) * (t - j + 1)
                for N in (10**8, 10**9):
                    if N - j < k:
                        continue
                    n += 1
                    R = N * (gsymN(j, t, N, k) - (11 - 3 * j)) - c1
                    if abs(R) > Fraction(1, 2):
                        fails += 1
    record("G2", "定理N1: N*(g-(11-3j)) -> (5-j)(k-1)(t-j+1), |残差|<1/2 at N=1e8,1e9", n, fails)

    # ---- G3: 定理N3(1): g_5(1) = g_5(2) = -4 (恒等) ----
    n = 0; fails = 0
    for t in range(5, 41):
        for w in range(4, 31):
            N = t * (w - 1)
            if N - 5 < 2:
                continue
            n += 2
            if g_dir(5, t, w, 1) != -4:
                fails += 1
            if g_dir(5, t, w, 2) != -4:
                fails += 1
    record("G3", "定理N3: g_5(1)=g_5(2)=-4 恒等 (t<=40, w<=30)", n, fails)

    # ---- G4: 観察N7: j=5 の w 単調非増 (掃引違反 0) ----
    n = 0; fails = 0
    for t in range(5, 36):
        for k in range(1, t + 1):
            prev = None
            for w in range(4, 80):
                N = t * (w - 1)
                if N - 3 < k - 1 or N - 5 < k:
                    continue
                v = g_dir(5, t, w, k)
                if prev is not None and v > prev:
                    fails += 1
                prev = v
                n += 1
    record("G4", "観察N7: j=5 g_5(k) の w 単調非増 (t<=35, w<=79)", n, fails)

    # ---- G5: 定理N2 の有限証人: j>=6, k=t で単調性違反が存在 ----
    n = 0; fails = 0
    witnesses = {}
    for j in range(6, 13):
        for t in range(j, 21):
            prev = None; wit = None
            for w in range(4, 80):
                v = g_dir(j, t, w, t)
                if prev is not None and v > prev and wit is None:
                    wit = w - 1  # w-1 -> w で増加
                prev = v
            n += 1
            if wit is None:
                fails += 1
            else:
                witnesses[f"j{j}_t{t}"] = wit
    record("G5", "定理N2(有限証人): j=6..12, t=j..20, k=t で違反 w が存在", n, fails,
           {"witness_count": len(witnesses), "sample": dict(list(witnesses.items())[:6])})

    # ---- G6: 予想N5: D_5(t,w) < 0 <=> t <= w^2-3w+7+[w>=8] ----
    n = 0; fails = 0
    b_table = {}
    for w in range(4, 17):
        b = w * w - 3 * w + 7 + (1 if w >= 8 else 0)
        b_table[w] = b
        for t in range(5, 321):
            actual = D(5, t, w) < 0
            pred = t <= b
            n += 1
            if actual != pred:
                fails += 1
    record("G6", "予想N5: D5<0 <=> t<=w^2-3w+7+[w>=8] (t<=320, w=4..16)", n, fails,
           {"b_table": {str(k2): v for k2, v in b_table.items()}})

    # ---- G7: 観察N6: j=6,7 の楔構造 ----
    n = 0; fails = 0
    tau6 = {4: 20, 5: 43, 6: 104, 7: 393}
    tau7 = {4: 30, 5: 117}
    for w, tau in tau6.items():
        for t in range(6, 2001):
            actual = D(6, t, w) >= 0
            pred = t >= tau
            n += 1
            if actual != pred:
                fails += 1
    for t in range(6, 2001):
        n += 1
        if D(6, t, 8) >= 0:
            fails += 1
    for w, tau in tau7.items():
        for t in range(7, 2001):
            actual = D(7, t, w) >= 0
            pred = t >= tau
            n += 1
            if actual != pred:
                fails += 1
    for t in range(7, 2001):
        n += 1
        if D(7, t, 6) >= 0:
            fails += 1
    record("G7", "観察N6: 楔 D_j>=0 <=> t>=tau_j(w); j=6: tau={4:20,5:43,6:104,7:393}, w=8で全域負; j=7: tau={4:30,5:117}, w=6で全域負 (t<=2000)", n, fails)

    # ---- G8: 系N4: 十分大きな w で D_j < 0 (w=300 の有限確認) ----
    n = 0; fails = 0
    for j in range(4, 13):
        t = j
        while t <= 40:
            n += 1
            if D(j, t, 300) >= 0:
                fails += 1
            t += 5
    record("G8", "系N4(有限確認): D_j(t,300) < 0 for j=4..12, t=j..40 step5", n, fails)

    # ---- G9: 定理N3(2): j=5, k>=3: c2 = 4(k-2)(k-1)(t-4) (大N) ----
    n = 0; fails = 0
    for t in range(5, 31):
        for k in range(3, 31):
            if k > t:
                continue
            c2 = 4 * (k - 2) * (k - 1) * (t - 4)
            N = 10**9
            n += 1
            R = N * N * (gsymN(5, t, N, k) + 4) - c2
            if abs(R) > Fraction(1, 2):
                fails += 1
    record("G9", "定理N3: N^2*(g_5(k)+4) -> 4(k-2)(k-1)(t-4) at N=1e9 (k>=3)", n, fails)

    all_pass = all(r["pass"] for r in results)
    out = {
        "kit": "caps-genj-asympt-20261230",
        "item": "K8186-caps-genj-asympt",
        "generated_at": "2026-12-30T19:29:37Z",
        "all_pass": all_pass,
        "total_checks": sum(r["n_checks"] for r in results),
        "total_failures": sum(r["failures"] for r in results),
        "elapsed_sec": round(time.time() - t0, 1),
        "checks": results,
    }
    with open(__file__.replace("scripts/verify_genj_asympt.py",
                               "output/output_genj_asympt.json"), "w",
              encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(f"\nall_pass={all_pass} total_checks={out['total_checks']} "
          f"elapsed={out['elapsed_sec']}s")
    return 0 if all_pass else 1

if __name__ == "__main__":
    sys.exit(main())
