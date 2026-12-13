#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
固定ノルムゲーム G_d(s0, c) の census と定理B検証。

ゲーム定義:
  盤面 B_n = {-n..n} (2n+1 点)。
  d = 2:        禁止 = 4点部分集合で sum t = s0            (放物線盤は s0=0)
  d >= 3:       禁止 = 2d点部分集合で sum t = s0 かつ sum t^2 = c
  safe    : 禁止配置を含まない
  blocked : q notin T が (2d-1)点 tau subseteq T と禁止配置をなす
  saturated (極大): 残り点がすべて block 済みの safe 集合
  s(n) : 飽和 safe 集合の最小サイズ (最大側は K(n))

幾何的動機 (d=3): 曲線 gamma_a(t) = (t, t^2, t^3 + a t) 上の球面ゲームは
  禁止 = 6点組で sum = 0 かつ e2 = 1+2a、すなわち sum t^2 = -2(1+2a) = c。
  a = -11 (c=42) が整数 a で最小の非自明例 (c≡2 mod 4 で最初に実現可能)。

定理B (d>=3): 飽和 safe k 点集合は 2n+1 <= k + 2*C(k,2d-2)/(2d-1) を満たす。
  導出: tau = B+{x} (|B|=2d-2) の資格条件
        sumsq(B) + x^2 + (s0 - sumB - x)^2 = c   … x の2次式 (leading 2)
        => 各 B につき資格 x は高々 2 個
        => 資格 (2d-1)点部分集合は高々 2*C(k,2d-2)/(2d-1) 個
        => 非資格 (block 不能) は >= C(k,2d-1) - 2*C(k,2d-2)/(2d-1)
        => budget b = C(k,2d-1) - (2n+1-k) >= 同値 => 主張。
  d=2 には第2条件がなく全 3 点組が資格 => 成立しない (対照)。

本スクリプト:
  1) d=2 モードで既出版値と交差検証 (s(3)=4・飽和4点集合ちょうど6件,
     s(7)=6, s(12)=7, n=25 k=9 出版証人の飽和性と定理B不成立の確認)
  2) G_3(0,42) の s(n) 完全決定 (naive 交叉実装つき)
  3) 全ての飽和集合に対して定理B限界の検証
"""
import json
import sys
from itertools import combinations
from math import comb

def game_setup(n, d, s0=0, c=None):
    """(forb_by_max, blockers, m, pts) を返す"""
    pts = list(range(-n, n + 1))
    m = len(pts)
    size = 2 * d
    forb_by_max = [[] for _ in range(m)]
    if d == 2:
        for combo in combinations(range(m), size):
            if sum(pts[i] for i in combo) != s0:
                continue
            mask = 0
            for i in combo:
                mask |= 1 << i
            forb_by_max[combo[-1]].append(mask)
    else:
        for combo in combinations(range(m), size):
            vals = [pts[i] for i in combo]
            if sum(vals) != s0:
                continue
            if sum(v * v for v in vals) != c:
                continue
            mask = 0
            for i in combo:
                mask |= 1 << i
            forb_by_max[combo[-1]].append(mask)
    # blockers
    blockers = [[] for _ in range(m)]
    tsize = 2 * d - 1
    for combo in combinations(range(m), tsize):
        vals = [pts[i] for i in combo]
        s_tau = sum(vals)
        q = s0 - s_tau
        if q < -n or q > n:
            continue
        qi = q + n
        if qi in combo:
            continue
        if d >= 3:
            if sum(v * v for v in vals) + q * q != c:
                continue
        tmask = 0
        for i in combo:
            tmask |= 1 << i
        blockers[qi].append(tmask)
    return forb_by_max, blockers, m, pts


def census_s(n, d, s0=0, c=None, count_all_at=None, verbose=False):
    """s(n) を完全探索で決定。count_all_at=k のときサイズkの飽和集合を全数計上。
    戻り値: (s, witness_mask, counts dict)  s=None のとき飽和集合は盤面全体のみ"""
    forb_by_max, blockers, m, pts = game_setup(n, d, s0, c)
    forced = 0
    for q in range(m):
        if not blockers[q]:
            forced |= 1 << q
    n_forb = sum(len(x) for x in forb_by_max)

    def saturated(mask):
        for q in range(m):
            if (mask >> q) & 1:
                continue
            ok = False
            for tm in blockers[q]:
                if tm & mask == tm:
                    ok = True
                    break
            if not ok:
                return False
        return True

    def dfs(pos, mask, size, k, acc):
        """pos..m-1 から残り k-size 点選ぶ。安全+forced枝刈り付き"""
        if size == k:
            if saturated(mask):
                acc.append(mask)
                return True
            return False
        if m - pos < k - size:
            return False
        # 枝刈り: forced 点は必須
        # pos 以降の forced 点の個数
        # (簡易: この実装では skip 時に forced なら枝刈り)
        # 選ぶ場合
        if pos < m:
            # safety check: p=pos を加えて安全か
            safe = True
            for f in forb_by_max[pos]:
                if f & mask == (f & ~(1 << pos)):
                    # f の他の点がすべて mask にあれば f & mask == f ^ bit(pos)
                    pass
                if (f & ~(1 << pos)) & mask == (f & ~(1 << pos)):
                    safe = False
                    break
            if safe:
                if dfs(pos + 1, mask | (1 << pos), size + 1, k, acc):
                    return True
            # skip 場合: pos が forced なら不可
            if (forced >> pos) & 1:
                return False
            return dfs(pos + 1, mask, size, k, acc)
        return False

    def dfs_all(pos, mask, size, k, acc):
        """サイズ k の飽和集合をすべて列挙 (検証用)"""
        if size == k:
            if saturated(mask):
                acc.append(mask)
            return
        if m - pos < k - size:
            return
        if pos < m:
            safe = True
            for f in forb_by_max[pos]:
                if (f & ~(1 << pos)) & mask == (f & ~(1 << pos)):
                    safe = False
                    break
            if safe:
                dfs_all(pos + 1, mask | (1 << pos), size + 1, k, acc)
            if (forced >> pos) & 1:
                return
            dfs_all(pos + 1, mask, size, k, acc)

    counts = {}
    if count_all_at is not None:
        acc = []
        dfs_all(0, 0, 0, count_all_at, acc)
        counts[count_all_at] = len(acc)
    # s を小さい k から
    for k in range(0, m + 1):
        acc = []
        dfs(0, 0, 0, k, acc)
        if acc:
            return k, acc[0], counts
    return None, None, counts


def naive_census_s(n, d, s0=0, c=None):
    """独立な全数列挙による s(n) (枝刈りなし・交叉検証用)"""
    pts = list(range(-n, n + 1))
    m = len(pts)
    size = 2 * d
    forb = []
    for combo in combinations(range(m), size):
        vals = [pts[i] for i in combo]
        if sum(vals) != s0:
            continue
        if d >= 3 and sum(v * v for v in vals) != c:
            continue
        forb.append(frozenset(combo))
    tsize = 2 * d - 1
    for k in range(0, m + 1):
        for T in combinations(range(m), k):
            Ts = set(T)
            if any(f <= Ts for f in forb):
                continue
            sat = True
            for q in range(m):
                if q in Ts:
                    continue
                ok = False
                for tau in combinations(list(Ts), tsize):
                    vals = [pts[i] for i in tau]
                    qq = s0 - sum(vals)
                    if qq != q - n:
                        continue
                    if d >= 3:
                        if sum(v * v for v in vals) + (q - n) ** 2 != c:
                            continue
                    ok = True
                    break
                if not ok:
                    sat = False
                    break
            if sat:
                return k, sorted(pts[i] for i in T)
    return None, None


def theoremB_bound(k, d):
    """2n+1 <= k + 2*C(k,2d-2)/(2d-1) の右辺 (float でよい・比較用)"""
    return k + 2 * comb(k, 2 * d - 2) / (2 * d - 1)


def main():
    lines = []
    fails = 0

    # ===== 1) d=2 交差検証 =====
    # s(3)=4, 飽和4点集合ちょうど6件
    s3, w3, cnt3 = census_s(3, 2, count_all_at=4)
    ok = (s3 == 4 and cnt3.get(4) == 6)
    fails += 0 if ok else 1
    lines.append(f"d2 n=3: s={s3}, saturated 4-sets={cnt3.get(4)} (published: 4, exactly 6) "
                 f"{'OK' if ok else 'MISMATCH'}")
    # naive 交叉
    ns3, _ = naive_census_s(3, 2)
    ok = (ns3 == s3)
    fails += 0 if ok else 1
    lines.append(f"d2 n=3 naive cross: s={ns3} {'OK' if ok else 'MISMATCH'}")

    for nn, expect in [(7, 6), (12, 7)]:
        sv, _, _ = census_s(nn, 2)
        nv, _ = naive_census_s(nn, 2)
        ok = (sv == expect and nv == expect)
        fails += 0 if ok else 1
        lines.append(f"d2 n={nn}: s={sv} naive={nv} (published {expect}) {'OK' if ok else 'MISMATCH'}")

    # 出版 n=25 k=9 証人 (indices [0,8,14,16,30,32,45,49,50] -> t = idx-25)
    wit25 = [0, 8, 14, 16, 30, 32, 45, 49, 50]
    tvals = [i - 25 for i in wit25]
    forb_by_max, blockers, m, pts = game_setup(25, 2)
    mask = 0
    for t in tvals:
        mask |= 1 << (t + 25)
    safe = True
    for p in range(51):
        if (mask >> p) & 1:
            for f in forb_by_max[p]:
                if f & mask == f:
                    safe = False
    sat = all(any(tm & mask == tm for tm in blockers[q])
              for q in range(51) if not (mask >> q) & 1)
    ok = safe and sat
    fails += 0 if ok else 1
    b_ok = 51 <= theoremB_bound(9, 2)
    lines.append(f"d2 n=25 published k=9 witness: safe={safe} saturated={sat} {'OK' if ok else 'FAIL'}; "
                 f"theoremB bound rhs={theoremB_bound(9, 2):.1f} vs 2n+1=51: holds={b_ok} (d=2 では定理Bは不成立であることを確認)")

    # ===== 2) G_3(0,42) census =====
    results = {}
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    for nn in range(0, nmax + 1):
        sv, wm, _ = census_s(nn, 3, 0, 42)
        wit = None
        if wm is not None:
            wit = [i - nn for i in range(2 * nn + 1) if (wm >> i) & 1]
        results[nn] = (sv, wit)
        bnd = theoremB_bound(sv, 3) if sv else None
        ok = (bnd is None) or (2 * nn + 1 <= bnd + 1e-9)
        fails += 0 if ok else 1
        lines.append(f"G3(0,42) n={nn}: s={sv} witness={wit} theoremB_rhs={bnd} "
                     f"{'OK' if ok else 'VIOLATION'}")
    # naive 交叉 (n<=8)
    for nn in range(0, min(8, nmax) + 1):
        nv, _ = naive_census_s(nn, 3, 0, 42)
        ok = (nv == results[nn][0])
        fails += 0 if ok else 1
        lines.append(f"G3(0,42) n={nn} naive cross: s={nv} {'OK' if ok else 'MISMATCH'}")

    print('\n'.join(lines))
    print(f"# fixednorm_census (nmax={nmax}): fails={fails} " + ("ALL PASS" if fails == 0 else "FAIL"))
    with open('census_results.json', 'w') as f:
        json.dump({str(k): {'s': v[0], 'witness': v[1]} for k, v in results.items()}, f, indent=1)

if __name__ == '__main__':
    main()
