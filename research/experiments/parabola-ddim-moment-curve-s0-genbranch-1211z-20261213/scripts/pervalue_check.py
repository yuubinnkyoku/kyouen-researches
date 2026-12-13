#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""per-value 安定化閾値 D_i(m)（K2262の経験則の定理化・系P）。

μ_i の最終値は v_{i-1} = C₆(m) の (i-1) 番目（m=4 を除く）。D_i(m) := 
μ_i が最終値に安定する eventual 閾値。m >= 13 の紙公式:
  D₂ = m+1（自明: μ₂=2m は K2268）
  D₃ = ceil((3m-2)/2)
  D₄ = (3m-2)/2 (m 偶数) / (3m+1)/2 (m 奇数)
  D₅ = 2m-3（K2271 の孤立安定点と一致）
  D₆ = 2m-1（K2262 の経験則「m>=10: 6m-6, d>=2m-1」の定理化）
  D₇ = 2m（= D(m), K2270）

検証:
  P1: 機械抽出 D_i(m)（m=4..20, i=2..7, d<=70）と紙公式（m>=13）の一致
  P2: K2262 の経験的 μ₆ 閾値（m=5..12 個別値 + m>=10: d>=2m-1）との完全一致
  P3: 閾値の sharp 性（D_i - 1 で不安定）の機械確認
"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from genbranch_check import typeC_product, typeB_closed, typeA_closed

CAPM = lambda d: 13 * d + 40
DMAX = 70
Dtab = {4: 9, 5: 13, 6: 12, 7: 14, 8: 11, 9: 18, 10: 19, 11: 22, 12: 24}


def pool6(d, m):
    CAP = CAPM(d)
    cv = typeC_product(m)
    vals = set(v for v in cv if v <= CAP)
    vals |= typeB_closed(d, m, CAP)
    vals |= typeA_closed(d, m, CAP)
    return sorted(vals)[:6]


def extract_D(m, i, target_fn):
    """target_fn(d) が μ_i の期待値（d-依存可）。eventual 閾値を抽出。"""
    def ok(d):
        s = pool6(d, m)
        return len(s) >= i - 1 and s[i - 2] == target_fn(d)
    for dstart in range(m + 1, DMAX + 1):
        if all(ok(d) for d in range(dstart, DMAX + 1)):
            return dstart
    return None


def main():
    errs = []
    print("P1: per-value thresholds D_i(m), machine vs paper formula (m>=13)")
    print("m\tD2\tD3\tD4\tD5\tD6\tD7\tpaper-match")
    k2262_mu6 = {5: (30, 10), 6: (36, 12), 7: (36, 13), 8: (40, 11), 9: (48, 17)}
    p2_bad = []
    for m in range(4, 21):
        if m == 4:
            targets = [lambda d: 8, lambda d: 12, lambda d: 16, lambda d: 24,
                       lambda d: 4 * d - 8, lambda d: 4 * d + 2]
        else:
            c6 = sorted(typeC_product(m))[:6]
            targets = [(lambda v: (lambda d: v))(v) for v in c6]
        Dis = [extract_D(m, i, targets[i - 2]) for i in range(2, 8)]
        # 紙公式 (m>=13)
        pm = "-"
        if m >= 13:
            D3 = (3 * m - 2 + 1) // 2  # ceil((3m-2)/2)
            D4 = (3 * m - 2) // 2 if m % 2 == 0 else (3 * m + 1) // 2
            paper = [m + 1, D3, D4, 2 * m - 3, 2 * m - 1, 2 * m]
            if Dis != paper:
                errs.append(f"P1 m={m}: machine {Dis} != paper {paper}")
            pm = "OK" if Dis == paper else "MISMATCH"
        # P2: K2262 μ₆ 値と閾値
        if m in k2262_mu6:
            val, thr = k2262_mu6[m]
            if not (targets[4](m + 1) == val and Dis[4] == thr):
                p2_bad.append((m, val, thr, Dis[4]))
        elif m >= 10 and Dis[4] != 2 * m - 1:
            p2_bad.append((m, "6m-6", 2 * m - 1, Dis[4]))
        print(f"{m}\t{Dis[0]}\t{Dis[1]}\t{Dis[2]}\t{Dis[3]}\t{Dis[4]}\t{Dis[5]}\t{pm}")
    print(f"[P1] m=13..20 machine D_i == paper formulas: {'ALL MATCH' if not any('P1' in e for e in errs) else 'MISMATCH'}")
    if p2_bad:
        for b in p2_bad:
            errs.append(f"P2 m={b[0]}: K2262 expects mu6={b[1]} from d>={b[2]}, machine D6={b[3]}")
    print(f"[P2] K2262 empirical mu6 thresholds (m=5..9 individual, m>=10: d>=2m-1): "
          f"{'ALL MATCH' if not p2_bad else f'{len(p2_bad)} MISMATCH'}")

    # P3: sharpness: D_i - 1 で不安定（最終値でない）
    p3 = 0
    for m in range(5, 21):
        if m == 4:
            continue
        c6 = sorted(typeC_product(m))[:6]
        Dis = [extract_D(m, i, (lambda v: (lambda d: v))(v)) for i, v in zip(range(2, 8), c6)]
        for i, D in zip(range(2, 8), Dis):
            if D is None or D <= m + 1:
                continue
            d = D - 1
            s = pool6(d, m)
            if len(s) >= i - 1 and s[i - 2] == c6[i - 2]:
                p3 += 1
                errs.append(f"P3 m={m} i={i}: still stable at d={D-1} < D={D} (not sharp)")
    print(f"[P3] sharpness (unstable at D_i - 1), m=5..20: violations={p3}")

    print()
    if errs:
        print(f"pervalue_check: FAIL ({len(errs)} errors)")
        for e in errs[:20]:
            print(" ", e)
        return 1
    print("pervalue_check: ALL PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
