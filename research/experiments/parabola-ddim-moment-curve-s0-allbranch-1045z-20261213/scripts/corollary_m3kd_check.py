#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""系T-m3 / 系T-kd の機械交差（紙証明との交叉）。

系T-m3 (d>=7, k=3):  Ê ∩ [1, 4d+10] == {6, 12, 4d-6, 4d+2}
  さらに型Cの一意witness: μ₂(m=3)=6（対{−d,2−d}, t=1）・μ₃(m=3)=12（対{−d,1−d}, t=2）
  は全 d>=3 で Ê 値（sporadic F は d<=4 のみ）。
系T-kd (d>=9, k=d):  Ê ∩ [1, 6d-6] == {2d, 4d-4, 4d, 4d+2, 6d-12, 6d-6}
  （6値全て単一交換・F族不要。μ₂(kd)=2d は全 d>=2 で Ê 値）
"""
import sys
from model_check import type_A_values, type_BC_values

def Ehat(d, k, CAP):
    return type_A_values(d, k, CAP) | type_BC_values(d, k, CAP)

def main():
    dmax = int(sys.argv[1]) if len(sys.argv) > 1 else 70
    errs = 0
    for d in range(2, dmax + 1):
        # --- m=3 (k=3): d>=7 の全集合主張 ---
        if d >= 7 and d >= 3:
            T3 = 4 * d + 10
            vals = sorted(v for v in Ehat(d, 3, T3) if v <= T3)
            expect = sorted({6, 12, 4 * d - 6, 4 * d + 2})
            if vals != expect:
                errs += 1
                print(f"m3 VIOLATION d={d}: {vals} != {expect}")
        # --- m=3 型C witness: 6, 12 ∈ Ê かつ min(Ê)=6 (d>=3) ---
        if d >= 3:
            e = Ehat(d, 3, max(40, 4 * d + 10))
            if 6 not in e or 12 not in e or min(e) != 6:
                errs += 1
                print(f"m3 typeC witness VIOLATION d={d}: min={min(e)} 6in={6 in e} 12in={12 in e}")
        # --- kd (k=d): d>=9 の全集合主張 ---
        if d >= 9:
            Tkd = 6 * d - 6
            vals = sorted(v for v in Ehat(d, d, Tkd) if v <= Tkd)
            expect = sorted({2 * d, 4 * d - 4, 4 * d, 4 * d + 2, 6 * d - 12, 6 * d - 6})
            if vals != expect:
                errs += 1
                print(f"kd VIOLATION d={d}: {vals} != {expect}")
            # 6値の狭義単調性
            if len(set(expect)) != 6:
                errs += 1
                print(f"kd 6-set duplicate d={d}")
        # --- kd 型C witness: 2d ∈ Ê かつ min(Ê)=2d (d>=2) ---
        e = Ehat(d, d, max(40, 2 * d + 10))
        if 2 * d not in e or min(e) != 2 * d:
            errs += 1
            print(f"kd witness VIOLATION d={d}: min={min(e)} expect_min={2*d}")
    print(f"corollary_m3kd cross-check d=2..{dmax}: violations={errs}")
    return errs

if __name__ == "__main__":
    sys.exit(1 if main() else 0)
