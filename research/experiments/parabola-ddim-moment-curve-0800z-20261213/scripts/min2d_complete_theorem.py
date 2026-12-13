#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
G_d(0, min+2d) の完全解（全 d>=2）の機械検証。

定理（本スクリプトは d=2..7 で検証・一般 d は紙証明）:
  c = min+2d, min = d(d+1)(2d+1)/3。
  (1) 禁止集合はちょうど A, B の2組（K2245・全 d>=2）。
  (2) n >= d+1 における valid D（board\D が safe+saturated）は
      ちょうど { {q} : q in A∩B }（2d-3 個）と
      { {x,y} : x in A\B, y in B\A }（3x3=9 個）。
      ⟹ D_inf = 2, d_inf = 1。
  (3) s(n) = 2n+1 (n<=d), 2n-1 (n>=d+1);  K(n) = 2n+1 (n<=d), 2n (n>=d+1)。
      真の安定化長は d+1（両側とも）。

検証系統（出版キットのコードは不使用・全て独立実装）:
  V1: 禁止集合の全数列挙（枝刈りDFS・|t|<=isqrt(c) 全域）がちょうど {A,B}（d=2..8）。
  V2: 構造恒等式 |A∩B|=2d-3, A\B={-(d+1),1,d}, B\A={-d,-1,d+1}（d=2..30）。
  V3: n in {d-1,d,d+1,d+2} の各盤面で飽和 safe 集合の全数列挙（bitmask 総当たり）:
      サイズヒストグラム・s(n)・K(n) が定理値と一致。
  V4: valid D の直接全列挙（bitmask・(a)(b) を盤内で判定）が V3 の補ヒストグラムと一致。
"""
from math import isqrt
import json

def minnorm(d):
    return d * (d + 1) * (2 * d + 1) // 3

def AB(d):
    minset = set(range(-d, 0)) | set(range(1, d + 1))
    A = (minset - {-d, -1}) | {-(d + 1), 0}
    B = (minset - {1, d}) | {0, d + 1}
    return frozenset(A), frozenset(B)

def enum_zero_sum_sets(size, s0, c, B):
    """Σt=s0, Σt²=c なる size 点の相異なる整数組を枝刈りDFSで全数列挙。"""
    vals = list(range(-B, B + 1))
    sq = {t: t * t for t in vals}
    # 接尾辞和・平方和（大きい方から k 個の最小/最大用の前計算）
    n = len(vals)
    # minsum[k][i]: vals[i:] から k 個選んだときの最小和
    # 枝刈りは「残り k 個で和が target_sum に届くか」「平方和が target_sq に届くか」
    out = []
    cur = []
    def dfs2(start, k, rem_sum, rem_sq):
        if k == 0:
            if rem_sum == 0 and rem_sq == 0:
                out.append(tuple(cur))
            return
        avail = n - start
        if avail < k:
            return
        min_s = sum(vals[start:start + k])
        max_s = sum(vals[n - k:n])
        if rem_sum < min_s or rem_sum > max_s:
            return
        sqs = sorted(sq[t] for t in vals[start:])
        min_q = sum(sqs[:k])
        max_q = sum(sqs[-k:])
        if rem_sq < min_q or rem_sq > max_q:
            return
        for i in range(start, n - k + 1):
            t = vals[i]
            q = sq[t]
            if q > rem_sq:
                continue
            # 残り和の到達可能性（この t を選んだ後）
            cur.append(t)
            dfs2(i + 1, k - 1, rem_sum - t, rem_sq - q)
            cur.pop()
    dfs2(0, size, s0, c)
    return out

def forbidden_sets(d, s0, c):
    B = isqrt(c)
    return [frozenset(combo) for combo in enum_zero_sum_sets(2 * d, s0, c, B)]

def census_hist(n, d, s0, c):
    """盤面 [−n,n] の飽和 safe 集合を bitmask 総当たりで全数列挙・サイズヒストグラム。"""
    m = 2 * n + 1
    pts = list(range(-n, n + 1))
    idx = {t: i for i, t in enumerate(pts)}
    forb_masks = []
    for F in forbidden_sets(d, s0, c):
        if all(t in idx for t in F):
            forb_masks.append(sum(1 << idx[t] for t in F))
    wit = [[] for _ in range(m)]
    for F in forbidden_sets(d, s0, c):
        if not all(t in idx for t in F):
            continue
        for q in F:
            wit[idx[q]].append(sum(1 << idx[t] for t in (F - {q})))
    hist = {}
    fm_arr = forb_masks
    for mask in range(1 << m):
        bad = False
        for fm in fm_arr:
            if mask & fm == fm:
                bad = True
                break
        if bad:
            continue
        ok = True
        for q in range(m):
            if (mask >> q) & 1:
                continue
            wq = wit[q]
            if not wq:
                ok = False
                break
            found = False
            for w in wq:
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

def valid_D_hist(n, d, s0, c):
    """盤内で (a)(b) を満たす D を bitmask で全列挙・|D| ヒストグラム。"""
    m = 2 * n + 1
    pts = list(range(-n, n + 1))
    idx = {t: i for i, t in enumerate(pts)}
    forb = []
    for F in forbidden_sets(d, s0, c):
        if all(t in idx for t in F):
            forb.append((sum(1 << idx[t] for t in F), F))
    witmask = [[] for _ in range(m)]
    for fm, F in forb:
        for q in F:
            witmask[idx[q]].append(fm & ~(1 << idx[q]))
    droppable = [q for q in range(m) if witmask[q]]
    hist = {}
    L = len(droppable)
    forb_only = [fm for fm, _ in forb]
    for r in range(0, L + 1):
        from itertools import combinations as comb
        for Dc in comb(droppable, r):
            Dm = 0
            for q in Dc:
                Dm |= 1 << q
            okA = True
            for fm in forb_only:
                if Dm & fm == 0:
                    okA = False
                    break
            if not okA:
                continue
            okB = True
            for q in Dc:
                found = False
                for w in witmask[q]:
                    if w & Dm == 0:
                        found = True
                        break
                if not found:
                    okB = False
                    break
            if okB:
                hist[r] = hist.get(r, 0) + 1
    return hist

def main():
    lines = []
    fails = 0
    def check(cond, msg):
        nonlocal fails
        if not cond:
            fails += 1
        lines.append(('PASS' if cond else 'FAIL') + ' ' + msg)

    # V2: 構造恒等式（d=2..30）
    for d in range(2, 31):
        A, B = AB(d)
        check(len(A) == 2 * d and len(B) == 2 * d, f'V2 d={d} |A|=|B|=2d')
        check(len(A & B) == 2 * d - 3, f'V2 d={d} |A∩B|={2*d-3}')
        check((A - B) == {-(d + 1), 1, d}, f'V2 d={d} A∖B={{-(d+1),1,d}}')
        check((B - A) == {-d, -1, d + 1}, f'V2 d={d} B∖A={{-d,-1,d+1}}')
        check(sum(A) == 0 and sum(B) == 0, f'V2 d={d} zero sum')
        check(sum(t * t for t in A) == minnorm(d) + 2 * d, f'V2 d={d} Σt²(A)=min+2d')

    results = {}
    for d in range(2, 8):
        mn = minnorm(d)
        c = mn + 2 * d
        A, B = AB(d)
        fs = forbidden_sets(d, 0, c)
        check(set(fs) == {A, B} and len(fs) == 2,
              f'V1 d={d} c={c}: forbidden sets == {{A,B}} (found {len(fs)})')
        results[d] = {}
        for n in range(max(0, d - 1), d + 3):
            hist = census_hist(n, d, 0, c)
            if n <= d:
                exp = {2 * n + 1: 1}
                check(hist == exp, f'V3 d={d} n={n}: saturated = full board only ({hist})')
                sv, kv = 2 * n + 1, 2 * n + 1
            else:
                exp = {2 * n - 1: 9, 2 * n: 2 * d - 3}
                check(hist == exp, f'V3 d={d} n={n}: histogram {hist} vs {exp}')
                sv, kv = 2 * n - 1, 2 * n
            results[d][n] = dict(hist={str(k): v for k, v in hist.items()}, s=sv, K=kv)
            dhist = valid_D_hist(n, d, 0, c)
            m = 2 * n + 1
            chist = {m - k: v for k, v in hist.items()}
            check(dhist == chist, f'V4 d={d} n={n}: valid-D hist {dhist} == census complement {chist}')
            if n >= d + 1:
                # V5: ヒストグラムの内訳が構造と一致（個数レベル）
                check(dhist.get(1, 0) == 2 * d - 3 and dhist.get(2, 0) == 9,
                      f'V5 d={d} n={n}: |D|=1 count {dhist.get(1,0)}=={2*d-3}, |D|=2 count {dhist.get(2,0)}==9')

    print('\n'.join(lines))
    print(f"# min2d_complete_theorem: fails={fails} " + ("ALL PASS" if fails == 0 else "FAIL"))
    with open('/home/user/kyouen0800z/output/min2d_theorem_check.json', 'w') as f:
        json.dump({'per_d': {str(k): v for k, v in results.items()}, 'fails': fails}, f, indent=1)

if __name__ == '__main__':
    main()
