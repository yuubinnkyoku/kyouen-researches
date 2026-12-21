#!/usr/bin/env python3
"""
sig19_characterization.py — the (19,0,0,19) realizability problem reduces
to a single clean condition per slope type.

Refinement of K2062 (slope-level obstruction: (19,0,0,19) requires
27|A or 9|B). With the normal form
    a = AL-(3B/g)M,  b = (A/g)M-BL,  c = (A/g)M+BL,  d = AL+(3B/g)M,
note b+c = 2(A/g)M and c-b = 2BL. Since a template's signature is
(19,0,0,19) iff 9|b, 9|c, a = d = +-37 (mod 81) (K2062 C3, equivalent
because a^2 = 37^2 = 19 mod 27):

THEOREM (biconditional characterization).
(1) 27|A and 9|B: the family is EMPTY. P = A^2-B^2 = 81(9A'^2-B'^2)
    and Q = 81A'^2-81B'^2 = 81(A'^2-B'^2) are both divisible by 81
    (A = 27A', B = 9B'), so Q M^2 - P L^2 = 8 reads 0 = 8 mod 81.
(2) 27|A, 9 does not divide B (g = 3): a member has signature
    (19,0,0,19)  IFF  9 | L.
    (<=) 9|L: b = 9A'M - BL = 0 mod 9 and c = 9A'M + BL = 0 mod 9.
    The family equation mod 81 gives (BM)^2 = -8 = 73 mod 81 (P L^2
    vanishes since L^2 = 0 mod 81, Q = -B^2 mod 81), so BM = +-37
    mod 81; a = 27A'L - BM = -BM = +-37 and d = +BM = +-37 mod 81
    (27A'L = 0 mod 81 because 9|L). Signature is (19,0,0,19).
    (=>) 9|b and 9|c force 9|(b+c) = 18A'M (free) and 9|(c-b) = 2BL,
    i.e. 9|L since 9 does not divide B.
(3) 9|B, 27 does not divide A (so 3 does not divide A, g = 1): a member
    has signature (19,0,0,19)  IFF  9 | M. (Symmetric: c-b = 2BL is
    free; b+c = 2AM forces 9|M; then the equation mod 81 gives
    (AL)^2 = 73 mod 81, a = AL - 3BM = AL = +-37, d = AL = +-37.)

So realizability of (19,0,0,19) is EQUIVALENT to: some 27|A (9∤B) family
has a member with 9|L, or some 9|B (3∤A) family has a member with 9|M.

This script verifies the theorem by COMPLETE enumeration of all
residue tuples mod 81 (the theorem is a mod-81 statement, so mod-81
enumeration is a full proof check):
  (1) all (A mod 81, B mod 81) with 27|A, 9|B: P = Q = 0 mod 81.
  (2) all (A, B, M, L) mod 81 with 27|A, 9∤B, Q M^2 - P L^2 = 8 mod 81:
      9|L  =>  sig27 = (19,0,0,19);
      sig27 = (19,0,0,19)  =>  9|L.
  (3) all (A, B, M, L) mod 81 with 9|B, 3∤A, equation mod 81:
      9|M  =>  sig27 = (19,0,0,19);
      sig27 = (19,0,0,19)  =>  9|M.
  (4) sanity: no tuple with 27∤A and 9∤B and sig (19,0,0,19) satisfies
      the equation mod 81 (K2062 obstruction, re-verified).
"""
from math import gcd

M81 = 81


def P_of(A, B):
    return A * A - B * B


def Q_of(A, B):
    g = 3 if A % 3 == 0 else 1
    return (A * A - 9 * B * B) // (g * g)


def sig27(a, b, c, d):
    return (a * a % 27, b * b % 27, c * c % 27, d * d % 27)


def template(A, B, M, L):
    g = 3 if A % 3 == 0 else 1
    a = A * L - (3 * B // g) * M
    b = (A // g) * M - B * L
    c = (A // g) * M + B * L
    d = A * L + (3 * B // g) * M
    return a, b, c, d


def main():
    ok = True
    S19 = (19, 0, 0, 19)

    # ---- (1) 27|A and 9|B: P = Q = 0 mod 81 ----
    n1 = 0
    for A in range(0, M81, 27):
        for B in range(0, M81, 9):
            if gcd(A, B) in (0,) or (A % 27 == 0 and B % 9 == 0):
                if A % 27 or B % 9:
                    continue
                if P_of(A, B) % M81 or Q_of(A, B) % M81:
                    print(f"  FAIL (1): A={A} B={B}")
                    ok = False
                n1 += 1
    print(f"(1) 27|A and 9|B: {n1} residue pairs, P = Q = 0 mod 81 "
          f"for all: {'PASS' if ok else 'FAIL'}")

    # ---- (2) 27|A, 9 does not divide B ----
    n2 = n2_fwd = n2_bwd = 0
    fail = False
    for A in range(0, M81, 27):
        for B in range(M81):
            if B % 9 == 0 or gcd(A % 27 or 27, B) != 1 and False:
                pass
            if B % 9 == 0:
                continue
            # coprimality is not needed for the congruence-level claim,
            # but keep 3 does not divide B (true since 9 does not divide
            # and we only need B invertible mod 9)
            P = P_of(A, B)
            Q = Q_of(A, B)
            for M in range(M81):
                for L in range(0, M81, 9):  # 9|L direction: forward
                    if (Q * M * M - P * L * L - 8) % M81 == 0:
                        n2_fwd += 1
                        a, b, c, d = template(A, B, M, L)
                        if sig27(a, b, c, d) != S19:
                            print(f"  FAIL (2 fwd): {A},{B},{M},{L}")
                            fail = True
            # backward: sig (19,0,0,19) => 9|L
            for M in range(M81):
                for L in range(M81):
                    if (Q * M * M - P * L * L - 8) % M81 == 0:
                        n2 += 1
                        a, b, c, d = template(A, B, M, L)
                        if sig27(a, b, c, d) == S19 and L % 9 != 0:
                            print(f"  FAIL (2 bwd): {A},{B},{M},{L}")
                            fail = True
    print(f"(2) 27|A, 9∤B: {n2_fwd} solutions with 9|L, all sig19 "
          f"{'PASS' if not fail else 'FAIL'}; "
          f"{n2} total solutions, all sig19 have 9|L "
          f"{'PASS' if not fail else 'FAIL'}")
    ok = ok and not fail

    # ---- (3) 9|B, 3 does not divide A ----
    n3 = n3_fwd = 0
    fail = False
    for A in range(M81):
        if A % 3 == 0:
            continue
        for B in range(0, M81, 9):
            P = P_of(A, B)
            Q = Q_of(A, B)
            for M in range(0, M81, 9):  # 9|M forward
                for L in range(M81):
                    if (Q * M * M - P * L * L - 8) % M81 == 0:
                        n3_fwd += 1
                        a, b, c, d = template(A, B, M, L)
                        if sig27(a, b, c, d) != S19:
                            print(f"  FAIL (3 fwd): {A},{B},{M},{L}")
                            fail = True
            for M in range(M81):
                for L in range(M81):
                    if (Q * M * M - P * L * L - 8) % M81 == 0:
                        n3 += 1
                        a, b, c, d = template(A, B, M, L)
                        if sig27(a, b, c, d) == S19 and M % 9 != 0:
                            print(f"  FAIL (3 bwd): {A},{B},{M},{L}")
                            fail = True
    print(f"(3) 9|B, 3∤A: {n3_fwd} solutions with 9|M, all sig19 "
          f"{'PASS' if not fail else 'FAIL'}; "
          f"{n3} total solutions, all sig19 have 9|M "
          f"{'PASS' if not fail else 'FAIL'}")
    ok = ok and not fail

    # ---- (4) 27∤A and 9∤B: no sig19 among equation solutions mod 81 ----
    n4 = 0
    fail = False
    for A in range(M81):
        if A % 27 == 0:
            continue
        for B in range(M81):
            if B % 9 == 0:
                continue
            P = P_of(A, B)
            Q = Q_of(A, B)
            for M in range(M81):
                QMM = Q * M * M
                for L in range(M81):
                    if (QMM - P * L * L - 8) % M81 == 0:
                        n4 += 1
                        a, b, c, d = template(A, B, M, L)
                        if sig27(a, b, c, d) == S19:
                            print(f"  FAIL (4): {A},{B},{M},{L}")
                            fail = True
    print(f"(4) 27∤A, 9∤B: {n4} solutions mod 81, none sig19 "
          f"{'PASS' if not fail else 'FAIL'} (K2062 re-verified)")
    ok = ok and not fail

    print()
    if ok:
        print("ALL SIG19 CHARACTERIZATION CHECKS PASS")
        print("(19,0,0,19) realizability <=> a 27|A (9∤B) family has a")
        print("member with 9|L, or a 9|B (3∤A) family has a member with")
        print("9|M. Families with 27|A and 9|B are empty (81|P, 81|Q).")
    else:
        print("FAILURES PRESENT")
        raise SystemExit(1)


if __name__ == '__main__':
    main()
