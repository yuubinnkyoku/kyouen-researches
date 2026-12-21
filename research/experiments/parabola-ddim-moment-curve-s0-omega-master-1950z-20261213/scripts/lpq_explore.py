#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Exploration: L'(p) and Q(c) family values vs known value sets across m.

L'(p): remove {A+1, H-1, B-p+1}, add {A-p, H, B+1}
       inc = (A-p)^2 + H^2 + (B+1)^2 - (A+1)^2 - (H-1)^2 - (B-p+1)^2
       rel (A=0, H=m, B=4m):  = p^2 + m^2 + (4m+1)^2 - 1 - (m-1)^2 - (4m-p+1)^2
Q(c):  remove {A, H+c, B-c},  add {A-1, H, B+1}
       inc = (A-1)^2 + H^2 + (B+1)^2 - A^2 - (H+c)^2 - (B-c)^2
       rel: = 1 + m^2 + (4m+1)^2 - (m+c)^2 - (4m-c)^2
Questions:
  E1: closed forms (sympy-free hand expansion check via Fraction on samples)
  E2: at which m in a range are L'(2)=18m+2 and Q(2)=20m-6 dups of
      E/M/F/JK/LMN values (i.e. NOT new)?  -> explains m=58 specificity
  E3: which L'/Q values below cap 20m are non-dup at each sample m
"""
import sys
from fractions import Fraction

sys.path.insert(0, ".")
from s0_minnorm_theorem import candidate, norm_of
from d2m_deep_model import model_values, T_set
from d2m_deep_census import census
from family_coverage import family_values
from jk_family_check import jk_values
from lmn_family_check import lmn_values


def lp_val(m, p):
    return p * p + m * m + (4 * m + 1) ** 2 - 1 - (m - 1) ** 2 - (4 * m - p + 1) ** 2


def q_val(m, c):
    return 1 + m * m + (4 * m + 1) ** 2 - (m + c) ** 2 - (4 * m - c) ** 2


def e1_algebra():
    bad = []
    for (m, p) in [(33, 2), (50, 3), (58, 2), (64, 5), (100, 4)]:
        for A in [Fraction(-60), Fraction(-7), Fraction(0), Fraction(13)]:
            H = A + m
            B = A + 4 * m
            inc = ((A - p) ** 2 + H ** 2 + (B + 1) ** 2
                   - (A + 1) ** 2 - (H - 1) ** 2 - (B - p + 1) ** 2)
            if inc != lp_val(m, p):
                bad.append(("L'", m, p, str(A)))
    for (m, c) in [(33, 2), (50, 3), (58, 2), (64, 4), (100, 5)]:
        for A in [Fraction(-60), Fraction(-7), Fraction(0), Fraction(13)]:
            H = A + m
            B = A + 4 * m
            inc = ((A - 1) ** 2 + H ** 2 + (B + 1) ** 2
                   - A ** 2 - (H + c) ** 2 - (B - c) ** 2)
            if inc != q_val(m, c):
                bad.append(("Q", m, c, str(A)))
    return bad


def known_sets(m, cap):
    vals, M, E = model_values(m, cap=cap)
    F = family_values(m, cap)
    JK = jk_values(m, cap, pmax=16)
    LMN = lmn_values(m, cap, pmax=16)
    known = dict(JK)
    for v, tags in LMN.items():
        known.setdefault(v, []).extend(tags)
    return E, M, F, known


def main():
    print("== E1: inc identities A-free")
    bad = e1_algebra()
    print(f"  E1 {'PASS' if not bad else 'FAIL'} {bad[:5]}")
    print(f"  L'(p) = (8m+2)p + 2m - 2 : check",
          all(lp_val(m, p) == (8 * m + 2) * p + 2 * m - 2
              for m in range(5, 60) for p in range(1, 12)))
    print(f"  Q(c)  = 6mc + 8m + 2 - 2c^2 : check",
          all(q_val(m, c) == 6 * m * c + 8 * m + 2 - 2 * c * c
              for m in range(5, 60) for c in range(1, 12)))
    print(f"  L'(1)=10m? {all(lp_val(m,1)==10*m for m in range(5,60))}"
          f"  Q(1)=14m? {all(q_val(m,1)==14*m for m in range(5,60))}")
    print(f"  Q(1)=14m in T(m) for m>=8? "
          f"{all(14*m in T_set(m) for m in range(8, 90))}")

    print("\n== E2: dup analysis for L'(2)=18m+2, Q(2)=20m-6, m in 33..120")
    for m in range(33, 121):
        cap = 20 * m
        E, M, F, known = known_sets(m, cap)
        v18, v20 = 18 * m + 2, 20 * m - 6
        t18 = []
        if v18 in E: t18.append("E")
        if v18 in M: t18.append("M:" + "/".join(M[v18][:2]))
        if v18 in F: t18.append("F:" + "/".join(F[v18][:2]))
        if v18 in known: t18.append("K:" + "/".join(known[v18][:2]))
        t20 = []
        if v20 in E: t20.append("E")
        if v20 in M: t20.append("M:" + "/".join(M[v20][:2]))
        if v20 in F: t20.append("F:" + "/".join(F[v20][:2]))
        if v20 in known: t20.append("K:" + "/".join(known[v20][:2]))
        if not t18 or not t20:
            print(f"  m={m}: 18m+2={v18} dup={t18 or 'NEW'} | 20m-6={v20} dup={t20 or 'NEW'}")

    print("\n== E3: L'/Q values below cap 20m at sample m: non-dup ones")
    for m in [33, 40, 50, 58, 64, 100]:
        cap = 20 * m
        E, M, F, known = known_sets(m, cap)
        rows = []
        for p in range(1, min(3 * m, 40) + 1):
            v = lp_val(m, p)
            if v > cap:
                break
            dup = v in E or v in M or v in F or v in known
            rows.append((f"L'({p})", v, "dup" if dup else "NONDUP"))
        for c in range(1, 40):
            v = q_val(m, c)
            if v > cap:
                break
            dup = v in E or v in M or v in F or v in known
            rows.append((f"Q({c})", v, "dup" if dup else "NONDUP"))
        nd = [r for r in rows if r[2] == "NONDUP"]
        print(f"  m={m}: L'/Q below cap: {len(rows)}, non-dup: {nd}")


if __name__ == "__main__":
    main()
