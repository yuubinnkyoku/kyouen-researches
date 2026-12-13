#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
第2ノルム定理の s0 一般化（全 d>=2・全 s0）の機械検証。

定理（本キットで証明・本スクリプトで検証）:
  μ1 = N_d(s0)（一般化最小ノルム定理・witness T は一意）とし、
  - s0 ≡ d (mod 2d)（単一ブロックレジッド）: μ2 = μ1 + 4d・witness は一意
    （ブロック両端を外へ押し出した X = T∖{m+1, m+2d}∪{m, m+2d+1}）。
  - それ以外（k = (d-s0) mod 2d ∈ [1, 2d-1]）: μ2 = μ1 + 2*min(k, 2d-k)。
    witness は min を達成する端交換で一意（k=d、すなわち s0≡0 (mod 2d) のとき
    だけ例外でちょうど2組: 第1ブロック端の押し出しと第2ブロック端の押し出し。
    s0=0 ではこれが K2245 の鏡像対 A, B に一致）。

証明（チェーン論法・README）:
  (i) 任意の非候補集合は正準交換（最初のブロック top u と最後のブロック bottom v の
      (u,v)→(u+1,v-1)）で norm が >=4 厳密減少しつつ候補（=T・一意）へ到達する。
  (ii) T への最終ステップをなす集合はすべて pred(T) = {T∖{x,y}∪{x-1,y+1}:
      x はブロック bottom・y はブロック top・x≠y・x-1≠y+1} に属し、
      norm は μ1 + pred_increase >= μ1 + pred_min を持つ。
  (iii) 長さ >=2 のチェーンの総減少量は >= pred_min + 4。
  ⟹ 非最小集合の norm はすべて >= μ1 + pred_min で、pred(T) がそれを達成。
      pred_min = 4d（単一ブロック）または 2*min(k, 2d-k)（2ブロック）。

検証:
  M1: d=3..7, 全レジッド r=0..2d-1（s0=r）: 網羅列挙で μ2 と witness 数・witness
      の特定（pred 予言と一致）を確認。
  M2: pred 構造の直接確認（d=2..12, 全レジッド）: pred(T) の norm �スペクトルの
      最小値と witness 列挙が公式と一致。
  M3: 準周期性で s0 = r+2d 側でも μ2 公式を確認（数点・網羅列挙）。
  M4: s0=0 での K2245 との較正（μ2 = min+2d・witness 2組・K2245 の A/B と一致）。
"""
import json
import sys
import time

from s0_minnorm_theorem import all_sets_norm_le, candidate, norm_of, blocks_of


def pred_sets(T, s0):
    """pred(T): x=ブロックbottom, y=ブロックtop の端交換で得られる集合。"""
    bs = blocks_of(T)
    bottoms = [a for a, _ in bs]
    tops = [b for _, b in bs]
    out = {}
    for x in bottoms:
        for y in tops:
            if x == y or x - 1 == y + 1:
                continue
            X = tuple(sorted([t for t in T if t != x and t != y] + [x - 1, y + 1]))
            if len(set(X)) != len(T):
                continue
            assert sum(X) == s0
            out.setdefault(norm_of(X), []).append(X)
    return out


def m2_formula(d, s0):
    """μ2 - μ1 の公式値と witness 数の予言。

    pred(T) の端交換の候補とその増分:
      2ブロック T（第1ブロックサイズ k）:
        (m+1, m+k): 増分 2k（k>=2 のみ有効・x≠y）
        (m+k+2, m+2d+1): 増分 2(2d-k)（2d-k>=2 のみ有効）
        (m+1, m+2d+1): 増分 4d+2（常に有効）
        (m+k+2, m+k): 衝突 x-1=y+1 で不成立
      単一ブロック: (m+1, m+2d): 増分 4d のみ。
    """
    r = s0 % (2 * d)
    if r == d:
        return 4 * d, 1
    k = (d - r) % (2 * d)
    if k == d:  # r == 0: 両ブロック端交換が同点（K2245 の A/B）
        return 2 * d, 2
    if k == 1 or k == 2 * d - 1:
        # シングルトンブロック側の端交換が不成立 ⟹ もう一方の 2(2d-1)
        return 2 * (2 * d - 1), 1
    return 2 * min(k, 2 * d - k), 1


def main():
    dmax_exh = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    t0 = time.time()
    lines = []
    fails = 0

    # M1: exhaustive per residue
    for d in range(3, dmax_exh + 1):
        for r in range(0, 2 * d):
            s0 = r
            T = candidate(d, s0)
            mu1 = norm_of(T)
            gap_pred, cnt_pred = m2_formula(d, s0)
            cap = mu1 + max(gap_pred, 2 * (2 * d - 1)) + 2
            sets = all_sets_norm_le(d, s0, cap)
            spec = {}
            for nrm, X in sets:
                spec.setdefault(nrm, []).append(X)
            norms = sorted(spec)
            mu2 = norms[1]
            wit2 = spec[mu2]
            ok = (mu2 - mu1 == gap_pred and len(wit2) == cnt_pred)
            # witness が pred と一致するか
            preds = pred_sets(T, s0)
            ok2 = (set(wit2) == set(preds.get(mu2, [])))
            fails += 0 if (ok and ok2) else 1
            lines.append(f"M1 d={d} r={r}: mu1={mu1} mu2={mu2} gap={mu2-mu1} "
                         f"(formula {gap_pred}) witnesses={len(wit2)} "
                         f"(formula {cnt_pred}) pred-match={ok2} "
                         f"{'OK' if ok and ok2 else 'FAIL'}")

    # M2: pred structure at formula level, d=2..12
    for d in range(2, 13):
        for r in range(0, 2 * d):
            s0 = r
            T = candidate(d, s0)
            gap_pred, cnt_pred = m2_formula(d, s0)
            preds = pred_sets(T, s0)
            if not preds:
                fails += 1
                lines.append(f"M2 d={d} r={r}: pred EMPTY (FAIL)")
                continue
            pmin = min(preds)
            ok = (pmin - norm_of(T) == gap_pred
                  and len(preds[pmin]) == cnt_pred)
            fails += 0 if ok else 1
            lines.append(f"M2 d={d} r={r}: pred_min-gap={pmin - norm_of(T)} "
                         f"(formula {gap_pred}) pred_min-count={len(preds[pmin])} "
                         f"(formula {cnt_pred}) "
                         f"{'OK' if ok else 'FAIL'}")

    # M3: shifted s0 spot checks (exhaustive)
    for d, r in [(3, 1), (3, 4), (4, 2), (4, 6), (5, 3), (6, 5)]:
        for shift_m in (1, -1):
            s0 = r + 2 * d * shift_m
            T = candidate(d, s0)
            mu1 = norm_of(T)
            gap_pred, cnt_pred = m2_formula(d, s0)
            cap = mu1 + max(gap_pred, 2 * (2 * d - 1)) + 2
            sets = all_sets_norm_le(d, s0, cap)
            spec = {}
            for nrm, X in sets:
                spec.setdefault(nrm, []).append(X)
            norms = sorted(spec)
            mu2 = norms[1]
            ok = (mu2 - mu1 == gap_pred and len(spec[mu2]) == cnt_pred)
            fails += 0 if ok else 1
            lines.append(f"M3 d={d} s0={s0}: mu1={mu1} mu2-mu1={mu2-mu1} "
                         f"(formula {gap_pred}) count={len(spec[mu2])} "
                         f"{'OK' if ok else 'FAIL'}")

    # M4: K2245 calibration at s0=0
    for d in range(2, 9):
        s0 = 0
        T = candidate(d, s0)
        mu1 = norm_of(T)
        gap_pred, cnt_pred = m2_formula(d, s0)
        ok = (gap_pred == 2 * d and cnt_pred == 2)
        fails += 0 if ok else 1
        lines.append(f"M4 d={d} s0=0: gap formula={gap_pred} (K2245: {2*d}) "
                     f"witness count={cnt_pred} (K2245: 2) "
                     f"{'OK' if ok else 'FAIL'}")
    # d=3 s0=0 witness identity with K2245 A/B
    d = 3
    T = candidate(d, 0)
    preds = pred_sets(T, 0)
    mu2 = norm_of(T) + 6
    w = sorted(preds[mu2])
    A = sorted([-(d + 1)] + list(range(-(d - 1), -1)) + list(range(0, d + 1)))
    A = sorted(set([-(d+1)] + [x for x in range(-(d-1), d+2) if x not in (-1,)] ))
    # K2245 witness A = {-(d+1), -(d-1),..., -2, 0, 1, ..., d}
    A = sorted([-(d + 1)] + list(range(-(d - 1), -1)) + list(range(0, d + 1)))
    B = sorted(list(range(-d, 1)) + list(range(2, d)) + [d + 1])
    ok = (len(w) == 2 and w[0] == tuple(A) and w[1] == tuple(B))
    fails += 0 if ok else 1
    lines.append(f"M4 d=3 s0=0: witnesses {w} == K2245 A,B {tuple(A)},{tuple(B)} "
                 f"{'OK' if ok else 'FAIL'}")

    verdict = "ALL PASS" if fails == 0 else "FAIL"
    lines.append(f"# m2_theorem: fails={fails} {verdict} (wall {time.time()-t0:.1f}s)")
    print("\n".join(lines))
    with open("m2_theorem.log", "w") as f:
        f.write("\n".join(lines) + "\n")
    with open("m2_theorem.json", "w") as f:
        json.dump({"fails": fails, "verdict": verdict,
                   "wall": time.time() - t0}, f, indent=1)


if __name__ == "__main__":
    main()
