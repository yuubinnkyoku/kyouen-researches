#!/usr/bin/env python3
# -*- coding: utf-8 -*-
""" witness family theory（第6push・K2263/K2264 候補）の検証器。

3 つの普遍 witness 族（全 d≥2・全レジッド・代数証明・K2263）:

  補題J（ext-j 統合族）: window [−d−j, d]（2d+1+j 連続）から
    ホール {−d, −d−1, …, −d−j+1}（j 個）∪ {m−d−j} を除去。
    増分 = 2jm・有効条件 m ≥ j+1（j≥1）。
  補題H（ext-1 ペア族）: window [−d−1, d] からホール {−d+a, m−d−a−1} を除去。
    増分 = 2(a+1)(m−a)・有効条件 m ≥ 2a+2（a≥1）。
  補題I（ext-2 トリプル族）: window [−d−2, d] から
    ホール {−d−1, −d+b, m−d−b−2} を除去。
    増分 = 2(b+2)(m−b)・有効条件 m ≥ 2b+3（b≥1）。

既知族（参考）: b 系 4d−2m（K2257）・P1 第3要素 4d+2（K2254・
  window [−d−1, d+1] ホール {−d, m−d, d} の明示構成）。
m=6 固有族（sporadic・和制約が m=6 を強制）: window [−d−3, d] から
  ホール {−d−2, −d−1, −d+1, −d+2} を除去。増分 40（d≥7）。
m=4 固有族（sporadic・和制約が m=4 を強制）: window [−d−1, d+1] から
  ホール {−d+1, −d+3, d} を除去。増分 4d+8（d≥4）。d=8 でだけ候補集合の
  第6値に入る（4d−2m = 24 = J3(m=4) の重複で候補が縮むため）。

族の値の並び（m 十分大きい場合・一般分支）:
  2m (J1) < 4m−4 (H1) < 4m (J2) < 6m−12 (H2) < 6m−6 (I1) < 6m (J3)
  < 8m−24 (H3) < 8m−16 (I2) < 8m (J4) < …
μ₂..μ₇ = 2m, 4m−4, 4m, 6m−12, 6m−6, 6m（region III・m≥7）は
K2251/K2257/K2258/K2259/K2262 の値と完全整合。

検証:
  F1: 補題J 構成の妥当性（2d 相異・和=s₀）と増分 2jm（d=2..50・全 m・全 j）。
  F2: 補題H（増分 2(a+1)(m−a)）。F3: 補題I（増分 2(b+2)(m−b)）。
  補題R（右拡張族）: window [−d, d+1] からホール {2−u, d−1}（u=d−m）を
    除去。増分 8d−4m−4（=4d+4u−4）・有効 u≥1（m≤d−1）。u=1 は K2259 の
    右拡張系（4d）と同一構成。
  F4: 予測: 一般分支 4≤m≤d−1 全域（region III + 遷移帯 + 右端 m=d−u）で
      μ₂..μ₇ = 完全候補集合 {J,H,I,4d−2m,4d+2,R,sporadic(m)} の最小6個が
      層別厳密値と全レジッド一致することを検証（d=2..50・2162 レジッド）。
  F5: m=6 固有族の妥当性と増分 40（d=7..50）。
  F5b: m=4 固有族の妥当性と増分 4d+8（d=4..50）。
  F7: 補題R の妥当性と増分 8d−4m−4（全 4≤m≤d−1）。
  F6: スペクトル窓全列挙（独立）で μ₆/μ₇ が層別値と一致（d=2..5・margin 250）。

使用法: python3 mu_family_check.py [dmax]  （既定 50・約3分）
"""
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from s0_minnorm_theorem import candidate, norm_of, all_sets_norm_le
from mu4_hierarchy_check import layers, mus_from_layers


def fam_J(d, m, j):
    """補題J: window [-d-j, d] holes {-d..-d-j+1} u {m-d-j}. inc 2jm."""
    win = list(range(-d - j, d + 1))
    holes = set(range(-d - j + 1, -d + 1)) | {m - d - j}
    return tuple(sorted(t for t in win if t not in holes))


def fam_H(d, m, a):
    """補題H: window [-d-1, d] holes {-d+a, m-d-a-1}. inc 2(a+1)(m-a)."""
    win = list(range(-d - 1, d + 1))
    holes = {-d + a, m - d - a - 1}
    return tuple(sorted(t for t in win if t not in holes))


def fam_I(d, m, b):
    """補題I: window [-d-2, d] holes {-d-1, -d+b, m-d-b-2}. inc 2(b+2)(m-b)."""
    win = list(range(-d - 2, d + 1))
    holes = {-d - 1, -d + b, m - d - b - 2}
    return tuple(sorted(t for t in win if t not in holes))


def fam_m6(d):
    """m=6 固有族: window [-d-3, d] holes {-d-2,-d-1,-d+1,-d+2}. inc 40."""
    win = list(range(-d - 3, d + 1))
    holes = {-d - 2, -d - 1, -d + 1, -d + 2}
    return tuple(sorted(t for t in win if t not in holes))


def fam_m4(d):
    """m=4 固有族: window [-d-1, d+1] holes {-d+1, -d+3, d}. inc 4d+8."""
    win = list(range(-d - 1, d + 2))
    holes = {-d + 1, -d + 3, d}
    return tuple(sorted(t for t in win if t not in holes))


def fam_R(d, m):
    """補題R（右拡張族）: window [-d, d+1] holes {2-u, d-1}（u=d-m）。inc 8d-4m-4."""
    u = d - m
    win = list(range(-d, d + 2))
    holes = {2 - u, d - 1}
    return tuple(sorted(t for t in win if t not in holes))


def fam_4d2(d, m):
    """4d+2 族: window [-d-1, d+1] holes {-d, m-d, d}."""
    win = list(range(-d - 1, d + 2))
    holes = {-d, m - d, d}
    return tuple(sorted(t for t in win if t not in holes))


def check_construction(d, m, X, s0, W1, mu1, inc_expected, tag, errs):
    if X is None or len(set(X)) != 2 * d:
        errs.append(f"{tag} d={d} m={m}: invalid set")
        return
    if sum(X) != s0:
        errs.append(f"{tag} d={d} m={m}: sum {sum(X)} != s0 {s0}")
        return
    inc = norm_of(X) - mu1
    if inc != inc_expected:
        errs.append(f"{tag} d={d} m={m}: inc {inc} != {inc_expected}")


def candidates(d, m):
    C = set()
    for j in range(1, m):
        C.add(2 * j * m)
    a = 1
    while 2 * a + 2 <= m:
        C.add(2 * (a + 1) * (m - a)); a += 1
    b = 1
    while 2 * b + 3 <= m:
        C.add(2 * (b + 2) * (m - b)); b += 1
    C.add(4 * d - 2 * m)
    C.add(4 * d + 2)
    C.add(8 * d - 4 * m - 4)   # 補題R（右拡張族・u=d-m≥1）
    if m == 4:
        C.add(4 * d + 8)   # m=4 固有族（和制約が m=4 を強制）
    if m == 6:
        C.add(40)         # m=6 固有族（和制約が m=6 を強制）
    return C


def main():
    dmax = int(sys.argv[1]) if len(sys.argv) > 1 else 50
    errs = []

    # F1-F3, F5: family constructions
    nJ = nH = nI = n6 = n4d2 = n4 = nR = 0
    for d in range(2, dmax + 1):
        for m in range(1, d + 1):
            k = m
            s0 = (d - k) % (2 * d)
            W1 = tuple(candidate(d, s0))
            mu1 = norm_of(W1)
            for j in range(1, m):
                check_construction(d, m, fam_J(d, m, j), s0, W1, mu1, 2 * j * m, "F1", errs)
                nJ += 1
            a = 1
            while 2 * a + 2 <= m:
                check_construction(d, m, fam_H(d, m, a), s0, W1, mu1, 2 * (a + 1) * (m - a), "F2", errs)
                nH += 1; a += 1
            b = 1
            while 2 * b + 3 <= m:
                check_construction(d, m, fam_I(d, m, b), s0, W1, mu1, 2 * (b + 2) * (m - b), "F3", errs)
                nI += 1; b += 1
            if 4 <= m <= d - 1:
                check_construction(d, m, fam_4d2(d, m), s0, W1, mu1, 4 * d + 2, "F4p", errs)
                n4d2 += 1
            if m == 6 and d >= 7:
                check_construction(d, 6, fam_m6(d), (d - 6) % (2 * d), W1, mu1, 40, "F5", errs)
                n6 += 1
            if m == 4 and d >= 4:
                check_construction(d, 4, fam_m4(d), (d - 4) % (2 * d), W1, mu1, 4 * d + 8, "F5b", errs)
                n4 += 1
            if 4 <= m <= d - 1:
                check_construction(d, m, fam_R(d, m), s0, W1, mu1, 8 * d - 4 * m - 4, "F7", errs)
                nR += 1
    for tag, n in [("F1(J)", nJ), ("F2(H)", nH), ("F3(I)", nI), ("F4p(4d+2)", n4d2), ("F5(m=6)", n6), ("F5b(m=4)", n4), ("F7(R)", nR)]:
        print(f"[{tag}] constructions checked: {n} {'ALL PASS' if not any(e.startswith(tag.split('(')[0]) and tag.split('(')[0] in e for e in errs) else 'FAIL'}")

    # F4: prediction on region III general branch
    nOK = nOther = 0
    for d in range(2, dmax + 1):
        for k in range(0, 2 * d + 1):
            if k in (0, 2 * d) or k == d:
                continue
            m = min(k, 2 * d - k)
            if m < 4 or m > d - 1:
                continue
            s0 = (d - k) % (2 * d)
            W, Ps = layers(d, s0, depth=6)
            mus = mus_from_layers(Ps, jmax=7)
            pred = sorted(candidates(d, m))[:6]
            if pred == mus:
                nOK += 1
            else:
                nOther += 1
                errs.append(f"F4 d={d} k={k} m={m}: actual={mus} pred={pred}")
    print(f"[F4] WHOLE-general-branch prediction d=2..{dmax} (complete candidate set"
          f" incl. Lemma R and sporadic m=4/m=6 families, region III + transition band): "
          f"exact={nOK} other={nOther} {'ALL PASS' if nOther == 0 else 'FAIL'}")

    # F6: spectrum cross-check mu6/mu7 (independent), d=2..5
    n6c = 0
    for d in range(2, 6):
        for k in range(0, 2 * d + 1):
            s0 = (d - k) % (2 * d)
            W, Ps = layers(d, s0, depth=6)
            mus = mus_from_layers(Ps, jmax=7)
            W1 = tuple(candidate(d, s0))
            mu1 = norm_of(W1)
            spec = {}
            for nrm, T in all_sets_norm_le(d, s0, mu1 + 250):
                spec.setdefault(nrm, []).append(tuple(T))
            vals = sorted(spec)
            ok = len(vals) >= 7 and vals[5] - mu1 == mus[4] and vals[6] - mu1 == mus[5]
            n6c += 1
            if not ok:
                errs.append(f"F6 d={d} k={k}: spectrum={vals[:7]} layered={mus}")
    print(f"[F6] spectrum mu6/mu7 d=2..5 ({n6c} residues): "
          f"{'ALL PASS' if not any(e.startswith('F6') for e in errs) else 'FAIL'}")

    if errs:
        print(f"\n{len(errs)} ERRORS:")
        for e in errs[:30]:
            print(" ", e)
    print(f"mu_family_check: {'ALL PASS' if not errs else 'FAIL'} ({len(errs)} errors)")


if __name__ == "__main__":
    main()
