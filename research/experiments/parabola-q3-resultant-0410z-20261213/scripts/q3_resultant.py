#!/usr/bin/env python3
"""q3_resultant.py -- q=3 moment-constrained exact-accounting check for
budget-1 boards (k, n_b(k)) via b-resultant elimination in c0.

New system (0410z fast-lane session). The published hybrid_q3.mjs solves the
tri[0] quadratic for EVERY c0 in its moment class (O(k) per board, BigInt);
at k = 115,965,452 that is ~3.9e7 heavy iterations. Here the system is
eliminated to a single univariate polynomial in c0 whose integer roots are
found exactly (Sturm isolation / modular CRT), i.e. O(1) algebra.

For a moment candidate (S, Q), su = S*k*(k-3)/2 mod 3, the accounting system
in (a, b) = (c0, c1), c2 = k-a-b, is (published K2227 exact accounting):
  E1: tri[0](a,b) = B[0] - a + [su=0]     (exact QUADRATIC in b: the b^3
       terms of C(b,3) and C(c2,3) cancel -- published observation)
  E2: tri[1](a,b) = B[2] - c2 + [su=1]    (cubic in b)
  (the s=2 equation is dependent: e0+e1+e2 = 0 is an identity on budget-1
   boards because C(k,3) = 2n+2-k and exactly one delta fires.)
Polynomial forms in b with coefficients in Z[a] (asserted at 300 random
points per system against direct combinatorial counts):
  E1_6 = 6*E1 = p2(a) b^2 + p1(a) b + p0(a)
    p2 = 3(k-3a-2)
    p1 = 3(k-a)(3a-k+2) = -9a^2 + (12k-6)a + (-3k^2+6k)
    p0 = 6(C(a,3)+C(k-a,3)) - 6B[0] + 6a - 6[su=0]
       = (3k-6)a^2 + (-3k^2+6k+6)a + (k^3-3k^2+2k-6B[0]-6[su=0])
  E2m = -2*E2 = b^3 + q2 b^2 + q1(a) b + q0(a)      (monic)
    q2 = -(k+1)
    q1 = -3a^2 + (2k-1)a + (k+2)
    q0 = -a^3 + (2k-1)a^2 + (-k^2+k+2)a + (2B[2]-2k+2[su=1])
Reduction identity (proven coefficient-wise in b; asserted numerically):
  p2^2 * E2m - (L(a) b + M(a)) = E1_6 * (p2(a) b + p2(a) q2 - p1(a))
  L = p1^2 - p0*p2 - q2*p1*p2 + q1*p2^2
  M = p1*p0 - q2*p0*p2 + q0*p2^2
Consequences (completeness of candidate generation):
  - if p2(a) != 0 and (a,b) solves E1=E2=0 then b is a common root of E1_6
    and (Lb+M), so R_A(a) = Res_b(E1_6, Lb+M) = p0*L^2 - p1*L*M + p2*M^2 = 0;
  - if p2(a) = 0 (a = (k-2)/3, integer iff k = 2 mod 3) the identity forces
    L = p1^2, M = p1*p0 there, hence R_A(a) = 0 as well;
  so EVERY integer solution has R_A(a) = 0.  R_A has degree 11 in a.
System B (independent algebra): R_B(a) = det(Sylvester_5(E1_6, E2m)) by
Laplace expansion (no reduction algebra). det = 0 is necessary for a common
root unconditionally (resultant property; the degenerate p2=0 layouts were
checked directly: the padded 5x5 det reduces to the smaller Sylvester det).
Machine-verified identity, asserted every run: R_A = p2^2 * R_B
(R_A carries the spurious p2-root double factor; R_B is the true resultant,
degree 9).
Integer-root finders (independent algorithms, cross-asserted):
  A: Sturm isolation, exact Fraction arithmetic, squarefree part,
     zeros-dropped sign counts, #(lo,hi] = V(lo)-V(hi) bisection;
  B: full residue scan mod primes with product > k, CRT combine,
     exact integer check.
Both candidate sets are then solved exactly (quadratic in b; degenerate
linear/constant cases handled; constant case falls back to Sturm on the
cubic) and verified against the FULL necessary-condition chain: capacity
c_r <= B[r], first moment b+2c2 = S (mod 3), second moment b+c2 = Q (mod 3),
and direct combinatorial accounting tri[s] = ext[-s] + [s=su].
Brute mode (small k) enumerates all (c0,c1) distributions as a third check.

Usage: python3 q3_resultant.py K [brute]
       python3 q3_resultant.py anchors
       python3 q3_resultant.py selftest
"""
import sys
import random
from math import comb, gcd, isqrt, floor
from fractions import Fraction
from cong_solver import factorize as cs_factorize, solve_x2

# ---------------- polynomial utilities (coefficient lists, low -> high) ----
def ptrim(P):
    i = len(P) - 1
    while i >= 0 and P[i] == 0:
        i -= 1
    return P[:i + 1]

def padd(P, Q):
    n = max(len(P), len(Q))
    R = [0] * n
    for i, c in enumerate(P):
        R[i] += c
    for i, c in enumerate(Q):
        R[i] += c
    return ptrim(R)

def psub(P, Q):
    n = max(len(P), len(Q))
    R = [0] * n
    for i, c in enumerate(P):
        R[i] += c
    for i, c in enumerate(Q):
        R[i] -= c
    return ptrim(R)

def pneg(P):
    return [-c for c in P]

def pmul(P, Q):
    if not P or not Q:
        return []
    R = [0] * (len(P) + len(Q) - 1)
    for i, c in enumerate(P):
        if c:
            for j, d in enumerate(Q):
                R[i + j] += c * d
    return ptrim(R)

def peval(P, x):
    r = 0
    for c in reversed(P):
        r = r * x + c
    return r

def pderiv(P):
    return ptrim([i * P[i] for i in range(1, len(P))])

def pdivmod(P, D):
    """Exact division with remainder over Q. Returns (Q, R), R=[] if exact."""
    P = [Fraction(c) for c in P]
    D = [Fraction(c) for c in D]
    assert D and D[-1] != 0
    if len(P) < len(D):
        return [], ptrim(P)
    R = P[:]
    Q = [Fraction(0)] * (len(P) - len(D) + 1)
    for i in range(len(P) - len(D), -1, -1):
        c = R[i + len(D) - 1] / D[-1]
        Q[i] = c
        if c:
            for j in range(len(D)):
                R[i + j] -= c * D[j]
    return ptrim(Q), ptrim(R[:len(D) - 1])

def pmonic(P):
    if not P:
        return []
    lc = P[-1]
    return ptrim([Fraction(c) / lc for c in P])

def pgcd(A, B):
    A, B = ptrim(A), ptrim(B)
    if not A:
        return ptrim(B)
    if not B:
        return ptrim(A)
    A, B = pmonic(A), pmonic(B)
    while B:
        R = pdivmod(A, B)[1]
        A = B
        B = pmonic(R) if R else []
    return A

# ---------------- Sturm-based integer root finder --------------------------
def sturm_chain(P):
    """P: Fraction-coefficient squarefree poly, deg >= 1."""
    ch = [P]
    d = pderiv(P)
    assert d, "constant polynomial"
    if d[-1] < 0:
        d = pneg(d)
    ch.append(d)
    while len(ch[-1]) > 1:
        R = pdivmod(ch[-2], ch[-1])[1]
        if not R:
            break
        n = ptrim([Fraction(-c) / abs(R[-1]) for c in R])  # negative multiple
        ch.append(n)
    return ch

def Vcount(chain, x):
    signs = []
    for s in chain:
        v = peval(s, x)
        if v > 0:
            signs.append(1)
        elif v < 0:
            signs.append(-1)
    return sum(1 for i in range(len(signs) - 1) if signs[i] != signs[i + 1])

def int_roots_sturm(Pint):
    """All integer roots of a nonzero integer polynomial, exactly."""
    assert Pint and ptrim(Pint)[-1] != 0
    Pint = ptrim(Pint)
    if len(Pint) == 1:
        return []
    P = [Fraction(c) for c in Pint]
    g = pgcd(P, pderiv(P))
    if len(g) > 1:  # nonconstant gcd -> use squarefree part
        P = pdivmod(P, g)[0]
    if P[-1] < 0:
        P = pneg(P)
    chain = sturm_chain(P)
    B = 1 + max(abs(c) for c in P[:-1]) / abs(P[-1])  # Cauchy bound, Fraction
    roots = []

    def rec(lo, hi):
        cnt = Vcount(chain, lo) - Vcount(chain, hi)  # roots in (lo, hi]
        if cnt <= 0:
            return
        if cnt == 1 and hi - lo <= 1:
            m = floor(lo) + 1
            mhi = floor(hi)
            while m <= mhi:
                if peval(Pint, m) == 0:
                    roots.append(m)
                m += 1
            return
        mid = (lo + hi) / 2
        rec(lo, mid)
        rec(mid, hi)

    rec(-B, B)
    return sorted(set(roots))

# ---------------- modular/CRT integer root finder ---------------------------
def _primes_upto(N):
    sieve = bytearray([1]) * (N + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(N) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return [i for i in range(N + 1) if sieve[i]]

def int_roots_modular(Pint, k):
    """Integer roots in [0,k]: full residue scan mod primes (product > k),
    CRT combine, exact check. Complete: any integer root is found."""
    Pint = ptrim(Pint)
    assert Pint and Pint[-1] != 0
    base = max(2, isqrt(k) + 1)
    primes = []
    for p in _primes_upto(max(1000, 4 * base + 40)):
        if p < base:
            continue
        Pp = [c % p for c in Pint]
        if all(c == 0 for c in Pp):
            continue  # bad prime (would report every residue)
        rp = []
        for x in range(p):
            v = 0
            for c in reversed(Pp):
                v = (v * x + c) % p
            if v == 0:
                rp.append(x)
        primes.append((p, rp))
        prod = 1
        for (q, _) in primes:
            prod *= q
        if prod > k:
            break
    assert primes, "no usable primes"
    cands = [0]
    mod = 1
    for (p, rp) in primes:
        new = []
        if mod == 1:
            new = list(rp)
        else:
            inv = pow(mod % p, -1, p)
            for a in cands:
                for r in rp:
                    t = (r - a) * inv % p
                    new.append(a + mod * t)
        cands = new
        mod *= p
    out = []
    for a in sorted(set(cands)):
        if 0 <= a <= k and peval(Pint, a) == 0:
            out.append(a)
    return out

# ---------------- board / moment machinery (published) -----------------------
def moment_candidates(k):
    """All (S, Q) with Q = (N + A2 S^2)/D integral, |S| <= Smax, Q = S (mod 2)."""
    K = k
    C3 = comb(K, 3)
    n = (C3 + K - 2) // 2
    D = K * K - 5 * K + 8
    A2 = (K * K * (K - 3) * (K - 3)) // 2 - 2 * (K - 2)  # 2A
    N = (2 * n * (n + 1) * (2 * n + 1)) // 3              # 2*W3
    Smax = 2 * (3 * n - 3) // (K * (K - 3))
    g = gcd(A2, D)
    if N % g != 0:
        return n, []
    Dp = D // g
    cands = []
    seen = set()
    if Dp == 1:
        for S in range(0, Smax + 1):
            for Sg in ((S,) if S == 0 else (S, -S)):
                num = N + A2 * Sg * Sg
                if num % D == 0:
                    Q = num // D
                    if Q % 2 == Sg % 2 and Sg not in seen:
                        cands.append((Sg, Q))
                        seen.add(Sg)
        return n, sorted(cands)
    c = (-(N // g) * pow(A2 // g, -1, Dp)) % Dp
    fac = cs_factorize(Dp)
    roots = solve_x2(c, Dp, fac=fac)
    for (r, M) in roots:
        j = 0
        while True:
            for S in ({r + j * M} if j == 0 else {r + j * M, r - j * M}):
                if -Smax <= S <= Smax and S not in seen:
                    num = N + A2 * S * S
                    if num % D == 0:
                        Q = num // D
                        if Q % 2 == S % 2:
                            cands.append((S, Q))
                            seen.add(S)
            if r + j * M > Smax and r - j * M < -Smax:
                break
            j += 1
            if j > 10**9:
                break
    return n, sorted(cands)

def board_counts3(n):
    """Residue counts mod 3 of the integer board [-n, n]."""
    B = []
    for r in range(3):
        nonneg = (n - r) // 3 + 1 if r <= n else 0
        rr = (3 - r) % 3
        if rr == 0:
            neg = n // 3
        elif rr <= n:
            neg = (n - rr) // 3 + 1
        else:
            neg = 0
        B.append(nonneg + neg)
    assert sum(B) == 2 * n + 1
    return B

def tri_counts(c0, c1, c2):
    """Exact 3-subset sum-residue counts mod 3 (published forms)."""
    t0 = comb(c0, 3) + comb(c1, 3) + comb(c2, 3) + c0 * c1 * c2
    t1 = comb(c0, 2) * c1 + comb(c1, 2) * c2 + comb(c2, 2) * c0
    t2 = comb(c0, 2) * c2 + comb(c2, 2) * c1 + comb(c1, 2) * c0
    assert t0 + t1 + t2 == comb(c0 + c1 + c2, 3)
    return t0, t1, t2

# ---------------- system construction ----------------------------------------
def build_polys(k, su, Bc):
    d0 = 1 if su == 0 else 0
    d1 = 1 if su == 1 else 0
    p2 = [3 * (k - 2), -9]
    p1 = [-3 * k * k + 6 * k, 12 * k - 6, -9]
    p0 = [k**3 - 3 * k * k + 2 * k - 6 * Bc[0] - 6 * d0,
          -3 * k * k + 6 * k + 6, 3 * k - 6]
    q2 = [-(k + 1)]
    q1 = [k + 2, 2 * k - 1, -3]
    q0 = [2 * Bc[2] - 2 * k + 2 * d1, -k * k + k + 2, 2 * k - 1, -1]
    return p2, p1, p0, q2, q1, q0

def validate_forms(k, su, Bc, p2, p1, p0, q2, q1, q0, iters=300, seed=1):
    """Assert the polynomial forms and the reduction identity at random
    integer points, against direct combinatorial counts."""
    rng = random.Random(seed * 1000003 + k)
    for _ in range(iters):
        a = rng.randrange(0, k + 1)
        b = rng.randrange(0, k - a + 1)
        c2 = k - a - b
        t0, t1, t2 = tri_counts(a, b, c2)
        e1_6 = 6 * (t0 - (Bc[0] - a + (1 if su == 0 else 0)))
        assert e1_6 == peval(p2, a) * b * b + peval(p1, a) * b + peval(p0, a), \
            f"E1_6 form mismatch at a={a} b={b}"
        e2m = -2 * (t1 - (Bc[2] - c2 + (1 if su == 1 else 0)))
        assert e2m == b**3 + peval(q2, a) * b * b + peval(q1, a) * b + peval(q0, a), \
            f"E2m form mismatch at a={a} b={b}"
    L = padd(psub(psub(pmul(p1, p1), pmul(p0, p2)), pmul(q2, pmul(p1, p2))),
             pmul(q1, pmul(p2, p2)))
    M = padd(psub(pmul(p1, p0), pmul(q2, pmul(p0, p2))), pmul(q0, pmul(p2, p2)))
    for _ in range(iters):
        a = rng.randrange(0, k + 1)
        b = rng.randrange(0, k - a + 1)
        c2 = k - a - b
        t0, t1, t2 = tri_counts(a, b, c2)
        e1_6 = 6 * (t0 - (Bc[0] - a + (1 if su == 0 else 0)))
        e2m = -2 * (t1 - (Bc[2] - c2 + (1 if su == 1 else 0)))
        lhs = peval(p2, a) ** 2 * e2m - (peval(L, a) * b + peval(M, a))
        rhs = e1_6 * (peval(p2, a) * b + peval(p2, a) * peval(q2, a) - peval(p1, a))
        assert lhs == rhs, f"reduction identity mismatch at a={a} b={b}"
    return L, M

def sylvester_det(p2, p1, p0, q2, q1, q0):
    """det of the 5x5 Sylvester matrix of (quadratic, cubic), poly entries."""
    Z = []
    Mtx = [[p2, p1, p0, Z, Z],
           [Z, p2, p1, p0, Z],
           [Z, Z, p2, p1, p0],
           [[1], q2, q1, q0, Z],
           [Z, [1], q2, q1, q0]]

    def det(mat):
        n = len(mat)
        if n == 1:
            return mat[0][0]
        acc = []
        for j in range(n):
            if not mat[0][j]:
                continue
            minor = [row[:j] + row[j + 1:] for row in mat[1:]]
            term = pmul(mat[0][j], det(minor))
            acc = padd(acc, term) if j % 2 == 0 else psub(acc, term)
        return acc

    return det(Mtx)

def feasible_at(k, a, S, Q, su, Bc, p2, p1, p0, q2, q1, q0):
    """All feasible distributions with c0=a: exact solve of E1 in b, then the
    full necessary-condition chain (capacity, moments, direct accounting)."""
    out = []
    m = k - a
    P2, P1, P0 = peval(p2, a), peval(p1, a), peval(p0, a)
    bs = []
    if P2 != 0:
        disc = P1 * P1 - 4 * P2 * P0
        if disc == 0:
            if (-P1) % (2 * P2) == 0:
                bs.append((-P1) // (2 * P2))
        elif disc > 0:
            s = isqrt(disc)
            if s * s == disc:
                den = 2 * P2
                for num in (-P1 - s, -P1 + s):
                    if num % den == 0:
                        bs.append(num // den)
    elif P1 != 0:
        if (-P0) % P1 == 0:
            bs.append((-P0) // P1)
    else:
        if P0 == 0:
            # E1 identically zero at this a: integer roots of the cubic E2m
            qc = [peval(q0, a), peval(q1, a), peval(q2, a), 1]
            bs = [b for b in int_roots_sturm(qc) if 0 <= b <= m]
    for b in sorted(set(bs)):
        if not (0 <= b <= m):
            continue
        c2 = m - b
        if a > Bc[0] or b > Bc[1] or c2 > Bc[2]:
            continue
        if (b + 2 * c2) % 3 != S % 3:
            continue
        if (b + c2) % 3 != Q % 3:
            continue
        t0, t1, t2 = tri_counts(a, b, c2)
        if (t0 == Bc[0] - a + (1 if su == 0 else 0)
                and t1 == Bc[2] - c2 + (1 if su == 1 else 0)
                and t2 == Bc[1] - b + (1 if su == 2 else 0)):
            out.append((a, b, c2))
    return out

def q3_system(k, S, Q, su, Bc, seed=1, verbose=True):
    """Full q=3 check for one (S, Q, su). Returns (feasible, info)."""
    p2, p1, p0, q2, q1, q0 = build_polys(k, su, Bc)
    L, M = validate_forms(k, su, Bc, p2, p1, p0, q2, q1, q0, seed=seed)
    R_A = padd(padd(pmul(p0, pmul(L, L)), pneg(pmul(p1, pmul(L, M)))),
               pmul(p2, pmul(M, M)))
    assert R_A and R_A[-1] != 0, "R_A vanished"
    R_B = sylvester_det(p2, p1, p0, q2, q1, q0)
    # machine-verified identity, asserted every run: R_A = p2^2 * R_B
    p2sq = pmul(p2, p2)
    rel = None
    if pmul(p2sq, R_B) == R_A:
        rel = 1
    elif pmul(p2sq, R_B) == pneg(R_A):
        rel = -1
    assert rel is not None, "R_A = +-p2^2*R_B relation failed"
    roots_A = [a for a in int_roots_sturm(R_A) if 0 <= a <= k]
    roots_B = int_roots_modular(R_B, k)
    # cross-finder agreement on each polynomial (independent algorithms)
    roots_A_mod = int_roots_modular(R_A, k)
    roots_B_st = [a for a in int_roots_sturm(R_B) if 0 <= a <= k]
    assert roots_A == roots_A_mod, \
        f"finder disagreement on R_A: {roots_A} vs {roots_A_mod}"
    assert roots_B == roots_B_st, \
        f"finder disagreement on R_B: {roots_B} vs {roots_B_st}"
    cands = sorted(set(roots_A) | set(roots_B))
    feas = []
    for a in cands:
        feas += feasible_at(k, a, S, Q, su, Bc, p2, p1, p0, q2, q1, q0)
    info = dict(deg=len(R_A) - 1, degB=len(R_B) - 1, rel=rel, roots_A=roots_A,
                roots_B=roots_B, cands=cands)
    if verbose:
        print(f"    R_A deg={info['deg']} R_B deg={info['degB']}  "
              f"relation R_A={'+' if rel == 1 else '-'}p2^2*R_B"
              f"  Sturm(R_A)={roots_A} modular(R_B)={roots_B}")
    return feas, info

def brute_q3(k, cands, Bc):
    """Exhaustive (c0,c1) enumeration for small k; returns set of
    (S, su, c0, c1, c2) passing the full chain."""
    out = set()
    kk = k * (k - 3) // 2
    for (S, Q) in cands:
        for Sg in {S, -S}:
            if S == 0 and Sg < 0:
                continue
            su = (Sg * kk) % 3
            for a in range(k + 1):
                for b in range(k - a + 1):
                    c2 = k - a - b
                    if a > Bc[0] or b > Bc[1] or c2 > Bc[2]:
                        continue
                    if (b + 2 * c2) % 3 != Sg % 3:
                        continue
                    if (b + c2) % 3 != Q % 3:
                        continue
                    t0, t1, t2 = tri_counts(a, b, c2)
                    if (t0 == Bc[0] - a + (1 if su == 0 else 0)
                            and t1 == Bc[2] - c2 + (1 if su == 1 else 0)
                            and t2 == Bc[1] - b + (1 if su == 2 else 0)):
                        out.add((Sg, su, a, b, c2))
    return out

def run(k, brute=False, seed=1):
    n, cands = moment_candidates(k)
    print(f"# q3_resultant: k={k} n_b={n} (budget-1)")
    Bc = board_counts3(n)
    print(f"# board residue counts mod 3: {Bc}")
    if not cands:
        print(f"RESULT: k={k}: KILLED by moment integrality (no S candidates)")
        return []
    print(f"# moment S-candidates: {[(S, Q) for (S, Q) in cands]}")
    total = []
    Qmap = {abs(S): Q for (S, Q) in cands}
    Svals = sorted({Sg for (S, _) in cands for Sg in (S, -S)})
    for idx, Sg in enumerate(Svals):
        Q = Qmap[abs(Sg)]
        su = (Sg * (k * (k - 3) // 2)) % 3
        print(f"  -- S={Sg:+} Q%3={Q % 3} su={su}")
        feas, info = q3_system(k, Sg, Q, su, Bc, seed=seed + idx)
        print(f"     feasible distributions: {len(feas)}"
              + (f" e.g. c={feas[0]}" if feas else ""))
        total += [(Sg, su) + f for f in feas]
    if brute:
        bs = brute_q3(k, cands, Bc)
        ps = set(total)
        print(f"  brute: {len(bs)} feasible; pipeline: {len(ps)}; "
              f"agreement: {bs == ps}")
        assert bs == ps, "BRUTE DISAGREEMENT"
    if not total:
        print(f"RESULT: k={k} n={n}: KILLED at q=3 "
              f"(moment-constrained exact accounting; resultant elimination)")
    else:
        print(f"RESULT: k={k} n={n}: SURVIVES q=3 ({len(total)} feasible) "
              f"-- counting-feasible, NOT an existence claim")
    return total

def self_test():
    # root finders on known polynomials
    # (x-1)(x-7)(x+2)(x^4+5): integer roots {1,7,-2}
    P = pmul(pmul(pmul([-1, 1], [-7, 1]), [2, 1]), [5, 0, 0, 0, 1])
    assert int_roots_sturm(P) == [-2, 1, 7], int_roots_sturm(P)
    assert set(int_roots_modular(P, 100)) == {1, 7}, int_roots_modular(P, 100)
    # with multiplicity
    P2 = pmul(pmul([-1, 1], [-1, 1]), [3, 0, 1])  # (x-1)^2(x^2+3)
    assert int_roots_sturm(P2) == [1]
    assert set(int_roots_modular(P2, 50)) == {1}
    # no integer roots
    P3 = [1, 0, 1]
    assert int_roots_sturm(P3) == []
    assert int_roots_modular(P3, 50) == []
    print("# self-test: root finders PASS")

if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "selftest":
        self_test()
    elif args and args[0] == "anchors":
        EXPECT = {4: "feasible", 12: "kill", 16: "survive", 19: "survive",
                  28: "kill", 56: "kill", 22576: "kill", 25884: "kill",
                  2837612: "kill"}
        for k, exp in EXPECT.items():
            print("=" * 70)
            r = run(k, brute=(k <= 60))
            got = "feasible" if r else "kill"
            ok = (got == exp) or (exp == "survive" and got == "feasible")
            tag = "OK" if ok else "MISMATCH"
            print(f"ANCHOR k={k}: expected {exp}, got {got} -> {tag}")
            assert ok, f"anchor mismatch at k={k}"
        print("ALL ANCHORS PASS")
    else:
        k = int(args[0])
        brute = len(args) > 1 and args[1] == "brute"
        run(k, brute=brute)
