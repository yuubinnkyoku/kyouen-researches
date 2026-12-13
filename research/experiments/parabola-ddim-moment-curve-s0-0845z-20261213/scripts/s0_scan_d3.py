#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
G_3(s0, c) のレジッド別完全走査（s0=1..5・c<=118）。

d=3 の 2 モーメント族は s0 mod 6 の 6 レジッドに帰着する（並行移動共変性）:
  G_3(s0+6m, c + 2m*s0 + 6m^2) の骨格（禁止・資格・droppable・D_inf・d_inf）は
  G_3(s0, c) と m 並行移動で一致。r=0（s0≡0 mod 6）は K2241 で走査済み。
本スクリプトは残る 5 レジッド（r=1..5）を c<=118（c≡s0 mod 2）で走査:
  - skeleton: 禁止・資格・droppable・D_inf・n0（fixednorm_skeleton_general と同一ロジック）
  - census 交差: 非剛性ゲームの n ∈ {n0, n0+1} で s(n) が骨格予測 2n+1-D_inf と一致
  - 定理B（2n+1 <= s + 2*C(s,4)/5）の検査
  - K 側（d_inf）: valid D の最小サイズ（K2248 の双対フレームワーク）

出力: s0_scan_d3.jsonl（1行1ゲーム・追記再開可能）+ s0_scan_d3.log（サマリ）。
"""
import json
import os
import sys
import time
from math import comb, isqrt
from itertools import combinations

from fixednorm_census import census_s

OUT = "s0_scan_d3.jsonl"


def skeleton(s0, c, d=3):
    B = isqrt(c) + 1
    rng = range(-B, B + 1)
    size = 2 * d
    forb = []
    for combo in combinations(rng, size):
        if sum(combo) != s0:
            continue
        if sum(t * t for t in combo) != c:
            continue
        forb.append(combo)
    elig = []
    for combo in combinations(rng, size - 1):
        s = sum(combo)
        q = s0 - s
        if q in combo:
            continue
        if sum(t * t for t in combo) + q * q != c:
            continue
        elig.append((combo, q))
    droppable = sorted({q for _, q in elig})
    return forb, elig, droppable, B


def d_infty_dual(forb, elig, droppable):
    """valid D の最大サイズ D_inf と最小サイズ d_inf を全列挙で計算。"""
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
                valid.append(list(D))
    if not valid:
        return 0, 0, [[]]
    return max(len(v) for v in valid), min(len(v) for v in valid), valid


def main():
    cmax = int(sys.argv[1]) if len(sys.argv) > 1 else 118
    budget = float(sys.argv[2]) if len(sys.argv) > 2 else 240.0
    t0 = time.time()
    done = set()
    if os.path.exists(OUT):
        with open(OUT) as f:
            for line in f:
                try:
                    rec = json.loads(line)
                    done.add((rec["s0"], rec["c"]))
                except Exception:
                    pass
    out = open(OUT, "a")
    nrigid = 0
    ncensus = 0
    fails = 0
    for s0 in range(1, 6):
        for c in range(s0 % 2 if s0 % 2 == 1 else 2, cmax + 1, 2):
            if (s0, c) in done:
                continue
            if time.time() - t0 > budget:
                out.close()
                print(f"# budget reached at s0={s0} c={c} — resume next run")
                return
            forb, elig, droppable, B = skeleton(s0, c)
            if not forb:
                rec = dict(s0=s0, c=c, rigid=True)
                out.write(json.dumps(rec) + "\n")
                out.flush()
                continue
            nrigid += 1
            n0 = 0
            for F in forb:
                n0 = max(n0, max(abs(t) for t in F))
            for tau, q in elig:
                n0 = max(n0, max(abs(t) for t in tau), abs(q))
            Dinf, dinf, valid = d_infty_dual(forb, elig, droppable)
            rec = dict(s0=s0, c=c, rigid=False, nforb=len(forb),
                       droppable=droppable, D_inf=Dinf, d_inf=dinf, n0=n0,
                       s_formula=f"s(n)=2n+1-{Dinf} for n>={n0}",
                       K_formula=f"K(n)=2n+1-{dinf} for n>={n0}")
            # census crosscheck
            cens = {}
            ok_all = True
            for n in (n0, n0 + 1):
                s, wm, _ = census_s(n, 3, s0, c)
                pred = 2 * n + 1 - Dinf
                ok = (s == pred)
                b_ok = (2 * n + 1 <= s + 2 * comb(s, 4) / 5 + 1e-9) if s else True
                cens[n] = dict(s=s, pred=pred, ok=ok, theoremB=b_ok)
                ok_all = ok_all and ok and b_ok
                ncensus += 1
            rec["census"] = cens
            rec["census_ok"] = ok_all
            if not ok_all:
                fails += 1
            out.write(json.dumps(rec) + "\n")
            out.flush()
    out.close()
    print(f"# s0_scan_d3 cmax={cmax}: non-rigid={nrigid} census_points={ncensus} "
          f"fails={fails} {'ALL PASS' if fails == 0 else 'FAIL'} "
          f"(wall {time.time()-t0:.1f}s)")


if __name__ == "__main__":
    main()
