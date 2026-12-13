#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
一般化最小ノルム定理（s0 任意）の機械検証。

定理（本キットで証明・本スクリプトで検証）:
  d >= 2, s0 ∈ Z に対し、2d 個の相異なる整数で Σt = s0 を満たすものの
  Σt² の最小値 N_d(s0) は一意の witness T_d(s0) で達成される:
    - s0 ≡ d (mod 2d) のとき: T = [m+1, m+2d]（2d 連続整数）
      m = (s0 - d(2d+1)) / (2d)
    - それ以外のとき:       T = [m+1, m+k] ∪ [m+k+2, m+2d+1]
      （2d+1 連続整数から内部の1点 m+k+1 を除いた集合）
      k = (d - s0) mod 2d ∈ [1, 2d-1]
      m = (s0 + k + 1 - (2d+1)(d+1)) / (2d)
  また:
    - 準周期性: N_d(s0+2d) = N_d(s0) + 2*s0 + 2d（witness は +1 並行移動）
    - 鏡映対称: N_d(-s0) = N_d(s0)（witness は鏡映）
  s0=0 では K2244（最小ノルム定理・N=d(d+1)(2d+1)/3・witness {±1..±d}）に帰着。

証明の構造（紙証明・README 参照）:
  (i) 交換補題: 2d 相異整数集合 T（Σt=s0）が「単一ブロック」でも
      「2d+1 連続から内部1点を除いた集合」でもないなら、
      最初のブロック top u と最後のブロック bottom v の交換
      (u,v)→(u+1,v-1) は和を保存し Σt² を厳密に減少させる（v-u>=3）。
      よって最小化集合は候補クラス（上の2種）に属する。
  (ii) 候補クラスの和解の数: 単一ブロックの和 ≡ d (mod 2d)、
      2d+1-minus-1 の和 ≡ d-k (mod 2d)。各 s0 に対して候補はちょうど1つ。
      ⟹ 最小化集合は一意。

検証（すべて有限完全列挙・窓は網羅的）:
  V1: d=2..6, s0 ∈ [-d-2, d+2] — 網羅窓 [|t| <= isqrt(N_d(s0))+1] で
      norm <= N_d(s0) かつ sum=s0 の 2d 点集合を枝刈りDFSで完全列挙し、
      ちょうど1組（witness と一致）であることを確認。
  V2: 候補公式の整合（d=2..12, s0 ∈ [-6d, 6d]）:
      サイズ・相異・和・単一ブロック⟺s0≡d (mod 2d)・k の一意性・m の整数性。
  V3: 準周期性（d=2..12, s0 ∈ [-6d, 6d]）: N と witness の並行移動の公式確認。
  V4: 鏡映対称（同範囲）。
  V5: 交換補題の計算内容（d=2..8・ランダム 200 配置×7）:
      非候補集合に対する交換が和保存・相異保存・norm 厳密減少であること。
  V6: 追加の網羅的スポットチェック（負の s0・|s0|>2d の s0 で数点）。
"""
import json
import random
import sys
import time
from math import isqrt


def candidate(d, s0):
    """定理の witness T_d(s0) を返す（公式から直接構成・整合性は assert）。"""
    r = s0 % (2 * d)
    if r == d:
        num = s0 - d * (2 * d + 1)
        assert num % (2 * d) == 0, (d, s0)
        m = num // (2 * d)
        T = list(range(m + 1, m + 2 * d + 1))
    else:
        k = (d - r) % (2 * d)
        assert 1 <= k <= 2 * d - 1, (d, s0, k)
        num = s0 + k + 1 - (2 * d + 1) * (d + 1)
        assert num % (2 * d) == 0, (d, s0, k)
        m = num // (2 * d)
        T = list(range(m + 1, m + k + 1)) + list(range(m + k + 2, m + 2 * d + 2))
    assert len(T) == 2 * d and len(set(T)) == 2 * d, (d, s0, T)
    assert sum(T) == s0, (d, s0, T, sum(T))
    return tuple(sorted(T))


def norm_of(T):
    return sum(t * t for t in T)


def all_sets_norm_le(d, s0, cap):
    """sum=s0 かつ norm<=cap の 2d 相異整数集合を網羅窓で完全列挙。

    窓: |t| <= isqrt(cap)+1（norm<=cap の集合の要素はすべて |t|<=isqrt(cap)）。
    枝刈り: 残り j 点の (a) 自乗和下限（0 に近い j 点）(b) 和の到達可能範囲。
    戻り値: [(norm, tuple(sorted)), ...]（norm 昇順・同 norm は辞書順）。
    """
    B = isqrt(cap) + 1
    vals = list(range(-B, B + 1))
    n = len(vals)
    size = 2 * d
    out = []

    # vals[i:] から j 点選ぶときの自乗和下限: 0 に最も近い j 点
    def minnorm(i, j):
        if j == 0:
            return 0
        pool = sorted(vals[i:], key=abs)[:j]
        return sum(t * t for t in pool)

    def minsum(i, j):
        if j == 0:
            return 0
        return sum(vals[i:i + j])

    def maxsum(i, j):
        if j == 0:
            return 0
        return sum(vals[n - j:n])

    def dfs(i, cnt, psum, pnorm, chosen):
        rem = size - cnt
        if rem == 0:
            if psum == s0:
                out.append((pnorm, tuple(chosen)))
            return
        if n - i < rem:
            return
        if pnorm + minnorm(i, rem) > cap:
            return
        rest = s0 - psum
        if rest < minsum(i, rem) or rest > maxsum(i, rem):
            return
        # vals[i] を使うか使わないか
        v = vals[i]
        # 使う
        chosen.append(v)
        dfs(i + 1, cnt + 1, psum + v, pnorm + v * v, chosen)
        chosen.pop()
        # 使わない
        dfs(i + 1, cnt, psum, pnorm, chosen)

    dfs(0, 0, 0, 0, [])
    out.sort()
    return out


def blocks_of(T):
    """ソート済み集合を極大連続ブロックに分解 [(a,b), ...]。"""
    bs = []
    a = T[0]
    prev = T[0]
    for t in T[1:]:
        if t == prev + 1:
            prev = t
        else:
            bs.append((a, prev))
            a = t
            prev = t
    bs.append((a, prev))
    return bs


def is_candidate_shape(T):
    """候補クラス（単一ブロック or 2d+1連続から内部1点を除く）か。"""
    T = sorted(T)
    bs = blocks_of(T)
    if len(bs) == 1:
        return True
    if len(bs) == 2:
        (a1, b1), (a2, b2) = bs
        if a2 - b1 == 2:  # gap 1
            return True
    return False


def V1(dmax=6):
    """網羅的完全列挙で minimality + uniqueness を確認。"""
    lines = []
    fails = 0
    for d in range(2, dmax + 1):
        for s0 in range(-d - 2, d + 3):
            T = candidate(d, s0)
            N = norm_of(T)
            sets = all_sets_norm_le(d, s0, N)
            ok = (len(sets) == 1 and sets[0][0] == N and sets[0][1] == T)
            fails += 0 if ok else 1
            lines.append(f"V1 d={d} s0={s0}: N={N} witness={list(T)} "
                         f"enumerated={len(sets)} "
                         f"{'OK' if ok else 'FAIL'}")
    return lines, fails


def V2(dmax=12):
    """候補公式の整合。"""
    lines = []
    fails = 0
    for d in range(2, dmax + 1):
        cnt_single = 0
        cnt_two = 0
        for s0 in range(-6 * d, 6 * d + 1):
            T = candidate(d, s0)
            r = s0 % (2 * d)
            bs = blocks_of(T)
            if r == d:
                cnt_single += 1
                ok = (len(bs) == 1)
            else:
                cnt_two += 1
                ok = (len(bs) == 2 and bs[1][0] - bs[0][1] == 2)
            if not ok:
                fails += 1
                lines.append(f"V2 d={d} s0={s0}: SHAPE FAIL {bs}")
        lines.append(f"V2 d={d}: single-block residues={cnt_single} "
                     f"two-block={cnt_two} (expect {2*d+1} single, "
                     f"{12*d+1-(2*d+1)} two) "
                     f"{'OK' if fails == 0 else 'see above'}")
    return lines, fails


def V3(dmax=12):
    """準周期性 N(s0+2d) = N(s0) + 2 s0 + 2d・witness 並行移動。"""
    lines = []
    fails = 0
    for d in range(2, dmax + 1):
        for s0 in range(-6 * d, 6 * d + 1):
            T1 = candidate(d, s0)
            T2 = candidate(d, s0 + 2 * d)
            ok1 = norm_of(T2) == norm_of(T1) + 2 * s0 + 2 * d
            ok2 = tuple(t + 1 for t in T1) == T2
            if not (ok1 and ok2):
                fails += 1
                lines.append(f"V3 d={d} s0={s0}: FAIL {T1} {T2}")
    lines.append(f"V3 d=2..{dmax}: quasi-periodicity "
                 f"{'OK' if fails == 0 else 'FAIL'} ({fails} fails)")
    return lines, fails


def V4(dmax=12):
    """鏡映対称 N(-s0)=N(s0)・witness 鏡映。"""
    lines = []
    fails = 0
    for d in range(2, dmax + 1):
        for s0 in range(-6 * d, 6 * d + 1):
            T1 = candidate(d, s0)
            T2 = candidate(d, -s0)
            ok = (norm_of(T2) == norm_of(T1)
                  and tuple(sorted(-t for t in T2)) == T1)
            if not ok:
                fails += 1
                lines.append(f"V4 d={d} s0={s0}: FAIL {T1} {T2}")
    lines.append(f"V4 d=2..{dmax}: mirror symmetry "
                 f"{'OK' if fails == 0 else 'FAIL'} ({fails} fails)")
    return lines, fails


def V5(dmax=8, trials=200, seed=20261213):
    """交換補題: 非候補集合の端ブロック交換が和保存・相異保存・norm 厳密減少。"""
    rng = random.Random(seed)
    lines = []
    fails = 0
    checked = 0
    for d in range(2, dmax + 1):
        for _ in range(trials):
            # ランダムな 2d 相異整数集合（和は任意・交換は和保存なので s0 不問）
            while True:
                T = sorted(rng.sample(range(-3 * d - 6, 3 * d + 7), 2 * d))
                if not is_candidate_shape(T):
                    break
            bs = blocks_of(T)
            u = bs[0][1]  # 最初のブロック top
            v = bs[-1][0]  # 最後のブロック bottom
            # 補題の前提: u+1, v-1 ∉ T（ブロック端の定義から自動）・u+1 != v-1
            assert u + 1 not in T and v - 1 not in T
            if len(bs) >= 3:
                ok_gap = (v - u >= 4)
            else:
                ok_gap = (v - u >= 3)  # r=2 で gap>=2
            if not ok_gap:
                fails += 1
                lines.append(f"V5 d={d}: gap assumption FAIL {T}")
                continue
            T2 = sorted([t for t in T if t != u and t != v] + [u + 1, v - 1])
            ok = (len(T2) == 2 * d and len(set(T2)) == 2 * d
                  and sum(T2) == sum(T)
                  and norm_of(T2) < norm_of(T))
            if not ok:
                fails += 1
                lines.append(f"V5 d={d}: exchange FAIL {T} -> {T2}")
            checked += 1
    lines.append(f"V5 d=2..{dmax}: exchange lemma on {checked} random non-candidate "
                 f"sets {'OK' if fails == 0 else 'FAIL'} ({fails} fails)")
    return lines, fails


def V6():
    """追加スポット: |s0| > 2d の網羅チェック（各 d で数点・負も含む）。"""
    lines = []
    fails = 0
    spots = []
    for d in range(2, 6):
        for s0 in (3 * d, -3 * d, 5 * d + 1, -(5 * d + 1), 7 * d):
            spots.append((d, s0))
    for d, s0 in spots:
        T = candidate(d, s0)
        N = norm_of(T)
        sets = all_sets_norm_le(d, s0, N)
        ok = (len(sets) == 1 and sets[0][0] == N and sets[0][1] == T)
        fails += 0 if ok else 1
        lines.append(f"V6 d={d} s0={s0}: N={N} enumerated={len(sets)} "
                     f"{'OK' if ok else 'FAIL'}")
    return lines, fails


def main():
    t0 = time.time()
    all_lines = []
    total_fails = 0
    for name, fn in [("V1", V1), ("V2", V2), ("V3", V3), ("V4", V4),
                    ("V5", V5), ("V6", V6)]:
        t1 = time.time()
        lines, fails = fn()
        all_lines.append(f"===== {name} ({time.time()-t1:.1f}s) =====")
        all_lines.extend(lines)
        total_fails += fails
        print(f"{name}: fails={fails} ({time.time()-t1:.1f}s)")
    verdict = "ALL PASS" if total_fails == 0 else "FAIL"
    all_lines.append(f"# s0_minnorm_theorem: fails={total_fails} {verdict} "
                     f"(wall {time.time()-t0:.1f}s)")
    print("\n".join(all_lines))
    with open("s0_minnorm_check.log", "w") as f:
        f.write("\n".join(all_lines) + "\n")
    with open("s0_minnorm_check.json", "w") as f:
        json.dump({"fails": total_fails, "verdict": verdict,
                   "wall": time.time() - t0}, f, indent=1)


if __name__ == "__main__":
    main()
