#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""系T-gen検証器: 中間分支(4<=m<=d-1)の単一交換6値集合の全称決定。

主結果（K2269鏡映三角形分解（並走出版）に対する増分）:
  1. 安定化閾値 D(m)（sharp・eventual）: m>=13 は D=2m（紙証明）、m=5..12 は機械+紙、m=4 は D=9。
  2. F_m6 は型C(t=3,c=1) 単一交換（multi-exchange 扱いの amend）。
  3. K2269 主張（型C==T(k)・型B==T(2d-k)・系M）の独立実装による交叉検証。

閉形式（K2269のT(x)と値集合として一致・G6で全称確認）:
  型C (hole+左ギャップ・d-自由積構造):
    Ê_C(m) = { 2j(m-c) : 1<=j<=m-1, 0<=c<=j-1, c != m-j }
           = { 2j*m' : 1<=j<=m-1, m-j+1<=m'<=m } \\ { 2j^2 : 2j>=m+1 }
    witness: remove {-d+c, (m-j)-d}, add {m-d, -d-(j-c)}, inc=2j(m-c)（d項完全消去）
  型B (hole+右ギャップ):
    Ê_B(d,m) = { 2q(2d-m-q+t) : 1<=t<=q<=2d-m, 2q != 2d+t-m } == T(2d-m)
    最小値補題: 全型B値 >= 4d-2m
  型A (両側ギャップ): A ∩ [1,8d) = {4d+2}（K2269）

検証:
  G0: μ₂統一則の独立交叉 (min(Ê)==2m, 2<=m<=d, 全d)
  G1: 閉形式Ê == parametric Ê (model_check) d=2..30 全k>=1 (CAP=13d+40)
      + d=2..12 brute-force全交換との直接突合
  G2: 中間分支 4<=m<=d-1 全レジッド d=2..70: 閉形式Êの6最小 == μ表
      (例外はちょうど (8,4)/(8,12) — F_m4=40 がμ₇に入るレジッド)
  G3: 安定化: D(m) 抽出 (m=4..20)。m>=13: D=2m sharp（重複補題+sharpness補題 6m-4∉C(m)）、
      m=5..12: 機械 d<=70 + 紙上界 D*(m)、m=4: D(4)=9 sharp
  G4: 帰属: F_m6 == 型C(t=3,c=1)単一交換 (d=7..70)・F_m4は3-交換 (d=5..70)
  G5: 積構造3方式同値: 積==K2268(t,j)==直接対列挙 (m=1..70)
  G6: K2269交叉検証: (a) T(m)==型C積 (b) T(2d-m)==型B閉形式 (c) 系Mプール6最小==安定形
"""
import os
import sys
import math

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from model_check import type_A_values, type_BC_values
from s0_minnorm_theorem import candidate, norm_of


# --------------------------------------------------------------- 閉形式Ê

def typeC_product(m):
    """Ê_C(m): d-自由積構造。 {2j(m-c)}。"""
    vals = set()
    for j in range(1, m):
        for c in range(0, j):
            if c == m - j:
                continue
            vals.add(2 * j * (m - c))
    return vals


def typeC_tj(m):
    """K2268の(t,j)形式: inc = 2mt+2j(m-t-j), 1<=t<=m-1, 0<=j, 2j<=m-t-1。"""
    vals = set()
    for t in range(1, m):
        for j in range(0, (m - t - 1) // 2 + 1):
            vals.add(2 * m * t + 2 * j * (m - t - j))
    return vals


def typeB_closed(d, m, CAP):
    """Ê_B(d,m) ∩ [1,CAP]。 2q(2d-m-q+t), 1<=t<=q<=2d-m, 2q!=2d+t-m。"""
    Q = 2 * d - m
    vals = set()
    for q in range(1, Q + 1):
        if 2 * q * (Q - q + 1) > CAP:
            continue  # inc は t について増加: t=1 で超えるなら全て超える
        for t in range(1, q + 1):
            inc = 2 * q * (Q - q + t)
            if inc > CAP:
                break
            if 2 * q == 2 * d + t - m:
                continue  # x == y
            vals.add(inc)
    return vals


def typeA_closed(d, m, CAP, bounded=True):
    """Ê_A(d,m) ∩ [1,CAP] (k>=1)。 bounded=False で a,b 全域。"""
    vals = set()
    hi = min(2 * d, math.isqrt(CAP // 2) + 2) if bounded else 2 * d
    for a in range(0, hi + 1):
        if a == m:
            continue
        for b in range(0, hi + 1):
            if b == 2 * d - m or a + b == 2 * d:
                continue
            p = max(a + 1, b + 1)
            while True:
                inc = 2 * p * (2 * d - a - b + p)
                if inc > CAP:
                    break
                if inc > 0:
                    vals.add(inc)
                p += 1
    return vals


def ehat_closed(d, m, CAP, ccache=None):
    """閉形式Ê(d,m) (1<=m<=d, k=m または鏡映 k=2d-m)。"""
    if ccache is not None and m in ccache:
        cv = ccache[m]
    else:
        cv = typeC_product(m)
        if ccache is not None:
            ccache[m] = cv
    vals = set(v for v in cv if v <= CAP)
    vals |= typeB_closed(d, m, CAP)
    vals |= typeA_closed(d, m, CAP)
    return vals


def ehat_param(d, k, CAP):
    return type_A_values(d, k, CAP) | type_BC_values(d, k, CAP)


def brute_ehat(d, s0, CAP):
    """全単一2-交換の直接列挙 (T1と同じ方法・独立実装)。"""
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


# --------------------------------------------------------------- μ表

def load_mu_table(path50, path70):
    table = {}
    with open(path50) as f:
        header = f.readline().split("\t")
        assert header[:2] == ["d", "k"], header
        for line in f:
            p = line.rstrip("\n").split("\t")
            if not p or not p[0]:
                continue
            d, k = int(p[0]), int(p[1])
            table[(d, k)] = tuple(int(x) for x in p[2:8])
    with open(path70) as f:
        header = f.readline().split("\t")
        assert header[:4] == ["d", "k", "m", "s0"], header
        for line in f:
            p = line.rstrip("\n").split("\t")
            if not p or not p[0]:
                continue
            d, k = int(p[0]), int(p[1])
            table[(d, k)] = tuple(int(x) for x in p[4:10])
    return table


# --------------------------------------------------------------- main

def main():
    dmax_identity = 30
    dmax_table = 70
    CAPM = lambda d: 13 * d + 40
    mu_path50 = os.path.join(os.path.dirname(HERE), "mu67_spectrum.tsv")
    mu_path70 = os.path.join(os.path.dirname(HERE), "mu_allbranch_d70_ext51_70.tsv")
    table = load_mu_table(mu_path50, mu_path70)
    errs = []
    log = []
    ccache = {}

    # G0: μ₂統一則の独立交叉
    g0 = 0
    for d in range(2, dmax_table + 1):
        for m in range(2, d + 1):
            e = ehat_closed(d, m, CAPM(d), ccache)
            if min(e) != 2 * m:
                g0 += 1
                if g0 <= 5:
                    errs.append(f"G0 (d={d},m={m}): min(Ehat)={min(e)} != {2*m}")
    log.append(f"[G0] mu2 unified law cross-check (closed-form min(Ehat)==2m, "
               f"2<=m<=d, d=2..{dmax_table}): violations={g0}")

    # G1: 閉形式 == parametric (d=2..30 全 k>=1) + bounded==full + brute交叉
    g1a = g1b = g1c = 0
    for d in range(2, dmax_identity + 1):
        CAP = CAPM(d)
        for k in range(1, 2 * d):
            m = min(k, 2 * d - k)
            par = ehat_param(d, k, CAP)
            clo = ehat_closed(d, m, CAP, ccache)
            if par != clo:
                g1a += 1
                if g1a <= 8:
                    errs.append(f"G1 d={d} k={k}: parametric-closed diff: "
                                f"only-par={sorted(par-clo)[:5]} only-closed={sorted(clo-par)[:5]}")
        # bounded typeA == full typeA (代表の妥当性)
        for m in range(1, d + 1):
            b = typeA_closed(d, m, CAP, bounded=True)
            f_ = typeA_closed(d, m, CAP, bounded=False)
            if b != f_:
                g1b += 1
                if g1b <= 5:
                    errs.append(f"G1-bound d={d} m={m}: bounded-full diff: "
                                f"only-full={sorted(f_-b)[:5]} only-bounded={sorted(b-f_)[:5]}")
    for d in range(2, 13):
        CAP = CAPM(d)
        for k in range(1, 2 * d):
            m = min(k, 2 * d - k)
            s0 = (d - k) % (2 * d)
            bru = brute_ehat(d, s0, CAP)
            clo = ehat_closed(d, m, CAP, ccache)
            if bru != clo:
                g1c += 1
                if g1c <= 8:
                    errs.append(f"G1-brute d={d} k={k}: brute-closed diff")
    log.append(f"[G1] closed-form Ehat == parametric Ehat, d=2..{dmax_identity} all k>=1 "
               f"({sum(2*d-1 for d in range(2,dmax_identity+1))} registers): diffs={g1a}; "
               f"bounded==full typeA: diffs={g1b}; brute-force cross d=2..12: diffs={g1c}")

    # G2: 中間分支 4<=m<=d-1: 閉形式Ê 6最小 == μ表 (d=2..70)
    g2 = 0
    exceptions = []
    nreg = 0
    for d in range(2, dmax_table + 1):
        CAP = CAPM(d)
        for m in range(4, d):
            nreg += 1
            e = ehat_closed(d, m, CAP, ccache)
            six = sorted(e)[:6]
            for k in (m, 2 * d - m):
                mus = table[(d, k)]
                if six != list(mus):
                    g2 += 1
                    if (d, m) not in [(8, 4)]:
                        exceptions.append((d, k, six, mus))
                    if len(exceptions) <= 10:
                        errs.append(f"G2 (d={d},k={k}): six={six} mus={mus}")
    log.append(f"[G2] intermediate registers 4<=m<=d-1, d=2..{dmax_table} "
               f"({nreg} (d,m) pairs, both k): 6-smallest closed-form Ehat == mu table: "
               f"mismatches={g2} (expected exactly 2: (8,4),(8,12)); "
               f"unexpected={sorted(set((dd,kk) for dd,kk,_,_ in exceptions))}")

    # G3: 安定化
    g3 = 0
    Dvals = {}
    rows = ["m\tC6(m)\tD(m)\tstabilized-form"]
    for m in range(4, 21):
        cv = typeC_product(m)
        c6 = sorted(cv)[:6]
        if m >= 13:
            expect = [2 * m, 4 * m - 4, 4 * m, 6 * m - 12, 6 * m - 6, 6 * m]
            if c6 != expect:
                g3 += 1
                errs.append(f"G3 m={m}: C6={c6} != general form {expect}")
        # 鋭い閾値 D(m): 全 d>=D で 6最小 == 安定形
        if m == 4:
            def stable(d):
                e = ehat_closed(d, 4, CAPM(d), ccache)
                return sorted(e)[:6] == sorted({8, 12, 16, 24, 4 * d - 8, 4 * d + 2})
            form = "{8,12,16,24,4d-8,4d+2}"
        else:
            def stable(d):
                e = ehat_closed(d, m, CAPM(d), ccache)
                return sorted(e)[:6] == c6
            form = ",".join(str(v) for v in c6)
        D = None
        for dstart in range(m + 1, dmax_table + 1):
            if all(stable(dd) for dd in range(dstart, dmax_table + 1)):
                D = dstart
                break
        if D is None:
            g3 += 1
            errs.append(f"G3 m={m}: no stabilization threshold found in d<={dmax_table}")
            D = -1
        # --- 安定化の全称構成の機械検証 ---
        if m == 4:
            # sharp D(4)=9: d=9 で安定形、d=8 で 4d-8=24 が C(4) の重複となり 6番目が 44 に変わる
            if D != 9:
                g3 += 1
                errs.append(f"G3 m=4: sharp D(4)={D} != 9")
        elif m >= 13:
            # 紙証明: D(m)=2m sharp。
            # (安定) d>=2m: 4d-2m = 2*2*(d-m) ∈ C(m) (j+m' = d-m+2 >= m+1) 重複なので無害、
            #   4d+2 > 6m, q=2: 8d-4m-4 >= 12m-4 > 6m (m>2)、q>=3/コーナーも >= 4d-2m >= 6m。
            # (sharp) d=2m-1: 4d-2m = 6m-4 < 6m かつ 6m-4 ∉ C(m) (m>=13) が侵入者。
            if D != 2 * m:
                g3 += 1
                errs.append(f"G3 m={m}: sharp D(m)={D} != 2m={2*m}")
            # 重複補題: d>=2m で 4d-2m は無害 (d=2m なら =6m ∈ C(m) 重複、d>2m なら >6m)
            for dd in range(2 * m, dmax_table + 1):
                v = 4 * dd - 2 * m
                if v <= c6[5] and v not in cv:
                    g3 += 1
                    errs.append(f"G3 m={m}: dup lemma fails at d={dd}: 4d-2m={v} <= c6[5] and ∉ C(m)")
                    break
            # sharpness 補題: 6m-4 ∉ C(m) for m >= 13
            if (6 * m - 4) in cv:
                g3 += 1
                errs.append(f"G3 m={m}: sharpness lemma fails: 6m-4={6*m-4} ∈ C(m)")
        else:
            # m=5..12: 機械は d<=70 をカバー。d>70 は紙上界 D*(m) で安定を保証:
            #   type B q=1/コーナー: 4d-2m > c6[5] ⟺ d >= m + ceil((c6[5]+1)/4)
            #   type A: 4d+2 > c6[5] ⟺ d >= ceil((c6[5]-1)/4)
            #   type B q=2: 8d-4m-4 > c6[5] ⟺ d >= ceil((c6[5]+4m+5)/8)
            c6fifth = c6[5]
            Dstar = max(m + 1,
                        m + (c6fifth + 4) // 4,          # m + ceil((c6[5]+1)/4)
                        (c6fifth + 2) // 4 + 1,           # ceil((c6[5]-1)/4) 安全側
                        (c6fifth + 4 * m + 12) // 8)      # ceil((c6[5]+4m+5)/8) 安全側
            if Dstar > dmax_table:
                g3 += 1
                errs.append(f"G3 m={m}: paper bound D*(m)={Dstar} > dmax={dmax_table}")
            if D > Dstar:
                g3 += 1
                errs.append(f"G3 m={m}: machine D(m)={D} > paper bound D*(m)={Dstar} (inconsistent)")
        Dvals[m] = D
        rows.append(f"{m}\t{form}\t{D}\t{'d-dependent' if m == 4 else 'd-free'}")
    log.append(f"[G3] stabilization errors={g3}; sharp D(m): D(4)={Dvals.get(4)}, "
               f"D(5..12)={','.join(str(Dvals.get(mm, -1)) for mm in range(5, 13))} "
               f"(machine d<={dmax_table} + paper D* for d>{dmax_table}), "
               f"D(m)=2m for m>=13 (paper: dup lemma 4d-2m=2*2*(d-m)∈C(m), sharpness 6m-4∉C(m)); "
               f"see typeC_tables.tsv")
    with open(os.path.join(os.path.dirname(HERE), "output", "typeC_tables.tsv"), "w") as f:
        f.write("\n".join(rows) + "\n")

    # G4: 帰属の厳密化
    g4 = 0
    for d in range(7, dmax_table + 1):
        # F_m6 (K2264 m=6固有族) == 型C (t=3, c=1) 単一交換
        h = 6 - d
        Xf = set(range(-d - 3, d + 1)) - {-d - 2, -d - 1, -d + 1, -d + 2}
        Xc = (set(range(-d, d + 1)) - {h} - {-d + 1, -d + 2}) | {h, -d - 3}
        if Xf != Xc or len(Xf) != 2 * d or sum(Xf) != d - 6:
            g4 += 1
            errs.append(f"G4 F_m6 d={d}: set identity failed")
        if norm_of(tuple(Xf)) - norm_of(tuple(candidate(d, d - 6))) != 40:
            g4 += 1
            errs.append(f"G4 F_m6 d={d}: inc != 40")
        if 40 not in typeC_product(6):
            g4 += 1
            errs.append("G4: 40 not in C(6)")
    for d in range(5, dmax_table + 1):
        # F_m4 は 3-交換
        h = 4 - d
        X = set(range(-d - 1, d + 2)) - {-d + 1, -d + 3, d}
        W1 = set(candidate(d, d - 4))
        if len(X - W1) != 3 or sum(X) != d - 4 or len(X) != 2 * d:
            g4 += 1
            errs.append(f"G4 F_m4 d={d}: not a 3-exchange")
    # (8,4): 40 ∉ Ê, μ₇ = 40 (F_m4)
    e84 = ehat_closed(8, 4, CAPM(8), ccache)
    if 40 in e84:
        g4 += 1
        errs.append("G4 (8,4): 40 unexpectedly in Ehat")
    if table[(8, 4)][5] != 40 or table[(8, 12)][5] != 40:
        g4 += 1
        errs.append("G4: mu7(8,4)/(8,12) != 40")
    # (4,4) kd sporadic: 28 ∉ Ê(4,4), μ₇ = 28
    e44 = ehat_closed(4, 4, CAPM(4), ccache)
    if 28 in e44 or table[(4, 4)][5] != 28:
        g4 += 1
        errs.append("G4 (4,4): sporadic 28 attribution failed")
    log.append(f"[G4] attribution: F_m6 == typeC(t=3,c=1) single exchange d=7..{dmax_table} "
               f"(set-identity+inc40 OK); F_m4 is a 3-exchange d=5..{dmax_table}; "
               f"(8,4)/(8,12): 40 not in Ehat, mu7=40=F_m4; (4,4): 28 not in Ehat, mu7=28 sporadic; "
               f"errors={g4}")

    # G5: 積構造の同値性 (product == (t,j) == 直接ペア列挙)
    g5 = 0
    for m in range(1, dmax_table + 1):
        p1 = typeC_product(m)
        p2 = typeC_tj(m)
        if p1 != p2:
            g5 += 1
            errs.append(f"G5 m={m}: product != tj form")
        # 直接ペア列挙 (d = m+1 と d = 2m+1 の2点で)
        for d in (m + 1, 2 * m + 1):
            occ = lambda x: -d <= x <= d and x != m - d
            direct = set()
            for t in range(1, m):
                s = m - 2 * d - t
                for x in range(-d, d + 1):
                    if not occ(x):
                        continue
                    y = s - x
                    if y <= x or not occ(y):
                        continue
                    inc = (m - d) ** 2 + (d + t) ** 2 - x * x - y * y
                    if inc > 0:
                        direct.add(inc)
            if direct != p1:
                g5 += 1
                errs.append(f"G5 m={m} d={d}: direct enumeration != product form")
    log.append(f"[G5] product structure equivalence: product==tj==direct-pair-enumeration, "
               f"m=1..{dmax_table} (direct at d=m+1 and d=2m+1): violations={g5}")

    # G6: K2269鏡映三角形分解（並走出版・独立実装による交叉検証）
    # T(x) := {2sr : 1<=s<r<=x, s+r>x}（d-自由）。主張:
    #   型C == T(k)、型B == T(2d-k)、A∩[1,8d)={4d+2}、
    #   系M: 5<=m<=d で μ₂..μ₇ == 6最小distinct of T(m)∪T(2d−m)∪{4d+2}
    def Tset(x):
        vals = set()
        for s in range(1, x + 1):
            for r in range(s + 1, x + 1):
                if s + r > x:
                    vals.add(2 * s * r)
        return vals

    g6 = 0
    tcache = {}
    # (a) T(m) == 型C積構造、m=2..70（K2269の型C主張の独立確認）
    for m in range(2, dmax_table + 1):
        tcache[m] = Tset(m)
        if tcache[m] != typeC_product(m):
            g6 += 1
            errs.append(f"G6 m={m}: T(m) != typeC product")
    # (b) T(2d−m) ∩ [1,CAP] == 型B閉形式、中間分支全レジッド d=2..70
    nb = 0
    for d in range(2, dmax_table + 1):
        for m in range(1, d + 1):
            q = 2 * d - m
            if q not in tcache:
                tcache[q] = Tset(q)
            CAP = CAPM(d)
            tb = set(v for v in tcache[q] if v <= CAP)
            bb = typeB_closed(d, m, CAP)
            if tb != bb:
                g6 += 1
                errs.append(f"G6 (d={d},m={m}): T(2d-m)∩CAP != typeB closed")
            nb += 1
    # (c) 系Mプールの6最小 == 安定化定理の安定形（d >= D(m)）、m=4..20
    #     （K2269系Mと本キットのD(m)閾値の整合; m=4はF_m4があるためd>=9でÊ側のみ）
    Dtab = {4: 9, 5: 13, 6: 12, 7: 14, 8: 11, 9: 18, 10: 19, 11: 22, 12: 24}
    nc = 0
    for m in range(4, 21):
        Dm = Dtab.get(m, 2 * m if m >= 13 else None)
        if Dm is None:
            continue
        for d in range(Dm, dmax_table + 1):
            q = 2 * d - m
            if q not in tcache:
                tcache[q] = Tset(q)
            pool = tcache[m] | tcache[q] | {4 * d + 2}
            six = sorted(pool)[:6]
            if m == 4:
                expect = sorted({8, 12, 16, 24, 4 * d - 8, 4 * d + 2})
            elif m >= 13:
                expect = [2 * m, 4 * m - 4, 4 * m, 6 * m - 12, 6 * m - 6, 6 * m]
            else:
                expect = sorted(typeC_product(m))[:6]
            if six != expect:
                g6 += 1
                errs.append(f"G6 m={m} d={d}: corollary-M pool 6-smallest {six} != stabilized {expect}")
            nc += 1
    log.append(f"[G6] K2269 mirror-triangle cross-validation (independent T(x) implementation): "
               f"(a) T(m)==typeC product m=2..{dmax_table}; (b) T(2d-m)==typeB closed on {nb} registers; "
               f"(c) corollary-M pool 6-smallest == stabilized form on {nc} (m,d) pairs with d>=D(m): violations={g6}")

    for line in log:
        print(line)
    if errs:
        print(f"\n{len(errs)} ERRORS (first 40):")
        for e in errs[:40]:
            print(" ", e)
    # G2 の (8,4)/(8,12) は予想済み例外: F_m4 (3-交換, inc=40) が Ê の外で μ7 を埋める (G4 で帰属確認済み)
    unexpected = [e for e in errs if not (e.startswith("G2 (d=8,k=4)") or e.startswith("G2 (d=8,k=12)"))]
    if unexpected:
        print(f"\n{len(unexpected)} UNEXPECTED ERRORS:")
        for e in unexpected[:40]:
            print(" ", e)
    ok = not unexpected
    print(f"genbranch_check: {'ALL PASS' if ok else 'FAIL'} "
          f"({len(errs)} errors, {len(unexpected)} unexpected; "
          f"{len(errs)-len(unexpected)} expected G2 exceptions (8,4)/(8,12) -> F_m4 attribution)")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
