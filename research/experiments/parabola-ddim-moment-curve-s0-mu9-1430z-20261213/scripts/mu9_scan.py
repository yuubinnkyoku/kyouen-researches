#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""μ₉ 完全決定走査（d=DMIN..DMAX・全レジッド）+ shallow階層検査（j=9）+ 帰属分類。

プロトコル（公開 mu8_ext_scan.py・mu8-1235zキットと同一・depth と cap のみ拡張）:
  - K2258 包含定理（全称・証明済み）: μ₉ witness は深さ ≤ 8（P_1..P_8）。
  - BFS（unit outward exchange・mu4_hierarchy_check.exchanges_of と同一ロジック）
    で深さ 8・norm cap 付きで全到達集合を列挙し、9番目の distinct norm の増分
    = μ₉（μ₁=0 が第1 distinct なので、増分値の第 (9−1) 最小 = 第8最小）。
  - 各経路で norm は狭義単調増加（inc > 0 のみ通過）するため、
    cap ≥ μ₉−μ₁ なら witness は必ず BFS 内に現れる（cap の正当性）。
  - 初期 cap: V = Ê ∪ F_pub ∪ F_W2 ∪ F_W3 ∪ μ₈sporadics（全て実在集合の
    増分値 ⟹ V ⊆ 真のスペクトル増分）の第8最小 distinct。よって cap0 ≥ μ₉−μ₁
    が保証される（第8最小は部分集合側で大きくなる）。
    V が8個に満たない小レジッドはフォールバック cap = 16d+80。
  - 自己検証: cap を μ₉−μ₁ に切り詰めて再計算し一致確認（cap 非依存性）。
  - shallow 検査: 深さ 7 でも同じ値（K2263 j=9 予想: witness ∈ P_1..P_7）。
    さらに深さ 6 も記録（参考・shallow-2）。

帰属分類（multi-exchange 侵入の地図作製）:
  μ₉ の値が Ê（単一交換・parametric）にあれば EHAT、既知 F 構成値
  （F_pub/F_W2/F_W3/μ₈sporadics）にあれば FKNOWN、どちらにも無ければ
  NEW（μ₉固有の multi-exchange 族候補・witness 抽出対象）。

使用法:
  python3 mu9_scan.py DMIN DMAX [--fallback C]
出力:
  output/mu9_data.json / output/mu9_table.tsv（stdout に進行ログ）

依存（mu8-1235z キットから verbatim・正規位置は allbranch-1045z キット）:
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
from model_check import (type_A_values, type_BC_values, F_values,
                         cap as model_cap, window_minus)


def f_w2_w3_vals(d, k):
    """F_W2 / F_W3（μ₈で発見の m=2/m=3 固有族・mu8_final_check.py と同一構成）。"""
    s0 = (d - k) % (2 * d)
    mu1 = norm_of(tuple(candidate(d, s0)))
    vals = set()
    constructions = [
        ("F_W2", window_minus(-d - 1, d + 1, [-d, -d + 3, d - 1]), 8 * d - 4),
        ("F_W3", window_minus(-d - 3, d + 1, [-d - 2, -d - 1, -d, -d + 1, d]),
         4 * d + 18),
    ]
    for tag, X, claimed in constructions:
        for sgn in (1, -1):
            Xs = tuple(sorted(sgn * t for t in X))
            if len(set(Xs)) != 2 * d:
                continue
            if sum(Xs) != s0:
                continue
            inc = norm_of(Xs) - mu1
            if inc != claimed:
                raise AssertionError(f"{tag} d={d} k={k}: inc {inc} != {claimed}")
            vals.add(inc)
    return vals


MU8_SPORADICS = [
    # (d, k, X, claimed_inc)  X = window-minus-holes（mu8_final_check.py と同一）
    (5, 5, (-7, -4, -3, -2, 0, 1, 2, 3, 4, 6), 34),
    (2, 0, (-3, -2, 3, 4), 32),
]


def mu8_sporadic_vals(d, k):
    s0 = (d - k) % (2 * d)
    mu1 = norm_of(tuple(candidate(d, s0)))
    vals = set()
    for dd, kk, X, claimed in MU8_SPORADICS:
        if (d, k) not in ((dd, kk), (dd, (2 * dd - kk) % (2 * dd))):
            continue
        for sgn in (1, -1):
            Xs = tuple(sorted(sgn * t for t in X))
            if len(set(Xs)) != 2 * d or sum(Xs) != s0:
                continue
            inc = norm_of(Xs) - mu1
            assert inc == claimed, (d, k, inc, claimed)
            vals.add(inc)
    return vals


def value_model(d, k, CAP):
    """V = Ê ∪ F_pub ∪ F_W2 ∪ F_W3 ∪ μ₈sporadics（全て実在集合の増分値）。

    正準レジッド km = min(k, 2d−k) で評価する（公開 model_check.py T3 と同一規約）。
    スペクトルの鏡映不変性（t→−t）・平行移動不変性（s0→s0+2d）により
    (d,k) と (d,km) の増分スペクトルは一致する（K2250）。Ê・F 構成は
    km の W₁ に対する実在集合の増分 ⟹ V ⊆ (d,k) の真スペクトル増分。
    """
    km = min(k, 2 * d - k)
    errs = []
    ehat = type_A_values(d, km, CAP) | type_BC_values(d, km, CAP)
    fpub, _ = F_values(d, km, errs)
    fw = f_w2_w3_vals(d, km)
    sp = mu8_sporadic_vals(d, km)
    if errs:
        raise AssertionError(f"value_model errs d={d} k={k}: {errs[:3]}")
    return ehat, fpub | fw | sp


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


def spectrum_gaps(d, s0, cap, maxdepth, top=12):
    """BFS閉包の distinct 増分を昇順に top 個まで（cap 未満のみ完全）。"""
    seen = bfs_seen(d, s0, cap, maxdepth)
    mu1 = norm_of(tuple(candidate(d, s0)))
    norms = sorted(set(norm_of(X) for X in seen))
    return [n - mu1 for n in norms[:top]]


def scan(dmin, dmax, fallback=16, rows=None, fails=0, shallow_fail=0,
          new_cnt=0, jsonl=None):
    t0 = time.time()
    rows = rows if rows is not None else []
    for d in range(dmin, dmax + 1):
        d_rows = []
        for k in range(0, 2 * d):
            s0 = (d - k) % (2 * d)
            CAP = max(model_cap(d), 20 * d + 40)
            ehat, fknown = value_model(d, k, CAP)
            V = ehat | fknown
            vs = sorted(V)
            if len(vs) >= 8:
                cap0 = vs[7]
                capsrc = "V8"
            else:
                cap0 = fallback * d + 80
                capsrc = "fb"
            # progressive deepening with cap tightening:
            # depth-t closure's 9th distinct increment is always >= mu9
            # (closure ⊆ true spectrum, so 9th-of-subset >= 9th-of-superset),
            # hence a valid cap for deeper stages. Tighten at each depth.
            cap = cap0
            gaps_by_depth = {}
            for depth in range(2, 9):
                gaps = spectrum_gaps(d, s0, cap, depth, top=14)
                gaps_by_depth[depth] = gaps
                if len(gaps) >= 9:
                    cap = gaps[8]
            gaps = gaps_by_depth[8]
            if len(gaps) < 9:
                fails += 1
                print(f"FAIL d={d} k={k}: <9 values below cap {cap}", flush=True)
                continue
            g8 = gaps[7]   # 7th distinct increment (mu8) - published cross-check
            g9 = gaps[8]   # 8th distinct increment (mu9) - the target
            # self-verification: tighten cap to mu9, rerun depth 8
            gaps_t = spectrum_gaps(d, s0, g9, 8, top=14)
            if len(gaps_t) < 9 or gaps_t[8] != g9:
                fails += 1
                print(f"SELFFAIL d={d} k={k}: {g9} vs {gaps_t}", flush=True)
            # shallow: depth 7 (K2263 j=9 conjecture) and depth 6 (reference)
            # (progressive run already used tightened caps >= mu9)
            g9d7 = gaps_by_depth[7]
            g9d6 = gaps_by_depth[6]
            shallow = (len(g9d7) >= 9 and g9d7[8] == g9)
            shallow2 = (len(g9d6) >= 9 and g9d6[8] == g9)
            if not shallow:
                shallow_fail += 1
                if shallow_fail <= 20:
                    print(f"SHALLOW-FAIL d={d} k={k} m={min(k,2*d-k)}: "
                          f"d7={g9d7[8] if len(g9d7)>=9 else None} d8={g9}", flush=True)
            # classification of mu9 (and mu8 for reference)
            cls8 = "EHAT" if g8 in ehat else ("FKNOWN" if g8 in fknown else "NEW8")
            if g9 in ehat:
                cls = "EHAT"
            elif g9 in fknown:
                cls = "FKNOWN"
            else:
                cls = "NEW"
                new_cnt += 1
                if new_cnt <= 60:
                    print(f"NEW d={d} k={k} m={min(k,2*d-k)}: mu9={g9} "
                          f"(cap0={cap0} mu8={g8}/{cls8})", flush=True)
            d_rows.append(dict(d=d, k=k, m=min(k, 2 * d - k), g8=g8, g9=g9,
                             g9d7=g9d7[8] if len(g9d7) >= 9 else None,
                             g9d6=g9d6[8] if len(g9d6) >= 9 else None,
                             shallow=shallow, shallow2=shallow2,
                             cls=cls, cls8=cls8, cap0=cap0, capsrc=capsrc,
                             gaps14=gaps))
        rows.extend(d_rows)
        if jsonl is not None:
            with open(jsonl, "a") as f:
                for r in d_rows:
                    f.write(json.dumps(r) + "\n")
        print(f"d={d} done ({time.time()-t0:.0f}s) cum-fails={fails} "
              f"new={new_cnt}", flush=True)
    return rows, fails, shallow_fail, new_cnt


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    fallback = 16
    if "--fallback" in sys.argv:
        fallback = int(sys.argv[sys.argv.index("--fallback") + 1])
    dmin = int(args[0]) if args else 2
    dmax = int(args[1]) if len(args) > 1 else 15
    t0 = time.time()
    jsonl = os.path.join(BASE, "output", "mu9_rows.jsonl")
    rows = []
    fails = shallow_fail = new_cnt = 0
    dstart = dmin
    if os.path.exists(jsonl):
        with open(jsonl) as f:
            for line in f:
                r = json.loads(line)
                rows.append(r)
                if r["cls"] == "NEW":
                    new_cnt += 1
        if rows:
            dstart = max(r["d"] for r in rows) + 1
        print(f"resume: {len(rows)} rows loaded, starting at d={dstart}",
              flush=True)
    rows, fails, shallow_fail, new_cnt = scan(
        dstart, dmax, fallback, rows, fails, shallow_fail, new_cnt, jsonl)
    with open(os.path.join(BASE, "output", "mu9_data.json"), "w") as f:
        json.dump(rows, f)
    with open(os.path.join(BASE, "output", "mu9_table.tsv"), "w") as f:
        f.write("d\tk\tm\tmu8-mu1\tmu9-mu1\tmu9-depth7\tmu9-depth6\tshallow"
                "\tshallow2\tcls\tcls8\tcap0\tcapsrc\n")
        for r in rows:
            f.write(f"{r['d']}\t{r['k']}\t{r['m']}\t{r['g8']}\t{r['g9']}"
                    f"\t{r['g9d7']}\t{r['g9d6']}\t{r['shallow']}\t{r['shallow2']}"
                    f"\t{r['cls']}\t{r['cls8']}\t{r['cap0']}\t{r['capsrc']}\n")
    print(f"rows={len(rows)} self-fails={fails} shallow-fails={shallow_fail} "
          f"new={new_cnt} wall {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
