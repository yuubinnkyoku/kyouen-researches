#!/usr/bin/env python3
"""holdout_two_value.py - PURE HOLDOUT extension of the K3720 laws.

All laws below were fixed on s <= 11 (odd) / s <= 10 (even) in
probe_two_value.py and verify_two_value.py. This script tests them on
LARGER, untouched s values only:

  (H1) right-part row law (s odd: head law + typing + j_max +
       unboundedness for m >= s-1) at s = 13, 15;
  (H2) parity dichotomy (s even: rows m >= s+2 all PURE) at s = 12, 14;
  (H3) odd-row collapse (odd m in [1,s] == m=1 row) at s = 17;
  (H4) even-row degeneracies at s = 15, 17:
       - E/F class: T_s(s-3) == T_s(s+1) identically;
       - misfire class: (s-5) vs (s-1) differ only at j=1;
       - E/F class: (s-7) vs (s-3) differ only at j=2.

EMPIRICAL HOLDOUT VERIFICATION ONLY (engine pin 447f639d)."""
import sys
sys.setrecursionlimit(1000000)
from engine import H
from probe_two_value import rowvals, is_pure, verify_odd_s, verify_even_s


def check_odd_collapse(s, zmax=40):
    seq1 = {j: rowvals(1, j, zmax, s) for j in range(1, s + 3)}
    bad = 0
    cells = 0
    for m in range(3, s + 1, 2):
        for j in range(1, s + 3):
            a, b = seq1[j], rowvals(m, j, zmax, s)
            zs = set(a) & set(b)
            cells += len(zs)
            bad += sum(1 for z in zs if a[z] != b[z])
    return cells, bad


def diff_cols(s, m1, m2, zmax=40):
    ds = []
    for j in range(1, s + 3):
        a, b = rowvals(m1, j, zmax, s), rowvals(m2, j, zmax, s)
        zs = set(a) & set(b)
        if any(a[z] != b[z] for z in zs):
            ds.append(j)
    return ds


def main():
    print('### (H1) right-part row law, PURE HOLDOUT s=13, 15 (odd)')
    for s in [13, 15]:
        chk, bad = verify_odd_s(s)
        print(f's={s}: cells={chk} BAD={bad}')
    print()
    print('### (H2) parity dichotomy, PURE HOLDOUT s=12, 14 (even)')
    for s in [12, 14]:
        chk, bad = verify_even_s(s)
        print(f's={s}: cells={chk} BAD={bad}')
    print()
    print('### (H3) odd-row collapse, PURE HOLDOUT s=17')
    cells, bad = check_odd_collapse(17)
    print(f's=17: cells={cells} BAD={bad}')
    print()
    print('### (H4) even-row degeneracies, PURE HOLDOUT s=15, 17')
    for s in [15, 17]:
        d1 = diff_cols(s, s - 3, s + 1)
        print(f's={s}: E/F T_s(s-3) vs T_s(s+1): {"IDENTICAL" if not d1 else d1}')
        d2 = diff_cols(s, s - 5, s - 1)
        print(f's={s}: misfire (s-5) vs (s-1): {"IDENTICAL" if not d2 else d2}')
        d3 = diff_cols(s, s - 7, s - 3)
        print(f's={s}: E/F (s-7) vs (s-3): {"IDENTICAL" if not d3 else d3}')


if __name__ == '__main__':
    main()
