#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
並行移動共変性（骨格の翻訳不変性）の機械検証。

命題: G_d(s0, c) の骨格（禁止族・資格対・droppable・D_inf・d_inf）は
並行移動 t -> t+m で G_d(s0+2dm, c + 2m*s0 + 2dm^2) の骨格と一致する:
  {F+m: F ∈ forb(s0,c)} = forb(s0+2dm, c')
  {(tau+m, q+m)} = elig(s0', c')
  droppable も +m・D_inf/d_inf は不変。
（族は和・ノルム条件で定義され、各 skeleton 実装の窓 |t|<=isqrt(c)+1 は
  それぞれの族に対して網羅的なため、翻訳の前後でどちらも完全。）

検証 T1: (d, s0, c, m) の組（正負の m を含む）で族レベルの完全一致を確認。
"""
import json
import time
from math import isqrt
from itertools import combinations


def skeleton(s0, c, d):
    B = isqrt(c) + 1
    rng = range(-B, B + 1)
    size = 2 * d
    forb = set()
    for combo in combinations(rng, size):
        if sum(combo) != s0:
            continue
        if sum(t * t for t in combo) != c:
            continue
        forb.add(combo)
    elig = set()
    for combo in combinations(rng, size - 1):
        s = sum(combo)
        q = s0 - s
        if q in combo:
            continue
        if sum(t * t for t in combo) + q * q != c:
            continue
        elig.add((combo, q))
    droppable = sorted({q for _, q in elig})
    return forb, elig, droppable


def d_infty(forb, elig, droppable):
    valid = []
    L = len(droppable)
    for r in range(1, L + 1):
        for D in combinations(droppable, r):
            Ds = set(D)
            if not all(any(t in Ds for t in F) for F in forb):
                continue
            ok2 = True
            for q in D:
                if not any(all(t not in Ds for t in tau)
                           for tau, qq in elig if qq == q):
                    ok2 = False
                    break
            if ok2:
                valid.append(len(D))
    return (max(valid) if valid else 0), (min(valid) if valid else 0)


def main():
    t0 = time.time()
    lines = []
    fails = 0
    cases = [
        (3, 1, 27, 1), (3, 1, 27, -1), (3, 1, 27, 2),
        (3, 5, 31, -1),  # r=5 -> s0=-1 (鏡映側との整合)
        (3, 3, 43, 1), (3, 3, 43, 2), (3, 2, 24, -1),
        (3, 0, 28, 1), (3, 0, 28, -1), (3, 0, 42, 3),
        (4, 1, 59, 1), (4, 1, 59, -2), (4, 4, 44, 1),
        (4, 0, 60, 1), (5, 3, 101, 1), (5, 3, 101, -1),
        (3, 1, 111, 1), (3, 3, 115, 1), (3, 2, 104, 1),
    ]
    for d, s0, c, m in cases:
        s1 = s0 + 2 * d * m
        c1 = c + 2 * m * s0 + 2 * d * m * m
        forb0, elig0, drop0 = skeleton(s0, c, d)
        forb1, elig1, drop1 = skeleton(s1, c1, d)
        tf = {tuple(t + m for t in F) for F in forb0}
        te = {(tuple(t + m for t in tau), q + m) for tau, q in elig0}
        ok_f = (tf == forb1)
        ok_e = (te == elig1)
        ok_d = (sorted(q + m for q in drop0) == drop1)
        D0, d0 = d_infty(forb0, elig0, drop0)
        D1, d1 = d_infty(forb1, elig1, drop1)
        ok_i = (D0 == D1 and d0 == d1)
        ok = ok_f and ok_e and ok_d and ok_i
        fails += 0 if ok else 1
        lines.append(f"T1 d={d} ({s0},{c}) --m={m}--> ({s1},{c1}): "
                     f"forb {ok_f} elig {ok_e} droppable {ok_d} "
                     f"D_inf {D0}=={D1} {ok_i} "
                     f"{'OK' if ok else 'FAIL'}")
    verdict = "ALL PASS" if fails == 0 else "FAIL"
    lines.append(f"# translation_check: fails={fails} {verdict} "
                 f"(wall {time.time()-t0:.1f}s)")
    print("\n".join(lines))
    with open("translation_check.log", "w") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
