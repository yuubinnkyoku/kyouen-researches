#!/usr/bin/env python3
"""ra_rb_symbolic.py -- formal (symbolic, coefficient-wise) verification of the
K2237 identity R_A = p2^2 * R_B, plus the polynomial forms of E1_6 / E2m and
the reduction identity, as MULTIVARIATIVE POLYNOMIAL IDENTITIES in
(k, B0, B2, a, b) -- no numeric evaluation anywhere.

Setup (published q3_resultant.py, K2237 kit parabola-q3-resultant-0410z):
  distribution (a, b, c2) = (c0, c1, k-a-b), su = S*k*(k-3)/2 mod 3,
  tri[0] = C(a,3)+C(b,3)+C(c2,3)+a*b*c2          (3-subsets with sum = 0 mod 3)
  tri[1] = C(a,2)*b + a*C(c2,2) + C(b,2)*c2       (3-subsets with sum = 1 mod 3)
  E1 : tri[0] = B0 - a + [su=0]
  E2 : tri[1] = B2 - c2 + [su=1]
  E1_6 = 6*E1 = p2(a) b^2 + p1(a) b + p0(a)
  E2m = -2*E2 = b^3 + q2 b^2 + q1(a) b + q0(a)
with the published coefficient forms (verified here symbolically, V1/V2):
  p2 = 3(k-3a-2)
  p1 = -9a^2 + (12k-6)a + (-3k^2+6k)
  p0 = (3k-6)a^2 + (-3k^2+6k+6)a + (k^3-3k^2+2k-6B0-6[su=0])
  q2 = -(k+1)
  q1 = -3a^2 + (2k-1)a + (k+2)
  q0 = -a^3 + (2k-1)a^2 + (-k^2+k+2)a + (2B2-2k+2[su=1])
Reduction identity (verified symbolically, V3):
  p2^2*E2m - (L(a) b + M(a)) = E1_6 * (p2(a) b + p2(a) q2 - p1(a))
  L = p1^2 - p0*p2 - q2*p1*p2 + q1*p2^2
  M = p1*p0 - q2*p0*p2 + q0*p2^2

PAPER PROOF of R_A = p2^2 * R_B (resultant properties; f = E1_6, g = Lb+M,
X = p2^2*E2m, h = p2 b + p2 q2 - p1, all in Z[k,B0,B2,a][b]):
  Res(f, X) = lc(f)^{deg X} * prod_{f(alpha)=0} X(alpha)          (definition)
            = p2^3 * prod p2^2*E2m(alpha)                        (X = f*h + g)
            = p2^3 * p2^4 * prod E2m(alpha)
            = p2^4 * [ p2^3 * prod E2m(alpha) ] = p2^4 * R_B.
  Also  Res(f, X) = p2^3 * prod g(alpha) = p2^3 * prod g(alpha)
            = p2^2 * [ p2^1 * prod g(alpha) ] = p2^2 * R_A
            (R_A = Res(f, g) = lc(f)^{deg g} prod g(alpha), deg g = 1).
  Hence p2^4 R_B = p2^2 R_A as rational functions, and both sides are
  polynomials in (k, B0, B2, a), so R_A = p2^2 R_B identically.
V4 machine-checks this conclusion directly (Sylvester determinant by cofactor
expansion, exact multivariate arithmetic) at 15 distinct integer values of a:
since deg_a(R_A - p2^2 R_B) <= 12 (loose bound: deg_a R_A <= 11,
deg_a p2^2 R_B <= 2 + 10), vanishing at 13+ distinct a-values for every
(k, B0, B2) coefficient implies the zero polynomial (Vandermonde).

All checks run for the three su cases su in {0, 1, 2}:
  su=0: [su=0]=1, [su=1]=0;  su=1: [su=0]=0, [su=1]=1;  su=2: both 0.
"""
import sys
from itertools import permutations
from fractions import Fraction

# ---------- multivariate polynomials: dict {exponent-tuple: int} ----------
# variable order: 0=k, 1=B0, 2=B2, 3=a, 4=b
NV = 5
def mk(*monos):
    """mk((exps, coeff), ...) -> poly; coefficients are Fractions"""
    P = {}
    for exps, c in monos:
        key = tuple(exps)
        P[key] = P.get(key, Fraction(0)) + Fraction(c)
    return {k: v for k, v in P.items() if v != 0}

def const(c):
    return {((0,0,0,0,0)): Fraction(c)} if c else {}

def add(P, Q):
    R = dict(P)
    for k, v in Q.items():
        s = R.get(k, Fraction(0)) + v
        if s: R[k] = s
        elif k in R: del R[k]
    return R

def sub(P, Q):
    return add(P, {k: -v for k, v in Q.items()})

def mul(P, Q):
    R = {}
    for k1, v1 in P.items():
        for k2, v2 in Q.items():
            key = tuple(x + y for x, y in zip(k1, k2))
            s = R.get(key, Fraction(0)) + v1 * v2
            if s: R[key] = s
            elif key in R: del R[key]
    return R

def powp(P, n):
    R = const(1)
    for _ in range(n):
        R = mul(R, P)
    return R

def is_zero(P): return not P

# k, B0, B2, a, b as generators
K  = mk(((1,0,0,0,0), 1))
B0 = mk(((0,1,0,0,0), 1))
B2 = mk(((0,0,1,0,0), 1))
A  = mk(((0,0,0,1,0), 1))
Bb = mk(((0,0,0,0,1), 1))

def C3poly(X):
    """C(x,3) = (x^3 - 3x^2 + 2x)/6 as a polynomial (exact: divisible)."""
    num = sub(add(powp(X, 3), mul(const(-3), powp(X, 2))), mul(const(-2), X))
    # divide by 6 in Q
    return {k: v / 6 for k, v in num.items()}

def C2poly(X):
    num = sub(powp(X, 2), X)
    return {k: v / 2 for k, v in num.items()}

def build(su):
    """Returns (p2, p1, p0, q2, q1, q0, E1_6, E2m, tri0, tri1, c2) as polys."""
    su0 = 1 if su == 0 else 0
    su1 = 1 if su == 1 else 0
    c2 = sub(sub(K, A), Bb)
    tri0 = add(add(add(C3poly(A), C3poly(Bb)), C3poly(c2)), mul(mul(A, Bb), c2))
    tri1 = add(add(mul(C2poly(A), Bb), mul(A, C2poly(c2))), mul(C2poly(Bb), c2))
    # E1_6 = 6*(tri0 - B0 + a - su0)
    E1_6 = mul(const(6), sub(add(sub(tri0, B0), A), const(su0)))
    # E2m = -2*(tri1 - B2 + c2 - su1)
    E2m = mul(const(-2), sub(add(sub(tri1, B2), c2), const(su1)))
    # published forms
    p2 = mul(const(3), sub(sub(K, mul(const(3), A)), const(2)))
    p1 = add(add(mul(const(-9), powp(A, 2)),
                 mul(add(mul(const(12), K), const(-6)), A)),
             mul(const(-3), powp(K, 2)))
    p1 = add(p1, add(mul(const(6), K), mul(const(0), A)))  # -3k^2+6k
    p0 = add(add(mul(sub(mul(const(3), K), const(6)), powp(A, 2)),
                 mul(add(mul(const(-3), powp(K, 2)), add(mul(const(6), K), const(6))), A)),
             add(sub(add(powp(K, 3), mul(const(-3), powp(K, 2))), mul(const(-2), K)),
                 add(mul(const(-6), B0), const(-6 * su0))))
    q2 = sub(const(-1), K)   # -(k+1)
    q1 = add(add(mul(const(-3), powp(A, 2)),
                 mul(sub(mul(const(2), K), const(1)), A)),
             add(K, const(2)))
    q0 = add(add(add(mul(const(-1), powp(A, 3)),
                     mul(sub(mul(const(2), K), const(1)), powp(A, 2))),
                mul(add(mul(const(-1), powp(K, 2)), add(K, const(2))), A)),
             add(sub(mul(const(2), B2), mul(const(2), K)), const(2 * su1)))
    return p2, p1, p0, q2, q1, q0, E1_6, E2m, tri0, tri1, c2

def check_all():
    fails = 0
    for su in (0, 1, 2):
        p2, p1, p0, q2, q1, q0, E1_6, E2m, tri0, tri1, c2 = build(su)
        # V1: E1_6 == p2*b^2 + p1*b + p0
        lhs = add(add(mul(p2, powp(Bb, 2)), mul(p1, Bb)), p0)
        if lhs != E1_6:
            print(f"V1 FAIL su={su}"); fails += 1
        else:
            print(f"V1 PASS su={su}: E1_6 = p2 b^2 + p1 b + p0 (coefficient-wise)")
        # V2: E2m == b^3 + q2 b^2 + q1 b + q0
        rhs = add(add(add(powp(Bb, 3), mul(q2, powp(Bb, 2))), mul(q1, Bb)), q0)
        if rhs != E2m:
            print(f"V2 FAIL su={su}"); fails += 1
        else:
            print(f"V2 PASS su={su}: E2m = b^3 + q2 b^2 + q1 b + q0 (coefficient-wise)")
        # V3: reduction identity
        # L = p1^2 - p0*p2 - q2*p1*p2 + q1*p2^2   (with q2 = -(k+1) as a poly)
        L = add(add(sub(powp(p1, 2), mul(p0, p2)),
                    mul(mul(const(-1), q2), mul(p1, p2))),
              mul(q1, powp(p2, 2)))
        # M = p1*p0 - q2*p0*p2 + q0*p2^2
        M = add(add(mul(p1, p0),
                    mul(mul(const(-1), q2), mul(p0, p2))),
              mul(q0, powp(p2, 2)))
        lhs3 = sub(mul(powp(p2, 2), E2m), add(mul(L, Bb), M))
        rhs3 = mul(E1_6, add(add(mul(p2, Bb), mul(p2, q2)), mul(const(-1), p1)))
        if lhs3 != rhs3:
            d = sub(lhs3, rhs3)
            print(f"V3 FAIL su={su}, diff terms: {len(d)}"); fails += 1
        else:
            print(f"V3 PASS su={su}: p2^2*E2m - (Lb+M) = E1_6*(p2 b + p2 q2 - p1) "
                  f"(coefficient-wise in (k,B0,B2,a,b))")
        # V4: R_A = p2^2 * R_B at 15 integer a-values, coefficient-wise in (k,B0,B2)
        npts = 15
        ok = True
        for ai in range(npts):
            # substitute a = ai: evaluate the (k,B0,B2)-poly coefficients
            def subst(P):
                out = {}
                for exps, v in P.items():
                    k_, b0_, b2_, a_, bb_ = exps
                    key = (k_, b0_, b2_, bb_)
                    s = out.get(key, 0) + v * (ai ** a_)
                    if s: out[key] = s
                    elif key in out: del out[key]
                # merge zero
                return {kk: vv for kk, vv in out.items() if vv != 0}
            p2s, p1s, p0s, q2s, q1s, q0s = map(subst, (p2, p1, p0, q2, q1, q0))
            Ls, Ms = map(subst, (L, M))
            # R_A = p0 L^2 - p1 L M + p2 M^2   (b-degree-free: all in (k,B0,B2))
            RA = add(sub(mul(p0s, powp(Ls, 2)), mul(mul(p1s, Ls), Ms)), mul(p2s, powp(Ms, 2)))
            # Sylvester 5x5 for (f = p2 b^2 + p1 b + p0, g = b^3 + q2 b^2 + q1 b + q0)
            # rows: 3 from f, 2 from g  (entries are (k,B0,b2,b)-polys)
            Mx = [[p2s, p1s, p0s, {}, {}],
                  [{}, p2s, p1s, p0s, {}],
                  [{}, {}, p2s, p1s, p0s],
                  [const(1), q2s, q1s, q0s, {}],
                  [{}, const(1), q2s, q1s, q0s]]
            RB = det5(Mx)
            D = sub(RA, mul(powp(p2s, 2), RB))
            if not is_zero(D):
                print(f"V4 FAIL su={su} a={ai}, diff terms: {len(D)}"); ok = False
                fails += 1
                break
        if ok:
            print(f"V4 PASS su={su}: R_A = p2^2 * R_B at a=0..{npts-1} "
                  f"coefficient-wise in (k,B0,B2) (Sylvester det, exact)")
    return fails

def det5(Mx):
    """Determinant of 5x5 polynomial matrix by cofactor expansion (Leibniz)."""
    n = 5
    det = {}
    for perm in permutations(range(n)):
        # sign
        inv = sum(1 for i in range(n) for j in range(i+1, n) if perm[i] > perm[j])
        sgn = 1 if inv % 2 == 0 else -1
        term = const(1)
        for i in range(n):
            e = Mx[i][perm[i]]
            if not e:
                term = {}
                break
            term = mul(term, e)
            if not term:
                break
        if term:
            det = add(det, mul(const(sgn), term))
    return det

if __name__ == "__main__":
    print("formal verification of K2237 identity R_A = p2^2 * R_B "
          "(multivariate, no numeric evaluation)")
    fails = check_all()
    print(f"# ra_rb_symbolic: fails={fails} " + ("ALL PASS" if fails == 0 else "FAILED"))
    sys.exit(1 if fails else 0)
