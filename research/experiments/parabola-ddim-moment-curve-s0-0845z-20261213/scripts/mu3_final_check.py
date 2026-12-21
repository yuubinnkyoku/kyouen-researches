#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""μ3 決定問題の包括検証 (最終版)。

主張 (K2254): P1 = pred(W1) は4場合の明示公式。
主張 (K2255): 局所最小は W1 唯一 (分類: 単一ブロック or 2ブロックgap-1)。
  帰結: 任意の集合は W1 へノルム減少チェーンで帰着 (唯一アトラクター)。
主張 (K2256): μ3 - μ1 = min(P1_2(k), R(k)),
  R(k) = min(E1route, E3route, E2route) (明示経路公式)。

V1: P1 公式 d=2..8 ×全レジッド×3サンプル (210)
V2: R 経路分解 d=2..15 全レジッド (列挙なし・明示 witness の直接計算と突合)
V3: μ3 = min(P1_2, R) スペクトル列挙 d=2..8 (70)
V5: μ3 witness 数 = #pred(P1)新規@R + #P1@P1_2 (d=2..8)
V6: 局所最小分類 + W1 唯一性 (d=3..5, 窓内全集合)
V7: μ3 witness ∈ P1 ∪ pred(P1) (d=2..8)
"""
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
DEV = os.path.join(os.path.dirname(HERE), "scripts")
if os.path.isdir(DEV):
    sys.path.insert(0, DEV)
from s0_minnorm_theorem import all_sets_norm_le, candidate, norm_of, blocks_of


def w1(d, s0):
    return tuple(candidate(d, s0))


def exchanges_of(T):
    out = []
    bs = blocks_of(list(T))
    bottoms = sorted(set(x for x, _ in bs))
    tops = sorted(set(y for _, y in bs))
    for x in bottoms:
        for y in tops:
            if x == y or x - 1 == y + 1:
                continue
            X = tuple(sorted([t for t in T if t != x and t != y] + [x - 1, y + 1]))
            if len(set(X)) != len(T):
                continue
            out.append((X, norm_of(X) - norm_of(T)))
    return out


def p1_of(d, s0):
    W = w1(d, s0)
    P1 = [(X, inc) for X, inc in exchanges_of(W) if inc > 0]
    return W, P1


def r_landings(d, s0):
    """pred(P1) の新規 landing とその μ1 からの増分。"""
    W, P1 = p1_of(d, s0)
    known = {W} | {X for X, _ in P1}
    out = []
    for w, inc1 in P1:
        for X, inc2 in exchanges_of(w):
            if X in known or inc2 <= 0:
                continue
            out.append((X, inc1 + inc2))
    return out


def r_computed(d, s0):
    ls = r_landings(d, s0)
    return min(t for _, t in ls) if ls else None


def e1_route(d, k):
    if k <= 1:
        return None
    if k == 2:
        return 4 * d + 8
    if k == 3:
        return 12
    return 4 * k - 4


def e2_route(d, k):
    if k == 0:
        return 8 * d - 4
    if k in (1, 2 * d - 1):
        return 8 * d + 2
    if k in (2, 2 * d - 2):
        return 4 * d + 8
    # 3 <= k <= 2d-3
    return 2 * (2 * d + 1) + 2 * min(k - 1, 2 * d - k + 1)


def routes(d, k):
    out = []
    for name, v in (("E1", e1_route(d, k)), ("E3", e1_route(d, 2 * d - k)),
                    ("E2", e2_route(d, k))):
        if v is not None:
            out.append((name, v))
    return out


def r_formula(d, k):
    rs = routes(d, k)
    return min(v for _, v in rs) if rs else None


def p1_2(d, k):
    if k == 0:
        return None
    if k in (1, d, 2 * d - 1):
        return 2 * (2 * d + 1)
    return 2 * max(k, 2 * d - k)


def main():
    fails_total = 0
    # V1
    fails = n = 0
    for d in range(2, 9):
        for r in range(0, 2 * d):
            for s0 in (r, r + 2 * d, r - 2 * d):
                W, P1 = p1_of(d, s0)
                k = (d - s0) % (2 * d)
                got = {}
                for X, inc in P1:
                    got[inc] = got.get(inc, 0) + 1
                if k == 0:
                    exp = {4 * d: 1}
                elif k in (1, 2 * d - 1):
                    exp = {2 * (2 * d - 1): 1, 2 * (2 * d + 1): 1}
                else:
                    exp = {}
                    for i in (2 * k, 2 * (2 * d - k), 2 * (2 * d + 1)):
                        exp[i] = exp.get(i, 0) + 1
                n += 1
                if got != exp:
                    fails += 1
                    print(f"V1 FAIL d={d} s0={s0} k={k}: {got} != {exp}")
    print(f"V1 (P1 formula, {n} cases): fails={fails}"
          f"{' ALL PASS' if fails == 0 else ''}")
    fails_total += fails
    # V2
    fails = n = 0
    for d in range(2, 16):
        for r in range(0, 2 * d):
            k = (d - r) % (2 * d)
            Rc = r_computed(d, r)
            Rf = r_formula(d, k)
            n += 1
            if Rc != Rf:
                fails += 1
                print(f"V2 FAIL d={d} k={k}: computed={Rc} formula={Rf} "
                      f"routes={routes(d, k)}")
    print(f"V2 (route decomposition, {n} cases): fails={fails}"
          f"{' ALL PASS' if fails == 0 else ''}")
    fails_total += fails
    # V3 + V5 + V7
    fails = n = 0
    for d in range(2, 9):
        for r in range(0, 2 * d):
            s0 = r
            W = w1(d, s0)
            mu1 = norm_of(W)
            k = (d - s0) % (2 * d)
            spec = {}
            for nrm, T in all_sets_norm_le(d, s0, mu1 + 60):
                spec.setdefault(nrm, []).append(tuple(T))
            norms = sorted(spec)
            mu3 = norms[2]
            P1v, Rv = p1_2(d, k), r_formula(d, k)
            pred = min(c for c in [P1v, Rv] if c is not None)
            n += 1
            ok3 = (mu3 - mu1) == pred
            # V5: witness count (distinct landing sets)
            _, P1 = p1_of(d, s0)
            ls = r_landings(d, s0)
            wit = {X for X, t in ls if t == pred and Rv == pred}
            wit |= {X for X, inc in P1 if P1v == pred and inc == P1v}
            ok5 = wit == set(spec[mu3])
            # V7
            ok7 = all(X in (wit | {X for X, _ in ls} | {X for X, _ in P1})
                      for X in spec[mu3])
            if not (ok3 and ok5 and ok7):
                fails += 1
                print(f"V3/5/7 FAIL d={d} r={r} k={k}: mu3-mu1={mu3-mu1} "
                      f"pred={pred} P1_2={P1v} R={Rv} "
                      f"cnt={len(spec[mu3])} pred_cnt={len(wit)} "
                      f"ok3={ok3} ok5={ok5} ok7={ok7}")
    print(f"V3+V5+V7 (spectrum mu3 + witness sets, {n} cases): fails={fails}"
          f"{' ALL PASS' if fails == 0 else ''}")
    fails_total += fails
    # V6: 分類 + W1 唯一性
    fails = n = nloc = 0
    for d in range(3, 6):
        for r in range(0, 2 * d):
            s0 = r
            W = w1(d, s0)
            mu1 = norm_of(W)
            for nrm, T in all_sets_norm_le(d, s0, mu1 + 40):
                T = tuple(T)
                n += 1
                bs = blocks_of(list(T))
                # 分類: 内向き交換なし ⟺ (b=1) or (b=2 and gap=1)
                cls = (len(bs) == 1 or
                       (len(bs) == 2 and bs[1][0] - bs[0][1] == 2))
                hasin = any(inc < 0 for X, inc in exchanges_of(T))
                if cls != (not hasin):
                    fails += 1
                    print(f"V6 FAIL d={d} s0={s0} T={T}")
                if not hasin:
                    nloc += 1
                    if T != W:
                        fails += 1
                        print(f"V6b FAIL d={d} s0={s0}: local min {T} != W1 {W}")
    print(f"V6 (local-min classification + uniqueness, {n} sets, "
          f"{nloc} local minima): fails={fails}"
          f"{' ALL PASS' if fails == 0 else ''}")
    fails_total += fails
    print(f"TOTAL fails={fails_total}"
          f"{' — ALL PASS' if fails_total == 0 else ' — FAIL'}")


if __name__ == "__main__":
    main()
