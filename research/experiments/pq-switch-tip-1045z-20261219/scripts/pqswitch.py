#!/usr/bin/env python3
# pqswitch.py — PQ band edge conditions in (p,q): exact algebraization,
#              switch points (sigma1/sigma2/sigma3), band tip, and erratum.
# 2026-12-19 fast lane 1045z session.
# Claim: research/claims/2026-12-19-1045z-pq-switch-tip-claim.md
# Base:  K2662 / kit pq-param-0930z-20261219 (model, spanmin, edge conditions).
#
# Self-contained, Python 3 stdlib only, deterministic (fixed grids and seeds).
#
# Model (K2662): normalized rungs from (s1,s2) = (sin a, sin b), a = 2*phi_max,
# b = 2*phi_min, s2 < s1 side of the unit square:
#   rung0 (0,1), rung1 (x1,h1)=(sin a,cos a), rung2 (x2,h2)=(sin b,cos b),
#   rung3 (x3,h3)=(sin(a+b),|cos(a+b)|), rung4 (x4,h4)=(sin(a-b),cos(a-b)).
# 18-point set = all sign variants (rung0 only y-sign). W = min span over
# 5-subsets, D = same on rotated coords (x-y,x+y); failure <=> gap = D-W = 0.
#
# Half-angle coordinates p = tan(a/2), q = tan(b/2), 0 < q < p < 1:
#   sin a = 2p/(1+p^2), cos a = (1-p^2)/(1+p^2) (same for b with q).
# Numerators (common denominator Dn = (1+p^2)(1+q^2)):
#   x3: N3 = p(1-q^2)+q(1-p^2), x4: N4 = p(1-q^2)-q(1-p^2),
#   h3: C3 = (1-p^2)(1-q^2)-4pq   (valid where a+b < pi/2, checked below),
#   h4: C4 = (1-p^2)(1-q^2)+4pq,  x1: 2p(1+q^2), x2: 2q(1+p^2),
#   h1: (1-p^2)(1+q^2), h2: (1-q^2)(1+p^2).
#
# Band edge tie conditions (competitor span = W; see proof.md):
#   E1: 2*x4 = x3    (all-+x-column subset; low edge, s1 < sigma3)
#   E2: 2*x2 = x1+x4 (subset {(0,1),(-x1,h1),(-x2,h2),(+-x4,h4)}; high edge,
#                     s1 < sigma1; LINEAR in q - the one exception)
#   E3: 2*x2 = x3    (all-+x-column; high edge, sigma1 < s1 < sigma2)
#   E4: 2*x4 = h2+h3 (rung-3 column subset K; low edge, sigma3 < s1 < s1*;
#                     NEW in this kit)
#   B : 2*x2 = h4+h3 (same subset K; high edge, sigma2 < s1 < s1*)
#   T1: a = 2b       (degeneration line rung2 = rung4)
#   T2: 2*x2 = h2+h3 (merged K-tie on the degeneration line; at the tip)
# All except E2 reduce to the "root-pair-reciprocal quadratic" form
#   a(p)*(q^2-1) + b(p)*q  = 0.
#
# Output: stdout and outputs/pqswitch.log (byte-identical across runs).

import sys, os
from math import sqrt, asin, sin
from fractions import Fraction
from itertools import combinations

LINES = []
def P(s=""):
    LINES.append(str(s)); print(s, flush=True)

FAILS = []
def check(name, ok, detail=""):
    if not ok:
        FAILS.append(name)
        P("  [FAIL] %s  %s" % (name, detail))
    return ok

# ============================================================
# Part 0: polynomial engine
# ============================================================

def ptrim(a):
    r = list(a)
    while r and r[-1] == 0: r.pop()
    return r if r else [0]

def padd(a, b):
    n = max(len(a), len(b)); r = [0]*n
    for i, c in enumerate(a): r[i] += c
    for i, c in enumerate(b): r[i] += c
    return ptrim(r)

def psub(a, b):
    return padd(a, [-c for c in b])

def pmul(a, b):
    r = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): r[i+j] += x*y
    return ptrim(r)

def ppow(a, k):
    r = [1]
    for _ in range(k): r = pmul(r, a)
    return r

def peval(a, x):
    v = Fraction(0)
    for c in reversed(a): v = v*x + Fraction(c)
    return v

def _asint(c):
    if isinstance(c, Fraction) and c.denominator == 1: return int(c)
    return c

def pdivmod(a, b):
    a = [Fraction(c) for c in a]; b = [Fraction(c) for c in b]
    db = len(b)-1; q = [Fraction(0)]*max(0, len(a)-db)
    while len(a)-1 >= db and any(a):
        shift = len(a)-1-db
        t = a[-1]/b[-1]
        q[shift] = t
        for i, c in enumerate(b): a[shift+i] -= t*c
        while a and a[-1] == 0: a.pop()
    return ptrim([_asint(c) for c in q]), ptrim([_asint(c) for c in a])

def pdiff(a):
    return ptrim([i*a[i] for i in range(1, len(a))])

def sturm_chain(a):
    a = ptrim(list(a))
    if a[-1] < 0: a = [-c for c in a]
    ap = pdiff(a)
    if ap == [0]: return [a]
    chain = [a, ap]; r0, r1 = a, ap
    from math import gcd
    while True:
        _, rem = pdivmod(r0, r1)
        rem = ptrim(rem)
        if rem == [0]: break
        rem = [-c for c in rem]
        g = 0
        for c in rem:
            g = gcd(g, abs(c.numerator) if isinstance(c, Fraction) else abs(c))
        if g > 1: rem = [c/g for c in rem]
        chain.append(rem); r0, r1 = r1, rem
    return chain

def sturm_count(chain, x):
    vals = []
    for a in chain:
        v = peval(a, x)
        vals.append(1 if v > 0 else (-1 if v < 0 else 0))
    vals = [v for v in vals if v != 0]
    return sum(1 for i in range(len(vals)-1) if vals[i]*vals[i+1] < 0)

def roots_in01(poly):
    return sturm_count(sturm_chain(poly), Fraction(0)) - sturm_count(sturm_chain(poly), Fraction(1))

def bisect_root01(poly, iters=90):
    lo, hi = Fraction(0), Fraction(1)
    flo = peval(poly, lo)
    for _ in range(iters):
        mid = (lo+hi)/2
        fm = peval(poly, mid)
        if fm == 0: return float(mid)
        if flo*fm < 0: hi = mid
        else: lo, flo = mid, fm
    return float((lo+hi)/2)

def pconst(f, g):
    """f == c*g for a nonzero rational constant c? (univariate)"""
    f = ptrim(f); g = ptrim(g)
    if len(f) != len(g): return (False, None)
    c = None
    for x, y in zip(f, g):
        if x == 0 and y == 0: continue
        if x == 0 or y == 0: return (False, None)
        r = Fraction(x, y)
        if c is None: c = r
        elif c != r: return (False, None)
    return (True, c)

def pstr(a):
    a = ptrim(a)
    if a == [0]: return "0"
    terms = []
    for i in range(len(a)-1, -1, -1):
        c = a[i]
        if c == 0: continue
        mag = str(abs(c)) if abs(c) != 1 or i == 0 else ""
        if i == 0: terms.append(("+" if c > 0 else "-") + str(abs(c)))
        elif i == 1: terms.append(("+" if c > 0 else "-") + mag + "p")
        else: terms.append(("+" if c > 0 else "-") + mag + "p^%d" % i)
    s = terms[0]
    if s[0] == "+": s = s[1:]
    for t in terms[1:]:
        s += (" - " + t[1:]) if t[0] == "-" else (" + " + t[1:])
    return s

# bivariate: polynomial in q, coefficients are int-polys in p
def bq_trim(f):
    f = list(f)
    while f and f[-1] == [0]: f.pop()
    return f if f else [[0]]

def bq_add(f, g):
    n = max(len(f), len(g)); r = []
    for i in range(n):
        r.append(padd(f[i] if i < len(f) else [0], g[i] if i < len(g) else [0]))
    return bq_trim(r)

def bq_mul_poly(f, c):
    return bq_trim([pmul(c, x) for x in f])

def bq_mul_q(f, k):
    return bq_trim([[0]]*k + list(f))

def bq_sub(f, g):
    return bq_add(f, bq_mul_poly(g, [-1]))

def bq_evalf(f, p, q):
    v = 0.0
    for i, c in enumerate(f):
        pc = 0.0
        for i0, cc in enumerate(c): pc += cc*p**i0
        v += pc*q**i
    return v

def bq_cmult(f, g):
    """bivariate const-mult: f == c*g componentwise, same shape"""
    f = bq_trim(f); g = bq_trim(g)
    if len(f) != len(g): return (False, None)
    c = None
    for i in range(len(f)):
        if f[i] == [0] and g[i] == [0]: continue
        if f[i] == [0] or g[i] == [0]: return (False, None)
        ok, r = pconst(f[i], g[i])
        if not ok: return (False, None)
        if c is None: c = r
        elif c != r: return (False, None)
    return (True, c)

def resultant_q(f, g):
    """Sylvester resultant in q (coeffs = int polys in p); returns poly in p."""
    f = bq_trim(f); g = bq_trim(g)
    df, dg = len(f)-1, len(g)-1
    if df == 0: return ppow(f[0], dg)
    if dg == 0: return ppow(g[0], df)
    n = df+dg
    M = [[[0]]*n for _ in range(n)]
    for k in range(dg):
        for i in range(df+1): M[k][k+df-i] = f[i]
    for k in range(df):
        for i in range(dg+1): M[dg+k][k+dg-i] = g[i]
    M = [[list(x) for x in row] for row in M]
    prev = [1]; sign = 1
    for k in range(n-1):
        if M[k][k] == [0]:
            sw = None
            for r in range(k+1, n):
                if M[r][k] != [0]: sw = r; break
            if sw is None: return [0]
            M[k], M[sw] = M[sw], M[k]; sign = -sign
        piv = M[k][k]
        for r in range(k+1, n):
            for c in range(k+1, n):
                t = psub(pmul(piv, M[r][c]), pmul(M[r][k], M[k][c]))
                t = pdivmod(t, prev)[0]
                M[r][c] = ptrim([_asint(x) for x in t])
            M[r][k] = [0]
        prev = piv
    return pmul(M[n-1][n-1], [sign])

# ============================================================
# Part 1: exact condition polynomials in Z[p][q]
# ============================================================
P_ = [0, 1]
P2 = pmul(P_, P_)

def nb(x0, x1=None, x2=None, x3=None):
    r = [x0, x1 if x1 is not None else [0], x2 if x2 is not None else [0], x3 if x3 is not None else [0]]
    return bq_trim(r)

N3 = nb(P_, psub([1], P2), pmul([-1], P_))
N4 = nb(P_, psub(P2, [1]), pmul([-1], P_))
C3 = nb(psub([1], P2), pmul([-4], P_), psub(P2, [1]))
C4 = nb(psub([1], P2), pmul([4], P_), psub(P2, [1]))
X1D = nb(pmul([2], P_), [0], pmul([2], P_))
X2D = nb([0], padd(pmul([2], [1]), pmul([2], P2)))   # 2q(1+p^2)
H2D = nb(padd([1], P2), [0], pmul([-1], padd([1], P2)))

AB = {}
def mkpoly(a, b):
    return bq_trim([pmul([-1], a), b, a])   # a(q^2-1)+bq = -a + bq + a q^2

AB["E1"] = (pmul([-1], P_), psub(pmul([3], P2), [3]))
AB["E3"] = (P_, padd([1], pmul([3], P2)))
AB["E4"] = (psub([1], pmul([2], P_)), psub(padd(pmul([2], P2), pmul([2], P_)), [2]))
AB["B"]  = (psub([1], P2), pmul([2], padd([1], P2)))
AB["T1"] = (P_, [2])
AB["T2"] = ([1], padd(padd([2], pmul([2], P_)), pmul([2], P2)))
COND = {k: mkpoly(a, b) for k, (a, b) in AB.items()}
COND["E2"] = bq_trim([pmul([2], P_), pmul([-1], padd(P2, [3]))])   # 2p-(p^2+3)q

def cleared(name):
    if name == "E1": return bq_sub(bq_mul_poly(N4, [4]), bq_mul_poly(N3, [2]))
    if name == "E2": return bq_sub(bq_sub(bq_mul_poly(X2D, [2]), X1D), bq_mul_poly(N4, [2]))
    if name == "E3": return bq_sub(bq_mul_poly(X2D, [2]), bq_mul_poly(N3, [2]))
    if name == "E4": return bq_sub(bq_mul_poly(N4, [4]), bq_add(H2D, C3))
    if name == "B":  return bq_sub(bq_mul_poly(X2D, [2]), bq_add(C4, C3))
    if name == "T1": return bq_trim([P_, [-2], pmul([-1], P_)])
    if name == "T2": return bq_sub(bq_mul_poly(X2D, [2]), bq_add(H2D, C3))
    raise KeyError(name)

GEOM = {"E1": "2x4=x3", "E2": "2x2=x1+x4", "E3": "2x2=x3",
        "E4": "2x4=h2+h3", "B": "2x2=h4+h3", "T1": "a=2b", "T2": "2x2=h2+h3"}

P()
P("==================================================================")
P("pqswitch.py - PQ band edges in (p,q): exact algebraization (1045z)")
P("==================================================================")
P()
P("== Part 1: condition polynomials and the a(q^2-1)+bq form ==")
for name in ["E1", "E2", "E3", "E4", "B", "T1", "T2"]:
    ok, c = bq_cmult(cleared(name), COND[name])
    check("clear-%s" % name, ok, "cleared != const*registered")
    if name == "E2":
        P("  %-3s %-12s  LINEAR in q: (p^2+3)q - 2p = 0   [cleared/const=%s]" % (name, GEOM[name], c))
    else:
        a, b = AB[name]
        check("shape-%s" % name, COND[name][0] == pmul([-1], COND[name][2]), "shape")
        P("  %-3s %-12s  a(q^2-1)+bq:  a = %-12s b = %s   [cleared/const=%s]"
          % (name, GEOM[name], pstr(a), pstr(b), c))

def rungs(s1, s2):
    c1 = sqrt(1-s1*s1); c2 = sqrt(1-s2*s2)
    return [(0.0, 1.0), (s1, c1), (s2, c2),
            (s1*c2 + c1*s2, abs(c1*c2 - s1*s2)),
            (abs(s1*c2 - c1*s2), c1*c2 + s1*s2)]

P()
P("  half-angle check (p = tan(a/2), q = tan(b/2)) at sample points:")
for (s1, s2) in [(0.30, 0.11), (0.50, 0.25), (0.689, 0.40), (0.75, 0.44),
                 (0.8187, 0.475), (0.8379, 0.456), (0.839287, 0.4777)]:
    rg = rungs(s1, s2)
    p = s1/(1+rg[1][1]); q = s2/(1+rg[2][1])
    x1h = 2*p/(1+p*p); h1h = (1-p*p)/(1+p*p)
    x2h = 2*q/(1+q*q); h2h = (1-q*q)/(1+q*q)
    x3h = 2*(p*(1-q*q)+q*(1-p*p))/((1+p*p)*(1+q*q))
    x4h = 2*(p*(1-q*q)-q*(1-p*p))/((1+p*p)*(1+q*q))
    h4h = ((1-p*p)*(1-q*q)+4*p*q)/((1+p*p)*(1+q*q))
    err = max(abs(x1h-rg[1][0]), abs(h1h-rg[1][1]), abs(x2h-rg[2][0]), abs(h2h-rg[2][1]),
              abs(x3h-rg[3][0]), abs(x4h-rg[4][0]), abs(h4h-rg[4][1]))
    check("halfangle", err < 1e-12, "err %.2e at (%.3f,%.3f)" % (err, s1, s2))
P("  all samples < 1e-12: OK")

P()
P("  regime check a+b < pi/2 (h3 = +cos(a+b)) at band/tip sample points:")
for (s1, s2) in [(0.30, 0.201045), (0.50, 0.338610), (0.689017, 0.475371),
                  (0.75, 0.488804), (0.818706, 0.474900), (0.837874, 0.455541),
                  (0.839287, 0.477656), (0.82, 0.496751)]:
    check("regime", asin(s1)+asin(s2) < asin(1.0), "a+b >= pi/2 at (%.4f,%.4f)" % (s1, s2))
P("  all a+b < pi/2: OK (h3 = +cos(a+b) throughout the s2<s1 band and tip)")

# ============================================================
# Part 2: universal lemma
# ============================================================
P()
P("== Part 2: universal lemma for a(q^2-1)+bq quadratics ==")
P("  For F = aF(q^2-1)+bF*q, G = aG(q^2-1)+bG*q with det = aF*bG - bF*aG:")
P("    Res_q(F,G) = -(det)^2 ;  aG*F - aF*G = -det*q ;  bG*F - bF*G = det*(q^2-1)")
QUAD = ["E1", "E3", "E4", "B", "T1", "T2"]
def detFG(F, G):
    aF, bF = AB[F]; aG, bG = AB[G]
    return psub(pmul(aF, bG), pmul(bF, aG))

for i, F in enumerate(QUAD):
    for G in QUAD[i+1:]:
        d = detFG(F, G)
        res = resultant_q(COND[F], COND[G])
        expect = pmul([-1], pmul(d, d))
        ok, c = pconst(res, expect)
        check("res-%s-%s" % (F, G), ok, "Res=%s" % pstr(res)[:70])
        aF, bF = AB[F]; aG, bG = AB[G]
        lhs1 = bq_sub(bq_mul_poly(COND[F], aG), bq_mul_poly(COND[G], aF))
        rhs1 = bq_mul_q([pmul([-1], d)], 1)
        ok1, _ = bq_cmult(lhs1, rhs1)
        check("syz1-%s-%s" % (F, G), ok1, "")
        lhs2 = bq_sub(bq_mul_poly(COND[F], bG), bq_mul_poly(COND[G], bF))
        rhs2 = bq_trim([pmul([-1], d), [0], d])
        ok2, _ = bq_cmult(lhs2, rhs2)
        check("syz2-%s-%s" % (F, G), ok2, "")
P("  all 15 pairs: resultants = -(det)^2 and both syzygies hold exactly: OK")

P()
P("  proportionality determinants det = a_F*b_G - b_F*a_G:")
P("    det(E3,B)  = %s   [sigma2: high edge switch E3 -> B]" % pstr(detFG("E3", "B")))
P("    det(E1,E4) = %s   [sigma3: low edge switch E1 -> E4]" % pstr(detFG("E1", "E4")))
P("    det(T1,T2) = %s   [tip: degeneration meets merged edge]" % pstr(detFG("T1", "T2")))
P("    det(E4,B)  = %s   [low and high K-branches cross]" % pstr(detFG("E4", "B")))
P("    det(E1,B)  = %s   [beyond-tip crossing, outside the band]" % pstr(detFG("E1", "B")))
# det(E4,B) factorization: 2(p-2)(p^3+p^2+p-1)
dB4 = detFG("E4", "B")
fac = pmul(psub(P_, [2]), [-1, 1, 1, 1])
ok, c = pconst(dB4, pmul([2], fac))
check("det(E4,B)-factor", ok, pstr(dB4))
P("  det(E4,B) = 2(p-2)(p^3+p^2+p-1): the low-edge E4 branch and the high-edge")
P("  B branch cross exactly at the tip point p* (same cubic as det(T1,T2)/2).")

# ============================================================
# Part 3: sigma1 = E2 /\ E3
# ============================================================
P()
P("== Part 3: sigma1 = E2/\\E3 (E2 linear: q = 2p/(p^2+3)) ==")
A3 = COND["E3"]
den = padd([3], P2); num = pmul([2], P_)
t0 = pmul(A3[0], ppow(den, 2))
t1 = pmul(pmul(A3[1], num), den)
t2 = pmul(A3[2], ppow(num, 2))
tot = padd(padd(t0, t1), t2)
target = pmul(P_, [-3, 0, 18, 0, 5])
ok, c = pconst(tot, target)
check("E2-sub-E3", ok, "")
P("  E3(q=2p/(p^2+3)) * (p^2+3)^2 = p*(5p^4+18p^2-3)   [exact]")
# published form equivalence
num_t = pmul([2], P_); den_t = psub([1], P2)
n2_ = pmul(num_t, num_t); d2_ = pmul(den_t, den_t)
cleared_octic = padd(padd(pmul([25], pmul(n2_, n2_)), pmul([-6], pmul(n2_, d2_))), pmul([-15], pmul(d2_, d2_)))
u = P2
fac1 = padd(pmul([5], pmul(u, u)), padd(pmul([18], u), [-3]))
fac2 = padd(pmul([-3], pmul(u, u)), padd(pmul([18], u), [5]))
prod = pmul(fac1, fac2)
ok, c = pconst(cleared_octic, prod)
check("octic-factors", ok, "")
P("  published 25t^4-6t^2-15 (t = tan a = 2p/(1-p^2)), cleared by (1-p^2)^4:")
P("    = (5u^2+18u-3)(-3u^2+18u+5), u = p^2   [exact]")
n2r = roots_in01(fac2)
check("cofactor-no-root", n2r == 0, "roots=%d" % n2r)
P("    cofactor -3u^2+18u+5 has no root for p in (0,1) (Sturm): in the")
P("    canonical range the published equation <=> 5p^4+18p^2-3 = 0.")

# ============================================================
# Part 4: special points
# ============================================================
P()
P("== Part 4: special points (Sturm-certified unique roots in (0,1)) ==")
def s1_of_p(p): return 2*p/(1+p*p)
def s2_of_q(q): return 2*q/(1+q*q)

def qroot_float(name, pval):
    if name == "E2":
        q = 2*pval/(pval*pval+3)
        return q if 0 < q < pval else None
    a, b = AB[name]
    av = sum(c*pval**i for i, c in enumerate(a))
    bv = sum(c*pval**i for i, c in enumerate(b))
    disc = bv*bv + 4*av*av
    r = None
    for cand in ((-bv + sqrt(disc))/(2*av), (-bv - sqrt(disc))/(2*av)):
        if 0 < cand < pval:
            r = cand
    return r

POLY = {
    "sigma1": [-3, 0, 18, 0, 5],
    "sigma2": ptrim(detFG("E3", "B")),
    "sigma3": ptrim(detFG("E1", "E4")),
    "tip": pdivmod(ptrim(detFG("T1", "T2")), [2])[0],
    "e1b": ptrim(detFG("E1", "B")),
}
NAMES = {"sigma1": "5p^4+18p^2-3",
         "sigma2": "3p^4+2p^3-2p^2+2p-1",
         "sigma3": "4p^3-5p^2-4p+3",
         "tip": "p^3+p^2+p-1",
         "e1b": "3p^4-2p^3-6p^2-2p+3"}
PTS = {}
for key in ["sigma1", "sigma2", "sigma3", "tip", "e1b"]:
    poly = POLY[key]
    n = roots_in01(poly)
    check("roots-%s" % key, n == 1, "count %d" % n)
    if n != 1:
        P("  %-7s %s : roots in (0,1) = %d  (unexpected)" % (key, NAMES[key], n))
        continue
    r = bisect_root01(poly)
    s1v = s1_of_p(r)
    PTS[key] = (r, s1v)
    note = "  (beyond the tip: outside the band)" if key == "e1b" else ""
    P("  %-7s %-24s p = %.15f  s1 = %.15f%s" % (key, NAMES[key], r, s1v, note))
P()
order = [PTS[k][1] for k in ["sigma1", "sigma2", "sigma3", "tip"]]
check("order", order[0] < order[1] < order[2] < order[3], str(order))
P("  order sigma1 < sigma2 < sigma3 < s1*: OK (%.9f < %.9f < %.9f < %.9f)"
  % (order[0], order[1], order[2], order[3]))

P()
P("  s1-space resultants Res_p(f(p), s1*(1+p^2)-2p):")
for key in ["sigma1", "sigma2", "sigma3", "tip"]:
    f = POLY[key]
    fp = [[c] for c in f]                    # coeffs as constant polys in s1
    gp = [[0, 1], [-2], [0, 1]]             # s1*p^2 - 2p + s1
    res = resultant_q(fp, gp)               # poly in s1
    P("    %-7s -> %s" % (key, pstr(res)))
ok, c = pconst(resultant_q([[c] for c in POLY["tip"]], [[0, 1], [-2], [0, 1]]),
               [-2, 0, 2, 1])
check("tip-s1-cubic", ok, "")
P("    tip: s1* is the unique real root of s1^3 + 2*s1^2 - 2 = 0.")

P()
P("  s2* (tip s2-coordinate) and merged conditions at the tip:")
pstar = PTS["tip"][0]
qstar = qroot_float("T1", pstar)
s2star = s2_of_q(qstar)
P("    p* = %.15f  q* = %.15f  s2* = %.15f" % (pstar, qstar, s2star))
for nm in ["T1", "T2", "E4", "B"]:
    v = bq_evalf(COND[nm], pstar, qstar)
    check("tip-vanish-%s" % nm, abs(v) < 1e-12, "%.2e" % abs(v))
P("    T1 = T2 = E4 = B = 0 at (p*,q*): the low-edge E4 branch and high-edge")
P("    B branch merge on the degeneration line at the tip point.")
z = s2star*s2star
cubic = 4*z**3 - 8*z*z + 6*z - 1
check("s2star-cubic", abs(cubic) < 1e-12, "%.2e" % abs(cubic))
P("    z = s2*^2 = %.15f satisfies 4z^3-8z^2+6z-1 = %.2e  [numeric]" % (z, cubic))
q2v = [0, 0, 1]
one_mq2 = psub([1], q2v)
sextic = padd(padd(padd(ppow(pmul([2], [0, 1]), 3),
                        pmul([4], pmul([0, 0, 1], one_mq2))),
                   pmul([2], pmul([0, 1], pmul(one_mq2, one_mq2)))),
              pmul([-1], ppow(one_mq2, 3)))
zcubic = [-1, 6, -8, 4]
Gz = [[0, 1], [0], [-4, 2], [0], [0, 1]]   # z(1+q^2)^2 - 4q^2
resz = resultant_q([[c] for c in sextic], Gz)
okz, cz = pconst(resz, pmul(zcubic, zcubic))
check("s2star-cubic-exact", okz, pstr(resz))
P("    exact: T1 substitution turns the tip cubic into a sextic in q;")
P("    Res_q(sextic, z(1+q^2)^2-4q^2) = 4096*(4z^3-8z^2+6z-1)^2, so")
P("    z = s2*^2 is a root of 4z^3-8z^2+6z-1 EXACTLY. [const=%s]" % cz)

P()
P("  curve coincidences at the switches:")
for key, (F, G) in [("sigma1", ("E2", "E3")), ("sigma2", ("E3", "B")), ("sigma3", ("E1", "E4"))]:
    p = PTS[key][0]
    q1 = qroot_float(F, p); q2 = qroot_float(G, p)
    if q1 is None or q2 is None:
        check("coincide-%s" % key, False, "missing root")
        continue
    d = abs(s2_of_q(q1) - s2_of_q(q2))
    check("coincide-%s" % key, d < 1e-12, "%.2e" % d)
    P("    %-7s  s2(%s) = %.15f = s2(%s) = %.15f  (diff %.1e)" % (key, F, s2_of_q(q1), G, s2_of_q(q2), d))

# ============================================================
# Part 5: float model
# ============================================================
P()
P("== Part 5: float model (spanmin) - regime map ==")

def points_of(rg):
    Pt = []; seen = set()
    for r, (x, h) in enumerate(rg):
        for sx in (1, -1):
            for sy in (1, -1):
                if r == 0 and sx == -1: continue
                p = (sx*x, sy*h)
                if p not in seen: seen.add(p); Pt.append(p)
    return Pt

def span_min(pts):
    n = len(pts)
    order = sorted(range(n), key=lambda k: pts[k][0])
    X = [pts[k][0] for k in order]
    best = None
    for i in range(n):
        xi = X[i]
        for j in range(i+1, n):
            xr = X[j] - xi
            band_idx = order[i:j+1]
            b = len(band_idx)
            if b < 5: continue
            by = sorted(band_idx, key=lambda k: pts[k][1])
            ypos = {k: pp for pp, k in enumerate(by)}
            pi = ypos[order[i]]; pj = ypos[order[j]]
            lo_m = pi if pi < pj else pj; hi_m = pj if pi < pj else pi
            ys = [pts[k][1] for k in by]
            m = None
            for a0 in range(0, lo_m+1):
                bb = hi_m if hi_m >= a0+4 else a0+4
                if bb < b:
                    v = ys[bb] - ys[a0]
                    if m is None or v < m: m = v
            if m is None: continue
            val = xr if xr > m else m
            if best is None or val < best: best = val
    return best

def gapf(s1, s2):
    pts = points_of(rungs(s1, s2))
    W = span_min(pts)
    rot = [(x-y, x+y) for (x, y) in pts]
    D = span_min(rot)
    return D - W, W, D

import random as _random
_rng = _random.Random(20261219)
def _span_brute(pts):
    best = None
    for idx in combinations(range(len(pts)), 5):
        xs = [pts[i][0] for i in idx]; ys = [pts[i][1] for i in idx]
        v = max(max(xs)-min(xs), max(ys)-min(ys))
        if best is None or v < best: best = v
    return best
bad = 0
for _trial in range(120):
    n = _rng.randint(10, 18)
    pts = list(set((_rng.randint(-50, 50), _rng.randint(-50, 50)) for _ in range(n)))
    if len(pts) < 10: continue
    if span_min(pts) != _span_brute(pts): bad += 1
check("spanmin-selftest", bad == 0, "%d mismatches" % bad)
P("  spanmin self-test (seed 20261219, 120 cases vs brute force): OK")

DELTA = 1.5e-4
P()
P("  regime map: gap at each condition's curve point s2c and at s2c -+ %.1e" % DELTA)
P("  (LOW-EDGE/HIGH-EDGE = active band boundary; 'in-band tie' = harmless tie)")
P("  %-8s %-4s %12s %12s %12s %12s  %s" % ("s1", "cond", "s2curve", "gap(s2c)", "gap(s2c-d)", "gap(s2c+d)", "verdict"))
for s1 in [0.30, 0.50, 0.6885, 0.6896, 0.75, 0.8180, 0.8194, 0.83, 0.8350, 0.8373, 0.8384, 0.8390, 0.83925]:
    p = s1/(1+sqrt(1-s1*s1))
    for nm in ["E1", "E2", "E3", "E4", "B"]:
        q = qroot_float(nm, p)
        if q is None:
            P("  %-8.4f %-4s %12s %12s %12s %12s  no root in (0,p)" % (s1, nm, "-", "-", "-", "-"))
            continue
        s2c = s2_of_q(q)
        g0, _, _ = gapf(s1, s2c)
        gm, _, _ = gapf(s1, max(1e-9, s2c-DELTA))
        gp, _, _ = gapf(s1, min(0.999999, s2c+DELTA))
        verdict = "-"
        if abs(g0) < 1e-9 and gm > 1e-9 and abs(gp) < 1e-9: verdict = "LOW-EDGE"
        elif abs(g0) < 1e-9 and gp > 1e-9 and abs(gm) < 1e-9: verdict = "HIGH-EDGE"
        elif abs(g0) < 1e-9: verdict = "in-band tie"
        else: verdict = "outside band"
        P("  %-8.4f %-4s %12.9f %12.3e %12.3e %12.3e  %s" % (s1, nm, s2c, g0, gm, gp, verdict))

P()
P("  cross-check vs published pqedge.log slices (kit pq-param-0930z-20261219):")
PUB = [(0.30, "E1", 0.104257207), (0.30, "E2", 0.201044965),
       (0.50, "E1", 0.188982237), (0.50, "E2", 0.338609522),
       (0.80, "E1", 0.406138466), (0.80, "E3", 0.496138938),
       (0.82, "E1", 0.430934817), (0.82, "B", 0.496750513)]
for s1, nm, pub in PUB:
    p = s1/(1+sqrt(1-s1*s1))
    q = qroot_float(nm, p)
    if q is None:
        check("pub-(%.2f,%s)" % (s1, nm), False, "no root")
        continue
    s2c = s2_of_q(q)
    d = abs(s2c - pub)
    check("pub-(%.2f,%s)" % (s1, nm), d < 1e-9, "diff %.2e" % d)
    P("    s1=%.2f  %s-curve s2=%.9f  published=%.9f  diff=%.1e %s" % (s1, nm, s2c, pub, d, "OK" if d < 1e-9 else "FAIL"))
P("  note: the 0.82 slice's high edge had NO identified tie in the published")
P("  log; it is the B (killer) curve, first identified in this session.")

# ============================================================
# Part 6: tip certification and erratum
# ============================================================
P()
P("== Part 6: band tip certification and erratum of published 0.838920650 ==")
s1s = PTS["tip"][1]
a = asin(s1s); s2s = sin(a/2)
def points18(rg):
    Pt = []
    for r, (x, h) in enumerate(rg):
        for sx in (1, -1):
            for sy in (1, -1):
                if r == 0 and sx == -1: continue
                Pt.append((sx*x, sy*h))
    return Pt
def gap18(s1, s2):
    pts = points18(rungs(s1, s2))
    W = span_min(pts)
    rot = [(x-y, x+y) for (x, y) in pts]
    D = span_min(rot)
    return D - W, W, D
g18, W18, D18 = gap18(s1s, s2s)
g16, W16, D16 = gapf(s1s, s2s)
check("tip-multiset-failure", abs(g18) < 1e-11, "gap %.2e" % g18)
check("tip-dedup-nofailure", g16 > 0.1, "gap %.2e" % g16)
P("  exact tip (s1*, s2*) = (%.15f, %.15f), on the degeneration line a = 2b" % (s1s, s2s))
P("    18-point multiset convention (rung2, rung4 kept as two entries even")
P("    though they coincide): gap = D-W = %9.2e -> merged K-tie (T2) realized," % g18)
P("    the tip point IS a failure.")
P("    deduplicated point set (rung2 = rung4 collapse, 16 points):")
P("    gap = D-W = %9.2e -> no tie: under this convention the tip point is" % g16)
P("    NOT a failure; the band is open at the top and s1* is its supremum.")
P("    (The earlier probe value 'gap 4.4e-16 at the tip' was the multiset")
P("    convention; both conventions agree off the degeneration line, and in")
P("    both the band is empty for every s1 > s1* tested below.)")

P()
P("  empirical tip via E4/B curve crossing (both are band edges for")
P("  sigma3 < s1 < s1*; the band is [s2_E4(s1), s2_B(s1)] and pinches where")
P("  the curves cross - det(E4,B) = 2(p-2)(p^3+p^2+p-1) gives the tip):")
def s2curve(nm, s1):
    p = s1/(1+sqrt(1-s1*s1))
    q = qroot_float(nm, p)
    return None if q is None else s2_of_q(q)
loT, hiT = 0.837, 0.8395
fT = lambda s1: (s2curve("E4", s1) or 0) - (s2curve("B", s1) or 0)
for _ in range(100):
    mid = (loT+hiT)/2
    if fT(mid) < 0: loT = mid
    else: hiT = mid
P("    s2_E4(s1) - s2_B(s1) changes sign at s1 = %.15f" % ((loT+hiT)/2))
check("tip-crossing", abs((loT+hiT)/2 - s1s) < 1e-12, "diff %.2e" % abs((loT+hiT)/2 - s1s))
P("    matches Sturm s1* = %.15f  (diff %.1e)" % (s1s, abs((loT+hiT)/2 - s1s)))

P()
P("  spanmin bracketing around the crossing:")
for s1 in [s1s-1e-6, s1s+1e-6]:
    lo = min(s2curve("E4", s1), s2curve("B", s1))
    hi = max(s2curve("E4", s1), s2curve("B", s1))
    ming = None; maxfail = None
    for k in range(21):
        s2 = lo + (hi-lo)*k/20
        g, _, _ = gapf(s1, s2)
        if abs(g) < 1e-11: maxfail = s2
        ming = g if ming is None or g < ming else ming
    tag = "failure between curves" if maxfail is not None else "no failure"
    P("    s1 = %.12f (%.1e from s1*): min gap between curves = %9.2e   %s"
      % (s1, s1-s1s, ming, tag))
    if s1 < s1s:
        check("bracket-below", maxfail is not None, "no failure below tip")
    else:
        check("bracket-above", ming > 1e-11 or maxfail is None, "failure above tip")

P()
P("  curve-midpoint bracketing: for sigma3 < s1 < s1* the band IS the interval")
P("  [s2_E4(s1), s2_B(s1)] between the two K-branches; its midpoint is a")
P("  failure point below the tip and (curves crossed) not one above:")
for eps in [1e-5, 1e-7, 1e-9]:
    for sgn, tag in [(-1, "below"), (1, "above")]:
        s1 = s1s + sgn*eps
        mid = (s2curve("E4", s1) + s2curve("B", s1))/2
        g, _, _ = gapf(s1, mid)
        isfail = abs(g) < 1e-11
        expectfail = (sgn < 0)
        check("midpoint-%s-%.0e" % (tag, eps), isfail == expectfail,
              "gap %.2e" % g)
        P("    s1 = s1* %s %.0e : gap at curve midpoint = %9.2e  -> %s"
          % ("-" if sgn < 0 else "+", eps, g, "failure" if isfail else "no failure"))
P("  -> the band end is bracketed to |s1 - s1*| < 1e-9 by single-point checks.")

P()
P("  targeted grid scans around the degeneration line s2deg = sin(asin(s1)/2):")
for s1 in [0.8390, 0.8392, 0.83925, 0.83928, 0.8392867, 0.83928676, 0.8392868, 0.83929]:
    a = asin(s1); s2deg = sin(a/2)
    best = None
    N = 1601
    for k in range(N):
        s2 = s2deg - 0.004 + 0.008*k/(N-1)
        g, _, _ = gapf(s1, s2)
        if best is None or g < best: best = g
    tag = "FAILURE EXISTS" if best < 1e-11 else "no failure"
    P("    s1=%.9f  s2deg=%.9f  min gap = %10.3e   %s" % (s1, s2deg, best, tag))
P("    (0.8390, 0.8392, 0.83925, 0.83928 all lie ABOVE the published tip")
P("     0.838920650 and show failures - the published value cannot be the")
P("     band end. Within ~1e-6 of s1* the band (~15*(s1*-s1) wide) is thinner")
P("     than this grid's spacing (5e-6), so those rows are resolution-limited;")
P("     the midpoint rows above bracket the true end at s1* to 1e-9.")

P()
P("  published detection replicated (pqedge.py band_interval M=120 grid +")
P("  bisection on band existence over [0.82, 0.85]):")
def band_exists_M(s1, M):
    for k in range(M):
        g, _, _ = gapf(s1, s1*(k+0.5)/M)
        if abs(g) < 1e-11: return True
    return False
loS, hiS = 0.82, 0.85
for _ in range(36):
    mid = (loS+hiS)/2
    if band_exists_M(mid, 120): loS = mid
    else: hiS = mid
P("    M=120 -> s1_tip = %.9f   (published: 0.838920650)" % loS)
check("erratum-replication", abs(loS - 0.838920650) < 2e-9, "got %.9f" % loS)
P("    mechanism: near the tip the band width ~ 15*(s1*-s1) drops below the")
P("    M=120 grid spacing (~s1/120 ~ 7e-3), so the grid loses the band at")
P("    s1 ~ 0.83892 - a detection artifact, not the true tip.")

P()
P("  no-failure scans above the tip (dense full-s2 grid + degeneration window):")
allneg = True
for s1 in [0.8394, 0.842, 0.845, 0.85, 0.87, 0.90, 0.94, 0.95]:
    best = None
    for k in range(1200):
        g, _, _ = gapf(s1, s1*(k+0.5)/1200)
        if best is None or g < best: best = g
        if best < 1e-11: break
    if best >= 1e-11:
        a = asin(s1); s2deg = sin(a/2)
        for k in range(401):
            s2 = s2deg - 0.002 + 0.004*k/400
            g, _, _ = gapf(s1, s2)
            if best is None or g < best: best = g
    tag = "OK none" if best >= 1e-11 else "FAILURE FOUND"
    if best < 1e-11: allneg = False
    P("    s1=%.4f  min gap = %10.3e   %s" % (s1, best, tag))
check("no-failure-above-tip", allneg, "")

# ============================================================
P()
P("==================================================================")
if FAILS:
    P("PQSWITCH FAIL: %d failed checks: %s" % (len(FAILS), ", ".join(FAILS)))
    rc = 1
else:
    P("PQSWITCH OK - all exact identities, Sturm certificates, and float")
    P("verifications passed.")
    rc = 0

outpath = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "outputs", "pqswitch.log")
os.makedirs(os.path.dirname(outpath), exist_ok=True)
with open(outpath, "w") as f:
    f.write("\n".join(LINES) + "\n")
sys.exit(rc)
