"""Exact univariate polynomial machinery over Fraction.
Polynomials are lists of coefficients (poly[i] = coeff of t^i), trailing zeros trimmed.
Supports Sturm-based real root isolation with exact rational arithmetic.
(Fetch-backed from kyouen-researches k3-prelim-0010z kit scripts/poly.py @ a42c3ef269,
 itself copied verbatim from rung-census-1e7-k1k2-closedform-2100z; unmodified.)
"""
from fractions import Fraction
from math import gcd


def trim(a):
    while a and a[-1] == 0:
        a = a[:-1]
    return a

def padd(a, b):
    n = max(len(a), len(b))
    return trim([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)])

def psub(a, b):
    n = max(len(a), len(b))
    return trim([(a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0) for i in range(n)])

def pmul(a, b):
    if not a or not b:
        return []
    r = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            r[i + j] += x * y
    return trim(r)

def pneg(a):
    return [-x for x in a]

def peval(a, x):
    r = Fraction(0)
    for c in reversed(a):
        r = r * x + c
    return r

def deriv(a):
    return trim([a[i] * i for i in range(1, len(a))])

def pdivmod(a, b):
    """Exact division: returns (q, r) with a = q*b + r, deg r < deg b."""
    a = a[:]
    assert b and b[-1] != 0
    db = len(b) - 1
    lc = b[-1]
    q = [Fraction(0)] * max(0, len(a) - db)
    while len(a) - 1 >= db and a:
        d = len(a) - 1 - db
        c = a[-1] / lc
        q[d] = c
        for i in range(len(b)):
            a[d + i] -= c * b[i]
        a = trim(a)
    return trim(q), a

def pgcd(a, b):
    while b:
        _, r = pdivmod(a, b)
        a, b = b, r
    if a and a[-1] != 0:
        s = a[-1]
        a = [x / s for x in a]
    return a

def to_int_poly(a):
    """Scale a rational poly to a primitive integer poly (positive leading coeff)."""
    den = 1
    for c in a:
        den = den * c.denominator // gcd(den, c.denominator)
    b = [int(c * den) for c in a]
    g = 0
    for c in b:
        g = gcd(g, abs(c))
    if g:
        b = [c // g for c in b]
    if b and b[-1] < 0:
        b = [-c for c in b]
    return b

def squarefree(a):
    d = deriv(a)
    if not d:
        return a
    g = pgcd(a, d)
    if not g:
        return a
    q, _ = pdivmod(a, g)
    return q

def sturm_chain(a):
    chain = [a[:]]
    r = deriv(a)
    chain.append(trim(r))
    while True:
        _, rem = pdivmod(chain[-2], chain[-1])
        if not rem:
            break
        chain.append(trim([-c for c in rem]))
    return chain

def sign_at(chain, x):
    signs = []
    for p in chain:
        v = peval(p, x)
        if v == 0:
            continue
        signs.append(1 if v > 0 else -1)
    var = 0
    for i in range(1, len(signs)):
        if signs[i] != signs[i - 1]:
            var += 1
    return var

def count_roots(chain, a, b):
    """Number of distinct real roots in (a, b]."""
    return sign_at(chain, a) - sign_at(chain, b)

def cauchy_bound(intpoly):
    an = abs(intpoly[-1])
    if len(intpoly) == 1:
        return Fraction(0)
    m = max(abs(c) for c in intpoly[:-1])
    return Fraction(m, an) + 1

def isolate_roots(a, lo, hi):
    """Isolate all distinct real roots of poly a in the OPEN interval (lo, hi)."""
    a = trim(a[:])
    if not a:
        return [], []
    ints = to_int_poly(a)
    if len(ints) == 1:
        return [], []
    sf = squarefree([Fraction(c) for c in ints])
    sf = to_int_poly(sf)
    if len(sf) == 1:
        return [], []
    rat_roots = []
    const = sf[0]
    if const != 0:
        lead = sf[-1]
        for p in _divisors(abs(const)):
            for q in _divisors(abs(lead)):
                cand = Fraction(p, q)
                if lo < cand < hi and peval([Fraction(c) for c in sf], cand) == 0:
                    rat_roots.append(cand)
    rat_roots = sorted(set(rat_roots))
    rest = [Fraction(c) for c in sf]
    for rr in rat_roots:
        rest = _deflate(rest, rr)
    rest = to_int_poly(rest)
    irr_intervals = []
    if len(rest) > 1:
        chain = sturm_chain([Fraction(c) for c in rest])
        B = cauchy_bound(rest)
        wl = max(lo, -B)
        wr = min(hi, B)
        if wl < wr:
            n = count_roots(chain, wl, wr)
            if n > 0:
                irr_intervals = _bisect_isolate(chain, wl, wr, n)
        refined = []
        for (a, b) in irr_intervals:
            while any(a <= rr <= b for rr in rat_roots):
                if a in rat_roots:
                    l_, h_ = a, b
                    while l_ in rat_roots:
                        m = (l_ + h_) / 2
                        if count_roots(chain, m, h_) == 1:
                            l_ = m
                        else:
                            h_ = m
                    a = l_
                elif b in rat_roots:
                    l_, h_ = a, b
                    while h_ in rat_roots:
                        m = (l_ + h_) / 2
                        if count_roots(chain, l_, m) == 1:
                            h_ = m
                        else:
                            l_ = m
                    b = h_
                else:
                    m = (a + b) / 2
                    if count_roots(chain, a, m) == 1:
                        b = m
                    else:
                        a = m
            refined.append((a, b))
        irr_intervals = refined
    return irr_intervals, rat_roots

def _deflate(a, r):
    q, rem = pdivmod(a, [Fraction(-r), Fraction(1)])
    assert not rem
    return q

def _divisors(n):
    ds = []
    i = 1
    while i * i <= n:
        if n % i == 0:
            ds.append(i)
            if i != n // i:
                ds.append(n // i)
        i += 1
    return ds

def _bisect_isolate(chain, lo, hi, n):
    out = []
    stack = [(lo, hi, n)]
    while stack:
        a, b, k = stack.pop()
        if k == 1:
            out.append((a, b))
            continue
        m = (a + b) / 2
        k1 = count_roots(chain, a, m)
        k2 = k - k1
        if k1 > 0:
            stack.append((a, m, k1))
        if k2 > 0:
            stack.append((m, b, k2))
    return sorted(out)

def refine_interval(chain, a, b, width):
    while b - a > width:
        m = (a + b) / 2
        if count_roots(chain, a, m) == 1:
            b = m
        else:
            a = m
    return a, b
