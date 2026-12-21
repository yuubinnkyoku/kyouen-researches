#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
thin_excl3_check.py — K1834 定理3（全 x/y 類サイズ ≤ 3 ⟹ count m−1 ⟹ count m−3）
の反証と、薄類（thin-class）内の反例完全分類の機械検証（主系・Python）。

独立実装: thin_excl3_indep.js（仕様のみから再実装・コード共有なし）。

チェック項目:
  W  : witness 群のスペクトラムを2方法（類ブロック列挙・整数窓直接スキャン）で
       一致確認し m−3 欠落・m−1 実現・全類 ≤ 3 を検証。
  FAM: RING/DC 族スイープで m−3 欠落を確認。
  ISO: P10 と K1834 witness W10/W10B/W10C の非同型性（類サイズ多重集合）。
  EXH: 5×5 完全列挙 m=5..11（Gosper's hack・全位置）。
       (a) m ≤ 9 の反例 0（K1834 定理2 の独立再確認・矩形窓）
       (b) thin 反例の全数発見と DC 構造との同値性（分類定理の有限確認）
       6×6 m=10,11 は thin_excl3_indep.js（バックグラウンド）で実施。
  プレフィルタ: 薄類（全行/列カウント ≤ 3）∧ 単独極値（端行/端列カウント = 1）は
       反例の必要条件（補題B・D2）なので、プレフィルタ通過集合のみフル検査。

fail-closed: 全チェックは違反時に非零終了。
"""
import sys, json
from collections import Counter

# ---------- スペクトラム: 方法1（類ブロック） ----------
def spectrum_blocks(P):
    P = list(P)
    xs = sorted({p[0] for p in P}); ys = sorted({p[1] for p in P})
    xi = {v: i for i, v in enumerate(xs)}; yi = {v: i for i, v in enumerate(ys)}
    r, s = len(xs), len(ys)
    M = [[0] * s for _ in range(r)]
    for (x, y) in P:
        M[xi[x]][yi[y]] += 1
    PR = [[0] * (s + 1) for _ in range(r + 1)]
    for i in range(r):
        row = M[i]; pri = PR[i]; pri1 = PR[i + 1]
        for j in range(s):
            pri1[j + 1] = pri1[j] + pri[j + 1] - pri[j] + row[j]
    counts = set()
    for i in range(r + 1):
        for j in range(i + 1, r + 1):
            PRj = PR[j]; PRi = PR[i]
            for k in range(s + 1):
                for h in range(k + 1, s + 1):
                    counts.add(PRj[h] - PRj[k] - PRi[h] + PRi[k])
    return counts

# ---------- スペクトラム: 方法2（整数窓直接スキャン・独立） ----------
def spectrum_direct(P):
    P = list(P)
    xs = sorted({p[0] for p in P}); ys = sorted({p[1] for p in P})
    xb = list(range(xs[0] - 1, xs[-1] + 2))
    yb = list(range(ys[0] - 1, ys[-1] + 2))
    counts = set()
    for a in xb:
        for b in xb:
            if b <= a: continue
            for c in yb:
                for d in yb:
                    if d <= c: continue
                    cnt = 0
                    for (x, y) in P:
                        if a <= x < b and c <= y < d:
                            cnt += 1
                    counts.add(cnt)
    return counts

def class_sizes(P):
    cx = Counter(x for x, y in P); cy = Counter(y for x, y in P)
    return cx, cy

def is_thin(P):
    cx, cy = class_sizes(P)
    return max(cx.values()) <= 3 and max(cy.values()) <= 3

def is_counterexample(P):
    m = len(P)
    sp = spectrum_blocks(P)
    return (m - 1) in sp and (m - 3) not in sp

def dc_structure(P):
    """DC 構造（対称性込み）: 2つの対角単独極値（p ∈ X_1∩Y_1, v ∈ X_r∩Y_s
    または反対角）かつ4つの第2類がすべてサイズ 3。"""
    for flip_x in (False, True):
        for flip_y in (False, True):
            for tr in (False, True):
                Q = [(y, x) if tr else (x, y) for (x, y) in P]
                if flip_x:
                    Q = [(-x, y) for (x, y) in Q]
                if flip_y:
                    Q = [(x, -y) for (x, y) in Q]
                cx = Counter(x for x, y in Q); cy = Counter(y for x, y in Q)
                xs = sorted(cx); ys = sorted(cy)
                if len(xs) < 3 or len(ys) < 3:
                    continue
                if cx[xs[0]] != 1 or cx[xs[-1]] != 1 or cy[ys[0]] != 1 or cy[ys[-1]] != 1:
                    continue
                p_cands = [q for q in Q if q[0] == xs[0]]
                v_cands = [q for q in Q if q[0] == xs[-1]]
                diag = any(q[1] == ys[0] for q in p_cands) and any(q[1] == ys[-1] for q in v_cands)
                anti = any(q[1] == ys[-1] for q in p_cands) and any(q[1] == ys[0] for q in v_cands)
                if not (diag or anti):
                    continue
                if cx[xs[1]] != 3 or cx[xs[-2]] != 3 or cy[ys[1]] != 3 or cy[ys[-2]] != 3:
                    continue
                return True
    return False

# ---------- witness 群 ----------
def P10():
    return [(0, 0)] + [(x, y) for x in (1, 2, 3) for y in (1, 2, 3) if (x, y) != (2, 2)] + [(4, 4)]

def DC(a, b):
    return [(0, 0)] + [(x, y) for x in range(1, a + 1) for y in range(1, b + 1)] + [(a + 2, b + 2)]

def RING(n):
    pts = [(0, 0)]
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if i == 1 or i == n or j == 1 or j == n:
                pts.append((i, j))
    pts.append((n + 2, n + 2))
    return pts

def BLOCK_EXAMPLE():
    rows = [(1, 1, 0, 1), (1, 0, 0, 0), (0, 0, 0, 1), (1, 0, 1, 1)]
    pts = [(0, 0)]
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            if v:
                pts.append((i + 1, j + 1))
    pts.append((6, 6))
    return pts

def BLOCK_EXAMPLE2():
    rows = [(1, 1, 0, 1), (0, 0, 1, 0), (1, 0, 0, 1), (1, 1, 0, 1)]
    pts = [(0, 0)]
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            if v:
                pts.append((i + 1, j + 1))
    pts.append((6, 6))
    return pts

def THICK_VARIANT():
    rows = [(1, 1, 1, 0, 0), (1, 0, 0, 1, 1), (1, 0, 0, 0, 1), (1, 1, 1, 0, 0)]
    pts = [(0, 0)]
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            if v:
                pts.append((i + 1, j + 1))
    pts.append((7, 7))
    return pts

def LONE7():
    # r=7, s=5 の薄類 m=11 DC構造（6×6 列挙の外側）。
    # x類 (1,3,1,1,1,3,1)・y類 (1,3,3,3,1)。
    return [(0, 0), (1, 1), (1, 2), (1, 3), (2, 1), (3, 2), (4, 3),
            (5, 1), (5, 2), (5, 3), (6, 4)]

# ---------- 5×5 完全列挙（プレフィルタ付き Gosper） ----------
POP = [bin(i).count("1") for i in range(32)]

def exh_5x5(m):
    """5×5 全 C(25,m) 集合。bitmask: bit idx = x + 5y。
    プレフィルタ: 全列カウント ≤ 3 ∧ 全行カウント ≤ 3 ∧ 端行/端列のいずれかに
    カウント 1（単独極値の必要条件）。通過集合のみフル検査。
    返り値: (counterexamples, thin_counterexamples, cls_fail, thin_ce_list, prefilter_pass)"""
    W = H = 5
    N = 25
    colmask = [0x1F << (5 * y) for y in range(H)]
    rowcounts_needed = []
    ces = []
    thin_ces = []
    cls_fail = 0
    pre = 0
    sub = (1 << m) - 1
    limit = 1 << N
    while sub < limit:
        # 列カウント
        cs = [POP[(sub >> (5 * y)) & 0x1F] for y in range(H)]
        if cs[0] <= 3 and cs[1] <= 3 and cs[2] <= 3 and cs[3] <= 3 and cs[4] <= 3:
            # 行カウント
            rs = [((sub >> x) & 0x108421).bit_count() for x in range(W)]  # bits x, x+5, x+10, x+15, x+20
            if rs[0] <= 3 and rs[1] <= 3 and rs[2] <= 3 and rs[3] <= 3 and rs[4] <= 3:
                # 単独極値（必要条件・クラスベース）: 非空端行/端列のカウントが
                # いずれかに1（位置ベースでなく端非空クラスの評価）
                yb = next((y for y in range(H) if cs[y] > 0), -1)
                yt = next((y for y in range(H - 1, -1, -1) if cs[y] > 0), -1)
                xl = next((x for x in range(W) if rs[x] > 0), -1)
                xr = next((x for x in range(W - 1, -1, -1) if rs[x] > 0), -1)
                if 1 in (cs[yb], cs[yt], rs[xl], rs[xr]):
                    pre += 1
                    P = []
                    mm = sub
                    idx = 0
                    while mm:
                        if mm & 1:
                            P.append((idx % W, idx // W))
                        mm >>= 1
                        idx += 1
                    P = tuple(P)
                    ce = is_counterexample(P)
                    t = is_thin(P)
                    d = dc_structure(P)
                    if ce:
                        ces.append(P)
                        if t:
                            thin_ces.append(P)
                    # 分類同値性（薄類内）: thin ∧ CE ⟺ thin ∧ DC
                    if (t and ce) != (t and d):
                        cls_fail += 1
        lo = sub & -sub
        lz = sub + lo
        ones = sub ^ lz
        ones = (ones // lo) >> 2
        sub = lz | ones
    return ces, thin_ces, cls_fail, pre

def main():
    out = {}
    fail = []

    # --- W: witness 検証 ---
    witnesses = {
        "P10": P10(), "DC33": DC(3, 3), "RING3": RING(3),
        "BLOCK_EX": BLOCK_EXAMPLE(), "BLOCK_EX2": BLOCK_EXAMPLE2(),
        "THICK_VARIANT": THICK_VARIANT(),
        "LONE7": LONE7(),
    }
    for name, P in witnesses.items():
        m = len(P)
        s1 = spectrum_blocks(P)
        s2 = spectrum_direct(P)
        if s1 != s2:
            fail.append(f"{name}: block/direct spectrum mismatch {sorted(s1 ^ s2)}")
        cx, cy = class_sizes(P)
        missing = sorted(set(range(m + 1)) - s1)
        w = {
            "m": m, "missing": missing,
            "m1_realized": (m - 1) in s1, "m3_realized": (m - 3) in s1,
            "xclasses": sorted(cx.values()), "yclasses": sorted(cy.values()),
            "thin": max(cx.values()) <= 3 and max(cy.values()) <= 3,
            "is_counterexample": is_counterexample(P),
            "dc_structure": dc_structure(P),
        }
        out[name] = w
        if name != "THICK_VARIANT":
            if not w["is_counterexample"]:
                fail.append(f"{name}: expected counterexample, got missing={missing}")
            if not w["thin"]:
                fail.append(f"{name}: expected thin")
            if not w["dc_structure"]:
                fail.append(f"{name}: expected DC structure")
        else:
            # 陰性対照: 対角単独隅（DC風）だが y 側第2類が 2 → 反例に
            # ならない（missing=[]・全フレーム実現）。定理T2の
            # 「第2類 ≥ 3」条件が落とせないことの実例。
            if w["is_counterexample"]:
                fail.append("THICK_VARIANT: expected NOT counterexample (negative control)")
            if w["thin"]:
                fail.append("THICK_VARIANT: expected NOT thin")
            if w["dc_structure"]:
                fail.append("THICK_VARIANT: expected NO DC structure")

    # --- FAM: 族スイープ ---
    fam = {}
    for n in range(3, 9):
        P = RING(n)
        fam[f"RING{n}"] = {"m": len(P), "counter": is_counterexample(P),
                           "thin": is_thin(P),
                           "missing": sorted(set(range(len(P) + 1)) - spectrum_blocks(P))}
    for (a, b) in [(3, 3), (3, 4), (4, 4), (5, 5)]:
        P = DC(a, b)
        fam[f"DC{a}x{b}"] = {"m": len(P), "counter": is_counterexample(P),
                             "thin": is_thin(P),
                             "missing": sorted(set(range(len(P) + 1)) - spectrum_blocks(P))}
    out["families"] = fam
    for k, v in fam.items():
        if not v["counter"]:
            fail.append(f"family {k}: expected counterexample")

    # --- ISO: 非同型性 ---
    W10 = [(0,0),(1,0),(2,0),(2,9),(3,9),(4,9),(5,0),(5,9),(5,4),(5,5)]
    W10B = [(0,0),(1,0),(1,9),(1,4),(2,9),(3,9),(4,0),(4,9),(4,5),(5,0)]
    W10C = [(0,0),(1,0),(1,1),(1,9),(2,9),(3,9),(5,1),(5,9),(5,3),(5,4)]
    def profile(P):
        cx, cy = class_sizes(P)
        return (tuple(sorted(cx.values())), tuple(sorted(cy.values())))
    prof_P10 = profile(P10())
    iso = {}
    for name, P in [("W10", W10), ("W10B", W10B), ("W10C", W10C)]:
        pr = profile(P)
        same = (pr == prof_P10) or (pr[1], pr[0]) == prof_P10
        iso[name] = {"profile": [list(pr[0]), list(pr[1])], "same_multiset_as_P10": same}
        if same:
            fail.append(f"{name}: profile collides with P10 (unexpected)")
    out["iso"] = {"P10_profile": [list(prof_P10[0]), list(prof_P10[1])], "witnesses": iso}

    # --- EXH: 5×5 完全列挙 m=5..11 ---
    exh = {}
    for m in range(5, 12):
        ces, thin_ces, cls_fail, pre = exh_5x5(m)
        exh[f"5x5_m{m}"] = {
            "counterexamples": len(ces),
            "thin_counterexamples": len(thin_ces),
            "prefilter_pass": pre,
            "thin_ce_dc_equivalence_failures": cls_fail,
            "thin_ce_list": [list(map(list, P)) for P in thin_ces][:64],
        }
        if m <= 9 and ces:
            fail.append(f"5x5 m={m}: found {len(ces)} counterexamples (expected 0 by Theorem 2)")
        if cls_fail:
            fail.append(f"5x5 m={m}: thin-CE ⟺ DC equivalence violated {cls_fail} times")
    out["exhaustive_5x5"] = exh

    out["failures"] = fail
    out["all_pass"] = len(fail) == 0
    print(json.dumps(out, indent=1, ensure_ascii=False))
    return 0 if not fail else 1

if __name__ == "__main__":
    sys.exit(main())
