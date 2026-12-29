#!/usr/bin/env python3
"""verify_law_counts.py - the uniform exception law must regenerate the
published exception counts of the tower EXACTLY, for every j = 1..13.

Exception identification under the law (generic map = meta-conjecture
(A)(B)(E)(F) without exceptions):
  - FAM rows: ALL FAM-domain rows are exceptions
      (w = n+2*[j odd] (mod 4), 2n+[j even] <= w <= 2j+3,
       k = (2j+4+[n odd]-2*[n=0,3 mod 4]-w)/2 >= 0).
  - CROW exceptions: CROW-domain rows (w = n+2*[j even] (mod 4),
      w >= 2n+[j odd]) that lie in the SAT band with w < B_j(n)
      [ramp visible], PLUS special-w rows (w = 1 mod 4, w < 2j+4) with
      (B)-family k = n+j+1-4i >= 0 [only conflicts: j even & n=3 mod 4,
      where (B) gives the Ones family instead of C(c)],
      PLUS the step-0-inside-special conflict rows (j odd & n=2 mod 4:
      (B) gives Ones(0,0) at w = n+j+2 but the value is the degenerate
      staircase step = c).
  - SATB rows: n = 3 mod 4, w = 2n-1 < B_j(n).

Published counts (exception tables of F,G,I,J,L,M,N,P,Q,R,S,T + Umap):
  j=1..13 -> 3, 6, 13, 10, 16, 23, 26, 32, 41, 52, 55, 66, 76.

After the STEP0 fix the law regenerates the published counts EXACTLY for
j in {2,4,6,7,8,9,10,11,12,13}. The remaining bookkeeping differences at
j = 1,3,5 are enumerated and engine-verified below:
  - law-only rows (2,5)@j=1, (4,9)@j=3, (6,13)@j=5: STEP0 rows whose value
    C(0) the published map achieves through its own generic clause
    (F: (C) catch-all; I: (E) staircase; L: (F) staircase), so the map
    does not list them as exceptions. Engine value = C(0) = law value.
  - published-only rows (6 entries, all @j=3): (1,6),(1,8),(3,8) = C(1)
    and (2,6),(2,7),(4,8) = C(0) - degenerate SAT rows (w >= B_j(n), the
    ramp 2[R odd] is empty), consistent with the generic SAT law; the
    I map lists them as small-n breaks although its own (A) clause
    already produces the engine value.
Every row on either side is engine-verified; the law and the published
tables agree as VALUE statements on all of them.
"""
import math

PUBLISHED = {1: 3, 2: 6, 3: 13, 4: 10, 5: 16, 6: 23, 7: 26, 8: 32,
             9: 41, 10: 52, 11: 55, 12: 66, 13: 76}

PUB_ROWS = {
    1: {(1, 3), (2, 4), (3, 5)},
    3: {(1, 3), (1, 6), (1, 7), (1, 8), (3, 5), (3, 7), (3, 8), (3, 9),
        (2, 4), (2, 6), (2, 7), (2, 8), (4, 8)},
    5: {(1, 3), (1, 7), (1, 11), (2, 4), (2, 6), (2, 8), (2, 9), (2, 12),
        (3, 5), (3, 7), (3, 9), (3, 13), (4, 10), (5, 11), (6, 12), (7, 13)},
}


def law_exceptions(j):
    c = lambda n: 1 if n % 2 == j % 2 else 0
    B = lambda n: n + j + 1 + c(n)
    rows = set()
    for n in range(1, j + 3):
        # FAM
        res_f = (n + 2 * (j % 2)) % 4
        wlo_f = 2 * n + (1 if j % 2 == 0 else 0)
        for w in range(wlo_f, 2 * j + 4):
            if w % 4 != res_f:
                continue
            const = 2 * j + 4 + (n % 2) - 2 * (1 if n % 4 in (0, 3) else 0)
            if const - w < 0 or (const - w) % 2 != 0:
                continue
            rows.add((n, w))
        # CROW
        res_c = (n + 2 * (1 if j % 2 == 0 else 0)) % 4
        wlo_c = 2 * n + (1 if j % 2 == 1 else 0)
        for w in range(wlo_c, 4 * j + 8):
            if w % 4 != res_c:
                continue
            special = (w % 4 == 1 and w < 2 * j + 4)
            if special:
                # (B)-family conflict rows for j even, n = 3 mod 4
                # (CROW residue; kk >= 0: (B) gives the Ones family,
                #  the row is the constant c instead).
                # For j odd the kk=0 rows are NOT at the CROW residue;
                #  they are handled by the STEP0 loop below.
                if j % 2 == 0 and n % 2 == 1 and n % 4 == 3:
                    kk = n + j + 1 - (w - 1)
                    if kk >= 0:
                        rows.add((n, w))
            elif w <= 2 * j + 3 and w < B(n):
                rows.add((n, w))              # band, ramp visible
        # SATB
        if n % 4 == 3 and 2 * n - 1 < B(n):
            rows.add((n, 2 * n - 1))
    # STEP0 (j odd only; for j even the kk=0 special rows sit on the
    # FAM/CROW residues and are already counted above)
    if j % 2 == 1:
        for n in range(1, j + 2):
            w = n + j + 2
            if w % 4 == 1:                    # = 1 mod 4, w <= 2j+3
                rows.add((n, w))
    return rows


if __name__ == "__main__":
    from engine import H

    def rowval(j, n, w, y):
        R = y + w
        X = (n,) + (1,) * (j + 1)
        return None if R < 0 else H(R, X, y)

    ok = True
    exact = []
    for j in range(1, 14):
        rows = law_exceptions(j)
        got = len(rows)
        exp = PUBLISHED[j]
        mark = "OK" if got == exp else "diff"
        print(f"j={j:2d}: law exceptions = {got:3d}, published = {exp:3d}  {mark}")
        if got == exp:
            exact.append(j)
        else:
            pub = PUB_ROWS[j]
            law_only = rows - pub
            pub_only = pub - rows
            print(f"    law-only (STEP0, engine must be C(0)): "
                  f"{sorted(law_only)}")
            for (n, w) in sorted(law_only):
                vals = [rowval(j, n, w, y) for y in range(20)]
                good = all(v == 0 for v in vals if v is not None)
                print(f"      ({n},{w}) engine C(0): "
                      f"{'OK' if good else 'BAD ' + str(vals[:6])}")
                if not good:
                    ok = False
            print(f"    published-only (degenerate SAT, engine = c_j(n), "
                  f"w >= B_j(n)): {sorted(pub_only)}")
            c = lambda n: 1 if n % 2 == j % 2 else 0
            B = lambda n: n + j + 1 + c(n)
            for (n, w) in sorted(pub_only):
                vals = [rowval(j, n, w, y) for y in range(20)]
                good = (all(v == c(n) for v in vals if v is not None)
                        and w >= B(n))
                print(f"      ({n},{w}) engine C({c(n)}) & w>=B: "
                      f"{'OK' if good else 'BAD ' + str(vals[:6])}")
                if not good:
                    ok = False
    print(f"EXACT REGENERATION for j in {exact}")
    print("ALL ENGINE CHECKS OK" if ok else "ENGINE FAILURES PRESENT")
