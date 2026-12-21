#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""K2274検証器: 5分支族（k0/m1/m2/m3/kd）のper-value閾値 D_i とpiecewise形の全称決定。

主張（系V・Ê(+F)側・K2266 taxonomy により全称・紙証明可能）:
  K2266系として5分支族の安定形6値集合は全称決定済み:
    k0 (d>=5): {4d, 8d-4, 8d, 8d+4, 12d-12, 12d-6}
    m1 (d>=6): {4d-2, 4d+2, 8d-8, 8d-4, 8d-2, 8d+2}  (8d-2/8d+2 は F_U1/U2)
    m2 (d>=6): {4, 4d-4, 4d+2, 4d+8, 8d-12, 8d-8}    (4d+8 は F_V1)
    m3 (d>=7): {6, 12, 4d-6, 4d+2, 4d+6, 4d+10}      (4d+6/4d+10 は F_V2/V3)
    kd (d>=9): {2d, 4d-4, 4d, 4d+2, 6d-12, 6d-6}     (F族不要)
  本系が新しく決めるのは:
  (1) per-value閾値 D_i（各μ_iが安定値に達する最小d・position意味論）とその算術的原因
      （重複・平方除外・交叉・witness非存在）,
  (2) d=2..8 の遷移形の完全表（K2267のOBSERVED行の全称昇格+小d側の精密化）。

検証:
  V0: 鏡映対称（k ↔ 2d-k の6最小一致, d=2..12）
  V1: μ交叉（layered BFS depth 6 == 6min(Ê∪F), d=2..10・5分支）
  V2: 安定形（d>=threshold..70: 6min == K2266安定集合）
  V3: piecewise抽出（d=2..70・D_i表・遷移形表）
  V4: 閾値の算術的原因の値レベル検証（重複条件・除外条件・交叉・F妥当性）
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from model_check import cap, type_A_values, type_BC_values, F_values
from mu4_hierarchy_check import layers, mus_from_layers

DMAX = 70
BRANCHES = [
    ("k0", 0, 5, [4, 8, 12, 16, 20, 24]),          # 安定形は d 倍率表記 → 係数
    ("m1", 1, 6, None),
    ("m2", 2, 6, None),
    ("m3", 3, 7, None),
    ("kd", None, 9, None),                          # k=d
]


def ehat_f_6min(d, k):
    """Ê(d,k) ∪ F(d,k) の6最小distinct値。"""
    CAP = cap(d)
    vals = set(type_A_values(d, k, CAP)) | set(type_BC_values(d, k, CAP))
    errs: list = []
    fvals, _ = F_values(d, k, errs)
    if errs:
        raise RuntimeError(f"F errors {errs}")
    vals |= fvals
    return sorted(vals)[:6]


def stable_set(tag, d):
    if tag == "k0":
        return sorted({4 * d, 8 * d - 4, 8 * d, 8 * d + 4, 12 * d - 12, 12 * d - 6})
    if tag == "m1":
        return sorted({4 * d - 2, 4 * d + 2, 8 * d - 8, 8 * d - 4, 8 * d - 2, 8 * d + 2})
    if tag == "m2":
        return sorted({4, 4 * d - 4, 4 * d + 2, 4 * d + 8, 8 * d - 12, 8 * d - 8})
    if tag == "m3":
        return sorted({6, 12, 4 * d - 6, 4 * d + 2, 4 * d + 6, 4 * d + 10})
    if tag == "kd":
        return sorted({2 * d, 4 * d - 4, 4 * d, 4 * d + 2, 6 * d - 12, 6 * d - 6})
    raise ValueError(tag)


def main():
    errors = []

    def k_of(tag, d):
        return d if tag == "kd" else dict(k0=0, m1=1, m2=2, m3=3)[tag]

    # ------------------------------------------------ V0: 鏡映対称（Ê単体・K2269の独立検証）
    print("V0: mirror symmetry of Ehat value SETS (type A u BC at k == at 2d-k), d=2..12")
    v0_ok = True
    for d in range(2, 13):
        CAP = cap(d)
        for k in range(0, d + 1):
            if k == 2 * d - k:
                continue
            a = type_A_values(d, k, CAP) | type_BC_values(d, k, CAP)
            b = type_A_values(d, 2 * d - k, CAP) | type_BC_values(d, 2 * d - k, CAP)
            if a != b:
                print(f"    MISMATCH d={d} k={k}: only-k={sorted(a - b)[:6]} only-mirror={sorted(b - a)[:6]}")
                errors.append(("V0", (d, k))); v0_ok = False
    print(f"    V0 {'OK' if v0_ok else 'FAIL'} (F構成は左アンカー版: 鏡映レジッドでは正準 km=min(k,2d-k) のモデルを用いる(repo慣例))")

    # ------------------------------------------------ V1: μ交叉
    print("V1: mu cross-check (layered BFS depth6 == 6min(Ehat u F)), canonical k<=d, d=2..10")
    v1_ok = True
    for d in range(2, 11):
        for tag, _, _, _ in BRANCHES:
            k = k_of(tag, d)
            if k > d:
                continue  # m3 at d=2 は m1 の鏡映（正準側でない）
            s0 = (d - k) % (2 * d)
            W, Ps = layers(d, s0, depth=6)
            mus = mus_from_layers(Ps, jmax=7)
            model = ehat_f_6min(d, k)
            if mus != model:
                print(f"    MISMATCH d={d} {tag} k={k}: mu={mus} model={model}")
                errors.append(("V1", (d, tag, mus, model))); v1_ok = False
    print(f"    V1 {'OK' if v1_ok else 'FAIL'}")

    # ------------------------------------------------ V2: 安定形
    print("V2: stable sets (d>=threshold..70: 6min == K2266 stable set)")
    v2_ok = True
    for tag, _, thr, _ in BRANCHES:
        bad = []
        for d in range(max(thr, 2), DMAX + 1):
            k = k_of(tag, d)
            if k > d:
                continue
            if ehat_f_6min(d, k) != stable_set(tag, d):
                bad.append(d)
        if bad:
            errors.append(("V2", (tag, bad[:5]))); v2_ok = False
        print(f"    {tag}: threshold {thr}, stable d={max(thr,2)}..{DMAX}: {'OK' if not bad else 'FAIL ' + str(bad[:5])}")

    # ------------------------------------------------ V3: piecewise + D_i
    print("V3: per-d 6min table (d=2..12) and per-position eventual thresholds D_i")
    # 安定値族（d>=thrでの位置順）。D_i は per-position 意味論:
    # D_i = min d0 >= 2 s.t. for all d >= d0: 6min(d)[i] == fam_i(d)
    FAMS = {
        "k0": [lambda d: 4 * d, lambda d: 8 * d - 4, lambda d: 8 * d, lambda d: 8 * d + 4,
               lambda d: 12 * d - 12, lambda d: 12 * d - 6],
        "m1": [lambda d: 4 * d - 2, lambda d: 4 * d + 2, lambda d: 8 * d - 8, lambda d: 8 * d - 4,
               lambda d: 8 * d - 2, lambda d: 8 * d + 2],
        "m2": [lambda d: 4, lambda d: 4 * d - 4, lambda d: 4 * d + 2, lambda d: 4 * d + 8,
               lambda d: 8 * d - 12, lambda d: 8 * d - 8],
        "m3": [lambda d: 6, lambda d: 12, lambda d: 4 * d - 6, lambda d: 4 * d + 2,
               lambda d: 4 * d + 6, lambda d: 4 * d + 10],
        "kd": [lambda d: 2 * d, lambda d: 4 * d - 4, lambda d: 4 * d, lambda d: 4 * d + 2,
               lambda d: 6 * d - 12, lambda d: 6 * d - 6],
    }
    tables = {}
    for tag, _, _, _ in BRANCHES:
        rows = []
        for d in range(2, DMAX + 1):
            k = k_of(tag, d)
            if k > d:
                continue
            rows.append((d, ehat_f_6min(d, k)))
        tables[tag] = rows
        print(f"  --- {tag} ---")
        for d, v in rows:
            if d <= 12:
                print(f"    d={d}: {v}")
        Ds = []
        for i, fam in enumerate(FAMS[tag]):
            d0 = None
            for j in range(len(rows)):
                d = rows[j][0]
                ok_all = all(rows[jj][1][i] == fam(rows[jj][0]) for jj in range(j, len(rows)))
                if ok_all:
                    d0 = d
                    break
            Ds.append(d0)
        print(f"    D_i (positions mu2..mu7): {Ds}")

    # ------------------------------------------------ V4: 算術的原因
    print("V4: arithmetic causes (value-level)")
    v4_ok = True

    def chk(cond, tag):
        nonlocal v4_ok
        if not cond:
            errors.append(("V4-" + tag, None)); v4_ok = False
        return cond

    # k0: 12d-12 dups at d=2,3,4 with 8d-4/8d/8d+4; 12d-6 never dups; at d=4 mu7 == 12d-6 (K2267 row OK)
    chk(12 * 2 - 12 == 8 * 2 - 4, "k0-d2dup")
    chk(12 * 3 - 12 == 8 * 3, "k0-d3dup")
    chk(12 * 4 - 12 == 8 * 4 + 4, "k0-d4dup")
    chk(all(12 * d - 6 not in {4 * d, 8 * d - 4, 8 * d, 8 * d + 4, 12 * d - 12} for d in range(2, 71)), "k0-nodup")
    chk(tables["k0"][2][1][-1] == 12 * 4 - 6, "k0-d4mu7")
    chk(tables["k0"][2][1][4] == 8 * 4 + 8, "k0-d4mu6-nonstable")
    print(f"    k0: 12d-12 dup d=2,3,4; 12d-6 never dups; d=4 mu7={tables['k0'][2][1][-1]}==12d-6, "
          f"mu6={tables['k0'][2][1][4]}==8d+8 (non-stable transient)")
    # kd: 4d-4 dup at d=2 (=2d); 6d-12 dups 4d@d=6, 4d+2@d=7; 8d-24 intrudes for d<=8, = at 9; 6d-12 excluded square d<=5
    chk(4 * 2 - 4 == 2 * 2, "kd-d2dup")
    chk(6 * 6 - 12 == 4 * 6, "kd-d6dup")
    chk(6 * 7 - 12 == 4 * 7 + 2, "kd-d7dup")
    chk(all((8 * d - 24 < 6 * d - 6) == (d <= 8) for d in range(2, 71)), "kd-Hcross")
    chk(8 * 9 - 24 == 6 * 9 - 6, "kd-d9tie")
    chk(18 == 2 * 3 * 3 and 18 not in (type_A_values(5, 5, cap(5)) | type_BC_values(5, 5, cap(5))), "kd-excl")
    chk(all((6 * dd - 12) in (type_A_values(dd, dd, cap(dd)) | type_BC_values(dd, dd, cap(dd))) for dd in (6, 7, 8)), "kd-presence")
    chk(6 * 5 - 12 == 18 and 18 == 2 * 3 * 3, "kd-exclval")  # 18 = 2*3^2 at d=5
    print("    kd: 4d-4 dup d=2; 6d-12 dup d=6,7; 8d-24 < 6d-6 iff d<=8 (tie d=9); 6d-12=18=2*3^2 excluded iff d<=5")
    # m1: 8d-8 witness invalid at d=2 (2c <= 2d-2-t fails), valid d>=3; F_U1/U2 valid from d>=2
    chk(2 * 1 > 2 * 2 - 2 - 1, "m1-d2invalid")  # c=1, t=1: 2c=2 > 2d-2-t=1
    chk(all(2 <= 2 * d - 2 - 1 for d in range(3, 71)), "m1-d3valid")
    print("    m1: 8d-8 witness (t=1,c=1) invalid at d=2 (2c>2d-2-t), valid d>=3")
    # m2: 4 universal (unique pair {-d,1-d}); 4d-4 dup at d=2 (=4); 8d-12 dup 4d+8 at d=5; 8d-8 dup 4d+8 at d=4
    chk(4 * 2 - 4 == 4, "m2-d2dup")
    chk(8 * 5 - 12 == 4 * 5 + 8, "m2-d5dup")
    chk(8 * 4 - 8 == 4 * 4 + 8, "m2-d4dup")
    print("    m2: 4d-4 dup d=2; 8d-12 dup 4d+8 at d=5; 8d-8 dup 4d+8 at d=4")
    # m3: 6,12 universal (unique pairs); 4d-6 dup with 6 at d=3; F_V2/V3 validity handled by F_values
    chk(4 * 3 - 6 == 6, "m3-d3dup")
    print("    m3: 4d-6 dup with 6 at d=3; F_V2/V3 validity handled by F_values")
    print(f"    V4 {'OK' if v4_ok else 'FAIL'}")

    # ------------------------------------------------ V5: K2267観測行との一致
    print("V5: extracted D_i == K2267 observed piecewise rows (position semantics)")
    K2267_ROWS = {
        "k0": [2, 2, 2, 2, 5, 4],
        "m1": [2, 2, 3, 3, 3, 4],
        "m2": [2, 3, 4, 5, 6, 6],
        "m3": [3, 5, 5, 5, 6, 7],
        "kd": [2, 4, 4, 4, 8, 9],
    }
    v5_ok = True
    for tag, _, _, _ in BRANCHES:
        fams = FAMS[tag]
        rows = tables[tag]
        got = []
        for i, fam in enumerate(fams):
            d0 = None
            for j in range(len(rows)):
                if all(rows[jj][1][i] == fam(rows[jj][0]) for jj in range(j, len(rows))):
                    d0 = rows[j][0]
                    break
            got.append(d0)
        ok = got == K2267_ROWS[tag]
        if not ok:
            errors.append(("V5", (tag, got, K2267_ROWS[tag]))); v5_ok = False
        print(f"    {tag}: extracted {got} vs K2267 {K2267_ROWS[tag]}: {'MATCH' if ok else 'MISMATCH'}")
    print(f"    V5 {'OK' if v5_ok else 'FAIL'}")

    print()
    if errors:
        print(f"branchlane_check: FAIL ({len(errors)} errors)")
        for e in errors[:30]:
            print("  ", e)
        sys.exit(1)
    print("branchlane_check: ALL PASS")


if __name__ == "__main__":
    main()
