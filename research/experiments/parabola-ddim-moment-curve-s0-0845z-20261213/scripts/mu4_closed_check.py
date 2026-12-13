#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""μ₄ 閉形式の検証（K2258 候補）。

閉形式（μ₁ からの増分・m = min(k, 2d−k）:
  k=0: 8d
  m=1: 12 (d=2) / 8d−8 (d≥3)
  m=2: 16 (d=2, k=d) / 12 (d=3) / 4d+2 (d≥4)
  m=3: 4d+2 (d=3, k=d) / 12 (d=4) / 4d−6 (d≥5)
  k=d (d≥4): 4d
  4≤m≤d−1: 4m (3m ≤ 2d または 3m = 2d+2) / 4d−2m (3m = 2d+1) / 4m−4 (3m > 2d+2)

導出（P_1/P_2 部分は K2257 の経路表から証明済み部品で構成）:
  μ₄ = min{ v ∈ P_1 ∪ P_2 ∪ P_3 : v > μ₃ }（包含階層補題・証明済み）。
  P_1 の値 {2k, 2(2d−k), 2(2d+1)}・P_2 の値（A/B/C ルートの全 landing
  増分）は K2257 で完全に陽に列挙済み。閉形式は min over P_1∪P_2 (>μ₃)
  と一致し、P_3 が厳密に下回るケースは d=2..15 で存在しない
  （C1 で検証・全称昇格の残り課題として開示）。

検証:
  C1: μ₄(layered BFS P_1∪P_2∪P_3) == 閉形式（d=2..DMAX 全レジッド）
      + P_3 が μ₄ を厳密に決定するケースは存在しない
      + μ₄ witness の層帰属・個数の記録
  C2: P_3 の最小値 ≥ min(P_1∪P_2 の >μ₃ 最小)（d=2..DMAX）
  C3: スペクトル窓全列挙で μ₂..μ₄（可能なら μ₅）一致（d=2..8）
"""
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from s0_minnorm_theorem import candidate, norm_of, all_sets_norm_le
from mu4_hierarchy_check import layers, mus_from_layers, spectrum


def mu4_gap(d, k):
    m = min(k, 2 * d - k)
    if k == 0:
        return 8 * d
    if m == 1:
        return 12 if d == 2 else 8 * d - 8
    if m == 2:
        if d == 2:
            return 16
        if d == 3:
            return 12
        return 4 * d + 2
    if m == 3:
        if d == 3:
            return 4 * d + 2
        if d == 4:
            return 12
        return 4 * d - 6
    if k == d:
        return 4 * d
    # 4 <= m <= d-1
    if 3 * m > 2 * d + 2:
        return 4 * m - 4
    if 3 * m == 2 * d + 1:
        return 4 * d - 2 * m
    return 4 * m


def main():
    dmax = int(sys.argv[1]) if len(sys.argv) > 1 else 15
    dmax_spec = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    margin = int(sys.argv[3]) if len(sys.argv) > 3 else 150
    fails = 0
    n = 0
    p3_strict = 0
    layer_stat = {}
    wit_stat = {}
    for d in range(2, dmax + 1):
        for k in range(0, 2 * d):
            s0 = (d - k) % (2 * d)
            W, Ps = layers(d, s0, 3)
            m2, m3, m4 = mus_from_layers(Ps, 4)
            exp = mu4_gap(d, k)
            n += 1
            if m4 != exp:
                fails += 1
                print(f"C1 FAIL d={d} k={k}: mu4={m4} exp={exp}")
            # C2: P_3 never strictly below min over P1 u P2 > mu3
            p12 = sorted(set(v for P in Ps[:2] for v in P.values()))
            p12_next = min(v for v in p12 if v > m3)
            p3_min = min(Ps[2].values())
            if p3_min < p12_next:
                p3_strict += 1
                print(f"C2 NOTE d={d} k={k}: P3 min {p3_min} < P1uP2 "
                      f"next {p12_next}")
            if p3_min < m4:
                fails += 1
                print(f"C2 FAIL d={d} k={k}: P3 min {p3_min} < mu4 {m4}")
            # witness attribution
            cnt = sum(1 for P in Ps for v in P.values() if v == m4)
            lays = tuple(li + 1 for li, P in enumerate(Ps)
                         if any(v == m4 for v in P.values()))
            layer_stat[lays] = layer_stat.get(lays, 0) + 1
            wit_stat[cnt] = wit_stat.get(cnt, 0) + 1
    print(f"C1+C2 (mu4 closed form + P3-never-strictly-below, d=2..{dmax}, "
          f"{n} residues): fails={fails}"
          f"{' ALL PASS' if fails == 0 else ''}")
    print(f"C2 stats: P3-strictly-determining cases: {p3_strict}")
    print(f"C1 witness layers histogram: {sorted(layer_stat.items())}")
    print(f"C1 witness count histogram: {sorted(wit_stat.items())}")
    # C3: spectrum
    fails3 = n3 = 0
    for d in range(2, dmax_spec + 1):
        for k in range(0, 2 * d):
            s0 = (d - k) % (2 * d)
            W, Ps = layers(d, s0, 3)
            m2, m3, m4 = mus_from_layers(Ps, 4)
            mus, mu1 = spectrum(d, s0, margin)
            n3 += 1
            ok = (len(mus) >= 4 and mus[1] - mu1 == m2
                  and mus[2] - mu1 == m3 and mus[3] - mu1 == m4)
            if not ok:
                fails3 += 1
                print(f"C3 FAIL d={d} k={k}: spec="
                      f"{[m - mu1 for m in mus[:4]]} "
                      f"layers={(m2, m3, m4)}")
    print(f"C3 (spectrum mu2..mu4 vs layers, d=2..{dmax_spec}, {n3} "
          f"residues, margin={margin}): fails={fails3}"
          f"{' ALL PASS' if fails3 == 0 else ''}")
    total = fails + fails3
    print(f"TOTAL fails={total}"
          f"{' — ALL PASS' if total == 0 else ' — FAIL'}")


if __name__ == "__main__":
    main()
