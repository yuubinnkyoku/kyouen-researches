#!/usr/bin/env python3
# q3_check.py — INDEPENDENT Python implementation of the q=3
# moment-constrained exact-accounting check for budget-1 boards
# (0400z long-term lane session, 2026-12-13).
#
# Written fresh against the published lemma statements (K2226 moment +
# K2227 exact accounting at q=3, as documented in the 0315z kit README §4):
#   distribution (c0,c1,c2), c0+c1+c2 = k;
#   tri[0] = C(c0,3)+C(c1,3)+C(c2,3)+c0*c1*c2 is an exact QUADRATIC in c1
#   for fixed c0 (c2 = m - c1, m = k - c0; the c1^3 terms cancel);
#   2*tri[0] = (m-2-2*c0)*c1^2 + (2*m*(c0+1)-m^2)*c1 + 2*C(c0,3)+2*C(m,3).
#   For each c0 in the class c0 = k - sumsq (mod 3), solve
#   tri[0] = ext[0] + [0 = sum(u) mod 3] exactly (discriminant + isqrt),
#   then verify the roots against tri[1], tri[2], the moment congruences
#   and the board bounds. Complete: any feasible distribution satisfies
#   the tri[0] equation.
#
# No code shared with hybrid_q3.mjs / hybrid_q3_big.mjs (JS) beyond the
# mathematical content; cross-validated against both on all 18 known
# moment-surviving boards + fuzz.
#
# Usage: python3 q3_check.py <k> <S> <sumsq>
#   (S >= 0 representative; +-S symmetric as in the published kits)
import sys, math

def C(a, b):
    if b < 0 or b > a: return 0
    return math.comb(a, b)

def board_counts3(n):
    B = []
    for r in range(3):
        nonneg = (n - r) // 3 + 1
        rr = (3 - r) % 3
        neg = n // 3 if rr == 0 else (n - rr) // 3 + 1
        B.append(nonneg + neg)
    return B

def tri_counts(c0, c1, c2):
    t0 = C(c0,3) + C(c1,3) + C(c2,3) + c0*c1*c2
    t1 = C(c0,2)*c1 + C(c1,2)*c2 + C(c2,2)*c0
    t2 = C(c0,2)*c2 + C(c2,2)*c1 + C(c1,2)*c0
    return t0, t1, t2

def q3_feasible(k, n, S, sumsq):
    B = board_counts3(n)
    su = (S * (k * (k - 3) // 2)) % 3
    Smod = S % 3
    sqmod = sumsq % 3
    c0class = (k - sumsq) % 3
    feasible = []
    def consider(c0, c1):
        c2 = k - c0 - c1
        if c2 < 0: return
        if c0 > B[0] or c1 > B[1] or c2 > B[2]: return
        if (c1 + 2*c2) % 3 != Smod: return
        if (c1 + c2) % 3 != sqmod: return
        t0, t1, t2 = tri_counts(c0, c1, c2)
        w0 = (B[0] - c0) + (1 if su == 0 else 0)
        w1 = (B[2] - c2) + (1 if su == 1 else 0)
        w2 = (B[1] - c1) + (1 if su == 2 else 0)
        if t0 == w0 and t1 == w1 and t2 == w2:
            feasible.append((c0, c1, c2))
    delta0 = 1 if su == 0 else 0
    for c0 in range(c0class, k + 1, 3):
        m = k - c0
        W0 = (B[0] - c0) + delta0
        a2 = m - 2 - 2*c0
        b2 = 2*m*(c0 + 1) - m*m
        cc = 2*(C(c0,3) + C(m,3)) - 2*W0
        roots = []
        if a2 == 0:
            if b2 == 0:
                if cc == 0:
                    c1class = (2*m - S) % 3
                    roots = list(range(c1class, m + 1, 3))
            elif cc % b2 == 0:
                c1 = -cc // b2
                if c1 >= 0: roots.append(c1)
        else:
            disc = b2*b2 - 4*a2*cc
            if disc >= 0:
                s = math.isqrt(disc)
                if s*s == disc:
                    den = 2*a2
                    for num in (-b2 - s, -b2 + s):
                        if num % den == 0:
                            c1 = num // den
                            if 0 <= c1 <= m: roots.append(c1)
        for c1 in dict.fromkeys(roots):  # dedupe, keep order
            consider(c0, c1)
    return feasible

def main():
    k, S, sumsq = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    n = (k*(k-1)*(k-2)//6 + k - 2) // 2
    f = q3_feasible(k, n, S, sumsq)
    print(f"# q3_check.py: k={k} n={n} S=+{S} sumsq={sumsq}")
    print(f"S=+{S}: q=3 feasible distributions = {len(f)}" + (f" e.g. c={f[0]}" if f else ""))
    print(f"RESULT: k={k}: " + ("KILLED at q=3" if not f else f"survives q=3 ({len(f)} feasible) — counting-feasible, NOT an existence claim"))

main()
