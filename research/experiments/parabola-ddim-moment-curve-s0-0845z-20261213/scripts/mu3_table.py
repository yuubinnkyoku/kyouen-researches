#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""μ₃ 閉形式表の生成 (d=2..15・全レジッド)。

mu3_gap(d, k) = min(P1_2(k), R(k)) の閉形式と、経路分解・witness 数を
構造計算 (列挙なし) で表化する。スペクトル列挙との突合は mu3_final_check.py。
"""
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
DEV = os.path.join(os.path.dirname(HERE), "scripts")
if os.path.isdir(DEV):
    sys.path.insert(0, DEV)
from s0_minnorm_theorem import candidate, norm_of, blocks_of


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


def structural(d, k):
    """P1_2, R, μ3 gap, witness 数を構造計算 (明示 witness のみ・列挙なし)。"""
    s0 = (d - k) % (2 * d)
    W = tuple(candidate(d, s0))
    mu1 = norm_of(W)
    P1 = [(X, inc) for X, inc in exchanges_of(W) if inc > 0]
    known = {W} | {X for X, _ in P1}
    landings = []
    for w, inc1 in P1:
        for X, inc2 in exchanges_of(w):
            if X in known or inc2 <= 0:
                continue
            landings.append((X, inc1 + inc2))
    p1incs = sorted(set(i for _, i in P1))
    p1_2 = p1incs[1] if len(p1incs) > 1 else None
    R = min(t for _, t in landings) if landings else None
    cands = [c for c in [p1_2, R] if c is not None]
    gap = min(cands)
    wit = {X for X, t in landings if t == gap and R == gap}
    wit |= {X for X, inc in P1 if p1_2 == gap and inc == p1_2}
    # 経路帰属 (witness がどの P1 member 経由か)
    return dict(mu1=mu1, p1_2=p1_2, R=R, gap=gap, nwit=len(wit))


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
    return 2 * (2 * d + 1) + 2 * min(k - 1, 2 * d - k + 1)


def r_closed(d, k):
    rs = [v for v in (e1_route(d, k), e1_route(d, 2 * d - k), e2_route(d, k))
          if v is not None]
    return min(rs)


def p1_2_closed(d, k):
    if k == 0:
        return None
    if k in (1, d, 2 * d - 1):
        return 2 * (2 * d + 1)
    return 2 * max(k, 2 * d - k)


def mu3_gap_closed(d, k):
    c = [v for v in (p1_2_closed(d, k), r_closed(d, k)) if v is not None]
    return min(c)


def main():
    fails = 0
    rows = []
    print("d\tk\tm\tmu1\tP1_2\troutes(E1,E3,E2)\tR\tmu3-mu1\twit")
    for d in range(2, 16):
        for k in range(0, 2 * d):
            st = structural(d, k)
            m = min(k, 2 * d - k)
            rt = (e1_route(d, k), e1_route(d, 2 * d - k), e2_route(d, k))
            # 閉形式との突合
            if st["gap"] != mu3_gap_closed(d, k):
                fails += 1
                print(f"CLOSED-FORM FAIL d={d} k={k}: {st['gap']} != "
                      f"{mu3_gap_closed(d, k)}")
            row = (f"{d}\t{k}\t{m}\t{st['mu1']}\t{st['p1_2']}\t"
                   f"{rt}\t{st['R']}\t{st['gap']}\t{st['nwit']}")
            print(row)
            rows.append(row)
    # k=d での K2246/K2249 との整合 (s0=0 第3値)
    print("\nk=d (s0=0) third-value consistency with K2246/K2249:")
    for d in range(2, 9):
        gap = mu3_gap_closed(d, d)
        expect = {2: 4 * d + 2, 3: 4 * d}.get(d, 4 * d - 4)
        ok = gap == expect
        print(f"  d={d}: mu3-mu1={gap} expect={expect} "
              f"{'OK' if ok else 'FAIL'}")
        if not ok:
            fails += 1
    print(f"\nmu3_table: fails={fails} {'ALL PASS' if fails == 0 else 'FAIL'}")
    outdir = os.path.join(os.path.dirname(HERE), "output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "mu3_table.tsv"), "w") as f:
        f.write("d\tk\tm\tmu1\tP1_2\troutes(E1,E3,E2)\tR\tmu3-mu1\twit\n")
        f.write("\n".join(rows) + "\n")


if __name__ == "__main__":
    main()
