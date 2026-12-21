#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""μ₈ 拡張計算（d=DMIN..DMAX）+ shallow階層検査（j=8）。

プロトコル（公開 mu8_scan.py・mu7-shallow-0915zキットと同一・capのみ高速化）:
  - K2258 包含定理（全称・証明済み）: μ₈ witness は深さ ≤ 7。
  - BFS（unit outward exchange・mu4_hierarchy_check.exchanges_of と同一ロジック）
    で深さ 7・norm cap 付きで全到達集合を列挙し、8番目の distinct 増分 = μ₈
    （μ₁=0 が第1 distinct なので、増分値の第 (8−1) 最小）。
  - 各経路で norm は狭義単調増加（inc > 0 のみ通過）するため、
    cap ≥ μ₈ なら witness は必ず BFS 内に現れる（cap の正当性）。
  - 自己検証: cap を μ₈ に切り詰めて再計算し一致確認（cap 非依存性）。
  - shallow 検査: 深さ 6 でも同じ値（K2263 j=8 予想の拡張レンジ検証）。

高速化（公開版との差分・正当性は上記のとおり）:
  初期 cap を 16d+80 でなく E8 = parametric Ê の8番目の最小値にする。
  Ê 値は深さ1で到達可能なので μ₈ ≤ E8 が保証され、cap ≥ μ₈ が成り立つ。
  検証 V-cap: --fullcap 指定レンジでは公開プロトコル（cap 16d+80）とも
  照合し一致を確認する（本キットの実運行では d≤20 で capdiff=0）。

使用法:
  python3 mu8_ext_scan.py DMIN DMAX [--fullcap DMAX2]
出力:
  output/mu8_ext_data.json / output/mu8_ext_table.tsv（stdout に進行ログ）

依存（本キットに verbatim 収録・正規位置は allbranch-1045z キット）:
  s0_minnorm_theorem.py / mu4_hierarchy_check.py / model_check.py
"""
import json
import os
import sys
import time

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE, "scripts"))
from s0_minnorm_theorem import candidate, norm_of
from mu4_hierarchy_check import exchanges_of
from model_check import type_A_values, type_BC_values, cap as model_cap


def bfs_seen(d, s0, cap, maxdepth):
    """BFS to maxdepth with norm cap. Return {set: depth}（W1 含む depth 0）。"""
    W = tuple(candidate(d, s0))
    mu1 = norm_of(W)
    limit = mu1 + cap
    seen = {W: 0}
    frontier = [W]
    for depth in range(1, maxdepth + 1):
        nxt = []
        for T in frontier:
            for X, inc in exchanges_of(T):
                if inc <= 0 or norm_of(X) > limit:
                    continue
                if X in seen:
                    continue
                seen[X] = depth
                nxt.append(X)
        frontier = nxt
    return seen


def nth_gap(d, s0, cap, maxdepth, n=8):
    seen = bfs_seen(d, s0, cap, maxdepth)
    mu1 = norm_of(tuple(candidate(d, s0)))
    norms = sorted(set(norm_of(X) for X in seen))
    if len(norms) < n:
        return None
    return norms[n - 1] - mu1


def e8_param(d, k):
    """parametric Ê の8番目の最小 distinct 値（cap は model_check の cap(d)）。"""
    CAP = model_cap(d)
    vals = type_A_values(d, k, CAP) | type_BC_values(d, k, CAP)
    s = sorted(vals)
    if len(s) < 8:
        return None
    return s[7]


def scan(dmin, dmax, fullcap_dmax=0):
    t0 = time.time()
    rows = []
    fails = 0
    shallow_fail = 0
    capdiff = 0
    for d in range(dmin, dmax + 1):
        for r in range(0, 2 * d):
            k = (d - r) % (2 * d)
            s0 = r
            e8 = e8_param(d, k)
            assert e8 is not None, (d, k)
            cap0 = min(16 * d + 80, e8)
            g8 = nth_gap(d, s0, cap0, 7)
            if g8 is None:
                fails += 1
                print(f"FAIL d={d} k={k}: <8 values below cap {cap0}", flush=True)
                continue
            g8b = nth_gap(d, s0, g8, 7)
            if g8b != g8:
                fails += 1
                print(f"SELFFAIL d={d} k={k}: {g8} vs {g8b}", flush=True)
            g8d6 = nth_gap(d, s0, g8, 6)
            shallow = (g8d6 == g8)
            if not shallow:
                shallow_fail += 1
                if shallow_fail <= 10:
                    print(f"SHALLOW-FAIL d={d} k={k} m={min(k,2*d-k)}: "
                          f"d6={g8d6} d7={g8}", flush=True)
            fc = None
            if d <= fullcap_dmax:
                fc = nth_gap(d, s0, 16 * d + 80, 7)
                if fc != g8:
                    capdiff += 1
                    print(f"CAPDIFF d={d} k={k}: tight={g8} full={fc}", flush=True)
            rows.append(dict(d=d, k=k, m=min(k, 2 * d - k), g8=g8, g8d6=g8d6,
                             shallow=shallow, e8=e8, fullcap=fc))
        print(f"d={d} done ({time.time()-t0:.0f}s)", flush=True)
    return rows, fails, shallow_fail, capdiff


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    fullcap = 0
    if "--fullcap" in sys.argv:
        fullcap = int(sys.argv[sys.argv.index("--fullcap") + 1])
    dmin = int(args[0]) if args else 2
    dmax = int(args[1]) if len(args) > 1 else 15
    t0 = time.time()
    rows, fails, shallow_fail, capdiff = scan(dmin, dmax, fullcap)
    with open(os.path.join(BASE, "output", "mu8_ext_data.json"), "w") as f:
        json.dump(rows, f)
    with open(os.path.join(BASE, "output", "mu8_ext_table.tsv"), "w") as f:
        f.write("d\tk\tm\tmu8-mu1\tmu8-depth6\tshallow\te8hat\tfullcap\n")
        for r in rows:
            fc = "" if r["fullcap"] is None else str(r["fullcap"])
            f.write(f"{r['d']}\t{r['k']}\t{r['m']}\t{r['g8']}\t{r['g8d6']}"
                    f"\t{r['shallow']}\t{r['e8']}\t{fc}\n")
    print(f"rows={len(rows)} self-fails={fails} shallow-fails={shallow_fail} "
          f"capdiffs={capdiff} wall {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
