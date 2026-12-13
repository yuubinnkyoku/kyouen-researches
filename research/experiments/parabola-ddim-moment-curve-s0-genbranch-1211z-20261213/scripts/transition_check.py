#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""遷移帯安定集合 S(m) の算術的特徴づけ（K2270 の非単調性の一般化）。

定理T（m >= 13、紙証明）:
  S(m) = {2m-3} ∪ ({3m/2} if m even) ∪ [2m, ∞)
  （D(m)=2m 未満の孤立安定点は、重複値 6m-12 (j=3,m'=m-2) と 4m (j=2,m'=m)
    の2族のみが生成。候補 (3m-2)/2 は型A値 6m-2 ∉ C(m) の侵入で崩れる。）

検証:
  T0: S(m) の全数列挙（m=4..30、d=m+1..2m）と T(m) = S(m) ∩ [m+1, D(m)) の抽出
  T1: m >= 13 で T(m) == {2m-3} ∪ ({3m/2} if m even)
  T2: 補題: P(m) ∩ [1, 3m] == {m, 2m-2, 2m, 3m-6, 3m-3, 3m}（m >= 13）
  T3: 補題: 6m-2 ∉ C(m) かつ 6m-10 ∉ C(m)（m >= 13）— 候補 (3m-2)/2 と
      q=1,t=2（無効: t<=q）の整理に対応する非侵入性
  T4: m=5..12 の T(m) と候補族 {2m-3, 3m/2, (3m-2)/2} ∩ ℤ ∩ band の c6[5] 比较
      （型A条件 4d+2 > c6[5] と m'=j 除外で全説明されること）
"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from genbranch_check import typeC_product, typeB_closed, typeA_closed

CAPM = lambda d: 13 * d + 40
Dtab = {4: 9, 5: 13, 6: 12, 7: 14, 8: 11, 9: 18, 10: 19, 11: 22, 12: 24}


def ehat6(d, m):
    CAP = CAPM(d)
    cv = typeC_product(m)
    vals = set(v for v in cv if v <= CAP)
    vals |= typeB_closed(d, m, CAP)
    vals |= typeA_closed(d, m, CAP)
    return sorted(vals)[:6]


def stable(d, m):
    if m == 4:
        return ehat6(d, 4) == sorted({8, 12, 16, 24, 4 * d - 8, 4 * d + 2})
    c6 = sorted(typeC_product(m))[:6]
    return ehat6(d, m) == c6


def Pset(m):
    s = set()
    for j in range(1, m):
        for mp in range(1, m + 1):
            if j + mp >= m + 1 and mp != j:
                s.add(j * mp)
    return s


def main():
    errs = []
    print("T0/T1: stable sets S(m) below eventual threshold")
    print("m\tD(m)\tT(m)=stable∩[m+1,D)\tpredicted(m>=13)")
    t1_bad = []
    for m in range(4, 31):
        Dm = Dtab.get(m, 2 * m if m >= 13 else None)
        if Dm is None:
            continue
        band = [d for d in range(m + 1, Dm) if stable(d, m)]
        pred = []
        if m >= 13:
            pred = sorted({2 * m - 3} | ({3 * m // 2} if m % 2 == 0 else set()))
            if band != pred:
                t1_bad.append((m, band, pred))
        print(f"{m}\t{Dm}\t{band}\t{pred if m >= 13 else '-'}")
    if t1_bad:
        for m, b, p in t1_bad:
            errs.append(f"T1 m={m}: T(m)={b} != predicted {p}")
    print(f"[T1] m=13..30 isolated stable points == {{2m-3}} ∪ ({{3m/2}} if even): "
          f"{'ALL MATCH' if not t1_bad else f'{len(t1_bad)} MISMATCH'}")

    # T2: P(m) ∩ [1,3m]
    t2 = 0
    for m in range(13, 71):
        expect = {m, 2 * m - 2, 2 * m, 3 * m - 6, 3 * m - 3, 3 * m}
        got = set(p for p in Pset(m) if p <= 3 * m)
        if got != expect:
            t2 += 1
            errs.append(f"T2 m={m}: P∩[1,3m]={sorted(got)} != {sorted(expect)}")
    print(f"[T2] P(m)∩[1,3m] == {{m,2m-2,2m,3m-6,3m-3,3m}} for m=13..70: violations={t2}")

    # T3: 6m-2, 6m-10 ∉ C(m)
    t3 = 0
    for m in range(13, 71):
        cv = typeC_product(m)
        for v in (6 * m - 2, 6 * m - 10):
            if v in cv:
                t3 += 1
                errs.append(f"T3 m={m}: {v} unexpectedly in C(m)")
    print(f"[T3] 6m-2, 6m-10 ∉ C(m) for m=13..70: violations={t3}")

    # T4: m=5..12 の T(m) が候補族で説明されること
    print("\nT4: m=4..12 candidate-family explanation")
    t4 = 0
    for m in range(4, 13):
        Dm = Dtab[m]
        cv = typeC_product(m)
        c6 = sorted(cv)[:6]
        c6f = c6[5] if len(c6) >= 6 else None
        band = [d for d in range(m + 1, Dm) if stable(d, m)]
        # 候補: 2d-m ∈ P(m) ∩ [1, c6f/2]（m=4 は別扱い）
        if m == 4:
            print(f"m=4: T={band} (d-dependent form; intruders 20,28,44 at d=5,6,8)")
            continue
        cands = []
        for p in Pset(m):
            if p <= c6f / 2 and (p + m) % 2 == 0:
                d = (p + m) // 2
                if m + 1 <= d < Dm:
                    okA = (4 * d + 2 > c6f) or (4 * d + 2 in cv)
                    cands.append((d, okA, 4 * d + 2))
        explained = [d for d, okA, _ in cands if okA]
        # さらに q>=2 型B値の非重複侵入を除外（機械で直接確認済みの band と比較）
        if band != explained:
            t4 += 1
            errs.append(f"T4 m={m}: band={band} != explained={explained} cands={cands}")
        print(f"m={m}: T={band} candidates={[(d, 'A-ok' if o else 'A-intruder') for d, o, _ in cands]}")
    print(f"[T4] m=5..12 T(m) == P-candidates passing type-A test: violations={t4}")

    print()
    if errs:
        print(f"transition_check: FAIL ({len(errs)} errors)")
        for e in errs[:20]:
            print(" ", e)
        return 1
    print("transition_check: ALL PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
