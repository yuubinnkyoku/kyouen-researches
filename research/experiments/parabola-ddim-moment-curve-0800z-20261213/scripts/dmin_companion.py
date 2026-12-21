#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
K(n) 同伴計算: 固定ノルム族 G_d(0,c) の d_inf（最小 valid |D|）の完全表。

骨格定理（K2240）は s(n) = 2n+1 - D_inf（D_inf = max valid |D|・最小飽和サイズ側）
を与える。本スクリプトは双対の K(n)（最大 safe サイズ側）を確定する:
  K(n) = 2n+1 - d_inf,  d_inf = min{|D| : D valid}   (n >= n0)
valid D = (a) 全禁止 F が D と交わる (b) 各 q∈D に証人 τ_q ⊆ board∖D
（n >= n0 では飽和 safe 集合 S = board∖D と valid D が一対一・K2240 と同じ
有限性議論。max safe は自動的に飽和するので K(n)=max 飽和 safe サイズ）。

系統:
  C1: 出版骨格データ（forb/elig/droppable/n0/D_infty/D_sets）の独立再構築と一致確認。
  C2: valid D の全数列挙（droppable 冪集合・bitmask）→ |D| ヒストグラム・
      d_inf・D_inf・最小化/最大化 D の個数。D_inf は出版値と照合。
  C3: 盤面 census（独立実装・droppable を仮定しない）: n=n0（d=3 は n0+1 も）で
      最小飽和サイズ（s 側・出版値と照合）と最大飽和サイズ（K 側・新規）を
      DFS 完全探索で確定し 2n+1-d_inf / 2n+1-D_inf と一致確認。
  C4: m <= 15 の盤面は bitmask 全数列挙ヒストグラムでも交叉（第三系統）。
"""
import json
import sys
from math import isqrt

sys.setrecursionlimit(100000)

def enum_zero_sum_sets(size, s0, c, B):
    vals = list(range(-B, B + 1))
    sq = {t: t * t for t in vals}
    n = len(vals)
    out = []
    cur = []
    def dfs(start, k, rem_sum, rem_sq):
        if k == 0:
            if rem_sum == 0 and rem_sq == 0:
                out.append(tuple(cur))
            return
        if n - start < k:
            return
        min_s = sum(vals[start:start + k])
        max_s = sum(vals[n - k:n])
        if rem_sum < min_s or rem_sum > max_s:
            return
        sqs = sorted(sq[t] for t in vals[start:])
        if rem_sq < sum(sqs[:k]) or rem_sq > sum(sqs[-k:]):
            return
        for i in range(start, n - k + 1):
            t = vals[i]
            q = sq[t]
            if q > rem_sq:
                continue
            cur.append(t)
            dfs(i + 1, k - 1, rem_sum - t, rem_sq - q)
            cur.pop()
    dfs(0, size, s0, c)
    return out

def enum_sets_general(size, B, s0, c):
    """資格 tau の列挙: sum(tau)+q=s0, sumsq(tau)+q^2=c, q=補完点。
    tau は sum について自由（q が決まる）なので sum でなく点組で全列挙し
    補完点条件を課す。"""
    vals = list(range(-B, B + 1))
    sq = {t: t * t for t in vals}
    n = len(vals)
    out = []
    cur = []
    # sum_tau ∈ [s0-B, s0+B]（|q|<=B）、sumsq_tau = c - q^2 >= 0
    # 全 tau を列挙するのは大きいので、q を外側に回す:
    # sumsq(tau) = c - q^2, sum(tau) = s0 - q を満たす (size) 点組
    seen = set()
    for q in vals:
        target_sq = c - q * q
        target_sum = s0 - q
        if target_sq < 0:
            continue
        for tau in enum_zero_sum_sets(size, target_sum, target_sq, B):
            if q in tau:
                continue
            key = (tau, q)
            if key in seen:
                continue
            seen.add(key)
            out.append((tau, q))
    return out

def skeleton_full(d, s0, c):
    B = isqrt(c)
    forb = sorted(tuple(sorted(s)) for s in enum_zero_sum_sets(2 * d, s0, c, B))
    elig = sorted((tuple(tau), q) for (tau, q) in enum_sets_general(2 * d - 1, B, s0, c))
    droppable = sorted({q for (_, q) in elig})
    return forb, elig, droppable, B

def valid_D_all(forb, elig, droppable):
    """valid D を全数列挙して |D| ヒストグラム・最小例・最大例を返す（bitmask）。"""
    dmap = {t: i for i, t in enumerate(droppable)}
    L = len(droppable)
    forb_masks = []
    for F in forb:
        fm = 0
        ok = True
        for t in F:
            if t not in dmap:
                ok = False
                break
            fm |= 1 << dmap[t]
        if ok:
            forb_masks.append(fm)
    wit = [[] for _ in range(L)]
    for (tau, q) in elig:
        if q not in dmap:
            continue
        tm = 0
        ok = True
        for t in tau:
            if t not in dmap:
                ok = False
                break
            tm |= 1 << dmap[t]
        if ok:
            wit[dmap[q]].append(tm)
    hist = {}
    min_D = None
    max_D = None
    # DFS（(b) 単調剪定: 追加は (b) を悪化させるのみ）
    cur = []
    def b_ok(Dm):
        for i in range(L):
            if (Dm >> i) & 1:
                found = False
                for w in wit[i]:
                    if w & Dm == 0:
                        found = True
                        break
                if not found:
                    return False
        return True
    def rec(i, Dm):
        nonlocal min_D, max_D
        if i == L:
            if Dm == 0:
                return
            covered = True
            for fm in forb_masks:
                if Dm & fm == 0:
                    covered = False
                    break
            if not covered:
                return
            r = bin(Dm).count('1')
            hist[r] = hist.get(r, 0) + 1
            if min_D is None or r < bin(min_D).count('1'):
                min_D = Dm
            if max_D is None or r > bin(max_D).count('1'):
                max_D = Dm
            return
        # exclude i
        rec(i + 1, Dm)
        # include i（(b) が壊れるなら剪定: q=i の証人は今後の追加で更に制限される）
        Dm2 = Dm | (1 << i)
        # q=i 自身の証人存在は必須
        found = any(w & Dm2 == 0 for w in wit[i]) if wit[i] else False
        if not found:
            return
        # 既存の D 要素の証人が i の追加で壊れるか
        for j in range(L):
            if (Dm >> j) & 1:
                okj = False
                for w in wit[j]:
                    if w & Dm2 == 0:
                        okj = True
                        break
                if not okj:
                    return
        rec(i + 1, Dm2)
    rec(0, 0)
    return hist, min_D, max_D, forb_masks, wit, dmap

def census_minmax(n, d, s0, c):
    """盤面 [−n,n] で飽和 safe 集合の最小・最大サイズを DFS 完全探索（独立系統）。
    droppable を仮定しない。"""
    m = 2 * n + 1
    pts = list(range(-n, n + 1))
    idx = {t: i for i, t in enumerate(pts)}
    B = isqrt(c)
    forb_masks = []
    for s in enum_zero_sum_sets(2 * d, s0, c, B):
        if all(t in idx for t in s):
            forb_masks.append(sum(1 << idx[t] for t in s))
    wit = [[] for _ in range(m)]
    for s in enum_zero_sum_sets(2 * d, s0, c, B):
        if not all(t in idx for t in s):
            continue
        for q in s:
            wit[idx[q]].append(sum(1 << idx[t] for t in s if t != q))
    forced = 0
    for q in range(m):
        if not wit[q]:
            forced |= 1 << q
    n_forb = len(forb_masks)

    def saturated(mask):
        for q in range(m):
            if (mask >> q) & 1:
                continue
            found = False
            for w in wit[q]:
                if w & mask == w:
                    found = True
                    break
            if not found:
                return False
        return True

    def search_k(k):
        """サイズ k の飽和 safe 集合を1つでも見つけたら True（完全探索）"""
        found = [False]
        forb_local = forb_masks
        def dfs(pos, mask, size):
            if found[0]:
                return
            if size == k:
                if saturated(mask):
                    found[0] = True
                return
            if m - pos < k - size:
                return
            if pos >= m:
                return
            # include pos（安全性）
            safe = True
            for fm in forb_local:
                if (fm >> pos) & 1 and (fm & mask) == (fm & ~(1 << pos)):
                    safe = False
                    break
            if safe:
                dfs(pos + 1, mask | (1 << pos), size + 1)
                if found[0]:
                    return
            # exclude pos（forced は不可）
            if (forced >> pos) & 1:
                return
            dfs(pos + 1, mask, size)
        dfs(0, 0, 0)
        return found[0]

    smin = None
    for k in range(0, m + 1):
        if search_k(k):
            smin = k
            break
    smax = None
    for k in range(m, -1, -1):
        if search_k(k):
            smax = k
            break
    return smin, smax

def census_hist_full(n, d, s0, c):
    """m<=15 用・bitmask 全数列挙ヒストグラム（第三系統）"""
    m = 2 * n + 1
    assert m <= 15
    pts = list(range(-n, n + 1))
    idx = {t: i for i, t in enumerate(pts)}
    B = isqrt(c)
    forb_masks = []
    for s in enum_zero_sum_sets(2 * d, s0, c, B):
        if all(t in idx for t in s):
            forb_masks.append(sum(1 << idx[t] for t in s))
    wit = [[] for _ in range(m)]
    for s in enum_zero_sum_sets(2 * d, s0, c, B):
        if not all(t in idx for t in s):
            continue
        for q in s:
            wit[idx[q]].append(sum(1 << idx[t] for t in s if t != q))
    hist = {}
    for mask in range(1 << m):
        bad = False
        for fm in forb_masks:
            if mask & fm == fm:
                bad = True
                break
        if bad:
            continue
        ok = True
        for q in range(m):
            if (mask >> q) & 1:
                continue
            found = False
            for w in wit[q]:
                if w & mask == w:
                    found = True
                    break
            if not found:
                ok = False
                break
        if ok:
            sz = bin(mask).count('1')
            hist[sz] = hist.get(sz, 0) + 1
    return hist

def main():
    lines = []
    fails = 0
    def check(cond, msg):
        nonlocal fails
        if not cond:
            fails += 1
        lines.append(('PASS' if cond else 'FAIL') + ' ' + msg)

    pub = {}
    for name, key in [('skeleton_d3_evenfull_results.json', 3), ('skeleton_d4_results.json', 4)]:
        pub[key] = json.load(open(name))

    results = []
    for d in (3, 4):
        for g in pub[d]:
            s0, c = g['s0'], g['c']
            forb, elig, droppable, B = skeleton_full(d, s0, c)
            # C1: 出版との一致
            pub_forb = sorted(tuple(sorted(f)) for f in g['forb'])
            check(pub_forb == forb, f'C1 d={d} c={c}: forb 再構築一致 ({len(forb)} 組)')
            pub_elig = sorted((tuple(t), q) for (t, q) in g['elig'])
            my_elig = sorted((tuple(t), q) for (t, q) in elig)
            check(pub_elig == my_elig, f'C1 d={d} c={c}: elig 再構築一致 ({len(elig)} 組)')
            pub_drop = sorted(g['droppable'])
            check(pub_drop == droppable, f'C1 d={d} c={c}: droppable 一致 ({len(droppable)})')
            # n0
            n0 = 0
            for F in forb:
                n0 = max(n0, max(abs(t) for t in F))
            for (tau, q) in elig:
                n0 = max(n0, max(abs(t) for t in tau), abs(q))
            check(n0 == g['n0'], f'C1 d={d} c={c}: n0={n0} == 出版 {g["n0"]}')
            # C2: valid D 全数列挙
            hist, minD, maxD, fm, wit, dmap = valid_D_all(forb, elig, droppable)
            d_inf = min(hist.keys()) if hist else 0
            D_inf = max(hist.keys()) if hist else 0
            check(D_inf == g['D_infty'], f'C2 d={d} c={c}: D_inf={D_inf} == 出版 {g["D_infty"]}')
            check(hist.get(D_inf, 0) == len(g['D_sets']),
                  f'C2 d={d} c={c}: 最大化 D の個数 {hist.get(D_inf,0)} == 出版 {len(g["D_sets"])}')
            # C3: 盤面 census（独立）
            nlist = [n0, n0 + 1]
            for nn in nlist:
                smin, smax = census_minmax(nn, d, s0, c)
                exp_s = 2 * nn + 1 - D_inf
                exp_K = 2 * nn + 1 - d_inf
                check(smin == exp_s, f'C3 d={d} c={c} n={nn}: census s={smin} == 2n+1-D_inf={exp_s}')
                check(smax == exp_K, f'C3 d={d} c={c} n={nn}: census K={smax} == 2n+1-d_inf={exp_K}')
            # C4: m<=15 なら全数列挙交叉
            if 2 * n0 + 1 <= 15:
                h = census_hist_full(n0, d, s0, c)
                exp_h = {2 * n0 + 1 - r: v for r, v in hist.items()}
                check(h == exp_h, f'C4 d={d} c={c} n={n0}: 全数列挙ヒストグラム一致 {h}')
            results.append(dict(d=d, s0=s0, c=c, n0=n0, d_inf=d_inf, D_inf=D_inf,
                                hist={str(k): v for k, v in sorted(hist.items())},
                                n_min_D=hist.get(d_inf, 0), n_max_D=hist.get(D_inf, 0),
                                K_formula=f'K(n)=2n+1-{d_inf} for n>={n0}',
                                s_formula=f's(n)=2n+1-{D_inf} for n>={n0}'))
            lines.append(f'REC d={d} c={c}: d_inf={d_inf} D_inf={D_inf} hist={dict(sorted(hist.items()))} n0={n0}')

    print('\n'.join(lines))
    print(f"# dmin_companion: fails={fails} " + ("ALL PASS" if fails == 0 else "FAIL"))
    with open('/home/user/kyouen0800z/output/dmin_companion_results.json', 'w') as f:
        json.dump(results, f, indent=1)

if __name__ == '__main__':
    main()
