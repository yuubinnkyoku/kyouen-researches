#!/usr/bin/env python3
"""
最小ノルム公式の一般d証明の機械検証（0735z 第3push）.

定理: 2d 個の相異なる整数で Σt=0 の Σt² 最小値は d(d+1)(2d+1)/3、
      等号 witness は {±1,…,±d} のみ。

証明の構造（紙証明・README §10.4 参照）:
  (i)   r=1（単一ブロック=2d連続整数）: 和 ≡ −d (mod 2d) ≠ 0 で不可能。
  (ii)  r≥3: 最初のブロックのtop u と最後のブロックのbottom v は
        v−u ≥ 3・u+1∉T・v−1∉T。交換 (u,v)→(u+1,v−1) は和を保ち
        Σt² を 2(u−v+1) < 0 だけ厳密に減らす → 最小化集合でない。
  (iii) r=2: 同じ交換で v−u ≥ 3 は排除。v−u=2（ブロック間ギャップ1）のとき
        T = {g−ℓ₁,…,g−1} ∪ {g+1,…,g+ℓ₂}・ℓ₁+ℓ₂=2d・和0 から
        g = −k(2d+1)/(2d)（k=|ℓ₁−d|）で、整数性から 2d|k → k=0 →
        ℓ₁=ℓ₂=d・g=0 → T={±1,…,±d}。

機械検証項目:
  V1: d=6,7 で Σt² ≤ d(d+1)(2d+1)/3 を満たす零和 2d 点集合を
      枝刈りDFSで完全列挙し、最小値と witness の一意性を確認。
  V2: 単一ブロック（2d連続整数）の和が ≠0 (mod 2d) を d=1..20 で確認。
  V3: 2ブロック gap-1 構造の零和解 g の整数性: ℓ₁+ℓ₂=2d の全組で
      g 整数 ⟺ ℓ₁=ℓ₂=d（このとき g=0）を d=1..20 で確認。
  V4: 交換 (u,v)→(u+1,v−1) の厳密減少量 2(v−u−1) と
      Σt² の変化の一致をランダム配置で確認（r≥2・v−u≥3）。
"""
import sys
from itertools import combinations

def ssum_d(d):
    """最小ノルム公式の値 d(d+1)(2d+1)/3 = 2·Σ_{j=1}^d j²."""
    return d * (d + 1) * (2 * d + 1) // 3

def v1_bruteforce(d, verbose=True):
    """零和 2d 点集合で Σt² ≤ d(d+1)(2d+1)/3 を枝刈り完全列挙."""
    target = ssum_d(d)
    # Σt² ≤ target なので各要素 |t| ≤ isqrt(target)
    t = target
    m = 0
    while m * m <= t:
        m += 1
    m -= 1  # m = isqrt(target)
    elems = list(range(-m, m + 1))
    n = 2 * d
    results = []
    chosen = []
    cur_sum = 0
    cur_sq = 0

    def dfs(idx, cnt, cur_sum, cur_sq):
        if cur_sq > target:
            return
        if cnt == n:
            if cur_sum == 0:
                results.append((cur_sq, tuple(sorted(chosen))))
            return
        if idx == len(elems):
            return
        # 枝刈り: 残り要素で平方和下限（残り個数の最小平方和: 0 と 1²,2²,...）
        rem = n - cnt
        # 残り要素の最小平方和（相異なる整数の最小平方和: 0,1,1,4,4,9,9,...）
        lb = 0
        for j in range(rem):
            lb += ((j + 1) // 2) ** 2
        if cur_sq + lb > target:
            return
        # 残り和の到達可能性: 残り要素は elems[idx:] から rem 個
        avail = len(elems) - idx
        if avail < rem:
            return
        # 和の下限・上限による枝刈り
        lo = sum(elems[idx:idx + rem])
        hi = sum(elems[-rem:])
        if not (lo <= -cur_sum <= hi):
            return
        # 取る
        e = elems[idx]
        chosen.append(e)
        dfs(idx + 1, cnt + 1, cur_sum + e, cur_sq + e * e)
        chosen.pop()
        # 取らない
        dfs(idx + 1, cnt, cur_sum, cur_sq)

    dfs(0, 0, 0, 0)
    results.sort()
    best = results[0][0] if results else None
    witnesses = [r for r in results if r[0] == best]
    ok_min = (best == target)
    expected = tuple(sorted([j for j in range(1, d + 1)] + [-j for j in range(1, d + 1)]))
    ok_unique = (len(witnesses) == 1 and witnesses[0][1] == expected)
    if verbose:
        print(f"V1 d={d}: 零和&Σt²<={target} の完全列挙 {len(results)}組 "
              f"min={best} (期待 {target}) {'PASS' if ok_min else 'FAIL'} | "
              f"witness一意={{±1..±d}} {'PASS' if ok_unique else 'FAIL'} "
              f"witnesses={[w[1] for w in witnesses[:3]]}")
    return ok_min and ok_unique

def v2_single_block(d):
    """2d 連続整数 {a..a+2d-1} の和は ≠0 for all a（mod 2d で −d）."""
    ok = True
    for a in range(-3 * d, 3 * d + 1):
        s = sum(range(a, a + 2 * d))
        if s == 0:
            ok = False
    # mod 検証: 和 ≡ −d (mod 2d)
    for a in range(-3 * d, 3 * d + 1):
        s = sum(range(a, a + 2 * d))
        if (s + d) % (2 * d) != 0:
            ok = False
    return ok

def v3_twoblock_gap1(d):
    """ℓ₁+ℓ₂=2d・gap-1 の零和解 g が整数 ⟺ ℓ₁=ℓ₂=d（g=0）."""
    ok = True
    for l1 in range(0, 2 * d + 1):
        l2 = 2 * d - l1
        # sum = 2d*g + (l2(l2+1) - l1(l1+1))/2 = 0
        num = l1 * (l1 + 1) - l2 * (l2 + 1)  # 4d*g = num
        if num % (4 * d) == 0:
            g = num // (4 * d)
            # 実際に構成して和を検証
            T = list(range(g - l1, g)) + list(range(g + 1, g + 1 + l2))
            if sum(T) != 0 or len(T) != 2 * d:
                ok = False
            elif not (l1 == d and g == 0):
                # 整数 g が存在するのに ℓ₁≠ℓ₂ → 定理 (iii) の反例
                ok = False
    return ok

def v4_exchange(d, trials=200):
    """交換 (u,v)→(u+1,v−1) の Σt² 変化 = 2(u−v+1) < 0 を確認."""
    import random
    random.seed(20261213)
    ok = True
    for _ in range(trials):
        # ランダムな 2d 点零和集合（大きく散らす）
        while True:
            pts = random.sample(range(-4 * d - 10, 4 * d + 11), 2 * d - 1)
            s = sum(pts)
            last = -s
            if last not in pts and -4 * d - 10 <= last <= 4 * d + 10:
                pts.append(last)
                break
        T = set(pts)
        assert len(T) == 2 * d and sum(T) == 0
        # ブロック分解
        ts = sorted(T)
        blocks = []
        start = ts[0]
        prev = ts[0]
        for x in ts[1:]:
            if x == prev + 1:
                prev = x
            else:
                blocks.append((start, prev))
                start = x
                prev = x
        blocks.append((start, prev))
        if len(blocks) >= 2:
            u = blocks[0][1]
            v = blocks[-1][0]
            if v - u >= 3:
                before = sum(x * x for x in T)
                T2 = (T - {u, v}) | {u + 1, v - 1}
                after = sum(x * x for x in T2)
                if after - before != 2 * (u - v + 1) or after >= before:
                    ok = False
                if len(T2) != 2 * d or sum(T2) != 0:
                    ok = False
    return ok

def main():
    print("=== 最小ノルム公式 一般d証明の機械検証 (0735z 3rd push) ===")
    all_ok = True
    # V1: d=3,4,5,6,7（d=3,4,5 は既存の d5_minc_check と重複するが再確認）
    for d in [3, 4, 5, 6, 7]:
        ok = v1_bruteforce(d)
        all_ok = all_ok and ok
    # V2/V3/V4
    v2ok = all(v2_single_block(d) for d in range(1, 21))
    print(f"V2 単一ブロック和≠0 (mod 2d 検証込み) d=1..20: {'PASS' if v2ok else 'FAIL'}")
    v3ok = all(v3_twoblock_gap1(d) for d in range(1, 21))
    print(f"V3 2ブロックgap-1 零和解の整数性 ⟺ ℓ₁=ℓ₂=d, g=0 d=1..20: {'PASS' if v3ok else 'FAIL'}")
    v4ok = all(v4_exchange(d) for d in range(2, 9))
    print(f"V4 交換の厳密減少量 2(u−v+1)<0・和保存・相異保存 d=2..8: {'PASS' if v4ok else 'FAIL'}")
    all_ok = all_ok and v2ok and v3ok and v4ok
    print(f"ALL {'PASS' if all_ok else 'FAIL'}")

if __name__ == "__main__":
    main()
