#!/usr/bin/env python3
"""tamper_check.py - corrected TAMPER for the j=20..25 law regeneration.

The in-run TAMPERs of verify_j2025.py were VACUOUS:
  - fam_hi (FAM upper bound 2j+3 -> 2j+4): at w=2j+4 the FAM residue
    (w = n+2[j odd] mod 4) forces n = 0 mod 4 while k >= 0
    (w <= s = 2j+4+[n odd]-2[..]) forces n = 1 mod 4 - no rows exist,
    the mutation is empty.
  - crow_lo (CROW lower bound 2n+[j odd] -> 2n): identical for j even.
A vacuous TAMPER says nothing about the comparison's teeth. Corrected
TAMPERs (each must change the law set; since clean law == discovered
set is engine-verified, any change breaks the equality check):
  T1 no_step0 (j=21, STEP0 contributes 6 rows)
  T2 no_satb  (j=20, SATB contributes 5 rows)
  T3 crow_shift (j=20: CROW residue n+2[j even] -> n+2[j even]+2)
  T4 fam_lo (j=20: FAM lower bound 2n+[j even] -> 2n; adds rows at
     w=2n for n=0 mod 4, n<=j+1 - membership changes)
Note: fam_s_drop (dropping the -2[n=0,3 mod 4] term of the FAM
s-formula) is ALSO vacuous for a membership-based comparison: it
shifts k by +1 for n=0,3 mod 4 but never flips k>=0, so the row set
is unchanged. The comparison tests (n,w)->clause membership only.
Micro-lemma (observed via the vacuous fam_hi): at w=2j+4 the FAM
residue (w=n+2[j odd] mod 4) forces n=0 mod 4 while k>=0 forces
n=1 mod 4, for every j - the FAM upper bound 2j+3 is residue-tight.
"""
import sys
from collections import Counter
from tower import fam_k
from verify_j2025 import generic_only, law_rows


def law_rows_mut(j, nmax, whi, mut=None):
    rows = {}

    def put(n, w, cl):
        if (n, w) not in rows and -4 <= w <= whi:
            rows[(n, w)] = cl
    for n in range(1, nmax + 1):
        c = 1 if n % 2 == j % 2 else 0
        B = n + j + 1 + c
        if mut != "no_satb":
            if n % 4 == 3 and 2 * n - 1 < B:
                put(n, 2 * n - 1, "SATB")
        if mut != "no_step0":
            if j % 2 == 1 and n <= j + 1 and n % 4 == (-j - 1) % 4:
                put(n, n + j + 2, "STEP0")
        if mut == "fam_lo":
            lo = 2 * n
        else:
            lo = 2 * n + (1 - j % 2)
        for w in range(-4, whi + 1):
            if w % 4 == (n + 2 * (j % 2)) % 4 and lo <= w <= 2 * j + 3:
                k = fam_k(n, w, j)
                if k is not None:
                    put(n, w, "FAM")
        shift = 2 if mut == "crow_shift" else 0
        for w in range(-4, whi + 1):
            if w % 4 == (n + 2 * (1 - j % 2) + shift) % 4 and \
                    w >= 2 * n + (j % 2):
                for y in range(61):
                    if y + w < 0:
                        continue
                    if generic_only(w, n, y, j) != c:
                        put(n, w, "CROW")
                        break
    return rows


if __name__ == "__main__":
    cases = [(21, 23, 56, "no_step0", "STEP0 removal (j=21, 6 rows)"),
             (20, 23, 54, "no_satb", "SATB removal (j=20, 5 rows)"),
             (20, 23, 54, "crow_shift", "CROW residue +2 (j=20)"),
             (20, 23, 54, "fam_lo", "FAM lower bound -> 2n (j=20)")]
    all_det = True
    for (j, nmax, whi, mut, desc) in cases:
        clean = law_rows(j, nmax, whi)
        mut_rows = law_rows_mut(j, nmax, whi, mut)
        det = mut_rows != clean
        all_det &= det
        print(f"TAMPER j={j} {mut} ({desc}): law rows {len(clean)} -> "
              f"{len(mut_rows)} "
              f"{'DETECTED' if det else 'NOT DETECTED (vacuous?)'}")
    print("RESULT:", "ALL TAMPER DETECTED" if all_det
          else "VACUOUS TAMPER PRESENT")
