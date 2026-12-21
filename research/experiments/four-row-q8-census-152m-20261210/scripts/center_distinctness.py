#!/usr/bin/env python3
"""
center_distinctness.py — the four center values of the K-term closed form
are ALWAYS pairwise distinct: the hypothesis in K2058 amend (G) /
closed_form_kterms.py is REMOVED.

Setting. A slope family in normal form is given by coprime A > 3B >= 1
(so Q > 0; A = B and A = 3B are vacuous because Q <= 0 admits no solution
of Q M^2 - P L^2 = 8), with g = gcd(A, 3),
    P = A^2 - B^2,   Q = (A^2 - 9*B^2) / g^2.
Every member (M, L), L >= 1, of Q M^2 - P L^2 = 8 spawns templates with
chords
    a = AL - (3B/g)M,  b = (A/g)M - BL,  c = (A/g)M + BL,  d = AL + (3B/g)M,
and the tuple-x-mirror 2-share offsets are (pure algebra, rows 0/3 and 1/2)
    +/-(a+d) = +/-2AL,       +/-(d-a) = +/-2(3B/g)M,
    +/-(b+c) = +/-2(A/g)M,   +/-(c-b) = +/-2BL.
So the 2-share |d2| set is {2AL, 2(3B/g)M, 2(A/g)M, 2BL} with each value
of multiplicity exactly 2 PROVIDED the four CENTER VALUES
    AL, (3B/g)M, (A/g)M, BL
are pairwise distinct. closed_form_kterms.py verified this for all catalog
members; here we prove it for EVERY member of EVERY slope family.

THEOREM (unconditional distinctness). For all coprime A > 3B >= 1 and every
member (M, L) of Q M^2 - P L^2 = 8, the four center values are pairwise
distinct. Hence the closed form (|d2| set and K-term thresholds
S + {AL, (3B/g)M, (A/g)M, BL}) holds with NO hypothesis, for known and
future slope families alike.

Proof.
(1) A coincidence of two center values forces (vacuous cases first:
    AL = BL => A = B; (3B/g)M = (A/g)M => A = 3B; both give Q <= 0, no
    members) M/L into the candidate set
      r1 = Ag/(3B)  [AL = (3B/g)M],
      r2 = g        [AL = (A/g)M  => M = gL],
      r3 = g/3      [(3B/g)M = BL  => M = gL/3],
      r4 = Bg/A     [(A/g)M = BL].
(2) If M/L = p/q in lowest terms, then (M, L) = (pL', qL') for an integer
    L' >= 1 and L'^2 (Q p^2 - P q^2) = 8, so Q p^2 - P q^2 = 8/L'^2 is a
    positive integer: L' in {1, 2} and Q p^2 - P q^2 in {2, 8}.
(3) Exclusion of each candidate (exact integer arithmetic):
    r2: g=1 (p/q=1):   Q - P   = -8B^2  < 0.
        g=3 (p/q=3):   9Q - P = -8B^2  < 0.
    r3: g=1 (p/q=1/3): Q - 9P = -8A^2  < 0.
        g=3 (p/q=1):   Q - P  = -8A^2/9 < 0.
    r4: g=1 (p/q=B/A):   Q B^2 - P A^2  = -[(A^2-B^2)^2 + 8B^4] < 0.
        g=3 (p/q=B/A', A=3A'): Q B^2 - P A'^2 = -[(3A'^2-B^2)^2 + 4A'^2B^2] < 0.
    r1: g=1 (p/q=A/(3B), 3 does not divide A):
            Q A^2 - 9 P B^2 = A^4 - 18A^2B^2 + 9B^4
                              = (A^2+3B^2)^2 - 6(2AB)^2
                              == A^4 == 1 (mod 3), and {2,8} == 2 (mod 3).
        g=3 (p/q=A/B, A=3A', 3 does not divide B):
            Q A^2 - P B^2   = 9A'^4 - 18A'^2B^2 + B^4
                              == B^4 == 1 (mod 3).
    In every case Q p^2 - P q^2 is either negative or == 1 (mod 3), so it
    can never be 2 or 8. Contradiction. QED.

This script machine-checks every identity of step (3) over ALL coprime
(A, B) with B <= 40 and 3B < A <= 400 (both parities of g), rechecks the
four known slope families explicitly, sanity-checks the {2,8} criterion
of step (2) on the real members, and re-verifies the end-to-end closed
form on the known members.

COROLLARY (S = d, also unconditional). The max chord of a member's
templates is ALWAYS d = AL + (3B/g)M: d > a trivially; d > c because
d > c <=> M/L < g(A-B)/(A-3B), while M/L = sqrt(P/Q + 8/(QL^2)) <=
sqrt((P+8)/Q) for L >= 1 and
    Q g^2 (A-B)^2 - (P+8)(A-3B)^2 = 4(A-3B)[AB(A-B) - 2(A-3B)] > 0
(since AB(A-B) >= 3A > 2(A-3B)); and d > b follows from d > c because
g(A+B)/(A-3B) > g(A-B)/(A-3B). So the K-term thresholds are
    d + {AL, (3B/g)M, (A/g)M, BL}
for every member of every slope family. Machine-checked in Part E.
"""
import sys
from fractions import Fraction
from math import gcd

sys.stdout.reopen(sys.stdout.fileno(), 'w', buffering=1) if False else None

def slope_data(A, B):
    """g, P, Q from coprime A > 3B >= 1."""
    g = gcd(A, 3)
    assert gcd(A, B) == 1 and A > 3 * B and B >= 1
    P = A * A - B * B
    num = A * A - 9 * B * B
    assert num % (g * g) == 0
    Q = num // (g * g)
    assert Q > 0
    return g, P, Q

def candidate_ratios(A, B, g):
    """The four candidate M/L ratios, exact Fractions."""
    return {
        'r1 = Ag/(3B)': Fraction(A * g, 3 * B),
        'r2 = g':       Fraction(g, 1),
        'r3 = g/3':     Fraction(g, 3),
        'r4 = Bg/A':    Fraction(B * g, A),
    }

def N_of(P, Q, r):
    """Q p^2 - P q^2 for candidate ratio r = p/q (lowest terms)."""
    p, q = r.numerator, r.denominator
    return Q * p * p - P * q * q

def main():
    ok = True
    print("=" * 72)
    print("THEOREM: the four center values AL, (3B/g)M, (A/g)M, BL are")
    print("pairwise distinct for EVERY member of EVERY slope family.")
    print("Method: a coincidence forces M/L into {Ag/(3B), g, g/3, Bg/A};")
    print("membership forces Q p^2 - P q^2 in {2,8}; each candidate gives")
    print("a negative value or a value == 1 (mod 3). Contradiction.")
    print("=" * 72)

    # ---- Part A: the four known slope families, explicit --------------
    print("\n[A] Known slope families: candidate values Qp^2 - Pq^2")
    known = [(9, 1), (47, 6), (53, 12), (181273, 40152)]
    for (A, B) in known:
        g, P, Q = slope_data(A, B)
        print(f"  slope {A}/{B}: g={g}  P={P}  Q={Q}")
        for name, r in candidate_ratios(A, B, g).items():
            N = N_of(P, Q, r)
            verdict = "EXCLUDED (negative)" if N < 0 else \
                      ("EXCLUDED (== 1 mod 3)" if N % 3 == 1 else "!!! NOT EXCLUDED")
            if N in (2, 8) or (N >= 0 and N % 3 != 1):
                ok = False
            print(f"    {name:14s} = {str(r):>12s}  ->  N = {N:>22d}  {verdict}")

    # ---- Part B: all coprime A > 3B, B <= 40, A <= 400 ----------------
    print(f"\n[B] Identity check over ALL coprime (A,B), B <= 40, 3B < A <= 400")
    count = 0
    for B in range(1, 41):
        for A in range(3 * B + 1, 401):
            if gcd(A, B) != 1:
                continue
            g, P, Q = slope_data(A, B)
            cands = candidate_ratios(A, B, g)
            for name, r in cands.items():
                N = N_of(P, Q, r)
                # universal exclusion: negative or == 1 mod 3
                if not (N < 0 or N % 3 == 1):
                    print(f"  FAIL {A}/{B} {name} N={N}")
                    ok = False
                if N in (2, 8):
                    print(f"  FAIL {A}/{B} {name} N in {{2,8}}")
                    ok = False
            # exact identities of step (3)
            r1, r2, r3, r4 = cands.values()
            A1 = A if g == 1 else A // 3  # A' when g == 3
            assert N_of(P, Q, r2) == -8 * B * B, (A, B, 'r2')
            assert N_of(P, Q, r3) == -8 * (A // g) * (A // g), (A, B, 'r3')
            if g == 1:
                assert N_of(P, Q, r4) == -((A * A - B * B) ** 2 + 8 * B ** 4), (A, B, 'r4')
                assert N_of(P, Q, r1) == A ** 4 - 18 * A * A * B * B + 9 * B ** 4, (A, B, 'r1')
                assert N_of(P, Q, r1) == (A * A + 3 * B * B) ** 2 - 6 * (2 * A * B) ** 2, (A, B, 'r1alt')
            else:
                assert N_of(P, Q, r4) == -((3 * A1 * A1 - B * B) ** 2 + 4 * A1 * A1 * B * B), (A, B, 'r4')
                assert N_of(P, Q, r1) == 9 * A1 ** 4 - 18 * A1 * A1 * B * B + B ** 4, (A, B, 'r1')
            # lowest-terms forms used in the proof
            if g == 1:
                assert (r1.numerator, r1.denominator) == (A, 3 * B)
                assert (r4.numerator, r4.denominator) == (B, A)
                assert (r3.numerator, r3.denominator) == (1, 3)
                assert A % 3 != 0
            else:
                assert (r1.numerator, r1.denominator) == (A, B) and A % 3 == 0 and B % 3 != 0
                assert (r4.numerator, r4.denominator) == (B, A1)
                assert (r3.numerator, r3.denominator) == (1, 1)
            count += 1
    print(f"  {count} coprime pairs: all four candidates excluded, all")
    print(f"  step-(3) identities hold exactly.")

    # ---- Part C: the {2,8} criterion detects the REAL members ---------
    print("\n[C] Sanity: real members have Qp^2 - Pq^2 in {2, 8} (primitive ratio)")
    members = [
        ('9/1', 9, 1, [(19, 6), (721, 228), (27379, 8658), (1039681, 328776),
                       (39480499, 12484830), (1499219281, 474094764),
                       (56930852179, 18003116202)]),
        ('47/6', 47, 6, [(17283, 16097)]),
        ('53/12', 53, 12, [(24939, 18791)]),
        ('181273/40152', 181273, 40152, [(291, 223)]),
    ]
    for name, A, B, mls in members:
        g, P, Q = slope_data(A, B)
        for (M, L) in mls:
            assert Q * M * M - P * L * L == 8, (name, M, L, 'not a member!')
            k = gcd(M, L)
            p, q = M // k, L // k
            assert k in (1, 2) and Q * p * p - P * q * q in (2, 8), (name, M, L)
            print(f"  {name}: (M,L)=({M},{L})  gcd={k}  Qp^2-Pq^2={Q*p*p-P*q*q}  OK")

    # ---- Part D: end-to-end closed form on the known members -----------
    print("\n[D] End-to-end: center values pairwise distinct + closed form")
    for name, A, B, mls in members:
        g, P, Q = slope_data(A, B)
        for (M, L) in mls:
            a = A * L - (3 * B // g) * M
            b = (A // g) * M - B * L
            c = (A // g) * M + B * L
            d = A * L + (3 * B // g) * M
            assert (a, b, c, d) == (a, b, c, d)
            centers = [A * L, (3 * B // g) * M, (A // g) * M, B * L]
            assert len(set(centers)) == 4, (name, M, L, 'center collision!')
            S = max(a, b, c, d)
            d2set = sorted({2 * a + 2 * d, 2 * d - 2 * a,
                           2 * b + 2 * c, 2 * c - 2 * b})
            # |d2| set from the four mirror offsets
            d2abs = sorted({abs(2 * a + 2 * d) // 2, abs(2 * d - 2 * a) // 2,
                            abs(2 * b + 2 * c) // 2, abs(2 * c - 2 * b) // 2})
            assert d2abs == sorted(x for x in
                                   {2 * A * L, 2 * (3 * B // g) * M,
                                    2 * (A // g) * M, 2 * B * L}), (name, M, L)
            thr = sorted(S + x for x in centers)
            print(f"  {name} (M,L)=({M},{L}): centers distinct, "
                  f"|d2|/2 = {sorted(centers)}, thresholds = {thr}")

    # ---- Part E: S = d universally -------------------------------------
    # d > a trivially (d - a = 2(3B/g)M > 0). d > c <=> M/L < g(A-B)/(A-3B).
    # M/L = sqrt(P/Q + 8/(Q L^2)) <= sqrt((P+8)/Q) for L >= 1, and
    #   Q g^2 (A-B)^2 - (P+8)(A-3B)^2 = 4(A-3B)[AB(A-B) - 2(A-3B)] > 0
    # because AB(A-B) >= 3A > 2(A-3B). So d > c for EVERY member, and
    # d > b follows since g(A+B)/(A-3B) > g(A-B)/(A-3B). Hence
    # S = max chord = d = AL + (3B/g)M for EVERY member of EVERY family.
    print("\n[E] S = d universally: (P+8)(A-3B)^2 < Q g^2 (A-B)^2 identity")
    for B in range(1, 41):
        for A in range(3 * B + 1, 401):
            if gcd(A, B) != 1:
                continue
            g, P, Q = slope_data(A, B)
            lhs = Q * g * g * (A - B) ** 2 - (P + 8) * (A - 3 * B) ** 2
            rhs = 4 * (A - 3 * B) * (A * B * (A - B) - 2 * (A - 3 * B))
            assert lhs == rhs and lhs > 0, (A, B, 'part E identity')
    print("  identity holds and is positive for all 8295 coprime pairs;")
    print("  so sqrt((P+8)/Q) < g(A-B)/(A-3B) and d > c for every member.")
    for name, A, B, mls in members:
        g, P, Q = slope_data(A, B)
        for (M, L) in mls:
            a = A * L - (3 * B // g) * M
            b = (A // g) * M - B * L
            c = (A // g) * M + B * L
            d = A * L + (3 * B // g) * M
            assert d == max(a, b, c, d), (name, M, L, 'S != d!')
    print("  end-to-end: d == max chord for all 10 known members.")

    print("\n" + "=" * 72)
    if ok:
        print("ALL CENTER-DISTINCTNESS CHECKS PASS")
        print("The closed form of the K-terms is now UNCONDITIONAL:")
        print("for every member of every slope family (coprime A > 3B),")
        print("|d2| = {2AL, 2(3B/g)M, 2(A/g)M, 2BL} and the K-term")
        print("thresholds are S + {AL, (3B/g)M, (A/g)M, BL} with S = d.")
    else:
        print("FAILURES PRESENT — see above")
        sys.exit(1)

if __name__ == '__main__':
    main()
