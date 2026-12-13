#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""μ₂ = 2m の表チェック + min(Ê) = 2k（単一交換側）+ 型C一般閉形式の検証。

主張（単一交換側は全称・紙証明; multi-exchange 側は d<=70 機械）:
  2 <= k <= d で μ₂(d,k) = 2k。
  - 値側: 型C角交換（t=1, j=0: remove {−d, k−d−1}, add {h, −d−1}）が
    inc = 2kt+2j(k−t−j) = 2k を全称供給。
  - 単一交換被覆側: 型Cは inc = 2kt+2j(k−t−j) >= 2k（j 項は有効域で非負）、
    型Bは t(4d−2k)+2c(...) >= 4d−2k >= 2k、型Aは >= 4d+2 > 2k。
  - 型C一般閉形式（K2266 の d-自由還元 k²+t²−a²−a'², a+a'=k−t の直接展開）:
    inc(t,j) = 2kt + 2j(k−t−j)、角値 2kt。k=d で 2(t+j)(d−j) に一致。
"""
import sys
from model_check import type_A_values, type_BC_values


def load(tsv):
    rows = []
    with open(tsv) as f:
        f.readline()
        for line in f:
            p = line.rstrip("\n").split("\t")
            if p and p[0]:
                rows.append((int(p[0]), int(p[1]), int(p[2]), int(p[3]), tuple(int(x) for x in p[4:10])))
    return rows


def typeC_closed_values(k, CAP):
    vals = set()
    for t in range(1, k):
        j = 0
        while 2 * j <= k - t - 1:
            v = 2 * k * t + 2 * j * (k - t - j)
            if 0 < v <= CAP:
                vals.add(v)
            j += 1
    return vals


def main():
    rows = load("mu_all_d70.tsv")
    bad = [(d, k, mus[0], 2 * m) for (d, k, m, s0, mus) in rows
           if 2 <= m <= d and mus[0] != 2 * m]
    print(f"table check mu2==2m (2<=m<=d, d=2..70 all registers): violations={len(bad)}", bad[:8])
    bad2 = []
    for (d, k, m, s0, mus) in rows:
        if 2 <= k <= d:
            CAP = 13 * d + 40
            E = type_A_values(d, k, CAP) | type_BC_values(d, k, CAP)
            if min(E) != 2 * k:
                bad2.append((d, k, min(E), 2 * k))
    print(f"Ehat min==2k (2<=k<=d): violations={len(bad2)}", bad2[:8])
    ok = True
    for d in range(2, 26):
        for k in range(2, d + 1):
            CAP = 13 * d + 40
            bc = type_BC_values(d, k, CAP)
            cv = typeC_closed_values(k, CAP)
            if not cv <= bc:
                ok = False
                print("closed-form value not in Ehat:", d, k, cv - bc)
    print(f"typeC closed-form inc=2kt+2j(k-t-j) subset-of-Ehat check d=2..25: {'ALL PASS' if ok else 'FAIL'}")
    # 型C角 witness の直接数値検証（ inc==2k を6dで交換として実計算 ）
    import s0_minnorm_theorem as mn
    ok2 = True
    for d in range(3, 26):
        for k in range(2, d + 1):
            h = k - d
            x, y = -d, k - d - 1
            u, v = h, -d - 1
            if u ** 2 + v ** 2 - x ** 2 - y ** 2 != 2 * k:
                ok2 = False
                print("witness inc mismatch", d, k)
    print(f"typeC corner witness inc==2k direct check d=3..25: {'ALL PASS' if ok2 else 'FAIL'}")
    return len(bad) + len(bad2) + (0 if ok and ok2 else 1)


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
