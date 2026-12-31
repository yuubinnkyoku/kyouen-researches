#!/usr/bin/env python3
"""explore_seed_theorem.py — universal proof exploration for the K8325 L1
seed law: for all v >= 2, a >= 6:  NumL_a(4,v) = 0  <=>  a >= 4v+5.

Structural factorization (hand derivation, checked exactly here):
Every constructor term of NumL_a evaluated at t=4 factors through
  P4(a,v) = prod_{j=4}^{a-1}(4v+4-j)          [a-4 factors, N-j at t=4]
    t1(4) = 4 * P4 * Q3,   Q3 = (4v)(4v-1)(4v-2)(4v-3)
    t2(4) = 2*12 * P4 * Q2,  Q2 = (4v)(4v-1)(4v-2)
    t3(4) = -2*4v * P1,   P1 = (4v+3)(4v+2)(4v+1) * P4 = R3*P4
    t4(4) = -(4-a)*4 * P1 = (4a-16) * R3 * P4
    t5(4) = -2 * U5,   U5 = P4 * W4, W4 = (4v-a+4)(4v-a+3)(4v-a+2)(4v-a+1)
    t6(4) = -12 * U6,  U6 = P4 * W3, W3 = (4v-a+4)(4v-a+3)(4v-a+2)
Hence the exact identity
  NumL_a(4,v) = P4(a,v) * F(a,v)
  F(a,v) = 4*Q3 + 24*Q2 + (4a-16-8v)*R3 - 2*W4 - 12*W3.
P4 = 0 <=> a >= 4v+5 (the factor j=4v+4 enters the product), and
P4 > 0 for 6 <= a <= 4v+4.  So the seed law is EQUIVALENT to
  F(a,v) > 0 on the triangle {v >= 2, 6 <= a <= 4v+4}.

This script:
  (1) checks the identity Num(4,v) == P4*F exactly on a grid (constructor
      vs independent product formulas);
  (2) checks the seed law on a large grid;
  (3) expands F as an exact bivariate polynomial in (a, v);
  (4) case analysis in s := 4v+4-a for the positivity proof, with exact
      single-variable dominance polynomials.
Standard library only, exact integers.
"""
from math import comb

def _vadd(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]

def _vmul(p, q):
    new = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            new[i + j] += x * y
    return new

def build_NumL_a(a):
    def lin(c1, c0, j):
        return [[-j], [c1, c0]]
    def NL(j):
        return lin(1, 1, j)
    def TV(i):
        return lin(0, 1, i)
    T1 = [[0], [1]]
    Tm1 = [[-1], [1]]
    Tma = [[-a], [1]]
    def prod(factors):
        r = [[1]]
        for f in factors:
            new = [[0]] * (len(r) + len(f) - 1)
            for i in range(len(new)):
                new[i] = [0]
            for i, x in enumerate(r):
                for jj, y in enumerate(f):
                    new[i + jj] = _vadd(new[i + jj], _vmul(x, y))
            r = new
        return r
    t1 = prod([NL(j) for j in range(4, a)] + [TV(i) for i in range(0, 4)])
    t2 = prod([Tm1, T1] + [NL(j) for j in range(4, a)] + [TV(i) for i in range(0, 3)])
    t3 = prod([TV(0)] + [NL(j) for j in range(1, a)])
    t4 = prod([Tma, T1] + [NL(j) for j in range(1, a)])
    t5 = prod([TV(a - 1)] + [TV(i) for i in range(0, a - 1)])
    t6 = prod([Tm1, T1] + [TV(i) for i in range(0, a - 1)])
    def tadd(p, q):
        n = max(len(p), len(q)); r = []
        for i in range(n):
            r.append(_vadd(p[i] if i < len(p) else [0], q[i] if i < len(q) else [0]))
        return r
    def tscale(p, c):
        return [[c * x for x in row] for row in p]
    num = tadd(tadd(tscale(t1, 4), tscale(t2, 2)),
               tadd(tadd(tscale(t3, -2), tscale(t4, -1)),
                    tadd(tscale(t5, -2), tscale(t6, -1))))
    while len(num) > 1 and all(c == 0 for c in num[-1]):
        num.pop()
    return num

def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

# ---- independent product formulas ----
def P4(a, v):
    p = 1
    for j in range(4, a):
        p *= (4 * v + 4 - j)
    return p

def Fval(a, v):
    Q3 = (4*v) * (4*v - 1) * (4*v - 2) * (4*v - 3)
    Q2 = (4*v) * (4*v - 1) * (4*v - 2)
    R3 = (4*v + 3) * (4*v + 2) * (4*v + 1)
    W4 = (4*v - a + 4) * (4*v - a + 3) * (4*v - a + 2) * (4*v - a + 1)
    W3 = (4*v - a + 4) * (4*v - a + 3) * (4*v - a + 2)
    return 4*Q3 + 24*Q2 + (4*a - 16 - 8*v)*R3 - 2*W4 - 12*W3

def main():
    # ---- (1) identity check on a grid ----
    bad = 0
    for a in range(6, 61):
        num = build_NumL_a(a)
        d0 = num  # t-poly; value at t=4 is sum pval(row,v)*4^j
        for v in range(2, 41):
            lhs = sum(pval(d0[j], v) * 4 ** j for j in range(len(d0)))
            rhs = P4(a, v) * Fval(a, v)
            if lhs != rhs:
                bad += 1
                print("IDENTITY FAIL", a, v, lhs, rhs)
    print(f"identity Num(4,v)==P4*F: a=6..60 x v=2..40 -> {bad} failures")

    # ---- (2) seed law on a large grid ----
    # P4 == 0  <=>  a >= 4v+5  is structural (factor j=4v+4 in the product);
    # corroborate P4 directly on a moderate grid, then check F>0 on the
    # triangle over a big grid (Fval is O(1) products of small factors).
    bad2 = 0
    for a in range(6, 101):
        for v in range(2, 101):
            z = (P4(a, v) == 0)
            claim = (a >= 4 * v + 5)
            if z != claim:
                bad2 += 1
                if bad2 < 10:
                    print("P4 ZERO LAW FAIL", a, v, "P4zero:", z, "claim:", claim)
    print(f"P4==0 <=> a>=4v+5: a,v <= 100 -> {bad2} failures")
    bad2b = 0
    for a in range(6, 301):
        for v in range(2, 301):
            if a <= 4 * v + 4 and Fval(a, v) <= 0:
                print("F <= 0 !!", a, v, Fval(a, v))
                bad2b += 1
    print(f"F>0 on triangle: a,v <= 300 -> {bad2b} failures")

    # bigger sparse grid for F positivity
    bad3 = 0
    for a in list(range(6, 100)) + [200, 500, 1000, 2000, 5000]:
        for v in list(range(2, 100)) + [150, 250, 500, 1000, 2500]:
            if a <= 4 * v + 4 and Fval(a, v) <= 0:
                print("F <= 0 (sparse)", a, v, Fval(a, v))
                bad3 += 1
    print(f"F>0 sparse grid: {bad3} failures")

    # ---- (3) exact bivariate expansion of F in (a, v) ----
    # build via interpolation-free method: expand each product as poly in (a,v)
    def polymul(p, q):
        # p, q: dict {(da, dv): coeff}
        r = {}
        for (da1, dv1), c1 in p.items():
            for (da2, dv2), c2 in q.items():
                k = (da1 + da2, dv1 + dv2)
                r[k] = r.get(k, 0) + c1 * c2
        return {k: c for k, c in r.items() if c}
    def lin_a_v(ca, cv, c0):
        return {(0, 0): c0, (1, 0): ca, (0, 1): cv}
    # Q3, Q2, R3: polys in v only
    def prod_v(factors):
        r = {(0, 0): 1}
        for f in factors:
            r = polymul(r, f)
        return r
    V = lambda: {(0, 1): 1}
    K = lambda c: {(0, 0): c}
    L = lambda c1, c0: {(0, 0): c0, (0, 1): c1}
    Q3p = prod_v([L(4, 0), L(4, -1), L(4, -2), L(4, -3)])
    Q2p = prod_v([L(4, 0), L(4, -1), L(4, -2)])
    R3p = prod_v([L(4, 3), L(4, 2), L(4, 1)])
    W4p = prod_v([lin_a_v(-1, 4, 4), lin_a_v(-1, 4, 3), lin_a_v(-1, 4, 2), lin_a_v(-1, 4, 1)])
    W3p = prod_v([lin_a_v(-1, 4, 4), lin_a_v(-1, 4, 3), lin_a_v(-1, 4, 2)])
    def padd(p, q, s=1):
        r = dict(p)
        for k, c in q.items():
            r[k] = r.get(k, 0) + s * c
        return {k: c for k, c in r.items() if c}
    def pscale(p, c):
        return {k: c * v for k, v in p.items()}
    # F = 4Q3 + 24Q2 + (4a-16-8v)R3 - 2W4 - 12W3
    #   = 4Q3 + 24Q2 + 4a*R3 - 16R3 - 8v*R3 - 2W4 - 12W3
    vR3 = polymul(V(), R3p)
    aR3 = polymul({(1, 0): 1}, R3p)
    Fp = pscale(Q3p, 4)
    Fp = padd(Fp, pscale(Q2p, 24))
    Fp = padd(Fp, pscale(aR3, 4))
    Fp = padd(Fp, pscale(R3p, -16))
    Fp = padd(Fp, pscale(vR3, -8))
    Fp = padd(Fp, pscale(W4p, -2))
    Fp = padd(Fp, pscale(W3p, -12))
    # verify the expansion against Fval
    def pval2(p, a, v):
        return sum(c * a**da * v**dv for (da, dv), c in p.items())
    bad4 = 0
    for a in range(6, 40):
        for v in range(2, 40):
            if pval2(Fp, a, v) != Fval(a, v):
                bad4 += 1
    print(f"bivariate expansion of F verified: {bad4} failures, terms: {len(Fp)}")
    # print the expansion sorted
    print("F(a,v) expansion:")
    for (da, dv) in sorted(Fp, key=lambda k: (-k[1], -k[0])):
        c = Fp[(da, dv)]
        print(f"  a^{da} v^{dv}: {c}")

    # ---- (4) case analysis: s = 4v+4-a ----
    # Case A: 0 <= s <= 2v.  F = 4Q3+24Q2+(8v-4s)R3 - 2s(s-1)(s-2)(s-3) - 12s(s-1)(s-2)
    #   lower bound: drop 24Q2 and (8v-4s)R3 (>= 0); use s(s-1)(s-2)(s-3) <= s^4,
    #   s(s-1)(s-2) <= s^3, s <= 2v:
    #   F >= 4Q3 - 2(2v)^4 - 12(2v)^3 =: GA(v)
    def GA(v):
        Q3 = (4*v)*(4*v-1)*(4*v-2)*(4*v-3)
        return 4*Q3 - 2*(2*v)**4 - 12*(2*v)**3
    # check GA > 0 for v >= 2 and that the case-A bound is valid on a grid
    badA = 0
    for v in range(2, 2000):
        if GA(v) <= 0:
            print("GA <= 0", v, GA(v)); badA += 1
    print(f"Case A dominance poly GA(v) > 0 for v in 2..1999: {badA} failures")
    # verify the Case A inequality itself on a grid
    badA2 = 0
    for v in range(2, 200):
        for s in range(0, 2*v + 1):
            a = 4*v + 4 - s
            if a < 6:
                continue
            lhs = Fval(a, v)
            if lhs < GA(v):
                print("case A bound violated", v, s, lhs, GA(v)); badA2 += 1
    print(f"Case A: F >= GA on grid: {badA2} violations")

    # Case B: 2v < s <= 4v-2  (a = 4v+4-s in [6, 2v+3])
    # Explore: for fixed a, F(a,v) as a cubic in v? Print degree in v of Fp:
    degv = max(dv for (da, dv) in Fp)
    dega = max(da for (da, dv) in Fp)
    print(f"F degree: a^{dega}, v^{degv}")
    # v^4 coefficient should be 0
    v4 = [ (da, c) for (da, dv), c in Fp.items() if dv == 4 ]
    print("v^4 coefficients (should be empty):", v4)
    v3 = sorted([(da, c) for (da, dv), c in Fp.items() if dv == 3])
    print("v^3 coefficients:", v3)

if __name__ == "__main__":
    main()
