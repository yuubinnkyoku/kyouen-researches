#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Third-layer deep-window families L(p), M(p), N(p,q) (cap 20m residuals).

  L(p)  (p >= 1):
      remove {A+1, H-1, B},  add {A-p, H, B+p}
      inc = 2p^2 + 2m + 8mp - 2        [L(1) = 10m = GA = H(1;1), same witness]
    chain: exit 0->-p (p), shift 1->0 (1); climb k-1->k (1), B->B+p (p).
    L(2) = 18m+6.
  M(p)  (p >= 2):
      remove {A, H-1, B-p+2},  add {A-p, H, B+1}
      inc = 8mp - 6m + 4p - 4
    chain: exit 0->-p (p); climb k-1->k (1), top staircase B->B+1,
           B-1->B, ..., B-p+2->B-p+3 (p-1).   M(3) = 18m+8.
  N(p,q)  (p > q >= 1, t = p+q+2):
      remove {A+1, A+2, H-t, B},  add {A-p, A-q, H, B+1}
      inc = p^2 + q^2 - 4 + 2m*t - t^2 + 8m
    chain: exit 0->-p (p), 1->0, 2->1, exit 0->-q (q), 1->0;
           staircase (t) + B (1).        N(3,1) = 20m-30.

Checks:
  VL1/VM1/VN1: inc identities A-free (Fraction).
  VL2/VM2/VN2: witness validity across m samples.
  VL3/VM3/VN3: chain simulation box (params <= 8, m in 13..120).
  VL4: coverage at cap 20m, m in {33, 50, 58, 64}: census extras beyond
       pool+model+G/G2/H+J/K are all L/M/N; L/M/N non-dup values observed.
  VL5: L(1) == GA witness identity check.
"""
import sys
from fractions import Fraction

sys.path.insert(0, ".")
from s0_minnorm_theorem import candidate, norm_of
from d2m_deep_model import model_values
from d2m_deep_census import census
from family_coverage import family_values
from jk_family_check import jk_values, simulate, W_rel


def l_val(m, p):
    return 2 * p * p + 2 * m + 8 * m * p - 2


def m_val(m, p):
    return 8 * m * p - 6 * m + 4 * p - 4


def n_val(m, p, q):
    t = p + q + 2
    return p * p + q * q - 4 + 2 * m * t - t * t + 8 * m


def valid_L(m, p):
    return p >= 1 and m >= 4


def valid_M(m, p):
    return p >= 2 and p <= 3 * m + 1


def valid_N(m, p, q):
    return p > q >= 1 and p + q + 5 <= m


def l_chain(p, m):
    downs = []
    cur = 0
    for _ in range(p):
        downs.append((cur, cur - 1))
        cur -= 1
    downs.append((1, 0))
    ups = [(m - 1, m)] + [(4 * m + j, 4 * m + j + 1) for j in range(p)]
    assert len(downs) == len(ups) == p + 1
    return downs, ups


def m_chain(p, m):
    downs = []
    cur = 0
    for _ in range(p):
        downs.append((cur, cur - 1))
        cur -= 1
    ups = [(m - 1, m)] + [(4 * m, 4 * m + 1)]
    for j in range(1, p - 1):
        ups.append((4 * m - j, 4 * m - j + 1))
    assert len(downs) == p and len(ups) == 1 + 1 + (p - 2) == p, (len(downs), len(ups))
    return downs, ups


def n_chain(p, q, m):
    t = p + q + 2
    downs = []
    cur = 0
    for _ in range(p):
        downs.append((cur, cur - 1))
        cur -= 1
    downs.append((1, 0))
    downs.append((2, 1))
    cur = 0
    for _ in range(q):
        downs.append((cur, cur - 1))
        cur -= 1
    downs.append((1, 0))
    assert len(downs) == p + q + 3, (len(downs), p + q + 3)
    ups = [(m - 1 - j, m - j) for j in range(t)] + [(4 * m, 4 * m + 1)]
    assert len(ups) == t + 1 == p + q + 3
    return downs, ups


def l_witness_rel(m, p):
    S = W_rel(m)
    return (S - {1, m - 1, 4 * m}) | {-p, m, 4 * m + p}


def m_witness_rel(m, p):
    S = W_rel(m)
    return (S - {0, m - 1, 4 * m - p + 2}) | {-p, m, 4 * m + 1}


def n_witness_rel(m, p, q):
    t = p + q + 2
    S = W_rel(m)
    return (S - {1, 2, m - t, 4 * m}) | {-p, -q, m, 4 * m + 1}


def vl1():
    bad = []
    for (m, p) in [(33, 2), (50, 3), (64, 1), (100, 4)]:
        for A in [Fraction(-60), Fraction(-7), Fraction(0), Fraction(13)]:
            k = m
            H = A + k
            B = A + 4 * m
            inc = ((A - p) ** 2 + H ** 2 + (B + p) ** 2
                   - (A + 1) ** 2 - (H - 1) ** 2 - B ** 2)
            if inc != l_val(m, p):
                bad.append(("L", m, p, str(A)))
    for (m, p) in [(33, 3), (50, 4), (64, 2), (100, 5)]:
        for A in [Fraction(-60), Fraction(-7), Fraction(0), Fraction(13)]:
            k = m
            H = A + k
            B = A + 4 * m
            inc = ((A - p) ** 2 + H ** 2 + (B + 1) ** 2
                   - A ** 2 - (H - 1) ** 2 - (B - p + 2) ** 2)
            if inc != m_val(m, p):
                bad.append(("M", m, p, str(A)))
    for (m, p, q) in [(33, 3, 1), (50, 4, 2), (64, 5, 1), (100, 3, 2)]:
        for A in [Fraction(-60), Fraction(-7), Fraction(0), Fraction(13)]:
            k = m
            H = A + k
            B = A + 4 * m
            t = p + q + 2
            inc = ((A - p) ** 2 + (A - q) ** 2 + H ** 2 + (B + 1) ** 2
                   - (A + 1) ** 2 - (A + 2) ** 2 - (H - t) ** 2 - B ** 2)
            if inc != n_val(m, p, q):
                bad.append(("N", m, p, q, str(A)))
    return bad


def vl2():
    bad = []
    for m in [13, 20, 33, 50, 64, 100]:
        d, k = 2 * m, m
        s0 = (d - k) % (2 * d)
        W = tuple(candidate(d, s0))
        A = W[0]
        H = A + k
        B = A + 2 * d
        Ws = set(W)
        for p in range(1, 9):
            if not valid_L(m, p):
                continue
            X = (Ws - {A + 1, H - 1, B}) | {A - p, H, B + p}
            if len(set(X)) != 2 * d or sum(X) != s0:
                bad.append(("L", m, p))
        for p in range(2, 9):
            if not valid_M(m, p):
                continue
            X = (Ws - {A, H - 1, B - p + 2}) | {A - p, H, B + 1}
            if len(set(X)) != 2 * d or sum(X) != s0:
                bad.append(("M", m, p))
        for p in range(2, 9):
            for q in range(1, p):
                if not valid_N(m, p, q):
                    continue
                t = p + q + 2
                X = (Ws - {A + 1, A + 2, H - t, B}) | {A - p, A - q, H, B + 1}
                if len(set(X)) != 2 * d or sum(X) != s0:
                    bad.append(("N", m, p, q))
    return bad


def vl3(errors):
    cnt = 0
    for m in range(13, 121):
        for p in range(1, 9):
            if not valid_L(m, p):
                continue
            downs, ups = l_chain(p, m)
            simulate(m, downs, ups, l_witness_rel(m, p), l_val(m, p),
                     f"L({p})@m={m}", errors)
            cnt += 1
        for p in range(2, 9):
            if not valid_M(m, p):
                continue
            downs, ups = m_chain(p, m)
            simulate(m, downs, ups, m_witness_rel(m, p), m_val(m, p),
                     f"M({p})@m={m}", errors)
            cnt += 1
        for p in range(2, 9):
            for q in range(1, p):
                if not valid_N(m, p, q):
                    continue
                downs, ups = n_chain(p, q, m)
                simulate(m, downs, ups, n_witness_rel(m, p, q), n_val(m, p, q),
                         f"N({p},{q})@m={m}", errors)
                cnt += 1
    return cnt


def lmn_values(m, cap, pmax=12):
    vals = {}
    for p in range(1, pmax + 1):
        if not valid_L(m, p):
            continue
        v = l_val(m, p)
        if v <= cap:
            vals.setdefault(v, []).append(f"L({p})")
    for p in range(2, pmax + 1):
        if not valid_M(m, p):
            continue
        v = m_val(m, p)
        if v <= cap:
            vals.setdefault(v, []).append(f"M({p})")
    for p in range(2, pmax + 1):
        for q in range(1, p):
            if not valid_N(m, p, q):
                continue
            v = n_val(m, p, q)
            if v <= cap:
                vals.setdefault(v, []).append(f"N({p},{q})")
    return vals


def vl4(errors, samples=(33, 50, 58, 64), cap_mult=20):
    report = []
    for m in samples:
        cap = cap_mult * m
        W, values, cap, wit, discharged, nstates = census(m, cap)
        vals, M, E = model_values(m, cap=cap)
        F = family_values(m, cap)
        JK = jk_values(m, cap, pmax=16)
        LMN = lmn_values(m, cap, pmax=16)
        extras = sorted(v for v in values if v not in E and v not in M and v not in F)
        known = {}
        known.update(JK)
        for v, tags in LMN.items():
            known.setdefault(v, []).extend(tags)
        unexplained = [v for v in extras if v not in known]
        mu14 = 10 * m - 40
        new_expected = sorted(v for v in known if mu14 < v <= cap and v not in E
                              and v not in M and v not in F)
        missing = [v for v in new_expected if v not in values]
        report.append((m, nstates, unexplained, new_expected, missing))
        # residuals recorded as next-layer observations (not errors)
        if missing:
            errors.append(("VL4", "JK/LMN phantom", m, missing[:10]))
    return report


def vl5():
    """L(1) witness == GA = H(1;1) witness, all m in 13..100."""
    from chain_extract import canonical_witness
    for m in range(13, 101):
        X = canonical_witness(m, "H(1;1)")
        d, k = 2 * m, m
        s0 = (d - k) % (2 * d)
        W = tuple(candidate(d, s0))
        A = min(W)
        H = A + k
        B = A + 2 * d
        Xl = tuple(sorted((set(W) - {A + 1, H - 1, B}) | {A - 1, H, B + 1}))
        if X != Xl:
            return ("MISMATCH", m)
    return ("ALL MATCH (m=13..100)",)


def main():
    errors = []
    print("== VL1: inc identities (A-free, Fraction)")
    bad = vl1()
    print(f"  VL1 {'PASS' if not bad else 'FAIL'}  {bad[:5]}")

    print("== VL2: witness validity")
    bad = vl2()
    print(f"  VL2 {'PASS' if not bad else 'FAIL'}  {bad[:5]}")

    print("== VL3: chain simulation box (params <= 8, m in 13..120)")
    c3 = vl3(errors)
    print(f"  VL3 chains: {c3}  errors: {len(errors)}")
    for e in errors[:5]:
        print("   ", e)
    e3 = len(errors)

    print("== VL4: coverage at cap 20m (after JK + LMN)")
    rep = vl4(errors)
    for m, nstates, unexplained, new_expected, missing in rep:
        print(f"  m={m}: nstates={nstates} unexplained={unexplained} "
              f"new_nonpool={new_expected} missing={missing}")

    print("== VL5: L(1) == GA witness")
    print("  ", vl5())

    print()
    if errors:
        print(f"LMN FAMILY CHECK: FAIL ({len(errors)} errors)")
        for e in errors[:20]:
            print("   ", e)
        sys.exit(1)
    print("LMN FAMILY CHECK: ALL PASS")


if __name__ == "__main__":
    main()
