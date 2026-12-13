#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""μ₉ 最終検証スイート（d=2..100・全10098レジッド）。

新規F族（μ₉で必要・μ₂..μ₈には干渉しない）— 3つの無限族（k 添字・正準レジッドで評価）:
  GA_k (3<=k<=d): window [−d−1, d+1], holes {−d+1, −d+k−1, d}, inc = 4d+2k
      （F_V2=GA_3, F_m4=GA_4, F_X5=GA_5, F_X6=GA_6 を統合・一般化）
  GC_k (2<=k<=d): window [−d−2, d+1], holes {−d−1, −d, −d+k−1, d}, inc = 4d+2k+4
      （F_V1=GC_2, F_V3=GC_3, F_X4=GC_4, F_kd9=GC_d を統合・一般化）
  GB_k (6<=k<=d): window [−d−2, d], holes {−d, −d+1, −d+k−4}, inc = 8k−12
      （F_X7=GB_7, F_X8=GB_8 を統合・一般化）
  μ₉ sporadic（明示的集合・鏡映つき）:
      (2,2):32 / (4,0):52 / (4,1):38 / (5,5):40? / (6,6):42 / (9,9):56? / (13,13):80

検査:
  F0: 公開d≤15 μ₈表の独立再現（g8 列）。
  F1: 新族の妥当性（|X|=2d・相異・和=s0・inc=閉形式・d≤200・k≤60）。
  F1s: 多項式恒等式の厳密検証（Faulhaber展開・Fraction 係数比較・全称）。
  F2: 完全モデル: μ₉ == 8最小 of (Ê ∪ F_pub ∪ F_W2 ∪ F_W3 ∪ μ₈spor ∪ GA∪GB∪GC
      ∪ μ₉spor)、全10098レジッド。m≤4 と (5,5) は全 Ê（parametric）。
      m≥5 は T(m)∪T(2d−m)∪{4d+2}∪族（A補題: k≥1 で A∩[1,8d)={4d+2}）。
  F3: 分支閉形式（k0/m1/m2/m3/m4/kd・データ全レジッドで明示検証）。
  F4: T(m)決定領域（τ₈(m) 階段公式+領域条件の双方向検証）。
  F5: 中間レジスタ (2m, m): μ₉ == 8m−16 (m≥13) + m≤12 例外の目録。
  F6: A補題の機械確認（d=2..30・全k≥1）。
  F7: shallow: 全レジッド depth7 == depth8（K2263 j=9 の d≤100 拡張）。
  F8: 非干渉: μ₈ == 完全プールの7最小（GA/GB/GC追加で μ₂..μ₈ 不変）。
  F9: 小d (2..4) 完全列挙による独立検証（BFS非依存）+ モデル値⊆真スペクトル。
"""
import os
import sys
import json
from fractions import Fraction
from collections import defaultdict

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE, "scripts"))
from s0_minnorm_theorem import candidate, norm_of, all_sets_norm_le
from model_check import type_A_values, type_BC_values, F_values


def T(x):
    return {2 * s * r for s in range(1, x + 1) for r in range(s + 1, x + 1)
            if s + r > x}


def window_minus(L, R, holes):
    return tuple(t for t in range(L, R + 1) if t not in set(holes))


# ---------------- 新族: GA / GC / GB ----------------

def ga_X(d, k):
    return window_minus(-d - 1, d + 1, [-d + 1, -d + k - 1, d])


def gc_X(d, k):
    return window_minus(-d - 2, d + 1, [-d - 1, -d, -d + k - 1, d])


def gb_X(d, k):
    return window_minus(-d - 2, d, [-d, -d + 1, -d + k - 4])


def family_inc(d, k, X):
    s0 = (d - k) % (2 * d)
    assert len(set(X)) == 2 * d and sum(X) == s0, (d, k)
    return norm_of(X) - norm_of(tuple(candidate(d, s0)))


ga_valid = lambda d, k: 3 <= k <= d
gc_valid = lambda d, k: 2 <= k <= d
gb_valid = lambda d, k: 6 <= k <= d
ga_val = lambda d, k: 4 * d + 2 * k
gc_val = lambda d, k: 4 * d + 2 * k + 4
gb_val = lambda d, k: 8 * k - 12


# ---------------- μ₉ sporadics（明示的集合・正準 k） ----------------
MU9_SPORADICS = [
    # (d, k, X, claimed_inc)  — 正準側と鏡映側の両 witness を明示
    (2, 2, (-5, 0, 1, 4), 32),
    (4, 0, window_minus(-5, 5, [-3, -2, 1]), 52),
    (4, 1, window_minus(-5, 5, [-4, -1, 2]), 38),
    (4, 7, (-4, -3, -2, 0, 1, 3, 4, 6), 38),
    (6, 6, window_minus(-7, 7, [-4, -2, 6]), 42),
]


def mu9_sporadic_vals(d, k):
    s0 = (d - k) % (2 * d)
    mu1 = norm_of(tuple(candidate(d, s0)))
    vals = set()
    for dd, kk, X, claimed in MU9_SPORADICS:
        if (d, k) not in ((dd, kk), (dd, (2 * dd - kk) % (2 * dd))):
            continue
        for sgn in (1, -1):
            Xs = tuple(sorted(sgn * t for t in X))
            if len(set(Xs)) != 2 * d or sum(Xs) != s0:
                continue
            inc = norm_of(Xs) - mu1
            assert inc == claimed, (d, k, inc, claimed)
            vals.add(inc)
    return vals


# ---------------- F_pub ∪ F_W2 ∪ F_W3（μ₈キットと同一構成） ----------------

def f_known_vals(d, m):
    """正準レジッド m で有効な F_pub/F_W2/F_W3 値（exact-sum 検証つき）。"""
    s0 = (d - m) % (2 * d)
    mu1 = norm_of(tuple(candidate(d, s0)))
    vals, _ = F_values(d, m, [])
    for tag, X, claimed in [
        ("F_W2", window_minus(-d - 1, d + 1, [-d, -d + 3, d - 1]), 8 * d - 4),
        ("F_W3", window_minus(-d - 3, d + 1,
                               [-d - 2, -d - 1, -d, -d + 1, d]), 4 * d + 18),
    ]:
        for sgn in (1, -1):
            Xs = tuple(sorted(sgn * t for t in X))
            if len(set(Xs)) == 2 * d and sum(Xs) == s0:
                assert norm_of(Xs) - mu1 == claimed, (tag, d, m)
                vals.add(claimed)
    # μ₈ sporadics
    for dd, kk, X, claimed in [
        (5, 5, (-7, -4, -3, -2, 0, 1, 2, 3, 4, 6), 34),
        (2, 0, (-3, -2, 3, 4), 32),
    ]:
        if (d, m) not in ((dd, kk), (dd, (2 * dd - kk) % (2 * dd))):
            continue
        for sgn in (1, -1):
            Xs = tuple(sorted(sgn * t for t in X))
            if len(set(Xs)) == 2 * d and sum(Xs) == s0:
                assert norm_of(Xs) - mu1 == claimed
                vals.add(claimed)
    return vals


# ---------------- F1s: 多項式恒等式（厳密・全称） ----------------
# 4-タプル (d^3, d^2, d^1, d^0)・Fraction 係数。

def _S(a, b):
    """Σ_{t=1}^{ad+b} t^2 = (2n^3+3n^2+n)/6, n = ad+b。"""
    n3 = (Fraction(2 * a ** 3), Fraction(6 * a * a * b),
          Fraction(6 * a * b * b), Fraction(2 * b ** 3))
    n2 = (Fraction(0), Fraction(3 * a * a), Fraction(6 * a * b),
          Fraction(3 * b * b))
    n1 = (Fraction(0), Fraction(0), Fraction(a), Fraction(b))
    num = tuple(n3[i] + n2[i] + n1[i] for i in range(4))
    return tuple(c / 6 for c in num)


def _sq(a, b):
    """(ad+b)^2 → 4-タプル。"""
    return (Fraction(0), Fraction(a * a), Fraction(2 * a * b),
            Fraction(b * b))


def _sub(p, q):
    return tuple(p[i] - q[i] for i in range(4))


def _add(p, q):
    return tuple(p[i] + q[i] for i in range(4))


def f1s_symbolic():
    errs = []
    for k in range(0, 61):
        # mu1 = d(d+1)(2d+1)/3 − (d−k)^2
        mu1 = (Fraction(2, 3), Fraction(1), Fraction(1, 3), Fraction(0))
        mu1 = _sub(mu1, _sq(1, -k))
        # GA: window [−d−1, d+1]: norm = 2 Σ_1^{d+1}
        wn = tuple(2 * c for c in _S(1, 1))
        if k >= 3:
            holes = _add(_add(_sq(-1, 1), _sq(-1, k - 1)), _sq(1, 0))
            inc = _sub(_sub(wn, holes), mu1)
            want = (Fraction(0), Fraction(0), Fraction(4), Fraction(2 * k))
            if inc != want:
                errs.append(f"GA k={k}: {inc} != {want}")
        # GC: window [−d−2, d+1]: Σ_1^{d+2} + Σ_1^{d+1}
        wn = _add(_S(1, 2), _S(1, 1))
        if k >= 2:
            holes = _add(_add(_add(_sq(-1, -1), _sq(-1, 0)), _sq(-1, k - 1)),
                        _sq(1, 0))
            inc = _sub(_sub(wn, holes), mu1)
            want = (Fraction(0), Fraction(0), Fraction(4),
                    Fraction(2 * k + 4))
            if inc != want:
                errs.append(f"GC k={k}: {inc} != {want}")
        # GB: window [−d−2, d]: Σ_1^{d+2} + Σ_1^{d}
        wn = _add(_S(1, 2), _S(1, 0))
        if k >= 6:
            holes = _add(_add(_sq(-1, 0), _sq(-1, 1)), _sq(-1, k - 4))
            inc = _sub(_sub(wn, holes), mu1)
            want = (Fraction(0), Fraction(0), Fraction(0),
                    Fraction(8 * k - 12))
            if inc != want:
                errs.append(f"GB k={k}: {inc} != {want}")
    return errs


# ---------------- F2: モデル値の集合 ----------------

def model_pool(d, k, m, g9):
    if m <= 4 or (d, k) == (5, 5):
        ehat = type_A_values(d, k, g9) | type_BC_values(d, k, g9)
        pool = ehat | f_known_vals(d, m)
    else:
        pool = T(m) | T(2 * d - m) | {4 * d + 2} | f_known_vals(d, m)
    if ga_valid(d, m):
        pool.add(ga_val(d, m))
    if gc_valid(d, m):
        pool.add(gc_val(d, m))
    if gb_valid(d, m):
        pool.add(gb_val(d, m))
    pool |= mu9_sporadic_vals(d, k)
    return pool


def main():
    log = []
    _logf = open(os.path.join(BASE, "output", "mu9_final_check_log.txt"), "w")

    def L(s):
        log.append(s)
        _logf.write(s + "\n")
        _logf.flush()
    rows = []
    with open(os.path.join(BASE, "output", "mu9_table.tsv")) as f:
        hdr = f.readline().rstrip("\n").split("\t")
        for line in f:
            p = line.rstrip("\n").split("\t")
            if not p or not p[0]:
                continue
            rows.append(dict(d=int(p[0]), k=int(p[1]), m=int(p[2]),
                             g8=int(p[3]), g9=int(p[4]), g9d7=int(p[5])))
    L(f"exact mu9 table: {len(rows)} registers (d=2..100)")

    # ---------- F0 ----------
    f0_ok = f0_bad = 0
    exact = {(r["d"], r["k"]): r["g8"] for r in rows}
    with open(os.path.join(BASE, "data", "published_mu8_table.tsv")) as f:
        f.readline()
        for line in f:
            p = line.rstrip("\n").split("\t")
            if not p or not p[0]:
                continue
            d, k, g8 = int(p[0]), int(p[1]), int(p[3])
            if exact.get((d, k)) == g8:
                f0_ok += 1
            else:
                f0_bad += 1
                L(f"  [F0] MISMATCH d={d} k={k}")
    L(f"[F0] published d<=15 mu8 table: {f0_ok}/{f0_ok + f0_bad} "
               f"{'ALL PASS' if f0_bad == 0 else 'FAIL'}")

    # ---------- F1 ----------
    f1_errs = []
    cnt = {"GA": 0, "GC": 0, "GB": 0}
    for name, valid, xf, vf in (("GA", ga_valid, ga_X, ga_val),
                                ("GC", gc_valid, gc_X, gc_val),
                                ("GB", gb_valid, gb_X, gb_val)):
        kmin = {"GA": 3, "GC": 2, "GB": 6}[name]
        for k in range(kmin, 61):
            for d in range(max(k, 3), 201):
                if valid(d, k):
                    inc = family_inc(d, k, xf(d, k))
                    if inc != vf(d, k):
                        f1_errs.append(f"{name} d={d} k={k}: {inc}")
                    else:
                        cnt[name] += 1
    for name in ("GA", "GC", "GB"):
        L(f"[F1] {name} valid: {cnt[name]} constructions "
                   f"(k={ {'GA':3,'GC':2,'GB':6}[name] }..60, d=k..200) "
                   f"{'ALL OK' if not f1_errs else 'see errors'}")
    for e in f1_errs[:10]:
        L("  " + e)

    # ---------- F1s ----------
    sym_errs = f1s_symbolic()
    L(f"[F1s] polynomial identities (Faulhaber/Fraction, k=0..60): "
               f"{'ALL PASS' if not sym_errs else 'FAIL'}")
    for e in sym_errs[:10]:
        L("  " + e)

    # ---------- F6 ----------
    f6_bad = 0
    for d in range(2, 31):
        for k in range(1, 2 * d):
            a = type_A_values(d, k, 8 * d - 1)
            if a != {4 * d + 2}:
                f6_bad += 1
                L(f"  [F6] d={d} k={k}: A<8d = {sorted(a)}")
    L(f"[F6] A-lemma (k>=1: A ∩ [1,8d) == {{4d+2}}), d=2..30 all k: "
               f"{'ALL PASS' if f6_bad == 0 else str(f6_bad) + ' FAIL'}")

    # ---------- F2 ----------
    f2_bad = []
    by_m = defaultdict(lambda: [0, 0])
    for r in rows:
        d, k, m, g9 = r["d"], r["k"], r["m"], r["g9"]
        pool = model_pool(d, k, m, g9)
        model = sorted(v for v in pool if 0 < v <= g9)
        pred = model[7] if len(model) >= 8 else None
        ok = pred == g9
        by_m[min(m, 5)][0 if ok else 1] += 1
        if not ok:
            f2_bad.append((d, k, m, g9, pred))
    L("[F2] mu9 == 8th-smallest of complete model, by m:")
    for m in sorted(by_m):
        p, i = by_m[m]
        L(f"  m={'5+' if m == 5 else m}: ok={p} bad={i}")
    L(f"  TOTAL bad={len(f2_bad)}")
    for x in f2_bad[:20]:
        L(f"  bad: d={x[0]} k={x[1]} m={x[2]} mu9={x[3]} pred={x[4]} "
                   f"gaps={x[5]}")

    # ---------- F3: branch closed forms ----------
    f3_bad = []
    # canonical rows k=m<=d
    def check_form(name, m, form, small):
        thr, exc = small
        for r in rows:
            d, k, mm = r["d"], r["k"], r["m"]
            if k != m or m != mm or k > d:
                continue
            want = exc.get(d, form(d) if d >= thr else None)
            if want is None:
                continue
            if r["g9"] != want:
                f3_bad.append((name, d, r["g9"], want))
    check_form("k0", 0, lambda d: 12 * d + 6,
               (8, {2: 36, 3: 42, 4: 52, 5: 60, 7: 88}))
    check_form("m1", 1, lambda d: 8 * d + 8,
               (5, {2: 26, 3: 28, 4: 38, 6: 54}))
    check_form("m2", 2, lambda d: 8 * d, (4, {3: 28, 5: 42}))
    check_form("m3", 3, lambda d: 8 * d - 16, (9, {4: 24, 5: 30, 6: 36,
                                                   7: 44, 8: 50}))
    check_form("m4", 4, lambda d: 4 * d + 12,
               (9, {4: 36, 5: 30, 8: 48}))
    # kd branch
    for r in rows:
        d, k = r["d"], r["k"]
        if k != d:
            continue
        if d >= 15 or d in (12, 14):
            want = 6 * d + 4
        elif d == 13:
            want = 80
        else:
            want = {2: 32, 3: 30, 4: 36, 5: 40, 6: 42, 7: 44, 8: 48,
                    9: 56, 10: 60, 11: 66}.get(d)
        if want is not None and r["g9"] != want:
            f3_bad.append(("kd", d, r["g9"], want))
    L(f"[F3] branch closed forms (k0/m1/m2/m3/m4/kd, canonical rows): "
               f"{'ALL PASS' if not f3_bad else str(len(f3_bad)) + ' FAIL'}")
    for x in f3_bad[:12]:
        L(f"  {x}")

    # ---------- F4 ----------
    def tau8(m):
        t = sorted(T(m))
        return t[7] if len(t) >= 8 else None
    f4a_bad = 0
    for m in range(6, 60):
        t8 = tau8(m)
        want = 8 * m - 16 if m >= 13 else {6: 60, 7: 48, 8: 56, 9: 60,
                                           10: 64, 11: 70, 12: 84}.get(m)
        if t8 != want:
            f4a_bad += 1
    L(f"[F4a] tau8(m) formula (m=6..59): "
               f"{'ALL PASS' if f4a_bad == 0 else str(f4a_bad) + ' FAIL'}")
    f4_ok = f4_bad = 0
    f4_ex = []
    for r in rows:
        d, k, m, g9 = r["d"], r["k"], r["m"], r["g9"]
        if m < 6 or m >= d:
            continue
        t8 = tau8(m)
        if t8 is None:
            continue
        cond = ((T(2 * d - m) & set(range(1, t8))) <= T(m)
                and (4 * d + 2 >= t8 or 4 * d + 2 in T(m)))
        famvals = ([ga_val(d, m)] if ga_valid(d, m) else []) + \
                  ([gc_val(d, m)] if gc_valid(d, m) else []) + \
                  ([gb_val(d, m)] if gb_valid(d, m) else []) + \
                  ([40] if m == 6 else [])
        fam_ok = all(v >= t8 or v in T(m) for v in famvals)
        if cond and fam_ok:
            if g9 == t8:
                f4_ok += 1
            else:
                f4_bad += 1
                if len(f4_ex) < 6:
                    f4_ex.append(("in-region-mismatch", d, k, m, g9, t8))
        elif g9 == t8:
            f4_bad += 1
            if len(f4_ex) < 6:
                f4_ex.append(("outside-but-eq", d, k, m, g9, t8))
    L(f"[F4] region (T(2d−m) small ⊆ T(m), fam >= tau8): "
               f"mu9==tau8: {f4_ok} OK / {f4_bad} BAD {f4_ex}")

    # ---------- F5: (2m, m) ----------
    f5_ok = f5_bad = 0
    f5_ex = []
    for r in rows:
        d, k = r["d"], r["k"]
        if d % 2 or k != d // 2:
            continue
        m2 = d // 2
        if m2 >= 13:
            want = 8 * m2 - 16
        else:
            want = {2: 32, 3: 36, 4: 48, 5: 50, 6: 50, 7: 44, 8: 52, 9: 60,
                    10: 64, 11: 70, 12: 84}.get(m2)
        if want is None:
            continue
        if r["g9"] == want:
            f5_ok += 1
        else:
            f5_bad += 1
            f5_ex.append((d, k, r["g9"], want))
    L(f"[F5] (2m,m) branch: 8m−16 for m>=13, exceptions m<=12: "
               f"{f5_ok} OK / {f5_bad} BAD {f5_ex}")

    # ---------- F7 ----------
    f7_ok = f7_bad = 0
    for r in rows:
        if r["g9"] == r["g9d7"]:
            f7_ok += 1
        else:
            f7_bad += 1
            L(f"  [F7] d={r['d']} k={r['k']}: {r['g9']} vs {r['g9d7']}")
    L(f"[F7] shallow j=9 (depth7==depth8): {f7_ok}/{f7_ok + f7_bad} "
               f"{'ALL PASS' if f7_bad == 0 else 'FAIL'}")

    # ---------- F8: mu8 model + GA/GB/GC non-interference ----------
    f8_bad = []
    for r in rows:
        d, k, m, g8 = r["d"], r["k"], r["m"], r["g8"]
        pool = model_pool(d, k, m, r["g9"])
        model = sorted(v for v in pool if 0 < v <= g8)
        pred = model[6] if len(model) >= 7 else None
        if pred != g8:
            f8_bad.append((d, k, m, g8, pred))
    L(f"[F8] mu8 == 7th-smallest of complete pool (GA/GB/GC do not "
               f"disturb mu2..mu8 model): {len(rows) - len(f8_bad)}/{len(rows)} "
               f"{'ALL PASS' if not f8_bad else 'FAIL'}")
    for x in f8_bad[:8]:
        L(f"  {x}")

    # ---------- F9 ----------
    f9_ok = f9_bad = f9c_bad = 0
    rowmap = {(r["d"], r["k"]): r for r in rows}
    for d in (2, 3, 4):
        for k in range(0, 2 * d):
            r = rowmap[(d, k)]
            s0 = (d - k) % (2 * d)
            mu1 = norm_of(tuple(candidate(d, s0)))
            sets_ = all_sets_norm_le(d, s0, mu1 + r["g9"])
            incs = {norm_of(X) - mu1 for _, X in sets_ if norm_of(X) > mu1}
            if len(incs) >= 8 and sorted(incs)[7] == r["g9"]:
                f9_ok += 1
            else:
                f9_bad += 1
                L(f"  [F9] d={d} k={k}: 8th != mu9")
            # model containment: model values <= g9 must be in true spectrum
            pool = model_pool(d, k, r["m"], r["g9"])
            for v in pool:
                if 0 < v <= r["g9"] and v not in incs:
                    f9c_bad += 1
                    L(f"  [F9c] d={d} k={k}: model value {v} "
                               f"not in true spectrum")
    L(f"[F9] small-d exhaustive (d=2..4): 8th == mu9: {f9_ok} OK / "
               f"{f9_bad} BAD; model ⊆ spectrum: "
               f"{'ALL PASS' if f9c_bad == 0 else str(f9c_bad) + ' FAIL'}")

    _logf.close()
    print("\n".join(log))


if __name__ == "__main__":
    main()
