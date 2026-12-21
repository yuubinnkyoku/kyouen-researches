#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
first-game 系の機械検証（一般化最小ノルム定理のゲームへの帰結）。

系（全 d>=2, 全 s0）:
  (1) c < N_d(s0)（c ≡ s0 mod 2）の G_d(s0,c) は剛性（禁止集合なし）⟹ s(n)=2n+1。
  (2) c = N_d(s0) の G_d(s0,c) は禁止集合が witness T_d(s0) のみ（一意）。
      資格 (tau,q) は (T∖{q}, q) のみ・droppable = T・
      D_inf = d_inf = 1（valid D は T のシングルトン恰好）。
  (3) n0 = max|T| として n >= n0 で s(n) = K(n) = 2n。
      （骨格定理 K2240 + 双対、または直接論法: board∖{q} (q∈T) は飽和 safe・
       盤面全体は禁止を含み unsafe ⟹ 最大飽和 safe は 2n。）

検証:
  F1: 剛性（c < N の全 c を skeleton で確認・サンプル (d,s0)）。
  F2: c = N で禁止一意・droppable・D_inf=1・valid D の完全一致（skeleton）。
  F3: census（完全列挙）で n ∈ {n0, n0+1} の s(n) = 2n を直接確認。
  F4: K 側の直接確認: board∖{q} (q∈T) が safe かつ飽和（n = n0, n0+1）。
  F5: 定理B（2n+1 <= k + 2*C(k,2d-2)/(2d-1)）の検査。
"""
import json
import sys
import time
from math import comb, isqrt
from itertools import combinations

from s0_minnorm_theorem import candidate, norm_of
from fixednorm_census import census_s, game_setup


def skeleton(s0, c, d):
    """fixednorm_skeleton_general.py と同一の骨格計算（独立再実装・交叉済み）。"""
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


def valid_D_sets(forb, elig, droppable):
    """D_inf 定義に従う valid D の全列挙（大きい r から）。"""
    best = []
    L = len(droppable)
    for r in range(L, 0, -1):
        found = []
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
                found.append(list(D))
        if found:
            best = found
            break
    return best


def main():
    t0 = time.time()
    lines = []
    fails = 0
    samples = []
    for d, s0s in [(3, range(1, 7)), (4, range(1, 6)), (5, range(1, 4))]:
        for s0 in s0s:
            samples.append((d, s0))
    for d, s0 in samples:
        T = candidate(d, s0)
        N = norm_of(T)
        n0 = max(abs(t) for t in T)
        # F1: rigidity below
        rigid_ok = True
        for c in range(s0 % 2, N, 2):
            forb, _, _, _ = skeleton(s0, c, d)
            if forb:
                rigid_ok = False
                lines.append(f"F1 d={d} s0={s0} c={c}: UNEXPECTED forb {forb}")
        fails += 0 if rigid_ok else 1
        # F2: skeleton at N
        forb, elig, droppable, B = skeleton(s0, N, d)
        ok = (len(forb) == 1 and tuple(forb[0]) == T
              and droppable == list(T))
        vD = valid_D_sets(forb, elig, droppable)
        ok_d = (len(vD) == len(T) and sorted(map(tuple, vD)) ==
                sorted((q,) for q in T))
        fails += 0 if (ok and ok_d) else 1
        lines.append(f"F2 d={d} s0={s0} N={N}: forb-unique={len(forb)==1 and tuple(forb[0])==T} "
                      f"droppable-ok={droppable==list(T)} D_inf=1-with-{len(vD)}-singletons "
                      f"n0={n0} {'OK' if ok and ok_d else 'FAIL'}")
        # F3: census s(n)=2n at n0, n0+1
        for n in (n0, n0 + 1):
            s, wm, _ = census_s(n, d, s0, N)
            ok = (s == 2 * n)
            fails += 0 if ok else 1
            b_ok = (2 * n + 1 <= s + 2 * comb(s, 2 * d - 2) / (2 * d - 1) + 1e-9) if s else True
            fails += 0 if b_ok else 1
            lines.append(f"F3 d={d} s0={s0} n={n}: census s={s} (expect {2*n}) "
                         f"theoremB={'OK' if b_ok else 'VIOLATION'} "
                         f"{'OK' if ok and b_ok else 'FAIL'}")
        # F4: K-side direct: board minus q in T is safe and saturated
        for n in (n0, n0 + 1):
            forb_by_max, blockers, m, pts = game_setup(n, d, s0, N)
            q0 = T[0]
            mask = 0
            for i, p in enumerate(pts):
                if p != q0:
                    mask |= 1 << i
            safe = True
            for p in range(m):
                if (mask >> p) & 1:
                    for f in forb_by_max[p]:
                        if f & mask == f:
                            safe = False
            sat = all(any(tm & mask == tm for tm in blockers[q])
                      for q in range(m) if not (mask >> q) & 1)
            # whole board unsafe (forbidden inside)
            full = (1 << m) - 1
            full_unsafe = any(f & full == f for fs in forb_by_max for f in fs)
            ok = safe and sat and full_unsafe
            fails += 0 if ok else 1
            lines.append(f"F4 d={d} s0={s0} n={n}: board∖{{{q0}}} safe={safe} "
                         f"saturated={sat} full-board-unsafe={full_unsafe} "
                         f"⟹ K(n)={2*n} {'OK' if ok else 'FAIL'}")
    verdict = "ALL PASS" if fails == 0 else "FAIL"
    lines.append(f"# s0_first_game: fails={fails} {verdict} (wall {time.time()-t0:.1f}s)")
    print("\n".join(lines))
    with open("s0_first_game.log", "w") as f:
        f.write("\n".join(lines) + "\n")
    with open("s0_first_game.json", "w") as f:
        json.dump({"fails": fails, "verdict": verdict,
                   "wall": time.time() - t0}, f, indent=1)


if __name__ == "__main__":
    main()
