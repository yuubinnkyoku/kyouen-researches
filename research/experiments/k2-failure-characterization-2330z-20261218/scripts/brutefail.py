#!/usr/bin/env python3
"""Theorem F, independent brute-force leg (no closed-form W/D used for the
failure decision): for every k=2 class m = p^2*u <= BOUND (p = A^2+B^2 prime,
u odd with all prime factors = 3 mod 4), rebuild the 10-point set
B(m) = {(0,+-M), (+-x1,+-h1), (+-x2,+-h2)} (S10a parameterization), then:
  W_brute = min over all C(10,5)=252 subsets of max(x-range, y-range)
  D_brute = min over all 252 subsets of max(range(x-y), range(x+y))
  failure <=> W_brute == D_brute
and verify: failure <=> A^2-4AB-B^2 > 0 (Theorem F), plus cross-checks
W_brute == S10b closed form, D_brute == min(delta1,delta2) (D2), and for
failures W_brute == 2*x2 == 8AB(A^2-B^2)u with W == 0 mod 16.
Also verifies each point lies on x^2+y^2 = m^2 with x = 0 mod 4, that the
10 points are distinct, and that B(m) has no other lattice points (full
circle enumeration for m <= BOUND).
"""
import sys
from itertools import combinations
from math import gcd, isqrt

BOUND = int(sys.argv[1]) if len(sys.argv) > 1 else 10**5
CIRCLE_LIMIT = int(sys.argv[2]) if len(sys.argv) > 2 else 10**5  # full-circle check only for m <= this

def is_prime(n):
    if n < 2: return False
    if n < 40: return n in (2,3,5,7,11,13,17,19,23,29,31,37)
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % p == 0: return False
    d = n - 1; r = 0
    while d % 2 == 0: d //= 2; r += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a, d, n)
        if x in (1, n-1): continue
        for _ in range(r-1):
            x = x*x % n
            if x == n-1: break
        else:
            return False
    return True

def rep(p):
    """unique A>B>=1 with A^2+B^2=p (p prime = 1 mod 4)"""
    for B in range(1, isqrt(p)):
        A = isqrt(p - B*B)
        if A*A + B*B == p and A > B:
            return A, B
    raise AssertionError

# 3-mod-4-smooth odd u <= limit
def smooth3(limit):
    ps = [q for q in range(3, isqrt(limit)+1, 2) if q % 4 == 3 and is_prime(q)]
    out = []
    def rec(i, v):
        out.append(v)
        for k in range(i, len(ps)):
            w = v * ps[k]
            if w > limit: break
            rec(k, w)
    rec(0, 1)
    # include primes 3 mod 4 above sqrt(limit) too
    extra = [q for q in range(3, limit+1, 2) if q % 4 == 3 and is_prime(q)]
    s = set(out) | set(q for q in extra if q <= limit)
    for q in extra:
        for v in list(s):
            w = v * q
            if w <= limit and w not in s:
                s.add(w)
    return sorted(x for x in s if x <= limit)

pmax = isqrt(BOUND)
us = smooth3(BOUND // 25)  # p >= 5 so u <= BOUND/25
n_classes = 0
n_fail = 0
mismatch = []
fail_mod16_bad = []
formula_bad = []
WmD_bad = []
examples = []
for p in range(5, pmax + 1, 2):
    if p % 4 != 1 or not is_prime(p):
        continue
    A, B = rep(p)
    assert gcd(A, B) == 1 and (A % 2) != (B % 2) and A > B >= 1
    for u in us:
        m = p * p * u
        if m > BOUND:
            continue
        n_classes += 1
        M = p * p * u
        x1 = 2*A*B*p*u; h1 = (A*A-B*B)*p*u
        x2 = 4*A*B*(A*A-B*B)*u; h2 = abs(A**4-6*A*A*B*B+B**4)*u
        pts = [(0, M), (0, -M), (x1, h1), (x1, -h1), (-x1, h1), (-x1, -h1),
               (x2, h2), (x2, -h2), (-x2, h2), (-x2, -h2)]
        assert len(set(pts)) == 10
        for (x, y) in pts:
            assert x*x + y*y == m*m and x % 4 == 0
        # full circle check: B(m) must be exactly these 10 points
        if m <= CIRCLE_LIMIT:
            circle = []
            for x in range(-m, m+1):
                y2 = m*m - x*x
                y = isqrt(y2)
                if y*y == y2 and x % 4 == 0:
                    circle.append((x, y))
                    if y != 0: circle.append((x, -y))
            assert sorted(circle) == sorted(pts), (m, sorted(circle), sorted(pts))
        # brute W and D
        Wb = None; Db = None
        for idx in combinations(range(10), 5):
            xs = [pts[i][0] for i in idx]
            ys = [pts[i][1] for i in idx]
            us_ = [pts[i][0]-pts[i][1] for i in idx]
            vs = [pts[i][0]+pts[i][1] for i in idx]
            sp = max(xs) - min(xs)
            sy = max(ys) - min(ys)
            if sy > sp: sp = sy
            su = max(us_) - min(us_)
            sv = max(vs) - min(vs)
            if sv > su: su = sv
            if Wb is None or sp < Wb: Wb = sp
            if Db is None or su < Db: Db = su
        isfail = (Wb == Db)
        pos = (A*A - 4*A*B - B*B) > 0
        if isfail != pos and len(mismatch) < 20:
            mismatch.append((m, A, B, p, u, Wb, Db))
        if isfail:
            n_fail += 1
            if Wb % 16 != 0 and len(fail_mod16_bad) < 20:
                fail_mod16_bad.append((m, A, B, Wb))
            if Wb != 2*x2 or Db != 2*x2:
                if len(WmD_bad) < 20:
                    WmD_bad.append((m, A, B, Wb, Db, 2*x2))
            if len(examples) < 10:
                examples.append((m, A, B, p, u, Wb))
        # closed-form cross-checks (S10b, D2)
        mx = max(x1,x2); mh = max(h1,h2); nh = min(h1,h2)
        W1 = min(max(mx, M+mh), max(mx+x2, M+h1), max(x1+mx, M+h2),
                 max(2*mx, M-nh), max(x1+mx, h1+mh), max(x2+mx, h2+mh),
                 max(2*x1, M+h1), max(2*x2, M+h2))
        d1 = max(x1-h1, x2-h2) + max(M, x1+h1, x2+h2)
        d2 = 2*max(M, x2+h2)
        D1 = min(d1, d2)
        if Wb != W1 or Db != D1:
            if len(formula_bad) < 20:
                formula_bad.append((m, A, B, p, u, Wb, W1, Db, D1))
print('bound:', BOUND)
print('k=2 classes:', n_classes)
print('brute failures:', n_fail)
print('mismatches (failure status vs A^2-4AB-B^2>0):', mismatch)
print('failure W mod 16 violations:', fail_mod16_bad)
print('failure W=D=2x2 violations:', WmD_bad)
print('closed-form W/D mismatches:', formula_bad)
print('failure examples (m,A,B,p,u,W):', examples)
ok = (not mismatch and not fail_mod16_bad and not WmD_bad and not formula_bad)
print('BRUTEFAIL OK' if ok else 'BRUTEFAIL MISMATCH')
sys.exit(0 if ok else 1)
