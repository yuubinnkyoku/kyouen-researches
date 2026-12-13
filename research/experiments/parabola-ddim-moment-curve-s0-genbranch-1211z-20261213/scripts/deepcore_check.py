#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""K2273検証器: deep-core μ₇帰属の修正（H3 = 8m−24）と安定形分類の完全決定。

主張（系E・全称・d-自由なC(m)算術・紙証明可能）:
  1. ERRATUM (K2265): deep-core μ₇ の帰属ラベル m=10,11 は「8m−16 (I2)」でなく
     「8m−24 (H3)」。値 56, 64 は不変（機械表・C6(m) の第6値と一致）。
     I2 = 8m−16 なら m=10,11 で 64, 72 となり第6最小にならない。
     K2265自身のμ₆リストは H3 = 8m−24 規約（m=8: 40 = H3）を採用済みで、
     修正によりμ₆/μ₇リストの内部整合が回復する。
  2. 分類 (Proposition E): 安定形が一般式 {2m, 4m−4, 4m, 6m−12, 6m−6, 6m} に一致するのは
     m ∈ {9, 12} ∪ {m ≥ 13}。sporadic逸脱は m ∈ {5, 6, 7, 8, 10, 11}（+m=4はd-依存）:
       m=5 : 6m−12 = 18 = 2·3² が除外値（2j ≥ m+1 = 6, j=3=m′）→ 第4値が20=4mに繰り上がり
              第6値 = 40 = 2·4·5 (J4)
       m=6 : 6m−12 = 24 = 4m の重複 → 一般式は5値のみ → 第6値 = 40（sporadic m=6族
              = 型C(t=3,c=1) 単一交換, K2270 amend）
       m=7 : I2 = 8m−16 = 40 ∈ (6m−6, 6m) = (36, 42) に侵入
              （H3 = 32 = 2·4² は除外値: j=m′=4, 2j = 8 ≥ m+1 = 8）
       m=8 : H3 = 8m−24 = 40 ∈ (6m−12, 6m−6) = (36, 42) に侵入（I2 = 48 = 6m は重複）
       m=10: H3 = 8m−24 = 56 ∈ (6m−6, 6m) = (54, 60) に侵入
       m=11: H3 = 8m−24 = 64 ∈ (6m−6, 6m) = (60, 66) に侵入
     m=9, 12 では全ての候補侵入者が除外か一般式の値と一致:
       m=9 : H3 = 48 = 6m−6（重複）・(5,5) = 50 は除外値（2j = 10 ≥ m+1 = 10）・I2 = 56 > 6m
       m=12: H3 = 72 = 6m（交叉点）・I2 = 80 > 6m
  3. 交叉点: 6m = 8m−24 ⟺ m = 12。よって m ≥ 13 ⟺ 6m < 8m−24 であり、
     K2270定理Sの一般形が m ≥ 13 で成立する算術的理由はこの交叉である
     （H3 が 6m を下回るのは m ≤ 11 のみ）。また I2 = 8m−16 < 6m ⟺ m ≤ 7 で、
     新値として侵入するのは m = 7 のみ（m ≤ 6 では一般式の値と重複）。

検証:
  E1: C6(m)（C(m)∩[2m,∞)の6最小distinct）が一般式と一致するかの分類 (m=5..30)。
      予想: 一致 ⟺ m ∉ {5,6,7,8,10,11}。
  E2: sporadic原因の厳密確認（各mで侵入者/除外/重複を値レベルで検証）+
      m=9,12の非侵入の確認（ギャップ内のC(m)値が空）。
  E3: K2265 deep-core μ₇ 値表 (m=5..12: 40,40,40,42,54,56,64,72) == c6[5] と
      修正ラベル (J4, sporadic-m6, I2, I1, J3, H3, H3, J3) の算術検証。
      「8m−16 (I2)」ラベルが m=10,11 で第6最小と矛盾することの確認。
  E4: 交叉の全称確認: 6m vs 8m−24（等号 iff m=12）、6m vs 8m−16（I2が6m未満 iff m≤7）。
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from genbranch_check import typeC_product


def c6(m, k=6, lo=None):
    """C(m) の [lo, ∞) における k 最小distinct値（昇順）。lo=None なら 2m。"""
    if lo is None:
        lo = 2 * m
    vals = sorted(v for v in typeC_product(m) if v >= lo)
    return vals[:k]


def general_form(m):
    """K2270定理Sの安定形（一般式, m>=13で全称）。distinct順に6値。"""
    return sorted({2 * m, 4 * m - 4, 4 * m, 6 * m - 12, 6 * m - 6, 6 * m})


def main():
    errors = []

    # ------------------------------------------------ E1: 分類
    matches, mismatches = [], []
    for m in range(5, 31):
        got = c6(m)
        want = general_form(m)
        (matches if got == want else mismatches).append(m)
    predicted_sporadic = {5, 6, 7, 8, 10, 11}
    e1_ok = set(mismatches) == predicted_sporadic and set(matches) == ({9, 12} | set(range(13, 31)))
    print("E1: stable form == general formula iff m in {9,12} u {m>=13} (m=5..30)")
    print(f"    match: {matches}")
    print(f"    mismatch: {mismatches}  predicted sporadic: {sorted(predicted_sporadic)}")
    if not e1_ok:
        errors.append(("E1", mismatches))

    # ------------------------------------------------ E2: sporadic原因 + 非侵入確認
    print("E2: sporadic causes and non-intrusion (value-level)")
    e2_ok = True

    def chk(cond, tag):
        nonlocal e2_ok
        if not cond:
            errors.append(("E2-" + tag, None)); e2_ok = False
        return cond

    # m=5: 18 = 2*3^2 excluded (2j >= m+1 = 6)
    m = 5
    chk(18 not in typeC_product(m), "m5-excl")
    chk(c6(m) == [10, 16, 20, 24, 30, 40], "m5-form")
    print(f"    m=5: 18 excluded from C(5): True, C6={c6(m)}")
    # m=6: 6m-12 = 24 = 4m dup -> general form has only 5 distinct; 6th = 40
    m = 6
    chk(6 * m - 12 == 4 * m, "m6-dup")
    chk(c6(m) == [12, 20, 24, 30, 36, 40], "m6-form")
    print(f"    m=6: 6m-12={6*m-12} == 4m={4*m} (dup), C6={c6(m)}")
    # m=7: I2 = 8m-16 = 40 in (6m-6, 6m) = (36, 42); H3 = 32 = 2*4^2 excluded square
    m = 7
    I2, H3 = 8 * m - 16, 8 * m - 24
    chk(6 * m - 6 < I2 < 6 * m and I2 in typeC_product(m), "m7-I2")
    chk(H3 not in typeC_product(m), "m7-H3excl")
    chk(c6(m) == [14, 24, 28, 30, 36, 40], "m7-form")
    print(f"    m=7: I2={I2} in (36,42) in C(m): True; H3={H3}=2*4^2 excluded: True; C6={c6(m)}")
    # m=8: H3 = 8m-24 = 40 in (6m-12, 6m-6) = (36, 42); I2 = 48 = 6m dup
    m = 8
    I2, H3 = 8 * m - 16, 8 * m - 24
    chk(6 * m - 12 < H3 < 6 * m - 6 and H3 in typeC_product(m), "m8-H3")
    chk(I2 == 6 * m, "m8-I2dup")
    chk(c6(m) == [16, 28, 32, 36, 40, 42], "m8-form")
    print(f"    m=8: H3={H3} in (36,42) in C(m): True; I2={I2}==6m (dup); C6={c6(m)}")
    # m=10, 11: H3 = 8m-24 in (6m-6, 6m); I2 above the 6 smallest
    for m in (10, 11):
        H3, I2 = 8 * m - 24, 8 * m - 16
        chk(6 * m - 6 < H3 < 6 * m and H3 in typeC_product(m), f"m{m}-H3")
        chk(I2 > c6(m)[-1], f"m{m}-I2")
        print(f"    m={m}: H3={H3} in ({6*m-6},{6*m}) in C(m): True; "
              f"I2={I2} above 6-smallest: True; C6={c6(m)}")
    # m=9, 12: no C(m) value strictly inside the general form's gaps
    for m in (9, 12):
        form = general_form(m)
        gaps = [(form[i], form[i + 1]) for i in range(len(form) - 1)]
        intruders = [v for v in typeC_product(m) if any(a < v < b for a, b in gaps)]
        chk(not intruders and c6(m) == form, f"m{m}-clean")
        print(f"    m={m}: form={form}, gap intruders={intruders}")
    # m=9: (5,5)=50 excluded (2j = 10 >= m+1 = 10)
    chk(50 not in typeC_product(9), "m9-50excl")
    print(f"    m=9: (5,5)=50 excluded from C(9): True")
    # m=12: H3 = 72 == 6m crossover
    chk(8 * 12 - 24 == 6 * 12, "m12-cross")
    print(f"    m=12: H3={8*12-24} == 6m={6*12} (crossover)")
    print(f"    E2 {'OK' if e2_ok else 'FAIL'}")

    # ------------------------------------------------ E3: K2265値表と修正ラベル
    print("E3: K2265 deep-core mu7 values == c6[5] (m=5..12), corrected labels")
    k2265_values = {5: 40, 6: 40, 7: 40, 8: 42, 9: 54, 10: 56, 11: 64, 12: 72}
    e3_ok = True
    for m in range(5, 13):
        if c6(m)[-1] != k2265_values[m]:
            errors.append(("E3-value", (m, c6(m)[-1], k2265_values[m]))); e3_ok = False

    def H(a, m): return 2 * (a + 1) * (m - a)
    def I(b, m): return 2 * (b + 2) * (m - b)
    def J(j, m): return 2 * j * m

    label_checks = [
        (5, J(4, 5), 40, "J4 = 2*4*5"),
        (6, 40, 40, "sporadic-m6 (= typeC t=3,c=1, K2270 amend)"),
        (7, I(2, 7), 40, "I2 = 8m-16"),
        (8, I(1, 8), 42, "I1 = 6m-6"),
        (9, J(3, 9), 54, "J3 = 6m"),
        (10, H(3, 10), 56, "H3 = 8m-24 (CORRECTED)"),
        (11, H(3, 11), 64, "H3 = 8m-24 (CORRECTED)"),
        (12, J(3, 12), 72, "J3 = 6m (= H3 tie)"),
    ]
    for m, fval, val, lab in label_checks:
        ok = (fval == val == c6(m)[-1]) and val in typeC_product(m)
        if not ok:
            errors.append(("E3-label", (m, fval, val, c6(m)[-1]))); e3_ok = False
        print(f"    m={m}: mu7={val} label={lab}: formula-match={fval == val}, in C(m)={val in typeC_product(m)} OK={ok}")
    # the WRONG label 8m-16 for m=10,11 does not give the 6th smallest
    for m in (10, 11):
        wrong = 8 * m - 16
        if wrong in c6(m):
            errors.append(("E3-wronglabel", (m, wrong))); e3_ok = False
        print(f"    m={m}: wrong label 8m-16={wrong} in 6-smallest: {wrong in c6(m)} (must be False)")
    # m=10: 64 = (4,8) is the 8th distinct value of C(10); for m=11 it is mu7
    c10 = sorted(v for v in typeC_product(10) if v >= 20)
    if c10.index(64) != 7:
        errors.append(("E3-m10-64", c10.index(64))); e3_ok = False
    print(f"    m=10: 64 is distinct #{c10.index(64) + 1} in C(10) (8th); for m=11 it is mu7")
    print(f"    E3 {'OK' if e3_ok else 'FAIL'}")

    # ------------------------------------------------ E4: 交叉の全称
    print("E4: crossover arithmetic (universal, m=5..60)")
    e4_ok = True
    for m in range(5, 61):
        if (6 * m == 8 * m - 24) != (m == 12):
            errors.append(("E4-H3cross", m)); e4_ok = False
        if (8 * m - 16 < 6 * m) != (m <= 7):
            errors.append(("E4-I2cross", m)); e4_ok = False
        if (6 * m < 8 * m - 24) != (m >= 13):
            errors.append(("E4-order", m)); e4_ok = False
    print("    6m == 8m-24 iff m == 12: verified m=5..60")
    print("    8m-16 < 6m iff m <= 7: verified m=5..60")
    print("    6m < 8m-24 iff m >= 13: verified m=5..60")
    print(f"    E4 {'OK' if e4_ok else 'FAIL'}")

    # ------------------------------------------------ E5: K2265 μ₆リストとの整合
    print("E5: K2265 deep-core mu6 list == c6[m][-2], labels follow same conventions")
    e5_ok = True
    mu6_checks = [
        (5, 30, J(3, 5), "J3 = 6m"),
        (6, 36, J(3, 6), "J3 = 6m"),
        (7, 36, I(1, 7), "I1 = 6m-6"),
        (8, 40, H(3, 8), "H3 = 8m-24"),
        (9, 48, I(1, 9), "I1 = 6m-6 (= H3 tie)"),
        (10, 54, I(1, 10), "I1 = 6m-6"),
        (11, 60, I(1, 11), "I1 = 6m-6"),
        (12, 66, I(1, 12), "I1 = 6m-6"),
    ]
    for m, val, fval, lab in mu6_checks:
        ok = (fval == val == c6(m)[-2]) and val in typeC_product(m)
        if not ok:
            errors.append(("E5", (m, fval, val, c6(m)[-2]))); e5_ok = False
        print(f"    m={m}: mu6={val} label={lab}: OK={ok}")
    print(f"    E5 {'OK' if e5_ok else 'FAIL'} (K2265 mu6 labels incl. m=8: H3=8m-24 all correct)")

    print()
    if errors:
        print(f"deepcore_check: FAIL ({len(errors)} errors)")
        for e in errors[:20]:
            print("  ", e)
        sys.exit(1)
    print("deepcore_check: ALL PASS")


if __name__ == "__main__":
    main()
