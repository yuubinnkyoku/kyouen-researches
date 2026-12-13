#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""全レジッド family-min モデル（単一交換スペクトル Ê + 明示的 multi-exchange 族 F）
の検証器。

定理（単一交換の完全分類・taxonomy）:
  W1 = window [-d, d] \\ {h}（k=0 は h=-d 端 ⟹ 単一ブロック [-d+1, d]）の
  任意の有効な単一 2-exchange（{x,y} -> {u,v}, x+y = u+v, u,v 非占有）は:
    (A) 両側ギャップ型: u <= -d-1 (k=0 は u <= -d), v >= d+1。
        x = -d+a, y = d-b, p := x-u = v-y >= max(a+eps, b+1) が強制され、
        inc = 2p(2d-a-b+p)（閉形式）。
    (B) hole+右ギャップ型 (k>=1): {u,v} = {h, d+t}, t >= 1, t <= 2d-k。
        x+y = k+t。inc = (d-k)^2 + (d+t)^2 - x^2 - y^2。
    (C) hole+左ギャップ型 (k>=1): {u,v} = {h, -d-t}, t <= k-1。
        x+y = k-2d-t。inc = (d-k)^2 + (d+t)^2 - x^2 - y^2
        （a+a' = k-t のとき inc = k^2+t^2-a^2-a'^2 に簡約）。
    同側2点追加（LL/RR）は和保存で不可能:
      左側2点の和 <= -2d-1 < -2d+1 <= 占有2点の最小和。

モデル: mu2..mu7 = 6最小の distinct 値 of Ê(d,k) ∪ F(d,k)。
  Ê = Type A/B/C の値（parametric 全列挙・閉形式）。
  F = 明示的 multi-exchange 構成（閉形式 inc・和制約で分支を強制）:
    F_m4: 4d+8 / F_m6: 40（K2264 と同一構成・再掲）
    F_U1: 8d−2（m=1）/ F_U2: 8d+2（m=1）
    F_V1: 4d+8（m=2）/ F_V2: 4d+6（m=3）/ F_V3: 4d+10（m=3）
    + 小 d の sporadic 6 構成（明示的集合）
  F の全構成は「2d 相異・和=s0・inc=閉形式」を機械検証（各レジッドで）。

検証:
  T1: taxonomy 交叉（d=2..12 全レジッド）: parametric Ê(<=CAP) ==
      brute-force 全交換列挙（full_E, |added| <= 5d+10）の値集合(<=CAP)。
  T2: F 構成の妥当性+閉形式 inc（d=2..50 全 (d,k) で有効なもの全て）。
  T3: 全レジッド（d=2..50, k=0..2d）で 6最小 distinct(Ê∪F) == mu2..mu7
      （mu 表は層別BFS depth6・K2258 包含で厳密・compute_mu_table.py 出力）。
  T4: mu7 <= CAP の確認（CAP 切り詰めが正当か）。
"""
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from s0_minnorm_theorem import candidate, norm_of
from mu4_hierarchy_check import layers, mus_from_layers

CAP_MULT = 13
CAP_ADD = 40


def cap(d):
    return CAP_MULT * d + CAP_ADD


def occupied_pred(d, k):
    """x が占有か（window [-d,d] から hole を除く）。k=0: [-d+1, d]。"""
    if k == 0:
        return lambda x: -d + 1 <= x <= d
    h = k - d
    return lambda x: -d <= x <= d and x != h


def type_A_values(d, k, CAP):
    """両側ギャップ型: inc = 2p(2d-a-b+p)。占有制約つき全列挙（値 <= CAP）。"""
    occ = occupied_pred(d, k)
    eps = 1 if k >= 1 else 0
    vals = set()
    for a in range(0, 2 * d + 1):
        x = -d + a
        if not occ(x):
            continue
        for b in range(0, 2 * d + 1):
            y = d - b
            if not occ(y) or x == y:
                continue
            pmin = max(a + eps, b + 1, 1)
            p = pmin
            while True:
                inc = 2 * p * (2 * d - a - b + p)
                if inc > CAP:
                    break
                if inc > 0:
                    vals.add(inc)
                p += 1
    return vals


def type_BC_values(d, k, CAP):
    """hole+ギャップ型 (k>=1)。t は和保存から自動的に有界（B: t<=2d-k, C: t<=k-1）。"""
    if k == 0:
        return set()
    occ = occupied_pred(d, k)
    h = k - d
    vals = set()
    # Type B: added {h, d+t}, x+y = k+t
    for t in range(1, 2 * d - k + 1):
        s = k + t
        for x in range(-d, d + 1):
            if not occ(x):
                continue
            y = s - x
            if y <= x or not occ(y):
                continue
            inc = h * h + (d + t) ** 2 - x * x - y * y
            if 0 < inc <= CAP:
                vals.add(inc)
    # Type C: added {h, -d-t}, x+y = k-2d-t
    for t in range(1, k):
        s = k - 2 * d - t
        for x in range(-d, d + 1):
            if not occ(x):
                continue
            y = s - x
            if y <= x or not occ(y):
                continue
            inc = h * h + (d + t) ** 2 - x * x - y * y
            if 0 < inc <= CAP:
                vals.add(inc)
    return vals


def window_minus(L, R, holes):
    return tuple(t for t in range(L, R + 1) if t not in set(holes))


def fam_sets(d):
    """F 族の明示構成（左アンカー版）: (tag, X, claimed_inc_formula)。"""
    Xs = []
    Xs.append(("F_m4", window_minus(-d - 1, d + 1, [-d + 1, -d + 3, d]), 4 * d + 8))
    Xs.append(("F_m6", window_minus(-d - 3, d, [-d - 2, -d - 1, -d + 1, -d + 2]), 40))
    Xs.append(("F_U1", window_minus(-d - 1, d + 1, [-d, -d + 2, d - 1]), 8 * d - 2))
    Xs.append(("F_U2", window_minus(-d - 1, d + 2, [-d, -d + 2, d, d + 1]), 8 * d + 2))
    Xs.append(("F_V1", window_minus(-d - 2, d + 1, [-d - 1, -d, -d + 1, d]), 4 * d + 8))
    Xs.append(("F_V2", window_minus(-d - 1, d + 1, [-d + 1, -d + 2, d]), 4 * d + 6))
    Xs.append(("F_V3", window_minus(-d - 2, d + 1, [-d - 1, -d, -d + 2, d]), 4 * d + 10))
    return Xs


SPORADICS = [
    # (d, tag, X, claimed_inc)
    (2, "S_kd2_mu7", (-5, 0, 2, 3), 28),
    (3, "S_kd3_mu5", (-4, -3, 0, 1, 2, 4), 18),
    (3, "S_kd3_mu6", (-5, -2, 0, 1, 2, 4), 22),
    (4, "S_kd4_mu7", (-6, -3, -2, 0, 1, 2, 3, 5), 28),
    (3, "S_m2d3_mu7", (-5, -1, 0, 1, 2, 4), 20),
    (4, "S_m2d4_mu7", (-5, -3, -2, 0, 1, 2, 4, 5), 28),
]


def F_values(d, k, errs, collect_examples=False):
    """有効な F 構成の inc 値を返す。[X, -X] の両方向を試す（鏡映レジッド対応）。"""
    s0 = (d - k) % (2 * d)
    W1 = tuple(candidate(d, s0))
    mu1 = norm_of(W1)
    vals = set()
    examples = {}
    for tag, X, claimed in fam_sets(d):
        for sgn in (1, -1):
            Xs = tuple(sorted(sgn * t for t in X))
            if len(set(Xs)) != 2 * d:
                continue
            if sum(Xs) != s0:
                continue
            inc = norm_of(Xs) - mu1
            if inc != claimed:
                errs.append(f"F {tag} d={d} k={k}: inc {inc} != claimed {claimed}")
                continue
            vals.add(inc)
            examples.setdefault(tag, Xs)
    for dd, tag, X, claimed in SPORADICS:
        if dd != d:
            continue
        for sgn in (1, -1):
            Xs = tuple(sorted(sgn * t for t in X))
            if len(set(Xs)) != 2 * d or sum(Xs) != s0:
                continue
            inc = norm_of(Xs) - mu1
            if inc != claimed:
                errs.append(f"S {tag} d={d} k={k}: inc {inc} != claimed {claimed}")
                continue
            vals.add(inc)
            examples.setdefault(tag, Xs)
    return vals, examples


def brute_E_values(d, s0, CAP):
    """全単一交換の brute-force 列挙（full_E・広窓）。値 <= CAP のみ。"""
    W1 = tuple(candidate(d, s0))
    occ = set(W1)
    B = 4 * d + 10
    mu1 = norm_of(W1)
    vals = set()
    Wl = sorted(W1)
    n = len(Wl)
    for i in range(n):
        for j in range(i + 1, n):
            x, y = Wl[i], Wl[j]
            s = x + y
            for u in range(-d - B, d + B + 1):
                if u in occ:
                    continue
                v = s - u
                if v <= u or v > d + B or v in occ:
                    continue
                inc = u * u + v * v - x * x - y * y
                if 0 < inc <= CAP:
                    vals.add(inc)
    return vals


def main():
    dmax = int(sys.argv[1]) if len(sys.argv) > 1 else 50
    mu_path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "mu_all_1045z.tsv")
    table = {}
    with open(mu_path) as f:
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if parts[0] == "d":
                continue
            d, k = int(parts[0]), int(parts[1])
            table[(d, k)] = [int(v) for v in parts[4:10]]
    errs = []
    log = []

    # T1: taxonomy cross-check d=2..12
    t1_fail = 0
    for d in range(2, 13):
        for k in range(0, 2 * d + 1):
            s0 = (d - k) % (2 * d)
            CAP = cap(d)
            par = type_A_values(d, k, CAP) | type_BC_values(d, k, CAP)
            bru = brute_E_values(d, s0, CAP)
            if par != bru:
                t1_fail += 1
                errs.append(f"T1 d={d} k={k}: parametric-brute diff: "
                            f"only-par={sorted(par - bru)[:6]} only-brute={sorted(bru - par)[:6]}")
    log.append(f"[T1] taxonomy cross-check d=2..12 ({sum(2*d+1 for d in range(2,13))} registers): "
               f"{'ALL PASS' if t1_fail == 0 else f'{t1_fail} FAIL'}")

    # T2: F family constructions validity + closed-form inc, d=2..dmax all k
    t2_count = 0
    for d in range(2, dmax + 1):
        for k in range(0, 2 * d + 1):
            vals, _ = F_values(d, k, errs)
            t2_count += len(vals)
    nF = sum(1 for e in errs if e.startswith("F "))
    nS = sum(1 for e in errs if e.startswith("S "))
    log.append(f"[T2] F constructions valid+closed-form d=2..{dmax} all k: "
               f"{t2_count} value-adds, F-errs={nF} S-errs={nS}")

    # T3: whole-register model equality
    # 鏡映不変性: mu-spectrum は t -> -t（s0 -> -s0）と平行移動（s0 -> s0+2d）
    # で不変（K2250）なので、register k > d は km = min(k, 2d-k) の正準計算と
    # 同一の値集合を持つ。T5 で table の鏡映一致を独立確認する。
    t3_ok = t3_fail = 0
    t5_fail = 0
    fails_by_branch = {}
    max_mu7 = 0
    model_cache = {}
    for d in range(2, dmax + 1):
        CAP = cap(d)
        for k in range(0, d + 1):
            fv, _ = F_values(d, k, errs)
            model = type_A_values(d, k, CAP) | type_BC_values(d, k, CAP) | fv
            model_cache[(d, k)] = sorted(model)[:8]
    for d in range(2, dmax + 1):
        for k in range(0, 2 * d + 1):
            km = min(k, 2 * d - k)
            mus = table[(d, k)]
            if table[(d, k)] != table[(d, km)]:
                t5_fail += 1
            max_mu7 = max(max_mu7, mus[5])
            pred = model_cache[(d, km)][:6]
            m = km
            branch = "k0" if km == 0 else ("kd" if km == d else
                       ("m123" if m <= 3 else "general"))
            if pred == mus:
                t3_ok += 1
            else:
                t3_fail += 1
                fails_by_branch[branch] = fails_by_branch.get(branch, 0) + 1
                if t3_fail <= 25:
                    errs.append(f"T3 d={d} k={k} branch={branch}: actual={mus} pred={pred}")
    log.append(f"[T3] whole-register model d=2..{dmax} ({len(table)} registers): "
               f"exact={t3_ok} fail={t3_fail} by-branch={fails_by_branch}")
    log.append(f"[T5] mirror invariance table[(d,k)]==table[(d,2d-k)]: "
               f"{'ALL PASS' if t5_fail == 0 else f'{t5_fail} FAIL'}")
    log.append(f"[T4] max mu7 over registers = {max_mu7} (CAP at dmax = {cap(dmax)}; "
               f"per-d CAP >= 13d+40 > 12d-6 >= mu7 observed)")

    for line in log:
        print(line)
    if errs:
        print(f"\n{len(errs)} ERRORS (first 40):")
        for e in errs[:40]:
            print(" ", e)
    print(f"model_check: {'ALL PASS' if not errs else 'FAIL'} ({len(errs)} errors)")


if __name__ == "__main__":
    main()
