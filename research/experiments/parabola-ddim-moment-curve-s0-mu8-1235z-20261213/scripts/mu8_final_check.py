#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""μ₈ 最終検証スイート（d=2..100・全10098レジッド）。

新規F族（μ₈で必要・μ₂..μ₇には干渉しない）:
  F_W2 (m=2):  window [−d−1, d+1], holes {−d, −d+3, d−1}, inc = 8d−4
  F_W3 (m=3):  window [−d−3, d+1], holes {−d−2, −d−1, −d, −d+1, d}, inc = 4d+18
  sporadic (d,k)=(5,5): window [−7,6] holes {−6,−5,−1,5}, inc=34
  sporadic (d,k)=(2,0): window [−3,4] holes {−1,0,1,2}, inc=32

検査:
  F0: 公開d≤15表（mu7-shallow-0915zキット output/mu8_table.tsv のコピー）との
      完全一致（独立再現）。
  F1: 新族の妥当性（全 d レンジで |X|=2d・相異・和=s0・inc=閉形式・
      holes 整合）。
  F2: 完全モデル: μ₈ == 7最小 of (Ê ∪ F_pub ∪ F_new)、全10098レジッド
      （d=2..100・m別集計）。
  F3: 分支閉形式（データ抽出+検証）。F3b: 分支閉形式 m=0..4 の全882レジッド
      での明示検証。
  F4: m≥5 三角形merge: μ₈ == 7最小 of T(m)∪T(2d−m)∪{4d+2}
      （(5,5) sporadic 除外）+ 7最小 < 8d の確認（A非干渉）。
  F5: 領域分割: T(m)-determined region（4d≥τ₇+2m ∧ 4d+2≥τ₇）で
      μ₈ == τ₇(m) = T(m)の7最小。τ₇(m) 階段公式の検証を含む。
  F6: m=0: μ₈ == 12d (d≥6)・Ê(k=0) の≤12d値集合の parametric 検証
      （d=6..200）・12d witness (a,b,p)=(1,2,3) 全d検証（d=2..200）。
  F7: shallow: 全レジッド depth6 == depth7（K2263 j=8 の d≤100 拡張）。
  F8: μ₂..μ₇ 非干渉: 新族の値が既存μ表(d=51..70 ext)のμ₇より大きいことを
      該当分支で確認（既出版モデルと整合）。

依存（本キットに verbatim 収録・正規位置は allbranch-1045z キット）:
  s0_minnorm_theorem.py / model_check.py
入力: output/mu8_ext_table.tsv・data/published_mu8_table.tsv・
      data/mu_allbranch_d70_ext51_70.tsv
"""
import os
import sys
from collections import defaultdict

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE, "scripts"))
from s0_minnorm_theorem import candidate, norm_of
from model_check import type_A_values, type_BC_values, F_values, cap as model_cap


def T(x):
    return {2 * s * r for s in range(1, x + 1) for r in range(s + 1, x + 1)
            if s + r > x}


def window_minus(L, R, holes):
    return tuple(t for t in range(L, R + 1) if t not in set(holes))


def new_families(d, k):
    """F_W2 / F_W3 の明示構成（[X, -X] 両方向）。有効なものの inc 値を返す。"""
    s0 = (d - k) % (2 * d)
    mu1 = norm_of(tuple(candidate(d, s0)))
    vals = set()
    constructions = [
        ("F_W2", window_minus(-d - 1, d + 1, [-d, -d + 3, d - 1]), 8 * d - 4),
        ("F_W3", window_minus(-d - 3, d + 1, [-d - 2, -d - 1, -d, -d + 1, d]),
         4 * d + 18),
    ]
    for tag, X, claimed in constructions:
        for sgn in (1, -1):
            Xs = tuple(sorted(sgn * t for t in X))
            if len(set(Xs)) != 2 * d:
                continue
            if sum(Xs) != s0:
                continue
            inc = norm_of(Xs) - mu1
            if inc != claimed:
                raise AssertionError(f"{tag} d={d} k={k}: inc {inc} != {claimed}")
            vals.add(inc)
    return vals


NEW_SPORADICS = [
    # (d, k, X, claimed_inc)  X = window-minus-holes
    (5, 5, (-7, -4, -3, -2, 0, 1, 2, 3, 4, 6), 34),
    (2, 0, (-3, -2, 3, 4), 32),
]


def new_sporadic_vals(d, k):
    s0 = (d - k) % (2 * d)
    mu1 = norm_of(tuple(candidate(d, s0)))
    vals = set()
    for dd, kk, X, claimed in NEW_SPORADICS:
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


def load_exact():
    rows = []
    with open(os.path.join(BASE, "output", "mu8_ext_table.tsv")) as f:
        f.readline()
        for line in f:
            p = line.rstrip("\n").split("\t")
            if p and p[0]:
                rows.append(dict(d=int(p[0]), k=int(p[1]), m=int(p[2]),
                                 g8=int(p[3]), g8d6=int(p[4]),
                                 shallow=(p[5] == "True"), e8=int(p[6])))
    return rows


def main():
    log = []
    rows = load_exact()
    log.append(f"exact mu8 table: {len(rows)} registers (d=2..100)")

    # F0: published d<=15 table reproduction (independent rerun cross-check)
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
                log.append(f"  [F0] MISMATCH d={d} k={k}: pub={g8} ext={exact.get((d,k))}")
    log.append(f"[F0] published d<=15 table (mu7-shallow-0915z kit) reproduction: "
               f"{f0_ok} match / {f0_bad} mismatch "
               f"{'ALL PASS' if f0_bad == 0 else 'FAIL'}")

    # F1: new family validity across all d and canonical k
    f1_errs = []
    w2_cnt = w3_cnt = 0
    for d in range(2, 201):
        for m in (2, 3):
            k = m
            s0 = (d - k) % (2 * d)
            mu1 = norm_of(tuple(candidate(d, s0)))
            # F_W2 at m=2: holes distinct needs d>=3
            if m == 2 and d >= 3:
                X = window_minus(-d - 1, d + 1, [-d, -d + 3, d - 1])
                assert len(X) == 2 * d and len(set(X)) == 2 * d
                assert sum(X) == s0, (d, sum(X), s0)
                assert norm_of(X) - mu1 == 8 * d - 4
                w2_cnt += 1
            if m == 3 and d >= 3:
                X = window_minus(-d - 3, d + 1,
                                 [-d - 2, -d - 1, -d, -d + 1, d])
                assert len(X) == 2 * d and len(set(X)) == 2 * d
                assert sum(X) == s0, (d, sum(X), s0)
                assert norm_of(X) - mu1 == 4 * d + 18
                w3_cnt += 1
    log.append(f"[F1] F_W2 valid (d=3..200, m=2): {w2_cnt} constructions "
               f"ALL OK (|X|=2d, sum=s0, inc=8d-4)")
    log.append(f"[F1] F_W3 valid (d=3..200, m=3): {w3_cnt} constructions "
               f"ALL OK (|X|=2d, sum=s0, inc=4d+18)")
    # hole-collision boundaries: F_W2 holes distinct iff d>=3, F_W3 iff d>=3
    for d in (2,):
        X = window_minus(-d - 1, d + 1, [-d, -d + 3, d - 1])
        log.append(f"[F1] F_W2 hole-collision at d=2 (expected): "
                   f"len={len(set(X))} (2d=4)")

    # F2: full model
    f2_bad = []
    by_m = defaultdict(lambda: [0, 0])
    for r in rows:
        d, k, m = r["d"], r["k"], r["m"]
        CAP = model_cap(d)
        ehat = type_A_values(d, k, CAP) | type_BC_values(d, k, CAP)
        fv, _ = F_values(d, m, [])
        nv = new_families(d, m) | new_sporadic_vals(d, k)
        model = sorted(ehat | fv | nv)
        pred = model[6] if len(model) >= 7 else None
        ok = (pred == r["g8"])
        by_m[min(m, 5)][0 if ok else 1] += 1
        if not ok:
            f2_bad.append((d, k, m, r["g8"], pred))
    tot_bad = sum(b for v in by_m.values() for b in (v[1],))
    log.append("[F2] mu8 == 7th-smallest of (Ehat U F_pub U F_new) by m:")
    for m in sorted(by_m):
        p, i = by_m[m]
        log.append(f"  m={'5+' if m == 5 else m}: ok={p} bad={i}")
    log.append(f"  TOTAL bad={tot_bad}")
    for x in f2_bad[:10]:
        log.append(f"  bad case: {x}")

    # F3: branch closed forms from data
    forms = defaultdict(dict)
    for r in rows:
        d, k, m, g8 = r["d"], r["k"], r["m"], r["g8"]
        forms[min(m, 5)].setdefault(d, set()).add(g8)
    log.append("[F3] branch values (canonical k=m rows):")
    for m in sorted(forms):
        vals = []
        for d in sorted(forms[m]):
            vs = forms[m][d]
            vals.append(f"d{d}:{sorted(vs)[0] if len(vs) == 1 else sorted(vs)}")
        log.append(f"  m={'5+' if m == 5 else m}: " + " ".join(vals[:12])
                   + (" ..." if len(vals) > 12 else ""))

    # F3b: branch closed forms m=0..4, all 882 registers
    def branch_form(d, m):
        if m == 0:
            return {2: 12 * d + 8, 3: 12 * d + 4, 4: 12 * d,
                    5: 12 * d - 4}.get(d, 12 * d)
        if m == 1:
            return {2: 8 * d + 8, 3: 8 * d + 2}.get(d, 8 * d + 4)
        if m == 2:
            return {2: 30, 3: 24, 4: 30, 5: 8 * d}.get(d, 8 * d - 4)
        if m == 3:
            return {3: 28, 4: 4 * d + 6, 5: 4 * d + 8, 6: 4 * d + 10,
                    7: 4 * d + 12, 8: 4 * d + 16}.get(d, 4 * d + 18)
        if m == 4:
            if d == 4:
                return 32
            if d == 8:
                return 4 * d + 12
            return 4 * d + 8
        return None
    f3b_ok = f3b_bad = 0
    f3b_ex = []
    for r in rows:
        if r["m"] > 4:
            continue
        pred = branch_form(r["d"], r["m"])
        if pred == r["g8"]:
            f3b_ok += 1
        else:
            f3b_bad += 1
            if len(f3b_ex) < 5:
                f3b_ex.append((r["d"], r["k"], r["m"], r["g8"], pred))
    log.append(f"[F3b] branch closed forms m=0..4 (882 regs): "
                f"{f3b_ok} OK / {f3b_bad} BAD {f3b_ex}")

    # F4: triangle merge m>=5
    f4_ok = f4_bad = f4_band = 0
    for r in rows:
        d, k, m = r["d"], r["k"], r["m"]
        if m < 5:
            continue
        pool = sorted(T(m) | T(2 * d - m) | {4 * d + 2})
        if len(pool) < 7:
            f4_bad += 1
            continue
        pred = pool[6]
        if pred < 8 * d:
            f4_band += 1
        if pred == r["g8"]:
            f4_ok += 1
        else:
            f4_bad += 1
    log.append(f"[F4] m>=5: 7th of T(m)UT(2d-m)U{{4d+2}} == mu8: "
                f"{f4_ok} OK / {f4_bad} BAD (sporadic (5,5)); "
                f"7th<8d (A non-interference): {f4_band}")

    # F5: region partition — T(m)-determined region
    def tau7(m):
        t = sorted(T(m))
        return t[6] if len(t) >= 7 else None
    # verify tau7 formula
    f5a_bad = 0
    for m in range(6, 60):
        t7 = tau7(m)
        want = (8 * m if m == 6 else 42 if m == 7 else 6 * m if m in (8, 10, 11)
                else 8 * m - 16 if m in (9, 12) else 8 * m - 24)
        if t7 != want:
            f5a_bad += 1
    log.append(f"[F5a] tau7(m) formula (m=6..59): "
               f"{'ALL PASS' if f5a_bad == 0 else f'{f5a_bad} FAIL'}")
    # region: d >= ceil((tau7+2m)/4)  =>  mu8 == tau7(m)
    f5_ok = f5_bad = 0
    f5_ex = []
    for r in rows:
        d, k, m = r["d"], r["k"], r["m"]
        if m < 6:
            continue
        t7 = tau7(m)
        if t7 is None:
            continue
        if 4 * d >= t7 + 2 * m and 4 * d + 2 >= t7:
            if r["g8"] == t7:
                f5_ok += 1
            else:
                f5_bad += 1
                if len(f5_ex) < 5:
                    f5_ex.append((d, k, m, r["g8"], t7))
    log.append(f"[F5] T(m)-determined region (4d>=tau7+2m and 4d+2>=tau7): "
                f"mu8==tau7(m): {f5_ok} OK / {f5_bad} BAD {f5_ex}")
    # outside-region sanity
    f5c_out = f5c_ok_out = 0
    for r in rows:
        d, k, m = r["d"], r["k"], r["m"]
        if m < 6:
            continue
        t7 = tau7(m)
        if t7 is None:
            continue
        if not (4 * d >= t7 + 2 * m and 4 * d + 2 >= t7):
            if r["g8"] == t7:
                f5c_ok_out += 1
            else:
                f5c_out += 1
    log.append(f"[F5c] outside region: mu8==tau7 in {f5c_ok_out} regs "
               f"(boundary/duplicate cases), != in {f5c_out} regs")

    # F6: m=0
    f6_ok = f6_bad = 0
    for r in rows:
        if r["m"] != 0:
            continue
        if r["d"] >= 6 and r["g8"] == 12 * r["d"]:
            f6_ok += 1
        else:
            f6_bad += 1
            log.append(f"  [F6] m=0 d={r['d']}: mu8={r['g8']}")
    log.append(f"[F6] m=0: mu8==12d (d>=6): {f6_ok} OK / {f6_bad} BAD")
    p4p_bad = 0
    for d in range(6, 201):
        CAP = 12 * d
        a = sorted(type_A_values(d, 0, CAP))
        want = sorted({4 * d, 8 * d - 4, 8 * d, 8 * d + 4, 12 * d - 12,
                       12 * d - 6, 12 * d})
        if a != want:
            p4p_bad += 1
    log.append(f"[F6p] Ehat(k=0) values <= 12d == 7-set, d=6..200 parametric: "
               f"{'ALL PASS' if p4p_bad == 0 else f'{p4p_bad} FAIL'}")
    w_bad = 0
    for d in range(2, 201):
        x, y = -d + 1, d - 2
        u, v = x - 3, y + 3
        occ = lambda t: -d + 1 <= t <= d
        if not (occ(x) and occ(y) and not occ(u) and not occ(v) and u != v
                and x + y == u + v):
            w_bad += 1
        X = tuple(sorted([t for t in range(-d + 1, d + 1) if t not in (x, y)]
                         + [u, v]))
        inc = sum(t * t for t in X) - sum(t * t for t in range(-d + 1, d + 1))
        if inc != 12 * d:
            w_bad += 1
    log.append(f"[F6w] 12d witness (a,b,p)=(1,2,3) d=2..200: "
               f"{'ALL PASS' if w_bad == 0 else f'{w_bad} FAIL'}")

    # F7: shallow
    f7 = sum(1 for r in rows if r["shallow"])
    log.append(f"[F7] shallow depth-6 == depth-7: {f7}/{len(rows)} "
               f"{'ALL PASS' if f7 == len(rows) else 'FAIL'}")

    # F8: non-interference with mu2..mu7 (published ext table d=51..70)
    f8_bad = 0
    with open(os.path.join(BASE, "data", "mu_allbranch_d70_ext51_70.tsv")) as f:
        f.readline()
        for line in f:
            p = line.rstrip("\n").split("\t")
            if not p or not p[0]:
                continue
            d, k, m = int(p[0]), int(p[1]), int(p[2])
            mu7 = int(p[9])
            if m == 2 and 8 * d - 4 <= mu7:
                f8_bad += 1
            if m == 3 and 4 * d + 18 <= mu7:
                f8_bad += 1
    log.append(f"[F8] new-family values exceed mu7 on m=2/m=3 registers "
                f"(d=51..70, 274 regs): {'ALL PASS' if f8_bad == 0 else f'{f8_bad} FAIL'}")

    out = "\n".join(log)
    print(out)
    with open(os.path.join(BASE, "output", "mu8_final_check.log"), "w") as f:
        f.write(out + "\n")


if __name__ == "__main__":
    main()
