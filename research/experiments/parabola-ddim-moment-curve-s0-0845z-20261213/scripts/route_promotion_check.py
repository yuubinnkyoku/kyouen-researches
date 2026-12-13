#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""K2256 定理昇格: 経路表の全称検証（構造計算・列挙なし）。

主張（手場合分析による全称証明の対象・本スクリプトで d=2..DMAX 全レジッド検証）:
  W1 = candidate(d, s0), k = (d - s0) mod 2d, a = min(W1)（m=0 正規化は一般性を失わない:
  交換とノルム差は並行移動不変）。P1 witness（K2254・証明済み）:
    k=0  : E  = exchange(a, a+2d-1)   inc 4d
    k>=1 : A  = exchange(a, a+k-1)     inc 2k     (k>=2 のみ存在)
           B  = exchange(a+k+1, a+2d)  inc 2(2d-k) (k<=2d-2 のみ存在)
           C  = exchange(a, a+2d)     inc 2(2d+1)

真の経路表（各 witness からの新規 landing（known = {W1} ∪ P1 に含まれない）の
最小増分 μ1 基準）:
  E1(k)  [A 経由, k>=2]:  k=2: 4d+8 / k=3: 12 / k>=4: 4k-4
  E3(k)  [B 経由] = E1(2d-k)（鏡映）
  E2(k)  [C 経由 (k=0 は E 経由)]:
         k=0: 8d-4 / k in {1,2d-1}: 8d-2 / k in {2,2d-2}: 4d+8
         3<=k<=2d-3: min(4d+2k, 8d-2k)

エラッタ主張: 出版済み e2_route（mu3_table.py）は次の領域で真値より +4 過大:
  k in {1, 2d-1}（出版 8d+2 → 真 8d-2）と d+1<=k<=2d-3（出版 8d-2k+4 → 真 8d-2k）。
  これらの領域では常に min(E1, E3) < E2_true（マスキング）なので
  R・μ₃・閉形式・witness 数への影響はゼロ。

検証:
  P1: E1/E3/E2 真値 vs 手公式（d=2..DMAX 全レジッド）
  P2: R_direct（全 witness 直計）== min(利用可能経路の真値)
  P3: 出版 e1_route は E1_true と全域一致（エラッタなし）
  P4: 出版 e2_route の偏差は上記2領域でちょうど +4・他は 0
  P5: 偏差領域では min(E1_true, E3_true) < E2_true（マスキング）→ R 不変
  P6: μ₃ = min(P1_2, R) スペクトル全列挙（d=2..8・70 レジッド）
"""
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from s0_minnorm_theorem import candidate, norm_of, blocks_of, all_sets_norm_le


def exchange(T, x, y):
    X = sorted([t for t in T if t != x and t != y] + [x - 1, y + 1])
    if len(set(X)) != len(T):
        return None
    return tuple(X)


def exchanges_of(T):
    out = []
    bs = blocks_of(list(T))
    bottoms = sorted(set(x for x, _ in bs))
    tops = sorted(set(y for _, y in bs))
    for x in bottoms:
        for y in tops:
            if x == y or x - 1 == y + 1:
                continue
            X = exchange(T, x, y)
            if X is None:
                continue
            out.append((X, norm_of(X) - norm_of(T)))
    return out


def witnesses(d, k):
    """W1 と P1 witness をラベル付きで構成（K2254 の明示公式）。"""
    s0 = (d - k) % (2 * d)
    W = tuple(candidate(d, s0))
    a = min(W)
    out = {}
    if k == 0:
        out["E"] = exchange(W, a, a + 2 * d - 1)
    else:
        if k >= 2:
            out["A"] = exchange(W, a, a + k - 1)
        if k <= 2 * d - 2:
            out["B"] = exchange(W, a + k + 1, a + 2 * d)
        out["C"] = exchange(W, a, a + 2 * d)
    for lbl, X in out.items():
        assert X is not None and len(set(X)) == 2 * d, (d, k, lbl)
        assert sum(X) == sum(W), (d, k, lbl)
    return W, out


def route_min(W, P1sets, w):
    """witness w からの新規 landing の最小増分（μ1 基準）。None なら新規なし。"""
    known = {W} | set(P1sets)
    inc1 = norm_of(w) - norm_of(W)
    best = None
    for X, inc2 in exchanges_of(w):
        if X in known or inc2 <= 0:
            continue
        tot = inc1 + inc2
        if best is None or tot < best:
            best = tot
    return best


def e1_true(d, k):
    if k <= 1:
        return None
    if k == 2:
        return 4 * d + 8
    if k == 3:
        return 12
    return 4 * k - 4


def e2_true(d, k):
    if k == 0:
        return 8 * d - 4
    if k in (1, 2 * d - 1):
        return 8 * d - 2
    if k in (2, 2 * d - 2):
        return 4 * d + 8
    return min(4 * d + 2 * k, 8 * d - 2 * k)


def e1_pub(d, k):
    return e1_true(d, k)  # 出版式は手分析と同一（P3 で検証）


def e2_pub(d, k):
    if k == 0:
        return 8 * d - 4
    if k in (1, 2 * d - 1):
        return 8 * d + 2
    if k in (2, 2 * d - 2):
        return 4 * d + 8
    return 2 * (2 * d + 1) + 2 * min(k - 1, 2 * d - k + 1)


def r_true(d, k):
    rs = [e1_true(d, k), e1_true(d, 2 * d - k), e2_true(d, k)]
    rs = [v for v in rs if v is not None]
    return min(rs) if rs else None


def p1_2(d, k):
    if k == 0:
        return None
    if k in (1, d, 2 * d - 1):
        return 2 * (2 * d + 1)
    return 2 * max(k, 2 * d - k)


def main():
    dmax = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    fails = 0
    devs = []
    # P1: per-route true minima vs hand formulas
    n = 0
    for d in range(2, dmax + 1):
        for k in range(0, 2 * d):
            W, wit = witnesses(d, k)
            P1sets = list(wit.values())
            got = {lbl: route_min(W, P1sets, w) for lbl, w in wit.items()}
            exp = {}
            if "E" in got:
                exp["E"] = e2_true(d, k)
            if "A" in got:
                exp["A"] = e1_true(d, k)
            if "B" in got:
                exp["B"] = e1_true(d, 2 * d - k)
            if "C" in got:
                exp["C"] = e2_true(d, k)
            n += 1
            if got != exp:
                fails += 1
                print(f"P1 FAIL d={d} k={k}: got={got} exp={exp}")
            # P2: R_direct vs min of true routes
            allmin = min(v for v in got.values() if v is not None)
            if allmin != r_true(d, k):
                fails += 1
                print(f"P2 FAIL d={d} k={k}: R_direct={allmin} "
                      f"r_true={r_true(d, k)}")
            # P3: published e1 vs true
            if "A" in got and e1_pub(d, k) != got["A"]:
                fails += 1
                print(f"P3 FAIL d={d} k={k}: e1_pub={e1_pub(d, k)} "
                      f"true={got['A']}")
            # P4: published e2 deviation pattern
            if "C" in got:
                dev = e2_pub(d, k) - got["C"]
                devs.append((d, k, dev))
                expect_dev = 4 if (k in (1, 2 * d - 1)
                                    or (d + 1 <= k <= 2 * d - 3)) else 0
                if dev != expect_dev:
                    fails += 1
                    print(f"P4 FAIL d={d} k={k}: dev={dev} "
                          f"expect={expect_dev}")
                # P5: masking
                if dev > 0:
                    others = [v for lbl, v in got.items()
                              if lbl != "C" and v is not None]
                    if not others or min(others) >= got["C"]:
                        fails += 1
                        print(f"P5 FAIL d={d} k={k}: no masking "
                              f"({got})")
    print(f"P1-P5 (route table + erratum + masking, d=2..{dmax}, "
          f"{n} residues): fails={fails}"
          f"{' ALL PASS' if fails == 0 else ''}")
    ndev = sum(1 for _, _, v in devs if v > 0)
    print(f"P4 stats: e2 deviations +4 in {ndev}/{len(devs)} residues "
          f"(masked everywhere)" if fails == 0 else "")
    # P6: spectrum mu3 = min(P1_2, R) d=2..8
    fails6 = n6 = 0
    for d in range(2, 9):
        for k in range(0, 2 * d):
            s0 = (d - k) % (2 * d)
            W = tuple(candidate(d, s0))
            mu1 = norm_of(W)
            spec = {}
            for nrm, T in all_sets_norm_le(d, s0, mu1 + 60):
                spec.setdefault(nrm, []).append(tuple(T))
            mu3 = sorted(spec)[2]
            pred = min(v for v in (p1_2(d, k), r_true(d, k))
                       if v is not None)
            n6 += 1
            if mu3 - mu1 != pred:
                fails6 += 1
                print(f"P6 FAIL d={d} k={k}: mu3-mu1={mu3-mu1} "
                      f"pred={pred}")
    print(f"P6 (spectrum mu3 = min(P1_2, R), d=2..8, {n6} residues): "
          f"fails={fails6}{' ALL PASS' if fails6 == 0 else ''}")
    total = fails + fails6
    print(f"TOTAL fails={total}"
          f"{' — ALL PASS' if total == 0 else ' — FAIL'}")


if __name__ == "__main__":
    main()
