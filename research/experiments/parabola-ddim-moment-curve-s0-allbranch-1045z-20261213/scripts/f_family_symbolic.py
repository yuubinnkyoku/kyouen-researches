#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""F 族構成の全称（記号）検証。

各 F 族は window [L, R]（L, R は d のアフィン式）から holes（アフィン式）を
除いた集合 X(d)。以下を「多項式として厳密に」検証する:
  S1: |X| = R - L + 1 - #holes == 2d                （恒等式）
  S2: sum(X) == s0 = d - k（目標レジスタ k はアフィン式）
  S3: norm(X) - norm(W1) == claimed inc（閉形式・アフィン整数和の Faulhaber 展開）
  S4: 構造的妥当性: holes 相異（アフィン等式の解となる d を明示的に除外）・
      holes が window 内・x != y 等の例外 d を列挙。
      ※ 恒等式 S1-S3 は全 d（多項式）で成立するが、X が 2d 相異整数集合として
      実在するのは妥当性条件下のみ。妥当性の悪い d 点は有限個で列挙できる。

多項式演算: 係数は Fraction。要素 t = c0 + c1*d（アフィン）なので
sum(X) は d の多項式（次数 <= 1+1）... window の端点和は Faulhaber で
d の多項式（次数 <= 3）。全て厳密（整数/有理数）演算。
"""
from fractions import Fraction

# ---------- 多項式演算 (係数リスト, 位置 i が d^i) ----------
def padd(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]

def pneg(a):
    return [-x for x in a]

def psub(a, b):
    return padd(a, pneg(b))

def pmul(a, b):
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out

def pconst(c):
    return [Fraction(c)]

def pd():  # 多項式 d
    return [Fraction(0), Fraction(1)]

def pscale(a, s):
    return [x * s for x in a]

def is_zero(a):
    return all(x == 0 for x in a)

def psum(polys):
    out = [Fraction(0)]
    for p in polys:
        out = padd(out, p)
    return out

def pdiv_int(a, n):
    return [x / n for x in a]

def fmt(a):
    terms = []
    for i in range(len(a) - 1, -1, -1):
        c = a[i]
        if c == 0:
            continue
        if i == 0:
            terms.append(f"{c}")
        elif i == 1:
            terms.append(f"{c}*d")
        else:
            terms.append(f"{c}*d^{i}")
    return " + ".join(terms) if terms else "0"

def peval(a, d):
    return sum(c * d ** i for i, c in enumerate(a))

# ---------- アフィン式 a0 + a1*d ----------
def aff_const(c):
    return (Fraction(c), Fraction(0))

def aff_d(coef=1):
    return (Fraction(0), Fraction(coef))

def aff_add(u, v):
    return (u[0] + v[0], u[1] + v[1])

def aff_neg(u):
    return (-u[0], -u[1])

def aff_sum(affs):
    s = (Fraction(0), Fraction(0))
    for u in affs:
        s = aff_add(s, u)
    return s

# シンプルに書き直し: (u0 + u1 d)^2 = u0^2 + 2 u0 u1 d + u1^2 d^2
def aff_sq_simple(u):
    u0, u1 = u
    out = [Fraction(0), Fraction(0), Fraction(0)]
    out[0] = u0 * u0
    out[1] = 2 * u0 * u1
    out[2] = u1 * u1
    while out and out[-1] == 0:
        out.pop()
    if not out:
        out = [Fraction(0)]
    return out

# ---------- 区間 [L, R] の和・二乗和（L, R はアフィン → d の多項式） ----------
def range_sum_poly(L, R):
    # sum_{t=L}^{R} t = (R(R+1) - (L-1)L) / 2
    Lm1 = psub(L, pconst(1))
    return pdiv_int(psub(pmul(R, padd(R, pconst(1))), pmul(Lm1, L)), 2)

def range_sqsum_poly(L, R):
    # sum t^2 = R(R+1)(2R+1)/6 - (L-1)L(2L-1)/6
    Lm1 = psub(L, pconst(1))
    hi = pmul(pmul(R, padd(R, pconst(1))), padd(pscale(R, 2), pconst(1)))
    lo = pmul(pmul(Lm1, L), padd(pscale(Lm1, 2), pconst(1)))
    return pdiv_int(psub(hi, lo), 6)

def range_count_poly(L, R):
    # R - L + 1
    return padd(psub(R, L), pconst(1))

def aff_to_poly(u):
    u0, u1 = u
    return padd(pconst(u0), pmul(pconst(u1), pd()))

# ---------- F 族の定義（アフィン式） ----------
def Wd(c=1):
    return aff_d(c)

def C(c):
    return aff_const(c)

FAMILIES = [
    # (tag, L, R, holes, k_affine, claimed_inc_poly)
    # k は「主レジッド」の k。鏡映 -X は k' = 2d-k に対応（自動）。
    ("F_U1", aff_add(C(-1), Wd(-1)), aff_add(C(1), Wd(1)),
     [Wd(-1), aff_add(C(2), Wd(-1)), aff_add(C(-1), Wd(1))], C(1),
     padd(pscale(pd(), 8), pconst(-2))),
    ("F_U2", aff_add(C(-1), Wd(-1)), aff_add(C(2), Wd(1)),
     [Wd(-1), aff_add(C(2), Wd(-1)), Wd(1), aff_add(C(1), Wd(1))], C(1),
     padd(pscale(pd(), 8), pconst(2))),
    ("F_V1", aff_add(C(-2), Wd(-1)), aff_add(C(1), Wd(1)),
     [aff_add(C(-1), Wd(-1)), Wd(-1), aff_add(C(1), Wd(-1)), Wd(1)], C(2),
     padd(pscale(pd(), 4), pconst(8))),
    ("F_V2", aff_add(C(-1), Wd(-1)), aff_add(C(1), Wd(1)),
     [aff_add(C(1), Wd(-1)), aff_add(C(2), Wd(-1)), Wd(1)], C(3),
     padd(pscale(pd(), 4), pconst(6))),
    ("F_V3", aff_add(C(-2), Wd(-1)), aff_add(C(1), Wd(1)),
     [aff_add(C(-1), Wd(-1)), Wd(-1), aff_add(C(2), Wd(-1)), Wd(1)], C(3),
     padd(pscale(pd(), 4), pconst(10))),
    ("F_m4", aff_add(C(-1), Wd(-1)), aff_add(C(1), Wd(1)),
     [aff_add(C(1), Wd(-1)), aff_add(C(3), Wd(-1)), Wd(1)], C(4),
     padd(pscale(pd(), 4), pconst(8))),
    ("F_m6", aff_add(C(-3), Wd(-1)), Wd(1),
     [aff_add(C(-2), Wd(-1)), aff_add(C(-1), Wd(-1)), aff_add(C(1), Wd(-1)), aff_add(C(2), Wd(-1))], C(6),
     pconst(40)),
]

def norm_W1_poly(k_aff):
    # norm([−d,d]∖{h}) = d(d+1)(2d+1)/3 − (d−k)^2,  h = −d+k
    dd = pd()
    full = pdiv_int(pmul(dd, pmul(padd(dd, pconst(1)), padd(pscale(dd, 2), pconst(1)))), 3)
    dmk = psub(dd, aff_to_poly(k_aff))
    return psub(full, pmul(dmk, dmk))

def s0_poly(k_aff):
    return psub(pd(), aff_to_poly(k_aff))

def check():
    ok = True
    for tag, L, R, holes, k_aff, claimed in FAMILIES:
        Lp, Rp = aff_to_poly(L), aff_to_poly(R)
        holepolys = [aff_to_poly(h) for h in holes]
        # S1: count
        cnt = psub(range_count_poly(Lp, Rp), pconst(len(holes)))
        s1 = is_zero(psub(cnt, pscale(pd(), 2)))
        # S2: sum
        sump = psub(range_sum_poly(Lp, Rp), psum(holepolys))
        s2 = is_zero(psub(sump, s0_poly(k_aff)))
        # S3: norm
        normX = psub(range_sqsum_poly(Lp, Rp), psum([aff_sq_simple(h) for h in holes]))
        inc = psub(normX, norm_W1_poly(k_aff))
        s3 = is_zero(psub(inc, claimed))
        # S4: 妥当性の例外 d（holes 相互等・holes が window 外・x=y 系は集合として意味をなす範囲）
        # アフィン等式の解を列挙（整数解のみが悪い点）
        bad_ds = set()
        for i in range(len(holes)):
            for j in range(i + 1, len(holes)):
                # holes[i] == holes[j]: (u0-v0) + (u1-v1) d = 0
                u, v = holes[i], holes[j]
                c0, c1 = u[0] - v[0], u[1] - v[1]
                if c1 == 0:
                    if c0 == 0:
                        bad_ds.add("ALWAYS-EQUAL")
                else:
                    x = -c0 / c1
                    if x.denominator == 1 and x >= 2:
                        bad_ds.add(int(x))
        print(f"{tag}: S1(count=2d)={s1} S2(sum==s0)={s2} S3(inc==claimed)={s3}")
        if not s3:
            print(f"  inc poly   = {fmt(inc)}")
            print(f"  claimed    = {fmt(claimed)}")
        print(f"  inc(d) = {fmt(claimed)}  | bad hole-collision d: {sorted(bad_ds) if bad_ds else 'none d>=2'}")
        # S4b: holes が window [L,R] 内（全 d>=2）・鏡映レジスタ k'<=2d-1 の自動性
        cont_ok = True
        cont_report = []
        for h in holes:
            # (h - L)(d) >= 0 and (R - h)(d) >= 0 for all d >= 2
            for diff, tag2 in ((aff_add(h, aff_neg(L)), "h>=L"), (aff_add(R, aff_neg(h)), "R>=h")):
                c0, c1 = diff
                # f(d) = c0 + c1*d >= 0 for all d >= 2: affine
                if c1 == 0:
                    good = c0 >= 0
                else:
                    root = -c0 / c1
                    # check at d=2 and monotone: min over d>=2 is at endpoint
                    f2 = c0 + 2 * c1
                    good = (f2 >= 0) and (c1 > 0 or root <= 2 and c0 + 2 * c1 >= 0)
                    if c1 < 0 and root > 2:
                        good = False
                cont_report.append(f"{tag2}@{fmt(aff_to_poly(h))[:20]}:{good}")
                if not good:
                    cont_ok = False
        print(f"  S4b window-containment all d>=2: {cont_ok}")

        if not (s1 and s2 and s3 and cont_ok):
            ok = False
    return ok

if __name__ == "__main__":
    print("F-family symbolic verification (exact polynomial identities in d):")
    print("target registers: F_U1/U2->k=1(m=1), F_V1->k=2, F_V2/V3->k=3, F_m4->k=4, F_m6->k=6 (+mirrors 2d-k)")
    ok = check()
    print("SYMBOLIC ALL PASS" if ok else "SYMBOLIC FAIL")
