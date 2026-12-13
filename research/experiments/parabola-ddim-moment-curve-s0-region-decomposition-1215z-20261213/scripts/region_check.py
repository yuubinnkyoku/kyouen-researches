#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""領域分割定理（定理R・系P・補題S/S'）の機械交叉検証器。

対象: m = min(k, 2d-k) >= 5 の全レジッド。
  補題S  : T(x) = {2sr : 1<=s<r<=x, s+r>x} の 6 最小 distinct は
           x >= 12 で {2x, 4x-4, 4x, 6x-12, 6x-6, 6x}（階段構造・slice 1..3）。
           x = 5..11 は明示表。
  補題S' : m >= 12, j = d-m >= 1 に対し T(q) ∩ [1, 6m) = {2q, 4q-4, 4q} ∩ [1, 6m)。
  定理R  : m >= 12 の全レジッドで
           mu2..mu7 = 6最小 distinct of {A6(m)} ∪ {2m+4j, 4m+8j-4, 4m+8j, 4m+4j+2}。
  系P    : d >= D*(m) で mu2..mu7 = A6(m)（d 自由）。
           D*(m) = 2m (m>=12), {13,13,14,15,18,19,22} (m=5..11)。
  例外表 : m = 5..11, m <= d < D*(m) の 58 レジッドは直接合成（有限表）。

検証:
  VE: 補題S（brute T(x) vs 閉形式/表・x=5..70）+ T(x)∩[1,6x] の値集合検査
  VF: 補題S'（brute T(q) vs 予測・m=12..70 の全 j>=1）
  VB: 定理R vs μ表（m>=12・S公式 vs 直合成の双方）+ m=5..11 直合成 vs μ表
  VA: 系P（純領域で μ==A6(m)）+ 境界の鋭さ（d=D*(m)-1 で μ!=A6(m)）
  VC: 例外表 58 レジッドの生成と検査
  VG: 領域マップ（m=12..1000, j=0..1000 の全点で 10 候補のラベル付き順序を
      抽出・グループ化。各グループは全順序=比較の連言で定義される凸領域）
  VH: 純領域の第7値（Ê 側）: 7番目 = 8m-24 (d=2m) / min(8m-24, 4d-2m) (d>2m)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

MU_PATH = sys.argv[1] if len(sys.argv) > 1 else "/home/user/s0region/mu_table_fresh_d2_70.tsv"
DMAX = 70
MAP_M = 1000
MAP_J = 1000

# ---------- 基本関数 ----------

def T_values(x):
    """T(x) = {2sr : 1<=s<r<=x, s+r>x} を総当たりで。"""
    return {2 * s * r for s in range(1, x + 1) for r in range(s + 1, x + 1) if s + r > x}

def brute_a6(x):
    return sorted(T_values(x))[:6]

SMALL_A6 = {
    5: [10, 16, 20, 24, 30, 40],
    6: [12, 20, 24, 30, 36, 40],
    7: [14, 24, 28, 30, 36, 40],
    8: [16, 28, 32, 36, 40, 42],
    9: [18, 32, 36, 42, 48, 54],
    10: [20, 36, 40, 48, 54, 56],
    11: [22, 40, 44, 54, 60, 64],
}

def closed_a6(m):
    return [2 * m, 4 * m - 4, 4 * m, 6 * m - 12, 6 * m - 6, 6 * m]

def A6(m):
    return list(SMALL_A6[m]) if m <= 11 else closed_a6(m)

DSTAR_SMALL = {5: 13, 6: 13, 7: 14, 8: 15, 9: 18, 10: 19, 11: 22}

def Dstar(m):
    return 2 * m if m >= 12 else DSTAR_SMALL[m]

def six_smallest(vals):
    return sorted(set(vals))[:6]

def S_cands(m, j):
    """定理R の 10 候補（ラベルつき）。j=0 では b 群は a 群と重複。"""
    return [
        ("a1", 2 * m), ("a2", 4 * m - 4), ("a3", 4 * m),
        ("a4", 6 * m - 12), ("a5", 6 * m - 6), ("a6", 6 * m),
        ("b1", 2 * m + 4 * j), ("b2", 4 * m + 8 * j - 4),
        ("b3", 4 * m + 8 * j), ("c", 4 * m + 4 * j + 2),
    ]

def region_mu(m, j):
    """定理R の予測 6 値（m>=12 用）。"""
    return six_smallest(v for _, v in S_cands(m, j))

def union_mu(m, d):
    """直合成: 6最小 distinct of T(m) ∪ T(2d-m) ∪ {4d+2}（m>=5 で妥当・系M）。"""
    q = 2 * d - m
    return six_smallest(list(T_values(m)) + list(T_values(q)) + [4 * d + 2])

# ---------- μ表の読み込み ----------

def load_mu(path):
    table = {}
    with open(path) as f:
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if parts[0] == "d":
                continue
            d, k, m = int(parts[0]), int(parts[1]), int(parts[2])
            table[(d, k)] = [int(v) for v in parts[4:10]]
    return table

# ---------- 検証 ----------

def main():
    mu = load_mu(MU_PATH)
    log = []
    errs = []

    # VE: 補題S
    ve_fail = 0
    for x in range(5, DMAX + 1):
        b = brute_a6(x)
        if b != A6(x):
            ve_fail += 1
            errs.append(f"VE A6 x={x}: brute={b} formula={A6(x)}")
        if x >= 12:
            expect = set(closed_a6(x))
            actual = {v for v in T_values(x) if 1 <= v <= 6 * x}
            if actual != expect:
                ve_fail += 1
                errs.append(f"VE band x={x}: T∩[1,6x] mismatch: "
                            f"only-brute={sorted(actual-expect)[:6]} only-formula={sorted(expect-actual)[:6]}")
    log.append(f"[VE] staircase lemma A6(x) x=5..{DMAX} + T(x)∩[1,6x] (x>=12): "
               f"{'ALL PASS' if ve_fail == 0 else f'{ve_fail} FAIL'}")

    # VF: 補題S'
    vf_fail = 0
    vf_n = 0
    for m in range(12, DMAX + 1):
        for d in range(m + 1, DMAX + 1):
            q = 2 * d - m
            actual = {v for v in T_values(q) if v < 6 * m}
            pred = {v for v in (2 * q, 4 * q - 4, 4 * q) if v < 6 * m}
            vf_n += 1
            if actual != pred:
                vf_fail += 1
                if vf_fail <= 5:
                    errs.append(f"VF m={m} d={d} q={q}: only-brute={sorted(actual-pred)[:6]} "
                                f"only-pred={sorted(pred-actual)[:6]}")
    log.append(f"[VF] T(q) intrusion subset m=12..{DMAX}, j>=1 ({vf_n} pairs): "
               f"{'ALL PASS' if vf_fail == 0 else f'{vf_fail} FAIL'}")

    # VB: 定理R vs μ表
    vb_fail = 0
    vb_n = 0
    vb_red = 0  # S公式==直合成 の不一致
    for d in range(5, DMAX + 1):
        for k in range(0, 2 * d + 1):
            m = min(k, 2 * d - k)
            if m < 5:
                continue
            j = d - m
            pred = region_mu(m, j) if m >= 12 else union_mu(m, d)
            if m >= 12 and pred != union_mu(m, d):
                vb_red += 1
                errs.append(f"VB-reduction m={m} d={d}: S-formula {pred} != direct union {union_mu(m, d)}")
            vb_n += 1
            if mu[(d, k)] != pred:
                vb_fail += 1
                if vb_fail <= 10:
                    errs.append(f"VB d={d} k={k} m={m}: actual={mu[(d,k)]} pred={pred}")
    log.append(f"[VB] theorem R vs mu-table, m>=5 registers ({vb_n} rows incl. mirror): "
               f"{'ALL PASS' if vb_fail == 0 else f'{vb_fail} FAIL'}; S-vs-direct-union mismatches={vb_red}")

    # VA: 系P（十分条件・d>=D*(m) で純）と正確な特徴付け（両方向）
    va_fail = 0
    va_n = 0
    for m in range(5, DMAX + 1):
        for d in range(Dstar(m), DMAX + 1):
            pred = A6(m)
            va_n += 1
            for k in (m, 2 * d - m):
                if mu[(d, k)] != pred:
                    va_fail += 1
                    errs.append(f"VA pure m={m} d={d}: actual={mu[(d,k)]} pred={pred}")
    log.append(f"[VA] pure region sufficient condition d>=D*(m) ({va_n} (m,d) pairs, both mirror rows): "
               f"{'ALL PASS' if va_fail == 0 else f'{va_fail} FAIL'}")

    # VA-exact: 正確な特徴付け（両方向・全 (m,d)）:
    #   pure ⟺ (T(q)∩[1,L(m)) ⊆ A6(m)) ∧ (4d+2 < L(m) ⟹ 4d+2 ∈ A6(m))
    #   ただし L(m) = A6(m)[5]（第6値）。
    vax_fail = 0
    vax_pure_n = 0
    vax_mismatch = []
    smallm_tie = {}
    m12_tie_bad = 0
    for m in range(5, DMAX + 1):
        L = A6(m)[5]
        A = set(A6(m))
        for d in range(m, DMAX + 1):
            q = 2 * d - m
            c = 4 * d + 2
            intr = {v for v in T_values(q) if v < L}
            pred_pure = intr.issubset(A) and (c >= L or c in A)
            act_pure = mu[(d, m)] == A6(m)
            if pred_pure != act_pure:
                vax_fail += 1
                if len(vax_mismatch) < 10:
                    vax_mismatch.append((m, d, pred_pure, act_pure))
            if act_pure:
                vax_pure_n += 1
                if d < Dstar(m):
                    smallm_tie.setdefault(m, []).append(d)
            # VA2: m>=12 の閉形式タイ直線の確認
            if m >= 12:
                j = d - m
                closed_pure = (j >= m) or (j == m - 3) or (m % 2 == 0 and 2 * j == m)
                if closed_pure != pred_pure:
                    m12_tie_bad += 1
                    errs.append(f"VA2 m={m} d={d}: closed-form pure={closed_pure} "
                                f"characterization={pred_pure}")
    log.append(f"[VA-exact] exact purity characterization (both directions), m=5..{DMAX}, m<=d<={DMAX}: "
               f"{'ALL PASS' if vax_fail == 0 else f'{vax_fail} MISMATCH'} "
               f"(pure registers found: {vax_pure_n})")
    log.append(f"[VA2] m>=12 closed-form purity (j>=m or j==m-3 or (m even, j==m/2)): "
               f"{'ALL PASS' if m12_tie_bad == 0 else f'{m12_tie_bad} FAIL'}")
    tie_str = "; ".join(f"m={m}: d={sorted(v)}" for m, v in sorted(smallm_tie.items()))
    log.append(f"[VA3] small-m tie windows below D*(m): {tie_str}")

    # VC: 例外表
    exc_rows = []
    vc_fail = 0
    for m in range(5, 12):
        for d in range(m, Dstar(m)):
            q = 2 * d - m
            pred = union_mu(m, d)
            exc_rows.append((d, m, q, pred))
            for k in (m, 2 * d - m):
                if mu[(d, k)] != pred:
                    vc_fail += 1
                    errs.append(f"VC m={m} d={d} k={k}: actual={mu[(d,k)]} pred={pred}")
    log.append(f"[VC] exception table m=5..11, m<=d<D*(m): {len(exc_rows)} registers: "
               f"{'ALL PASS' if vc_fail == 0 else f'{vc_fail} FAIL'}")

    # VG: 領域マップ（box 全点抽出）
    pieces = {}
    for m in range(12, MAP_M + 1):
        for j in range(0, MAP_J + 1):
            cands = S_cands(m, j)
            six = sorted(set(v for _, v in cands))[:6]
            full = []
            for v in sorted(set(v2 for _, v2 in cands)):
                gl = tuple(sorted(name for name, val in cands if val == v))
                full.append(gl)
            key = tuple(full)
            if key not in pieces:
                pieces[key] = {"n": 0, "min": (m, j), "max": (m, j)}
            p = pieces[key]
            p["n"] += 1
            if (m, j) < p["min"]:
                p["min"] = (m, j)
            if (m, j) > p["max"]:
                p["max"] = (m, j)
    log.append(f"[VG] region map extraction m=12..{MAP_M}, j=0..{MAP_J} "
               f"({MAP_M-11}x{MAP_J+1} points): {len(pieces)} distinct full-order pieces")

    # VG2: マップの各 piece を μ表（d<=70, m>=12）で確認
    vg_fail = 0
    for d in range(12, DMAX + 1):
        for k in range(0, 2 * d + 1):
            m = min(k, 2 * d - k)
            if m < 12:
                continue
            if mu[(d, k)] != region_mu(m, d - m):
                vg_fail += 1
    log.append(f"[VG2] map tuples vs mu-table d<=70 m>=12: "
               f"{'ALL PASS' if vg_fail == 0 else f'{vg_fail} FAIL'}")

    # VH: 純領域の第7値（Ê 側）: min(4d-2m, 8m-24) for m>=13
    vh_fail = 0
    vh_n = 0
    for m in range(13, DMAX // 2 + 1):
        for d in range(2 * m, DMAX + 1):
            q = 2 * d - m
            union7 = sorted(set(list(T_values(m)) + list(T_values(q)) + [4 * d + 2]))[6]
            if d == 2 * m:
                pred = 8 * m - 24  # 2q=6m は a6 と重複し新 distinct 値を与えない
            else:
                pred = min(8 * m - 24, 4 * d - 2 * m)
            vh_n += 1
            if union7 != pred:
                vh_fail += 1
                errs.append(f"VH m={m} d={d}: 7th={union7} pred={pred}")
    log.append(f"[VH] 7th distinct of T(m)∪T(q)∪{{4d+2}} in pure region m>=13 ({vh_n} pairs): "
               f"{'ALL PASS' if vh_fail == 0 else f'{vh_fail} FAIL'}")

    # VH2: parametric Ê との交叉（純領域サンプル）
    from model_check import type_A_values, type_BC_values, cap
    vh2_fail = 0
    samples = [(13, 26), (13, 27), (14, 28), (15, 30), (16, 32), (20, 40), (25, 50), (30, 60), (35, 70)]
    for m, d in samples:
        k = m
        CAP = cap(d)
        ehat = type_A_values(d, k, CAP) | type_BC_values(d, k, CAP)
        e7 = sorted(ehat)[:7]
        pred6 = region_mu(m, d - m)
        if d == 2 * m:
            extra = 8 * m - 24
        else:
            extra = min(8 * m - 24, 4 * d - 2 * m)
        pred7 = sorted(set(pred6 + [extra]))[:7]
        if len(pred7) < 7:
            vh2_fail += 1
            errs.append(f"VH2 m={m} d={d}: pred7 shorter than 7 {pred7}")
            continue
        if e7 != pred7:
            vh2_fail += 1
            errs.append(f"VH2 m={m} d={d}: ehat7={e7} pred={pred7}")
    log.append(f"[VH2] parametric Ehat 7-smallest vs formula, pure samples ({len(samples)}): "
               f"{'ALL PASS' if vh2_fail == 0 else f'{vh2_fail} FAIL'}")

    for line in log:
        print(line)
    if errs:
        print(f"\n{len(errs)} ERRORS (first 40):")
        for e in errs[:40]:
            print(" ", e)
    print(f"region_check: {'ALL PASS' if not errs else 'FAIL'} ({len(errs)} errors)")

    # 出力: 例外表 TSV
    out_dir = os.path.join(os.path.dirname(MU_PATH), "out")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "exception_table_m5_11.tsv"), "w") as f:
        f.write("d\tm\tq=k-or-2d-m\tmu2\tmu3\tmu4\tmu5\tmu6\tmu7\tnote\n")
        for d, m, q, pred in exc_rows:
            f.write(f"{d}\t{m}\t{q}\t" + "\t".join(str(v) for v in pred)
                    + "\tdirect-union T(m),T(q),4d+2\n")
    # 出力: 領域マップ TSV
    SYMBOL = {"a1": "2m", "a2": "4m-4", "a3": "4m", "a4": "6m-12",
             "a5": "6m-6", "a6": "6m", "b1": "2m+4j", "b2": "4m+8j-4",
             "b3": "4m+8j", "c": "4m+4j+2"}
    with open(os.path.join(out_dir, "region_map_pieces.tsv"), "w") as f:
        f.write("full_order_labels\tfull_order_values\tsix_smallest_labels\tsix_smallest_values\t"
                "n_points\tmin_m_j\tmax_m_j\n")
        for full, p in sorted(pieces.items(), key=lambda kv: (-kv[1]["n"])):
            labs = "|".join("+".join(g) for g in full)
            syms = "|".join("/".join(SYMBOL[l] for l in g) for g in full)
            six_l = "|".join("+".join(g) for g in full[:6])
            six_s = "|".join("/".join(SYMBOL[l] for l in g) for g in full[:6])
            f.write(labs + "\t" + syms + "\t" + six_l + "\t" + six_s
                    + f"\t{p['n']}\t{p['min']}\t{p['max']}\n")
    print(f"wrote exception_table_m5_11.tsv ({len(exc_rows)} rows), "
          f"region_map_pieces.tsv ({len(pieces)} pieces)")


if __name__ == "__main__":
    main()
