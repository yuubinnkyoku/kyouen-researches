#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
thirdnorm_theorem_check.py — 第3最小ノルム定理（一般 d ≥ 2）の機械検証 (W1–W4)

定理（0800z 第2push・全 d ≥ 2・K2246 を proved に昇格）:
  零和 2d 点相異整数集合の Σt² スペクトルは
    1番目 min = d(d+1)(2d+1)/3（witness {±1,…,±d} のみ・K2244）
    2番目 min+2d（witness A,B のみ・K2245）
    3番目 μ₃ = d=2: min+4d+2（witness C のみ）
             d=3: min+4d（鏡像2組）
             d≥4: min+4d−4（鏡像2組）
  で、min+2d と μ₃ の間（および min と min+2d の間）に他の達成可能値はなく、
  各値の witness 数は上記のとおり。

証明の構成要素（紙証明・README の成果3参照）:
  L1: pred(A) の完全特徴づけ（全 d ≥ 2）。
      T = A∖{x,y}∪{x−1,y+1} が canonical_exchange(T)=A を満たすには
      相異性（x−1,y+1 ∉ A）から x ∈ {−(d+1),−(d−1),0}・y ∈ {−(d+1),−2,d}。
      ブロック構造（first block top = x−1・last block bottom = y+1）から
      x=0 は常に不成立（first block が {−(d+1)} になり top が x−1=−1 と不整合）・
      y=−(d+1) は y>x で不可能。よって有効対はちょうど
        P1=(−(d+1),−2)  [要 −2∈A ⟺ d≥3]  norm min+4d
        P2=(−(d−1),−2) [要 d≥4]           norm min+4d−4
        P3=(−(d−1),d)  [要 d≥3]           norm min+6d
        P4=(−(d+1),d)  [常に]             norm min+6d+4
      各対のブロック構造は直接確認（x=−(d+1): first block={−(d+2)}・
      x=−(d−1): first block=[−(d+1),−d]・y=d: last block={d+1}・
      y=−2: last block=[−1,d]）。各ノルムの witness は対ごとに1組。
      pred(B) = 鏡像（t→−t で A↔B・CE と可換）。
  L2: チェーン論法。K2244 の正準交換（first block top u・last block bottom v・
      (u,v)→(u+1,v−1)・v−u≥3 で norm を 2(v−u−1)≥4 だけ厳密減少）の
      チェーンは任意の零和 2d 集合から始めて minset で終わる（終端分析:
      交換不能な集合は minset のみ）。K2245 の pred(minset)={A,B,C}
      （norms {min+2d, min+2d, min+4d+2}）と合わせて、
      min+2d < norm(T) < μ₃ なる T は存在しない（チェーン最終前は {A,B} に
      固定され、その前は pred(A)∪pred(B) の最小ノルム ≥ μ₃ で矛盾）。
      norm(T)=μ₃ の T も同様にチェーン長 ≤ 2 で pred(A)∪pred(B)∪{C} に帰着し、
      witness 数が確定する。

検証項目:
  W1: pred(A)/pred(B) のブルートフォース列挙（全対 (x,y)・CE(T)==A で絞り込み）
      が L1 の予言（有効対の集合・ノルム・witness が予言集合と厳密一致・各1組）
      と d=2..12 で一致することを確認。
  W2: 独立実装の枝刈り全数列挙（|t| ≤ ⌊√μ₃⌋・零和・norm ≤ μ₃）で
      スペクトル [min, μ₃] がちょうど {min, min+2d, μ₃} で witness 数が
      {1, 2, w₃} であることを d=2..7 で確認（0735z thirdnorm_scan の独立交叉）。
  W3: 正準交換チェーン（d=2..8・各 40 random 零和集合）: minset 到達・
      ノルム厳密減少・ステップ数の上限なし（有限性は理論保証）。
  W4: μ₃ 公式の pred 経由確認（d=2..12）: pred(minset)={A,B,C}・
      μ₃ = min{norm(T) : T ∈ pred(minset)∪pred(A)∪pred(B), norm(T) > min+2d}
      が公式と一致・norm=μ₃ の witness 数が {C のみ (d=2), 鏡像2組 (d≥3)} と一致。

出力: stdout（ログ）。全項目 PASS で最後に ALL PASS・exit 0。
"""
import sys
import json
import random
from math import isqrt

random.seed(20261213)


def minval(d):
    return d * (d + 1) * (2 * d + 1) // 3


def minset(d):
    return frozenset(range(-d, 0)) | frozenset(range(1, d + 1))


def A_set(d):
    # A = minset∖{−d,−1} ∪ {−(d+1),0}
    return (frozenset({-(d + 1)}) | frozenset(range(-(d - 1), -1))
            | frozenset(range(0, d + 1)))


def B_set(d):
    # B = minset∖{1,d} ∪ {0,d+1}
    return (frozenset(range(-d, 0)) | frozenset(range(2, d))
            | frozenset({0, d + 1}))


def C_set(d):
    # C = minset∖{±d} ∪ {±(d+1)}
    return (frozenset(range(-(d - 1), 0)) | frozenset(range(1, d))
            | frozenset({-(d + 1), d + 1}))


def norm(S):
    return sum(t * t for t in S)


def blocks(S):
    s = sorted(S)
    res = []
    cur = [s[0]]
    for x in s[1:]:
        if x == cur[-1] + 1:
            cur.append(x)
        else:
            res.append(cur)
            cur = [x]
    res.append(cur)
    return res


def canonical_exchange(S):
    """first block top u・last block bottom v・v−u≥3 のとき
    S∖{u,v}∪{u+1,v−1} を返す。それ以外は None。"""
    bs = blocks(S)
    if len(bs) < 2:
        return None
    u = bs[0][-1]
    v = bs[-1][0]
    if v - u < 3:
        return None
    return frozenset((set(S) - {u, v}) | {u + 1, v - 1})


def pred(S):
    """{T : canonical_exchange(T) == S} をブルートフォース列挙。
    T = S∖{x,y}∪{x−1,y+1}（x<y・x−1,y+1∉S・T が 2d 点相異）の全候補に
    CE(T)==S を直接判定する。"""
    Sset = set(S)
    n = len(S)
    L = sorted(S)
    out = []
    for i in range(n):
        for j in range(i + 1, n):
            x, y = L[i], L[j]
            if x - 1 in Sset or y + 1 in Sset:
                continue
            T = (Sset - {x, y}) | {x - 1, y + 1}
            if len(T) != n:
                continue
            Tf = frozenset(T)
            if canonical_exchange(Tf) == frozenset(Sset):
                out.append(Tf)
    return out


def mirror(S):
    return frozenset(-t for t in S)


def fkey(S):
    return tuple(sorted(S))


# ---------- W1: pred(A)/pred(B) の完全特徴づけ ----------

def predicted_predA(d):
    """L1 の予言: (witness, norm) のリスト。"""
    A = A_set(d)
    mn = minval(d)
    pairs = []
    if d >= 3:
        pairs.append((-(d + 1), -2, mn + 4 * d))
    if d >= 4:
        pairs.append((-(d - 1), -2, mn + 4 * d - 4))
    if d >= 3:
        pairs.append((-(d - 1), d, mn + 6 * d))
    pairs.append((-(d + 1), d, mn + 6 * d + 4))
    res = []
    for x, y, nrm in pairs:
        assert x in A and y in A and y > x, (d, x, y)
        T = frozenset((set(A) - {x, y}) | {x - 1, y + 1})
        assert len(T) == 2 * d
        res.append((T, nrm))
    return res


def check_w1(dmax=12):
    ok = True
    detail = {}
    for d in range(2, dmax + 1):
        A = A_set(d)
        B = B_set(d)
        mn = minval(d)
        # 前提の構造確認
        assert norm(A) == mn + 2 * d and norm(B) == mn + 2 * d
        assert sum(A) == 0 and sum(B) == 0 and len(A) == 2 * d
        predA = pred(A)
        predB = pred(B)
        exp = predicted_predA(d)
        got = sorted((norm(T), tuple(sorted(T))) for T in predA)
        want = sorted((nrm, tuple(sorted(T))) for T, nrm in exp)
        w1a = (got == want)
        # 各ノルムの witness は1組
        norms_got = [n for n, _ in got]
        w1b = (len(norms_got) == len(set(norms_got)))
        # ノルム集合の公式
        if d == 2:
            exp_norms = {mn + 6 * d + 4}
        elif d == 3:
            exp_norms = {mn + 4 * d, mn + 6 * d, mn + 6 * d + 4}
        else:
            exp_norms = {mn + 4 * d - 4, mn + 4 * d, mn + 6 * d, mn + 6 * d + 4}
        w1c = (set(norms_got) == exp_norms)
        # pred(B) = 鏡像
        predB_mir = sorted((norm(T), tuple(sorted(mirror(T)))) for T in predA)
        w1d = (sorted((norm(T), tuple(sorted(T))) for T in predB) == predB_mir)
        line_ok = w1a and w1b and w1c and w1d
        ok = ok and line_ok
        detail[d] = {
            "predA_norms": sorted(set(norms_got)),
            "predA_witness_counts": {n: norms_got.count(n) for n in sorted(set(norms_got))},
            "w1a_exact_match": w1a, "w1b_unique_witness": w1b,
            "w1c_norm_formula": w1c, "w1d_predB_mirror": w1d,
        }
        print(f"W1 d={d}: pred(A) norms {sorted(set(norms_got))} "
              f"exact={w1a} unique={w1b} formula={w1c} mirrorB={w1d} "
              f"{'PASS' if line_ok else 'FAIL'}")
    return ok, detail


# ---------- W2: 独立枝刈り全数列挙 ----------

def enum_zero_sum_at_most(d, cap):
    """Σt=0・|T|=2d・norm(T) ≤ cap を満たす相異整数集合を
    |t| ≤ ⌊√cap⌋ 全域で枝刈り DFS により完全列挙する。
    枝刈り: (i) 残り要素の最小ノルム（DP・suffix）(ii) 残り要素の和の
    到達可能性 [minsum, maxsum] (iii) 要素数。"""
    B = isqrt(cap)
    cand = list(range(-B, B + 1))
    m = len(cand)
    k_need = 2 * d
    sq = [t * t for t in cand]
    # minnorm[i][k]: cand[i:] から k 個選ぶときの Σt² の最小値
    INF = float('inf')
    minnorm = [[INF] * (k_need + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        minnorm[i][0] = 0
    for i in range(m - 1, -1, -1):
        for k in range(1, k_need + 1):
            a = minnorm[i + 1][k]
            b = sq[i] + minnorm[i + 1][k - 1] if minnorm[i + 1][k - 1] < INF else INF
            minnorm[i][k] = min(a, b)
    # minsum[i][k] = cand[i:] から k 個の最小和 = 先頭 k 個（昇順なので）
    # maxsum[i][k] = cand[i:] から k 個の最大和 = 末尾 k 個（i ≤ m−k のとき）
    minsum = [[0] * (k_need + 1) for _ in range(m + 1)]
    maxsum = [[0] * (k_need + 1) for _ in range(m + 1)]
    for k in range(1, k_need + 1):
        tail = sum(cand[m - k:m])
        for i in range(m - k + 1):
            minsum[i][k] = sum(cand[i:i + k])
        for i in range(m + 1):
            if i <= m - k:
                maxsum[i][k] = tail
            elif m - i == k:
                maxsum[i][k] = sum(cand[i:m])
            else:
                maxsum[i][k] = -10**18  # 使用されない（要素数枝刈りで先に除外）

    results = []
    chosen = []

    def dfs(i, k, s, nsq):
        r = k_need - k
        if r == 0:
            if s == 0 and nsq <= cap:
                results.append(frozenset(chosen))
            return
        if m - i < r:
            return
        if nsq + minnorm[i][r] > cap:
            return
        need = -s
        if need < minsum[i][r] or need > maxsum[i][r]:
            return
        # 候補を昇順に試す
        for j in range(i, m - r + 1):
            t = cand[j]
            nsq2 = nsq + sq[j]
            if nsq2 + minnorm[j + 1][r - 1] > cap:
                continue
            s2 = s + t
            need2 = -s2
            if need2 < minsum[j + 1][r - 1] or need2 > maxsum[j + 1][r - 1]:
                continue
            chosen.append(t)
            dfs(j + 1, k + 1, s2, nsq2)
            chosen.pop()

    dfs(0, 0, 0, 0)
    return results


def check_w2(dmax=7):
    ok = True
    detail = {}
    for d in range(2, dmax + 1):
        mn = minval(d)
        if d == 2:
            mu3 = mn + 4 * d + 2
            w3 = 1
        elif d == 3:
            mu3 = mn + 4 * d
            w3 = 2
        else:
            mu3 = mn + 4 * d - 4
            w3 = 2
        sets = enum_zero_sum_at_most(d, mu3)
        by_norm = {}
        for T in sets:
            by_norm.setdefault(norm(T), []).append(T)
        # スペクトル [min, mu3] はちょうど {min, min+2d, mu3}
        vals = sorted(v for v in by_norm if mn <= v <= mu3)
        w2a = (vals == [mn, mn + 2 * d, mu3])
        w2b = (len(by_norm.get(mn, [])) == 1
               and minset(d) in by_norm.get(mn, []))
        w2c = (len(by_norm.get(mn + 2 * d, [])) == 2
               and A_set(d) in by_norm.get(mn + 2 * d, [])
               and B_set(d) in by_norm.get(mn + 2 * d, []))
        w2d = (len(by_norm.get(mu3, [])) == w3)
        # witness の同一性（d≥3 は P1(d=3)/P2(d≥4) witness と鏡像）
        if d >= 3:
            exp = predicted_predA(d)
            mu3_witness = sorted(T for T, n in exp if n == mu3)
            want3 = sorted(mu3_witness + [mirror(T) for T in mu3_witness], key=fkey)
            got3 = sorted(by_norm.get(mu3, []), key=fkey)
            w2e = (got3 == want3)
        else:
            w2e = (sorted(by_norm.get(mu3, []), key=fkey) == sorted([C_set(d)], key=fkey))
        line_ok = w2a and w2b and w2c and w2d and w2e
        ok = ok and line_ok
        detail[d] = {
            "mu3": mu3, "spectrum_upto_mu3": vals,
            "witness_counts": {v: len(by_norm[v]) for v in vals},
            "total_sets_le_mu3": len(sets),
            "w2a_spectrum": w2a, "w2b_min": w2b,
            "w2c_second": w2c, "w2d_count": w2d, "w2e_identity": w2e,
        }
        print(f"W2 d={d}: spectrum[min..mu3]={vals} "
              f"counts={[len(by_norm[v]) for v in vals]} "
              f"(enum {len(sets)} sets) {'PASS' if line_ok else 'FAIL'}")
    return ok, detail


# ---------- W2x: 枝刈り列挙の naive 交叉 (d=2..5) ----------

def check_w2x(dmax=5):
    """enum_zero_sum_at_most の枝刈り DFS が naive 全数列挙
    （itertools.combinations・|t| ≤ ⌊√μ₃⌋ 全域）と一致することを確認。"""
    from itertools import combinations
    ok = True
    detail = {}
    for d in range(2, dmax + 1):
        mn = minval(d)
        if d == 2:
            mu3 = mn + 4 * d + 2
        elif d == 3:
            mu3 = mn + 4 * d
        else:
            mu3 = mn + 4 * d - 4
        fast = {T for T in enum_zero_sum_at_most(d, mu3)}
        B = isqrt(mu3)
        naive = set()
        for combi in combinations(range(-B, B + 1), 2 * d):
            if sum(combi) == 0 and sum(t * t for t in combi) <= mu3:
                naive.add(frozenset(combi))
        line_ok = (fast == naive)
        ok = ok and line_ok
        detail[d] = {"fast": len(fast), "naive": len(naive), "match": line_ok}
        print(f"W2x d={d}: pruned={len(fast)} naive={len(naive)} "
              f"{'PASS' if line_ok else 'FAIL'}")
    return ok, detail


# ---------- W3: 正準交換チェーン ----------

def check_w3(dmax=8, ntrial=40):
    ok = True
    detail = {}
    for d in range(2, dmax + 1):
        R = 5 * d
        reach = 0
        mono = 0
        for _ in range(ntrial):
            while True:
                T = frozenset(random.sample(range(-R, R + 1), 2 * d))
                if sum(T) == 0:
                    break
            chain = [T]
            cur = T
            prev_norm = norm(cur)
            local_mono = True
            while True:
                nxt = canonical_exchange(cur)
                if nxt is None:
                    break
                if norm(nxt) >= prev_norm:
                    local_mono = False
                    break
                prev_norm = norm(nxt)
                cur = nxt
                chain.append(cur)
            if cur == minset(d):
                reach += 1
            if local_mono and cur == minset(d):
                mono += 1
        line_ok = (reach == ntrial and mono == ntrial)
        ok = ok and line_ok
        detail[d] = {"trials": ntrial, "reached_minset": reach,
                     "strictly_decreasing": mono}
        print(f"W3 d={d}: chain->minset {reach}/{ntrial} "
              f"strict-decrease {mono}/{ntrial} "
              f"{'PASS' if line_ok else 'FAIL'}")
    return ok, detail


# ---------- W4: μ₃ 公式の pred 経由確認 ----------

def check_w4(dmax=12):
    ok = True
    detail = {}
    for d in range(2, dmax + 1):
        mn = minval(d)
        if d == 2:
            mu3_exp = mn + 4 * d + 2
            w3_exp = 1
        elif d == 3:
            mu3_exp = mn + 4 * d
            w3_exp = 2
        else:
            mu3_exp = mn + 4 * d - 4
            w3_exp = 2
        ms = minset(d)
        A = A_set(d)
        B = B_set(d)
        C = C_set(d)
        pred_ms = pred(ms)
        # pred(minset) = {A,B,C}
        w4a = (sorted(pred_ms, key=fkey) == sorted([A, B, C], key=fkey))
        pool = pred_ms + pred(A) + pred(B)
        over = sorted({norm(T) for T in pool if norm(T) > mn + 2 * d})
        mu3_got = over[0] if over else None
        w4b = (mu3_got == mu3_exp)
        wits = [T for T in pool if norm(T) == mu3_got]
        w4c = (len(wits) == w3_exp)
        if d == 2:
            w4d = (sorted(wits, key=fkey) == [C_set(d)])
        else:
            exp = predicted_predA(d)
            mu3_witness = sorted(T for T, n in exp if n == mu3_exp)
            want3 = sorted(mu3_witness + [mirror(T) for T in mu3_witness], key=fkey)
            w4d = (sorted(wits, key=fkey) == want3)
        line_ok = w4a and w4b and w4c and w4d
        ok = ok and line_ok
        detail[d] = {"pred_minset_is_ABC": w4a, "mu3": mu3_got,
                     "mu3_formula": w4b, "witness_count": len(wits),
                     "witness_identity": w4d}
        print(f"W4 d={d}: pred(minset)=ABC:{w4a} mu3={mu3_got} "
              f"(exp {mu3_exp}) witnesses={len(wits)} (exp {w3_exp}) "
              f"identity={w4d} {'PASS' if line_ok else 'FAIL'}")
    return ok, detail


def main():
    print("=== 第3最小ノルム定理（一般 d ≥ 2）の機械検証 — 0800z 第2push ===")
    all_ok = True
    print("--- W1: pred(A)/pred(B) 完全特徴づけ (d=2..12) ---")
    ok1, det1 = check_w1(12)
    all_ok = all_ok and ok1
    print("--- W2: スペクトル独立全数列挙 (d=2..7) ---")
    ok2, det2 = check_w2(7)
    all_ok = all_ok and ok2
    print("--- W2x: 枝刈り列挙の naive 交叉 (d=2..5) ---")
    ok2x, det2x = check_w2x(5)
    all_ok = all_ok and ok2x
    print("--- W3: 正準交換チェーン (d=2..8・各40) ---")
    ok3, det3 = check_w3(8, 40)
    all_ok = all_ok and ok3
    print("--- W4: μ₃ 公式の pred 経由確認 (d=2..12) ---")
    ok4, det4 = check_w4(12)
    all_ok = all_ok and ok4
    print("ALL PASS" if all_ok else "FAILURES PRESENT")
    result = {
        "w1": {str(k): v for k, v in det1.items()},
        "w2": {str(k): v for k, v in det2.items()},
        "w2x": {str(k): v for k, v in det2x.items()},
        "w3": {str(k): v for k, v in det3.items()},
        "w4": {str(k): v for k, v in det4.items()},
        "all_pass": all_ok,
    }
    with open("thirdnorm_theorem_check.json", "w") as f:
        json.dump(result, f, indent=1, sort_keys=True)
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
