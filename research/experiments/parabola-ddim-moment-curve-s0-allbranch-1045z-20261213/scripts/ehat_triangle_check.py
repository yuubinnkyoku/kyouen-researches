#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""鏡映三角形分解（triangle/mirror decomposition）の検証器。

主張（紙証明つき・本スクリプトは機械交叉）:
  定理M: 2 <= d, 1 <= k <= 2d-1（hole が内点）のとき
    Ê(k,d) = T(k) ∪ T(2d-k) ∪ A(d,k)
    T(x) := {2sr : 1 <= s < r <= x, s+r > x}   （d-自由・三角形集合）
    A(d,k) ∩ [1, 8d) = {4d+2}
  導出:
    型C: inc = 2kt+2j(k-t-j), (s,r) = (t+j, k-j) で inc = 2sr,
         域 2j <= k-t-1 ⟺ s<r, t >= 1 ⟺ s+r > k, j >= 0 ⟺ r <= k。
    型B: inc = t(4d-2k)+2c(2d-k-t-c), (s,r) = (t+c, q-c) (q=2d-k) で
         inc = 2(t+c)(q-c) = 2sr, 域 2c <= q-t-1 ⟺ s<r, t >= 1 ⟺ s+r > q。
    型A: p >= max(a+1, b+1)（eps=1）, inc = 2p(2d-a-b+p)。
         a >= b のとき inc >= 2(a+1)(2d-b+1): b=0 なら a=0 のとき 4d+2、
         a>=1 なら >= 8d+4; b>=1 なら >= 2(b+1)(2d-b+1) >= 8d（凹関数の
         端点最小）。b > a も同様（対称）。よって [1,8d) には 4d+2 のみ。

  系M（5 <= m <= d の全称決定）:
    μ₂..μ₇(d,k) = 6最小 distinct of T(m) ∪ T(2d-m) ∪ {4d+2},  m = min(k,2d-k)。
    証明: T(m) ∪ {4d+2} は 8d 未満に 6 個の distinct 値を持つ
    （m>=7: {2m,4m-4,4m,6m-12,6m-6,6m} <= 6m < 8d / m=6: T(6) の
    {12,20,24,30,36,40} < 48 / m=5: d>=6 は T(5) の 6 値 < 48、
    d=5 は 4d+2=22 を含む 6 値 < 40）。
    Ê の残り（A∖{4d+2}）は >= 8d、型Bの t=q 角は存在しないので
    第6最小に干渉しない。

検査:
  V0: T(x) の閉形式 == パラメトリック {2xt+2j(x-t-j)} (x=1..100)
  V1: type_BC_values == (T(k) ∪ T(2d-k)) ∩ [1,CAP] (d=2..50, 全k)
      （t=q の角は c=0 で x=y となり無効: B = T(q) がちょうど成立）
  V2: type_A_values ∩ [1,8d) == {4d+2} (d=2..50, 全内点 k)
  V3: 6smallest(T(m)∪T(2d-m)∪{4d+2}) == μ表 (5<=m<=d, d=2..70)
  V3x: m=1..4: 同 + F_values（全称F構成+sporadics）== μ表（全 d=2..70）
  V4: brute_E_values ∩ [1,8d) == (T(k)∪T(2d-k)∪{4d+2}) ∩ [1,8d) (d=2..8)
  V5: 既出版系との整合（T-m1/m2/m3/kd の値集合が分解から再現）
"""
import sys
from model_check import type_A_values, type_BC_values, brute_E_values, cap


def T(x):
    """三角形集合 T(x) = {2sr : 1 <= s < r <= x, s+r > x}。"""
    return {2 * s * r for s in range(1, x + 1) for r in range(s + 1, x + 1)
            if s + r > x}


def tparam(x):
    """パラメトリック形 {2xt + 2j(x-t-j) : 1<=t<=x-1, 2j <= x-t-1}。"""
    vals = set()
    for t in range(1, x):
        j = 0
        while 2 * j <= x - t - 1:
            v = 2 * x * t + 2 * j * (x - t - j)
            if v > 0:
                vals.add(v)
            j += 1
    return vals


def load(tsv):
    rows = []
    with open(tsv) as f:
        f.readline()
        for line in f:
            p = line.rstrip("\n").split("\t")
            if p and p[0]:
                rows.append((int(p[0]), int(p[1]), tuple(int(x) for x in p[4:10])))
    return rows


def main():
    errs = []

    # V0: 閉形式 == パラメトリック
    v0 = 0
    for x in range(1, 101):
        if T(x) != tparam(x):
            v0 += 1
            errs.append(f"V0 x={x}: closed!=param only-T={sorted(T(x)-tparam(x))[:5]} "
                        f"only-param={sorted(tparam(x)-T(x))[:5]}")
    print(f"[V0] T(x) closed-form == parametric (x=1..100): "
          f"{'ALL PASS' if v0 == 0 else f'{v0} FAIL'}")

    # V1: 型B∪型C == T(k) ∪ T(2d-k) ∪ {2q^2}
    v1 = 0
    v1_n = 0
    for d in range(2, 51):
        CAP = cap(d)
        for k in range(1, 2 * d):
            q = 2 * d - k
            bc = type_BC_values(d, k, CAP)
            pred = {v for v in (T(k) | T(q)) if v <= CAP}
            v1_n += 1
            if bc != pred:
                v1 += 1
                if v1 <= 5:
                    errs.append(f"V1 d={d} k={k}: only-bc={sorted(bc-pred)[:5]} "
                                f"only-pred={sorted(pred-bc)[:5]}")
    print(f"[V1] typeBC == T(k)∪T(2d-k) (d=2..50, {v1_n} interior regs): "
          f"{'ALL PASS' if v1 == 0 else f'{v1} FAIL'}")

    # V2: 型A の [1,8d) は {4d+2} のみ
    v2 = 0
    v2_n = 0
    a8d_always = True
    for d in range(2, 51):
        for k in range(1, 2 * d):
            a = type_A_values(d, k, 8 * d - 1)
            v2_n += 1
            if a != {4 * d + 2}:
                v2 += 1
                if v2 <= 5:
                    errs.append(f"V2 d={d} k={k}: A∩[1,8d)={sorted(a)}")
            if 8 * d not in type_A_values(d, k, 8 * d):
                a8d_always = False
    print(f"[V2] typeA ∩ [1,8d) == {{4d+2}} (d=2..50, {v2_n} regs): "
          f"{'ALL PASS' if v2 == 0 else f'{v2} FAIL'}; 8d∈A always: {a8d_always}")

    # V3: μ表と 6smallest(T(m)∪T(2d-m)∪{4d+2})
    rows = load("mu_all_d70.tsv")
    v3 = 0
    v3_n = 0
    for (d, k, mus) in rows:
        m = min(k, 2 * d - k)
        if not (5 <= m <= d):
            continue
        pred6 = sorted(T(m) | T(2 * d - m) | {4 * d + 2})[:6]
        v3_n += 1
        if pred6 != list(mus):
            v3 += 1
            if v3 <= 10:
                errs.append(f"V3 d={d} k={k} m={m}: actual={mus} pred={pred6}")
    print(f"[V3] 6smallest(T(m)∪T(2d-m)∪{{4d+2}}) == mu2..mu7 "
          f"(5<=m<=d, d=2..70, {v3_n} regs): {'ALL PASS' if v3 == 0 else f'{v3} FAIL'}")


    # V3x: m=1..4 分支: Ê部を三角形分解（全称）に置き換え、F部は
    #      既出版の全称構成 F_U1/U2/V1/V2/V3/m4 + sporadics（F_values）。
    #      これが通れば全分支 m>=1 の μ2..μ7 が
    #      「三角形分解（定理M・全称）+ F構成（全称・記号検証済み）」で決定。
    from model_check import F_values
    v3x = 0
    v3x_n = 0
    v3x_fail_by_m = {}
    ferrs = []
    for (d, k, mus) in rows:
        m = min(k, 2 * d - k)
        if not (1 <= m <= 4):
            continue
        fv, _ = F_values(d, m, ferrs)  # 正準レジッド km で F を評価（鏡映不変）
        # 小 d では候補が 6 個に満たず型Aの 8d 超の値も第6最小に入る
        # ので、定理M の第3成分 A を parametric に加える（m>=5 では不要:
        # V3 が 4d+2 のみで全称成立）。
        av = type_A_values(d, m, 13 * d + 40)
        cand = T(m) | T(2 * d - m) | av | fv
        pred6 = sorted(cand)[:6]
        v3x_n += 1
        if pred6 != list(mus):
            v3x += 1
            v3x_fail_by_m[m] = v3x_fail_by_m.get(m, 0) + 1
            if v3x <= 10:
                errs.append(f"V3x d={d} k={k} m={m}: actual={mus} pred={pred6}")
    print(f"[V3x] m=1..4: 6smallest(T(m)∪T(2d-m)∪A∪F_values) == mu2..mu7 "
          f"({v3x_n} regs): {'ALL PASS' if v3x == 0 and not ferrs else f'{v3x} FAIL {v3x_fail_by_m} F-errs={len(ferrs)}'}")

    # V4: brute force 交叉（d=2..8・全内点 k・[1,8d) 帯）
    v4 = 0
    v4_n = 0
    for d in range(2, 9):
        for k in range(1, 2 * d):
            s0 = (d - k) % (2 * d)
            bru = brute_E_values(d, s0, 8 * d - 1)
            pred = {v for v in (T(k) | T(2 * d - k) | {4 * d + 2}) if v < 8 * d}
            v4_n += 1
            if bru != pred:
                v4 += 1
                errs.append(f"V4 d={d} k={k}: only-brute={sorted(bru-pred)[:5]} "
                            f"only-pred={sorted(pred-bru)[:5]}")
    print(f"[V4] brute Ê ∩ [1,8d) == triangle∪{{4d+2}} ∩ [1,8d) (d=2..8, {v4_n} regs): "
          f"{'ALL PASS' if v4 == 0 else f'{v4} FAIL'}")

    # V5: 既出版系の再現（代表 d で値集合比較）
    v5 = 0
    def pred_set(k, d):
        return T(k) | T(2 * d - k) | {4 * d + 2}
    for d in [10, 20, 30]:
        # 系T-m1: Ê(k=1) ∩ [1,8d+2] == {4d-2, 4d+2, 8d-8, 8d-4}
        s1 = {v for v in pred_set(1, d) if v <= 8 * d + 2}
        if s1 != {4 * d - 2, 4 * d + 2, 8 * d - 8, 8 * d - 4}:
            v5 += 1
            errs.append(f"V5 T-m1 d={d}: {sorted(s1)}")
        # 系T-m2: Ê(k=2) ∩ [1,8d-8] == {4, 4d-4, 4d+2, 8d-12, 8d-8}
        s2 = {v for v in pred_set(2, d) if v <= 8 * d - 8}
        if s2 != {4, 4 * d - 4, 4 * d + 2, 8 * d - 12, 8 * d - 8}:
            v5 += 1
            errs.append(f"V5 T-m2 d={d}: {sorted(s2)}")
        # 系T-m3: Ê(k=3) ∩ [1,4d+10] == {6, 12, 4d-6, 4d+2}
        s3 = {v for v in pred_set(3, d) if v <= 4 * d + 10}
        if s3 != {6, 12, 4 * d - 6, 4 * d + 2}:
            v5 += 1
            errs.append(f"V5 T-m3 d={d}: {sorted(s3)}")
        # 系T-kd: Ê(k=d) ∩ [1,6d-6] == {2d, 4d-4, 4d, 4d+2, 6d-12, 6d-6}
        sk = {v for v in pred_set(d, d) if v <= 6 * d - 6}
        if sk != {2 * d, 4 * d - 4, 4 * d, 4 * d + 2, 6 * d - 12, 6 * d - 6}:
            v5 += 1
            errs.append(f"V5 T-kd d={d}: {sorted(sk)}")
    print(f"[V5] published corollaries T-m1/m2/m3/kd reproduced from decomposition "
          f"(d=10,20,30): {'ALL PASS' if v5 == 0 else f'{v5} FAIL'}")

    if errs:
        print(f"\n{len(errs)} ERRORS (first 20):")
        for e in errs[:20]:
            print(" ", e)
    rc = v0 + v1 + v2 + v3 + v3x + v4 + v5
    print(f"ehat_triangle_check: {'ALL PASS' if rc == 0 else 'FAIL'} ({rc})")
    return rc


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
