#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""系T-m1 / 系T-m2 の機械交差（導出した全称命題の d=6..60 での確認）。

系T-m1 (d>=6, k=1): Ê ∩ [1, 8d+2] == {4d-2, 4d+2, 8d-8, 8d-4}
系T-m2 (d>=6, k=2): Ê ∩ [1, 8d-8] == {4, 4d-4, 4d+2, 8d-12, 8d-8}
（F_U1/F_U2/F_V1 が残りのモデル値を全称供給する）
"""
import sys
from model_check import type_A_values, type_BC_values

def Ehat(d, k, CAP):
    return type_A_values(d, k, CAP) | type_BC_values(d, k, CAP)

def main():
    dmax = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    errs = 0
    for d in range(6, dmax + 1):
        # m1
        T1 = 8 * d + 2
        vals1 = sorted(v for v in Ehat(d, 1, T1) if v <= T1)
        expect1 = sorted({4 * d - 2, 4 * d + 2, 8 * d - 8, 8 * d - 4})
        if vals1 != expect1:
            errs += 1
            print(f"m1 VIOLATION d={d}: {vals1} != {expect1}")
        # m2
        T2 = 8 * d - 8
        vals2 = sorted(v for v in Ehat(d, 2, T2) if v <= T2)
        expect2 = sorted({4, 4 * d - 4, 4 * d + 2, 8 * d - 12, 8 * d - 8})
        if vals2 != expect2:
            errs += 1
            print(f"m2 VIOLATION d={d}: {vals2} != {expect2}")
        # 6値の狭義単調性（d>=6）
        s1 = sorted({4 * d - 2, 4 * d + 2, 8 * d - 8, 8 * d - 4, 8 * d - 2, 8 * d + 2})
        s2 = sorted({4, 4 * d - 4, 4 * d + 2, 4 * d + 8, 8 * d - 12, 8 * d - 8})
        if len(s1) != 6 or len(s2) != 6:
            errs += 1
            print(f"duplicate in 6-set d={d}: {s1} / {s2}")
    print(f"corollary_m12 cross-check d=6..{dmax}: violations={errs}")
    return errs

if __name__ == "__main__":
    sys.exit(1 if main() else 0)
