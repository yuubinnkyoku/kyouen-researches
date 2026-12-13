#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ê（単一交換のみ）で μ 表の 6 最小が再現するかの全レジッド調査（F必要性マップ）。

T3 (K2267) は Ê∪F で全レジッド exact。本スクリプトは Ê のみの 6最小distinct を
正確な μ 表（層別BFS・K2258 で μ₇ まで厳密）と比較し、F 値（multi-exchange）
が必要なレジッドを特定する。

予想される結果（d=2..70・5037レジッド）:
  Ê のみで完全再現: m=0 全レジッド（系T-k0 と整合）と m>=5 全レジッド。
  F 必需: m=1 全レジッド（8d-2, 8d+2 = F_U1/F_U2）
          m=2 全レジッド except d=5（4d+8 = F_V1）
          m=3 全レジッド except d=4（4d+6, 4d+10 = F_V2/F_V3）
          m=4 の3レジッドのみ: (4,4) sporadic 28、(8,4)/(8,12) F_m4 40。
  すなわち multi-exchange 値が第6最小に入るのは m<=3 分支と m=4 の3レジッドのみ。
"""
import sys
from model_check import type_A_values, type_BC_values


def load_mu_table(tsv):
    rows = []
    with open(tsv) as f:
        header = f.readline().split("\t")
        assert header[:4] == ["d", "k", "m", "s0"], header
        for line in f:
            p = line.rstrip("\n").split("\t")
            if not p or not p[0]:
                continue
            d, k, m, s0 = int(p[0]), int(p[1]), int(p[2]), int(p[3])
            rows.append((d, k, m, s0, tuple(int(x) for x in p[4:10])))
    return rows


def main():
    tsv = sys.argv[1] if len(sys.argv) > 1 else "mu_all_d70.tsv"
    rows = load_mu_table(tsv)
    mism = 0
    mismatch_by_m = {}
    total_by_m = {}
    examples = {}
    for (d, k, m, s0, mus) in rows:
        CAP = 13 * d + 40
        E = sorted(set(type_A_values(d, k, CAP) | type_BC_values(d, k, CAP)))
        six = E[:6]
        total_by_m[m] = total_by_m.get(m, 0) + 1
        if six != list(mus):
            mism += 1
            mismatch_by_m[m] = mismatch_by_m.get(m, 0) + 1
            missing = tuple(sorted(set(mus) - set(six)))
            examples.setdefault(m, []).append((d, k, missing))
    print(f"total registers: {len(rows)}, Ehat-only mismatches (F needed): {mism}")
    print("mismatch (F-needed) counts by m:", dict(sorted(mismatch_by_m.items())))
    for m in sorted(mismatch_by_m):
        exs = examples[m]
        print(f"m={m}: {mismatch_by_m[m]}/{total_by_m[m]} registers need F; examples:")
        for (d, k, missing) in exs[:3]:
            print(f"  (d={d},k={k}) missing={missing}")
        dist = {}
        for (d, k, missing) in exs:
            dist[len(missing)] = dist.get(len(missing), 0) + 1
        print(f"  missing-count distribution: {dist}")
    okm = [mm for mm in sorted(total_by_m) if mm not in mismatch_by_m]
    print("branches with ZERO F-needed registers (pure single-exchange):",
          okm if len(okm) < 12 else f"{okm[:6]}...{okm[-3:]} ({len(okm)} values)")
    return mism


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
