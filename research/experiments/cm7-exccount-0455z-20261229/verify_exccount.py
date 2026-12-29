#!/usr/bin/env python3
"""verify_exccount.py - verification suite for the K3754 exception-count
closed form (reference-row tower (n,1^{j+1}), K3749 unified law regions).

(1) law-count table j=1..20 vs published engine-verified exception-table
    sizes (F..W = j=1..15) - exact match expected on j in
    {2,4,6,7,8,9,10,11,12,13,14,15} (12 points), documented deviations at
    j=1,3,5 (K3749 law-only rows / I-map redundant rows);
(2) quasi-polynomial closed form vs machine law-count, j=1..200;
(3) per-clause quasi-polynomials (FAM/CROWvis/SATB/STEP0), j=1..60.
"""
from fractions import Fraction as F
from exc_count import count, fam_count, crow_count, satb_count, step0_count

PUBLISHED = {1: 3, 2: 6, 3: 13, 4: 10, 5: 16, 6: 23, 7: 26, 8: 32, 9: 41,
             10: 52, 11: 55, 12: 66, 13: 76, 14: 93, 15: 95}


def qpoly(j):
    r = j % 4
    if r == 0:
        return F(j * (3 * j + 8), 8)
    if r == 1:
        return F(11 * j * j + 38 * j + 79, 32)
    if r == 2:
        return F(3 * j * j + 10 * j + 16, 8)
    return F(11 * j * j + 34 * j + 55, 32)


def main():
    print("(1) law-count vs published exception tables")
    print("j : FAM CROW SATB STEP0 | law | published | match")
    ok = 0
    for j in range(1, 21):
        f, c, s, t0 = fam_count(j), crow_count(j), satb_count(j), step0_count(j)
        tot = f + c + s + t0
        pub = PUBLISHED.get(j)
        m = "" if pub is None else ("OK" if tot == pub else "DIFF")
        if m == "OK":
            ok += 1
        print(f"{j:2d} : {f:3d} {c:4d} {s:4d} {t0:5d} | {tot:3d} | {str(pub):>9s} | {m}")
    print(f"exact matches: {ok}/15 (expected 12; j=1,3,5 documented deviations)")

    print("\n(2) quasi-polynomial vs machine law-count, j=1..200")
    bad = sum(1 for j in range(1, 201) if qpoly(j) != count(j))
    print(f"mismatches: {bad}")
    print("closed form:")
    print("  j≡0 (mod 4): count(j) = j(3j+8)/8")
    print("  j≡1 (mod 4): count(j) = (11j^2+38j+79)/32")
    print("  j≡2 (mod 4): count(j) = (3j^2+10j+16)/8")
    print("  j≡3 (mod 4): count(j) = (11j^2+34j+55)/32")
    print("predictions: j=16: %d, j=17: %d, j=18: %d, j=19: %d, j=20: %d"
          % (count(16), count(17), count(18), count(19), count(20)))

    print("\n(3) per-clause quasi-polynomials (exact fit, j=1..60)")
    def fit_class(vals):
        (j1, c1), (j2, c2), (j3, c3) = vals[0], vals[1], vals[2]
        M = [[F(j1 * j1), F(j1), F(1), F(c1)],
             [F(j2 * j2), F(j2), F(1), F(c2)],
             [F(j3 * j3), F(j3), F(1), F(c3)]]
        for col in range(3):
            piv = next(i for i in range(col, 3) if M[i][col] != 0)
            M[col], M[piv] = M[piv], M[col]
            pv = M[col][col]
            M[col] = [x / pv for x in M[col]]
            for i in range(3):
                if i != col and M[i][col] != 0:
                    fct = M[i][col]
                    M[i] = [x - fct * y for x, y in zip(M[i], M[col])]
        a, b, c = M[0][3], M[1][3], M[2][3]
        exact = all(a * x * x + b * x + c == y for (x, y) in vals)
        return a, b, c, exact
    for name, fn in [("FAM", fam_count), ("CROWvis", crow_count),
                     ("SATB", satb_count), ("STEP0", step0_count)]:
        for r in range(4):
            pts = [(j, fn(j)) for j in range(1, 61) if j % 4 == r]
            a, b, c, exact = fit_class(pts)
            print(f"  {name} j≡{r}(4): {a}*j^2 + {b}*j + {c}   exact={exact}")


if __name__ == "__main__":
    main()
