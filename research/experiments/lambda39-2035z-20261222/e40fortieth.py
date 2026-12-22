#!/usr/bin/env python3
# e40fortieth.py - closed form of the fortieth-order crossing
#   constant e40 in
#   x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d39/j^39 + O(j^-40),
#   gamma_j := -j (x* - alpha* j - c0)
#            = gamma + delta/j + e4/j^2 + ... + e39/j^37 + e40/j^38 + O(j^-39)
# (K2843 next-task; the CLEAN PIN e40 = +2.606428e11, THREE prec200
#  routes published in the K2843 dbg_eq39 kit (1955z):
#   (i) d39 Newton 7-fit +260642793779.7173 (3..7-fit stable, <= 264 abs),
#   (ii) d38 exact-identity route d39(j) = j*d38(j) - e39:
#    +260642793778.6586 (the x^1 coefficient lands ON the closed e39,
#    |diff| 1.20e-04),
#   (iii) H'-route Cfit4 (C39 - H' e39)/G' = +260642793698.2246 with the
#    noise-free Cfit4 C39 = -32619670090.36 (Cfit5 -32619670203.92);
#  route1-vs-route3 |diff| 81.49, route1-vs-route2 |diff| 1.06 -- the
#  K2791 relation closed at n=39
#  the TWELFTH WAY; e41 = -5.644160e11, e42 = +1.223382e12,
#  e43 = -2.654081e12, e44 ~ +5.763e12 (weak), e45 ~ -1.250e13 (weak),
#  e46 ~ +2.507e13 (weak), the alternation continues through e46.
#  THE K2828 OPERATING RULE AT ORDER 39: the boundary MOVED to
#  j <= 1000 (the j=2000 member measured +3.743e+03 abs, the K2840
#  prediction ~+3.8e3 hit within 1.5%); order-40 watches the j=1000
#  member (predicted ~+3.7e6 abs; on arrival the boundary moves to
#  j <= 500 -- dbg_eq40 executes).
#
# FRESH EXTENSION OF THE K2802/K2804/K2806/K2808/K2810/K2812/K2814/
# K2816/K2818/K2820/K2822/K2824/K2826/K2829/K2832/K2835/K2838/K2841
# INDEPENDENT REIMPLEMENTATION (not a
# textual extension of e39thirtyninth.py): the kit lineage is
# parameterized by NMAX/LSEQ, so the whole ladder n = 1..40 (gamma,
# delta, e4..e40) is rebuilt by setting NMAX = 40 and appending the new
# letter EU (position 40, degree-40 poly in b; TWO-LETTER naming
# convention, TWENTY-FIRST application).
# Base
# definitions, composition rule, equation structure and all walls are
# unchanged from K2800/K2802/K2804/K2806/K2808/K2810:
#   - base constants / tLoX / Newton: the e4fourth-0715z kit lineage;
#   - composition rule: letter_n = (sqrt2/2)([cos R]_n + [sin R]_n)
#      + 2 sum_{i=0..n} [sin(A+P)]_i [sin(B+Q)]_{n-i};
#   - equation: comparing j^-n coefficients of
#      T_lo(j, alpha j + c0 + sum d_k/j^k) gives
#      0 = G'(c0) d_{n-1} + sum_{p=2..n} C_p(n),
#      e_n = -d_{n-1} = (sum C_p)/G'(c0).
# Series coefficients are built by DP POWER-TABLE CONVOLUTION
# (independent of the partition/multiset table); the equation structure
# is generated from the multiset table and checked against the
# PUBLISHED n=39 D-form (dform-e39-final.txt, K2841 kit, byte-exact
# copy) token by token.
#
# Walls:
#   (a) full-ladder regression: 362 published constants (K2764..K2841,
#       incl. e39 and the 21 n=39 constants, 48-50-digit prefixes; the
#       newest ladder constant e39 at 45 -- the prec62 floor at NMAX=40,
#       the floor holds at 45 this order);
#   (b) n=39 equation display == published D-form (exact);
#   (c) route (b): ordered-tuple Decimal convolution of the d-array
#       re-derives sum C_p = G' e_n (n = 38, 39, 40);
#   (d) two-path letters: polynomial path vs Decimal-value DP path
#       (G..EU at b0, b0 +- 1);
#   (e) semi-numeric: tLoX residuals R40/R41 (noise law),
#       Newton e39_j/e40_j/e41_j;
#   (f) cross-checks vs the CLEAN PIN e40 = +2.606428e11 (the K2843
#       three-route prec200 agreement) + drift law + the K2791 relation
#       CLOSED AT n=39 (C39 = G'e40 + H'e39 vs the noise-free Cfit4
#       -32619670090.36);
#   (g) determinism (run twice, byte-identical).
# dbg_a40.py adds the float64 truncated-series wall; dbg_eq40.py adds
# the prec130 rest-method/Richardson/C40/H'-route walls; dbg_dform40.py
# adds the third wall (Unicode roundtrip) and generates
# dform-e40-final.txt.
#
# n = 40 structure (K2802/K2841 machine prediction; p(40) = 37338,
#   rest side 37337 terms, 400 groups):
#   new letter EU (position 40, degree-40 poly in b), first alive:
#   ET'(c0) (ET deg 39 -- the NINETEENTH two-char letter derivative),
#   ES''(c0) (ES deg 38 -- the 16th two-char letter with a 2nd
#   derivative), ER3rd(c0) (ER deg 37), EQ4th(c0) (EQ deg 36),
#   EP5th(c0) (EP deg 35), EO6th(c0) (EO deg 34), EN7th(c0) (EN deg
#   33), EM8th(c0) (EM deg 32), EL9th(c0) (EL deg 31), EK10th(c0)
#   (EK deg 30), EJ11th(c0) (EJ deg 29), EI12th(c0) (EI deg 28),
#   EH13th(c0) (EH deg 27), EG14th(c0) (EG deg 26), EF15th(c0)
#   (EF deg 25), EE16th(c0) (EE deg 24), ED17th(c0) (ED deg 23),
#   EC18th(c0) (EC deg 22), EB19th(c0) (EB deg 21), EA20th(c0)
#   (EA deg 20 -- the TRUE TOP first alive AT THIS ORDER: the 2p law,
#   the K2802 general law 10th verification point, denominator
#   20! = 2432902008176640000).
#   E20th(c0) is NOT alive at n=40 (E is degree 19; E20th DOES NOT
#   EXIST -- the 2p law exact; the TRUE TOP EA20th carries the 2p
#   verification at n=40=2p).
#   E19th(c0) THIRD appearance (2 items: (1^18,3),(1^17,2^2) --
#   partitions of 21 into exactly 19 parts) -- the NINTH NON-first-alive
#   consumption of a TRUE TOP letter (after X15th 2nd at n=31, Y16th
#   2nd at n=33, Y16th 3rd at n=34, Z17th 2nd at n=35, Z17th 3rd at
#   n=36, J18th 2nd at n=37, J18th 3rd at n=38, E19th 2nd at n=39).
#   J18th(c0) FIFTH appearance (5 items: (1^17,5),(1^16,2,4),(1^16,3^2),
#   (1^15,2^2,3),(1^14,2^4) -- partitions of 22 into exactly 18 parts).
#   Y16th(c0) NINTH appearance (22 items: """ + _y16 + """ -- partitions
#   of 24 into exactly 16 parts).  X15th(c0) ELEVENTH appearance (42
#   items: """ + _x15 + """ -- partitions of 25 into exactly 15 parts).
#   W14th(c0) THIRTEENTH appearance (77 items: """ + _w14 + """
#   -- partitions of 26 into 14 parts).  V13th(c0) FIFTEENTH appearance
#   (134 items: """ + _v13 + """ -- partitions of 27 into 13 parts).
#   U12th(c0) SEVENTEENTH appearance (224 items: """ + _u12 + """
#   -- partitions of 28 into 12 parts).
#   T11th(c0) 19th appearance (355), S10th(c0) 21st appearance (530),
#   R9th(c0) 23rd appearance (732), Q8th(c0) 25th appearance (919);
#   P8th = 0 and N7th = 0 identically (never appear: r <= min(p, n-p)
#   caps at p = deg).
#   Survival table (rest side, machine count): 37337 terms + G'd39 =
#   37338 = p(40).
from decimal import Decimal, getcontext, ROUND_HALF_UP
from fractions import Fraction
from math import factorial
import sys

getcontext().prec = 62
D = Decimal
ZERO, ONE = D(0), D(1)
TOL = D(10) ** -56
BIG = D(10) ** -50

NMAX = 40
LSEQ = ['?', 'G', 'H', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U',
        'V', 'W', 'X', 'Y', 'Z', 'J', 'E', 'EA', 'EB', 'EC', 'ED', 'EE', 'EF', 'EG',
        'EH', 'EI', 'EJ', 'EK', 'EL', 'EM', 'EN', 'EO', 'EP', 'EQ', 'ER', 'ES',
        'ET', 'EU']


def atan_taylor(x, tol):
    x = +x
    term = x
    s = ZERO
    n = 0
    while True:
        n += 1
        s = s + term if n % 2 == 1 else s - term
        nxt = x ** (2 * n + 1) / D(2 * n + 1)
        if nxt < tol:
            return s, nxt
        term = nxt


def cos_sin(x, tol):
    x = +x
    t = ONE
    s_cos = ZERO
    n = 0
    xx = x * x
    while True:
        s_cos += t
        n += 1
        t = -t * xx / (D(2 * n - 1) * D(2 * n))
        if abs(t) < tol and n > 3:
            if abs(x) < D(2 * n - 3):
                break
    t = x
    s_sin = ZERO
    n = 0
    while True:
        s_sin += t
        n += 1
        t = -t * xx / (D(2 * n) * D(2 * n + 1))
        if abs(t) < tol and n > 3:
            if abs(x) < D(2 * n - 2):
                break
    return s_cos, s_sin, abs(t)


a1_, e1_ = atan_taylor(D(1) / 5, TOL / 40)
a2_, e2_ = atan_taylor(D(1) / 239, TOL / 40)
PI = 16 * a1_ - 4 * a2_
PI_ERR = 16 * e1_ + 4 * e2_
PI4 = PI / 4

SQ2 = D(2).sqrt()
S = (2 * SQ2 - 2).sqrt()      # sin(pi/4 + 2 t*)
Cv = SQ2 - 1                 # cos(pi/4 + 2 t*)
ph_v, ph_e = atan_taylor(Cv / S, TOL / 40)
PHI = PI / 2 - ph_v
TAU = (PHI - PI4) / 2
ALPHA = PI / (4 * TAU)
A = PI4 + TAU
B = TAU

cosA, sinA, _ = cos_sin(A, TOL / 20)
cosB, sinB, _ = cos_sin(B, TOL / 20)
F = SQ2 / 2 + 2 * sinA * sinB


def beta_of(c):
    return (D(3) - 4 * c) / (4 * ALPHA)


# ---------- exact polynomial arithmetic (coeffs[i] = coeff of b^i) ----------
def padd(*ps):
    deg = max(len(p) for p in ps)
    out = [ZERO] * deg
    for p in ps:
        for i, ci in enumerate(p):
            out[i] += ci
    return out


def pmul(p, q):
    out = [ZERO] * (len(p) + len(q) - 1)
    for i, ci in enumerate(p):
        if ci == 0:
            continue
        for k, ck in enumerate(q):
            out[i + k] += ci * ck
    return out


def pscale(p, lam):
    return [lam * ci for ci in p]


def peval(p, b):
    r = ZERO
    for ci in reversed(p):
        r = r * b + ci
    return r


def pderiv(p):
    return [D(i) * p[i] for i in range(1, len(p))] or [ZERO]


def const(x):
    return [D(x)]


VAR = [ZERO, ONE]   # b
half = D(1) / 2

B0 = -(10 * S + SQ2) / (8 * S)
C0 = D(3) / 4 - ALPHA * B0
Gp = -2 * TAU * S / ALPHA                # G'(c), constant

# ---------- p/q/r series polynomials (direct coefficient construction) ----------
# p_k = tau*(b^k + 2 b^{k-1}), q_k = tau*(b^k + b^{k-1}/2), r_k = 2 tau b^{k-1}
P = [None] * (NMAX + 1)
Q = [None] * (NMAX + 1)
R = [None] * (NMAX + 1)
for k in range(1, NMAX + 1):
    P[k] = [ZERO] * (k + 1)
    P[k][k] = TAU
    P[k][k - 1] = 2 * TAU
    Q[k] = [ZERO] * (k + 1)
    Q[k][k] = TAU
    Q[k][k - 1] = TAU * half
    R[k] = [ZERO] * k
    R[k][k - 1] = 2 * TAU
P[1][0] = 2 * TAU      # p1 = tau(b+2): [0]=2tau, [1]=tau (already set)
Q[1][0] = TAU * half   # q1 = tau(b+1/2)


# ---------- DP power tables (convolution; NO multiset/partition table) ----------
def powtable(u):
    """T[m][k] = [u^m]_k as a poly in b, m = 1..NMAX, k = m..NMAX."""
    T = [None] * (NMAX + 1)
    T[1] = list(u)
    for m in range(2, NMAX + 1):
        row = [None] * (NMAX + 1)
        for k in range(m, NMAX + 1):
            acc = [ZERO]
            for i in range(m - 1, k):
                if T[m - 1][i] is None:
                    continue
                acc = padd(acc, pmul(T[m - 1][i], u[k - i]))
            row[k] = acc
        T[m] = row
    return T


def trig_series(u):
    """([cos u]_k, [sin u]_k) polys, k = 1..NMAX (angle 0, series u)."""
    T = powtable(u)
    cs = [None] * (NMAX + 1)
    sn = [None] * (NMAX + 1)
    for k in range(1, NMAX + 1):
        c = [ZERO]
        for m in range(2, k + 1, 2):
            sgn = -1 if (m // 2) % 2 == 1 else 1
            c = padd(c, pscale(T[m][k], D(sgn) / D(factorial(m))))
        s = list(u[k])
        for m in range(3, k + 1, 2):
            sgn = -1 if ((m - 1) // 2) % 2 == 1 else 1
            s = padd(s, pscale(T[m][k], D(sgn) / D(factorial(m))))
        cs[k] = c
        sn[k] = s
    return cs, sn


cosP, sinP = trig_series(P)
cosQ, sinQ = trig_series(Q)
cosR, sinR = trig_series(R)

# a_k = [sin(A+P)]_k = sinA [cos P]_k + cosA [sin P]_k (a_0 = sinA)
# b_k = [sin(B+Q)]_k (b_0 = sinB);  w_k = [cos R]_k + [sin R]_k
Acoef = [None] * (NMAX + 1)
Bcoef = [None] * (NMAX + 1)
Wcoef = [None] * (NMAX + 1)
for k in range(1, NMAX + 1):
    Acoef[k] = padd(pscale(cosP[k], sinA), pscale(sinP[k], cosA))
    Bcoef[k] = padd(pscale(cosQ[k], sinB), pscale(sinQ[k], cosB))
    Wcoef[k] = padd(cosR[k], sinR[k])

# ---------- letters G..EC (position 1..22) ----------
LET = [None] * (NMAX + 1)
for k in range(1, NMAX + 1):
    conv = [ZERO]
    for i in range(0, k + 1):
        ai = const(sinA) if i == 0 else Acoef[i]
        bj = const(sinB) if k - i == 0 else Bcoef[k - i]
        conv = padd(conv, pmul(ai, bj))
    LET[k] = padd(pscale(Wcoef[k], SQ2 * half), pscale(conv, 2))

# ---------- two-path: Decimal-value DP path (no poly objects) ----------
def letter_values(b):
    pv = [None] + [TAU * (b ** k + 2 * b ** (k - 1)) for k in range(1, NMAX + 1)]
    qv = [None] + [TAU * (b ** k + b ** (k - 1) * half) for k in range(1, NMAX + 1)]
    rv = [None] + [2 * TAU * b ** (k - 1) for k in range(1, NMAX + 1)]

    def vpow(u):
        T = [None] * (NMAX + 1)
        T[1] = list(u)
        for m in range(2, NMAX + 1):
            row = [None] * (NMAX + 1)
            for k in range(m, NMAX + 1):
                acc = ZERO
                for i in range(m - 1, k):
                    if T[m - 1][i] is not None:
                        acc += T[m - 1][i] * u[k - i]
                row[k] = acc
            T[m] = row
        return T

    def vtrig(u):
        T = vpow(u)
        cs = [ZERO] * (NMAX + 1)
        sn = [ZERO] * (NMAX + 1)
        for k in range(1, NMAX + 1):
            for m in range(2, k + 1, 2):
                sgn = -1 if (m // 2) % 2 == 1 else 1
                cs[k] += D(sgn) / D(factorial(m)) * T[m][k]
            sn[k] = u[k]
            for m in range(3, k + 1, 2):
                sgn = -1 if ((m - 1) // 2) % 2 == 1 else 1
                sn[k] += D(sgn) / D(factorial(m)) * T[m][k]
        return cs, sn

    cP, sP = vtrig(pv)
    cQ, sQ = vtrig(qv)
    cR, sR = vtrig(rv)
    av = [sinA]
    bv = [sinB]
    wv = [ZERO]
    for k in range(1, NMAX + 1):
        av.append(sinA * cP[k] + cosA * sP[k])
        bv.append(sinB * cQ[k] + cosB * sQ[k])
        wv.append(cR[k] + sR[k])
    out = [ZERO]
    for k in range(1, NMAX + 1):
        conv = ZERO
        for i in range(0, k + 1):
            conv += av[i] * bv[k - i]
        out.append(SQ2 * half * wv[k] + 2 * conv)
    return out


# ---------- constants at c0: letter^(r)(c0) = (-1)^r letter_b^(r)(b0)/alpha^r ----------
LETVAL = [None] * (NMAX + 1)     # r = 0
LETDER = [None] * (NMAX + 1)     # LETDER[p][r] for r = 1..min(p, NMAX-p)
for p in range(1, NMAX + 1):
    LETVAL[p] = peval(LET[p], B0)
    LETDER[p] = {}
    rmax = min(p, NMAX - p) if p < NMAX else 0
    poly = LET[p]
    for r in range(1, rmax + 1):
        poly = pderiv(poly)
        LETDER[p][r] = peval(poly, B0) * (D(-1) ** r) / (ALPHA ** r)

# G'(c0) two ways (G is linear in b; the formula route is canonical, as in
# the published kits -- the poly route carries the sinA/cosA TOL/20 ~5e-58
# truncation noise, so the check is a tolerance check)
Gp_poly = LETDER[1][1]
assert abs(Gp_poly - Gp) < D(10) ** -57, f"G' mismatch: {Gp_poly} vs {Gp}"

# ---------- multiset machinery (build_e20.py lineage; display/structure) ----------
def multisets(n, m):
    out = []
    def rec(start, remaining, parts):
        if len(parts) == m - 1:
            if remaining >= start:
                out.append(tuple(parts) + (remaining,))
            return
        hi = remaining // (m - len(parts))
        for p in range(start, hi + 1):
            rec(p, remaining - p, parts + [p])
    rec(1, n, [])
    return out


def groups_of(ms):
    g = {}
    for v in ms:
        g[v] = g.get(v, 0) + 1
    return sorted(g.items())


def ms_coef(ms):
    den = 1
    for v, c in groups_of(ms):
        den *= factorial(c)
    return Fraction(1, den)


def eq_groups(n):
    """[(pos, r, [multisets])] for positions 2..n; r=0 (constant) at pos=n."""
    out = []
    for p in range(2, n + 1):
        if p == n:
            out.append((p, 0, [()]))
        else:
            for r in range(1, min(p, n - p) + 1):
                out.append((p, r, multisets(n - p, r)))
    return out


def dterm(ms):
    if not ms:
        return '1'
    parts = [f'D{v}' if c == 1 else f'D{v} ** {c}' for v, c in groups_of(ms)]
    core = ' * '.join(parts)
    den = 1
    for v, c in groups_of(ms):
        den *= factorial(c)
    if den == 1:
        return core
    return core + f' / {den}'


def const_name(letter, r):
    return letter + 'c' * r + '0'


def gen_dform(n):
    items = []
    for p, r, mss in eq_groups(n):
        cn = const_name(LSEQ[p], r)
        if r == 0:
            items.append(cn)
        elif r == 1:
            items.append(f'{cn} * {dterm(mss[0])}')
        else:
            inner = ' + '.join(dterm(ms) for ms in mss)
            items.append(f'{cn} * ({inner})')
    lines = [items[0]]
    for it in items[1:]:
        lines.append(f'       + {it}')
    return '\n'.join(lines)


# ---- Unicode display (dbg_dform20 lineage, extended for EB) ----
SUB = {'0': '\u2080', '1': '\u2081', '2': '\u2082', '3': '\u2083', '4': '\u2084',
       '5': '\u2085', '6': '\u2086', '7': '\u2087', '8': '\u2088', '9': '\u2089'}
SUP = {'0': '\u2070', '1': '\u00b9', '2': '\u00b2', '3': '\u00b3', '4': '\u2074',
       '5': '\u2075', '6': '\u2076', '7': '\u2077', '8': '\u2078', '9': '\u2079'}


def usub(n):
    return ''.join(SUB[c] for c in str(n))


def usup(n):
    return ''.join(SUP[c] for c in str(n))


def name_to_disp(name):
    if name == 'Gp':
        return "G\u2032"
    # name = letters + 'c'*r + '0'; letters in LSEQ (1 or 2 chars, never
    # containing 'c').  n=21 is the first order with a TWO-CHAR letter
    # carrying a derivative (EA'), so the parse is general, not a lookup.
    assert name.endswith('0'), name
    core = name[:-1]
    r = len(core) - len(core.rstrip('c'))
    letters = core[:len(core) - r]
    if r == 0:
        return letters
    pr = {1: '\u2032', 2: '\u2033', 3: '\u2034', 4: '\u2057'}
    if r <= 4:
        return letters + pr[r]
    return letters + '\u207d' + usup(r) + '\u207e'


def dterm_unicode(dt):
    parts = dt.split(' / ')
    den = parts[1] if len(parts) == 2 else None
    factors = parts[0].split(' * ')
    out = ''
    for f in factors:
        if ' ** ' in f:
            base, e = f.split(' ** ')
            out += 'd' + usub(base[1:]) + usup(e)
        else:
            out += 'd' + usub(f[1:])
    return out + ('/' + den if den else '')


def item_unicode(it):
    it = it.strip()
    if ' * ' not in it:
        return name_to_disp(it)
    cn, rest = it.split(' * ', 1)
    disp = name_to_disp(cn)
    rest = rest.strip()
    if rest.startswith('('):
        inner = rest[1:-1]
        terms = [t.strip() for t in inner.split(' + ')]
        return disp + '(' + '+'.join(dterm_unicode(t) for t in terms) + ')'
    return disp + dterm_unicode(rest)


def gen_dform_unicode(n):
    expr = gen_dform(n)
    body = expr.split('\n')
    items = [b.strip().lstrip('+').strip() for b in body if b.strip()]
    dform = '0 = G\u2032d' + usub(n - 1) + '\n'
    dform += item_unicode(items[0]) + '\n'
    for it in items[1:]:
        dform += '+' + item_unicode(it) + '\n'
    return dform.rstrip('\n')


# ---------- d-ladder solve: gamma, delta, e4..e22 ----------
DD = [None] * NMAX          # DD[k] = d_k, k = 1..NMAX-1
GAMMA = DELTA = None
E = {2: None, 3: None}      # E[n] = e_n (n >= 2; e2 = gamma, e3 = delta)


def C_p(n, p):
    """multiset-route contribution of letter position p to the j^-n equation."""
    if p == n:
        return LETVAL[p]
    tot = ZERO
    for r in range(1, min(p, n - p) + 1):
        cv = LETDER[p][r]
        s = ZERO
        for ms in multisets(n - p, r):
            prod = ONE
            for v, c in groups_of(ms):
                prod *= DD[v] ** c
            s += prod * (D(ms_coef(ms).numerator) / D(ms_coef(ms).denominator))
        tot += cv * s
    return tot


def solve_ladder():
    global GAMMA, DELTA
    for n in range(2, NMAX + 1):
        rest = ZERO
        for p in range(2, n + 1):
            rest += C_p(n, p)
        val = rest / Gp
        if n == 2:
            GAMMA = val
            DD[1] = -GAMMA
            E[2] = GAMMA
        elif n == 3:
            DELTA = val
            DD[2] = -DELTA
            E[3] = DELTA
        else:
            E[n] = val
            DD[n - 1] = -E[n]


solve_ladder()

# ---------- route (b): ordered-tuple Decimal convolution (no multiset table) ----------
def convpow(r, mmax):
    """arr[m] = (1/r!) sum over ORDERED tuples summing to m of prod d_k."""
    arr = [D(0)] * (mmax + 1)
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * (mmax + 1)
        for i in range(0, mmax + 1):
            if arr[i] == 0:
                continue
            for k in range(1, mmax - i + 1):
                nxt[i + k] += arr[i] * DD[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]


def route_b(n):
    """sum_p C_p via ordered-tuple convolution (independent of multisets())."""
    total = ZERO
    for p in range(2, n + 1):
        if p == n:
            total += LETVAL[p]
            continue
        cp = ZERO
        for r in range(1, min(p, n - p) + 1):
            cp += LETDER[p][r] * convpow(r, n - p)[n - p]
        total += cp
    return total


# ---------- semi-numeric: tLoX / Newton (e4fourth lineage, verbatim) ----------
def tLoX(j, x):
    u = PI / (4 * x - 3)
    c1, _, e1v = cos_sin(2 * u - PI4, TOL / 8)
    _, sv1, es1 = cos_sin(D(j + 2) * u + PI4, TOL / 16)
    _, sv2, es2 = cos_sin(D(2 * j + 1) * u / 2, TOL / 16)
    val = c1 + 2 * sv1 * sv2
    err = (e1v + PI_ERR / 4) + 2 * (es1 * abs(sv2) + es2 * abs(sv1)) + 2 * (PI_ERR / 4) * (abs(sv1) + abs(sv2)) + 2 * (PI_ERR / 4)
    return val, err + BIG


def dtlo_du(j, u):
    _, s1v, _ = cos_sin(PI4 - 2 * u, TOL / 16)
    ca, _, _ = cos_sin(D(j + 2) * u + PI4, TOL / 16)
    _, sb, _ = cos_sin(D(2 * j + 1) * u / 2, TOL / 16)
    _, sa, _ = cos_sin(D(j + 2) * u + PI4, TOL / 16)
    cb, _, _ = cos_sin(D(2 * j + 1) * u / 2, TOL / 16)
    return 2 * s1v + 2 * D(j + 2) * ca * sb + D(2 * j + 1) * sa * cb


def newton_crossing(j, iters=7):
    x = ALPHA * j + C0
    for _ in range(iters):
        T, Te = tLoX(j, x)
        u = PI / (4 * x - 3)
        dT = dtlo_du(j, u) * (-4 * PI) / ((4 * x - 3) * (4 * x - 3))
        x = x - (T - 1) / dT
    T, Te = tLoX(j, x)
    return x, T - 1


# ---------- published regression targets (K2764..K2804, prec130 sources) ----------
# gamma..e21 + the 11 n=21 constants: outputs/prec130-e21-values.txt
# (e21 kit, K2800); E(c0)..S10th(c0), EA(c0): K2790_FULL/K2798/K2800;
# R9th/Q8th: K2798 item ROUNDED displays; all others are truncation
# prefixes.  NEW: the 13 n=23 constants (E23, ED(c0)..U11th(c0)) are
# the K2804 published prec130 values (prec130-e23-values.txt,
# e23twentythird-0050z kit; independently cross-verified by the 0100z
# session, all 36 lines value-identical), extracted MECHANICALLY from
# that file at 48 decimals (no hand transcription).  Comparison
# accepts either prefix match or correctly-rounded match
# (ROUND_HALF_UP at the published length).  48-decimal prefixes are
# safe vs the ~1e-51 in-run prec62 noise of the top ladder constants.
PUB = {
    'GAMMA':  '0.93990088737540188632766609997492143703057774806324933',
    'DELTA':  '-1.2862120714677410069545066397167123518198587146139121',
    'E4':  '1.93575851883326132875862449792428372748912616553936',
    'E5':  '-3.1300811251019384960442384532284390890981282987576',
    'E6':  '5.3378681382206101487107979926387324541517450425140',
    'E7':  '-9.4721275002799825549678590604182858140600946926051',
    'E8':  '17.325808578744591702471047342654115919519151924994',
    'E9':  '-32.450494479133386159755167651777564972782722396265',
    'E10': '61.939298222635166077972410126213239141528279761914',
    'E11': '-120.06473735121168551858538816266609730416048102406',
    'E12': '235.73999347260099342739358880684699295713659088013',
    'E13': '-467.89439837484309316866589666831911899995028125866',
    'E14': '937.29504584095381964383495807606095094859874725909',
    'E15': '-1892.6669678060564502447955897048963883372200611341',
    'E16': '3848.5800362478504184376431867164103738407762859447',
    'E17': '-7873.9603652101009731537661135035012597510139512746',
    'E18': '16197.627780249951723701437811524120213512472107495',
    'E19': '-33482.843191101836121835812009608363406647729763475',
    'E20': '69517.090141538324888465294616071527456003620730753',
    'E21': '-144902.468397464550684301101372732619515022823456074835',
    'EA(c0)':   '-528.16803746505713162075047441225615594545455016',
    "E'(c0)":   '983.32601321424985942871967650890348527163592287',
    "J''(c0)":  '-1447.5805124307989064529043701093444878266258504',
    'Z3rd(c0)': '1593.22484833147635517320988105895847066823060244',
    'Y4th(c0)': '-1164.5389328129619344796840741484317970002310874',
    'X5th(c0)': '360.02114894616140375115240300792817145537987860',
    'W6th(c0)': '234.26379413200044691172298683811185026265944857',
    'V7th(c0)': '-305.01145419523458310427938499963410399924198389',
    'U8th(c0)': '123.97825096318403428386821995202475200113536798',
    'T9th(c0)': '-17.809265027750884433531115661971912683586500220',
    'S10th(c0)': '0.40993129683112328414638606160427941395953020837',
    'E(c0)':   '369.12596349441837308828232617694027454739551989',
    "J'(c0)":  '-635.79351729074987116833324748305885348348520687',
    "Z''(c0)":  '850.42542258921875593688696401446296897608716433',
    'Y3rd(c0)': '-821.71573328683073631969390292512728317534246791',
    'X4th(c0)': '481.05366495300988660086672278798149525589660999',
    'W5th(c0)': '-45.089229416548219366342896516796811768700363754',
    'V6th(c0)': '-170.82811047968701173052571917105414700765077872',
    'U7th(c0)': '127.55407593259923451277434383641085203961468195',
    'T8th(c0)': '-34.281717848946881231402154177160744442900944644',
    'S9th(c0)': '2.5686398357839099226799549586802691698891923796',
    'R9th(c0)': '-0.200716106343243079183369335856213928070153141074',
    'Q8th(c0)': '0.105637954746180350910028404937837',
    "G'(c0)":  '-0.074395788593062676853374817592873340636156868746',
    'c0':      '7.0811590001308456210323232921293161558604893145224',
    'EB(c0)':   '749.311811967414678562205779141909703204846390169183',
    "EA'(c0)":  '-1502.649912637403970918635857892150212543702833051665',
    'E"(c0)':   '2418.023038009494584322804897906176098637049149351174',
    'J3rd(c0)': '-2987.353163249318414936367226647330484877762951229293',
    'Z4th(c0)': '2603.485464417011107235630878056340829258612176781443',
    'Y5th(c0)': '-1264.290344319255591151928725501094518777600785361549',
    'X6th(c0)': '-118.085053111555314378084872702498210661769658945641',
    'W7th(c0)': '622.471363457696708858694665515623567756667091665981',
    'V8th(c0)': '-376.586150761920576624004657275852750707450565669183',
    'U9th(c0)': '88.122734718249047216589227216935189106325644318723',
    'T10th(c0)': '-5.786353715502469018264843088199738957423637593496',
    'E22': '303121.547187902201701548679276683782127137434275530471',
    'EC(c0)': '-1053.405425817049199804354301245801342321784342190445',
    "EB'(c0)": '2269.424714123447473438392607762723193084986260665213',
    'EA"(c0)': '-3970.315322623147180253907418737443657187895951062044',
    'E3rd(c0)': '5445.798205675420167112925945589508203148167109958700',
    'J4th(c0)': '-5498.551575404297752158073156854292051023208166835956',
    'Z5th(c0)': '3536.867030083971145666049736623218302600401500165345',
    'Y6th(c0)': '-688.377492173095442140619120001198839093741590672406',
    'X7th(c0)': '-1021.989046861992334345781576922626794397238510174063',
    'W8th(c0)': '980.630403678767177966112370055840397775720360365707',
    'V9th(c0)': '-345.693475072849688935760729464345261376660064923596',
    'U10th(c0)': '43.766563830979244006356710392153750376902450346417',
    'T11th(c0)': '-0.880763634837456391619817210426640586216357655035',
    'E23': '-636176.148018947961090541749022469831612206843155024062',
    'ED(c0)': '1466.242519620794828438418917709652726897492186213994',
    "EC'(c0)": '-3387.423873439422467498338000733547518231392457789053',
    'EB"(c0)': '6415.746480113563077116651654644505606589542427003396',
    'EA3rd(c0)': '-9687.629305000844190239768578655031598167980233861039',
    'E4th(c0)': '11113.557393704937969753632716841020042673024329607973',
    'J5th(c0)': '-8791.251730822304404790317800072247723175409336841757',
    'Z6th(c0)': '3525.460376312045001410234657027818550638378877687532',
    'Y7th(c0)': '1016.015088377599094357477540662763373832389889292095',
    'X8th(c0)': '-2179.110858849636019431222192462492513420140022543273',
    'W9th(c0)': '1129.805581191571047693961243628694934624927710533474',
    'V10th(c0)': '-233.894478426705301017538855683574774640949191518488',
    'U11th(c0)': '13.535126544937482222009092253180309304914984561966',
    # NEW (n=24): the 14 K2806 published prec130 values, extracted
    # MECHANICALLY from outputs/prec130-e24-values.txt at 48 decimals
    # (no hand transcription).
    'E24': '1339175.674779660679874216641438628652485805951075181736',
    'EE(c0)': '-2018.264763184892777919802371920963019699271266356363',
    "ED'(c0)": '4995.632509407447116557199995457322183839937812227206',
    'EC"(c0)': '-10210.619389938162977541310088012297201976059027169900',
    'EB3rd(c0)': '16861.786084647070567129631825779401192391840129890036',
    'EA4th(c0)': '-21672.510958517773885541455288936901480431998513664539',
    'E5th(c0)': '20236.827406861789687085685366252330489658226518644741',
    'J6th(c0)': '-11599.434833917401855960659995703489506836659649709386',
    'Z7th(c0)': '1210.564782689098271507906331750940283313908242466118',
    'Y8th(c0)': '3935.067687312896006918820332571303538312807039614051',
    'X9th(c0)': '-3138.937782718115327676820360611911974860241653263019',
    'W10th(c0)': '981.149130655414043114013775807348274868836005400775',
    'V11th(c0)': '-110.211075263388194506507863713512539321618548399295',
    'U12th(c0)': '1.931664014091976685687111627501984976611753760668',
    # NEW (n=25): the 14 K2808 published prec130 values, extracted
    # MECHANICALLY from outputs/prec130-e25-values.txt at 48 decimals
    # (no hand transcription).
    'E25': '-2826779.250758686084214127198727673316174371534757704054',
    'EF(c0)': '2742.780003177384565500536780926336661975029609602171',
    "EE'(c0)": '-7274.532137718665555839673818400021513527118314348143',
    'ED"(c0)': '16010.259126186829185481509218916266371715873289311128',
    'EC3rd(c0)': '-28769.525046333694049592963401904550780187950271447887',
    'EB4th(c0)': '41000.575276913653823094344171180657863561140419881685',
    'EA5th(c0)': '-44043.545279603576951485671134255634940690053011506346',
    'E6th(c0)': '32096.218818260372867638349594602400591004630084000126',
    'J7th(c0)': '-11023.168016581959275799590141578631936927409179858375',
    'Z8th(c0)': '-4623.876384635557744321759497336468990574887395530498',
    'Y9th(c0)': '7362.447843738891862476811229084198630567320277601564',
    'X10th(c0)': '-3390.724120497045175902370383394978488987792747011422',
    'W11th(c0)': '626.798093716689246433205852378229959665301593186251',
    'V12th(c0)': '-31.854999994290682630230913246378478629151343002608',
    # NEW (n=26): the 15 K2810 published prec130 values, extracted
    # MECHANICALLY from outputs/prec130-e26-values.txt at 48 decimals
    # (no hand transcription).
    'E26': '5982011.702880270759358923195267308085813917549168837335',
    'EG(c0)': '-3671.336405699891557123273352193389214982272771008096',
    "EF'(c0)": '10448.652169012896559616708639557845399485904424990177',
    'EE"(c0)': '-24733.260696620826596525368218808978915460246738428393',
    'ED3rd(c0)': '48178.887363726058257609594476128748215621386513968861',
    'EC4th(c0)': '-75534.523022395240046721818465320368002071348590784174',
    'EB5th(c0)': '91725.185208215630496265365406139541483913653715570717',
    'EA6th(c0)': '-80334.632239042211116227858075789884701315164743964467',
    'E7th(c0)': '42463.533451266314959559983702291790577309902704094834',
    'J8th(c0)': '-2972.257433256775126832485331752512603304224726742237',
    'Z9th(c0)': '-13749.105889679574973743146936838837141445338693311575',
    'Y10th(c0)': '9810.428034327058950086483399497473939641717459766742',
    'X11th(c0)': '-2760.932499413958704903552648533208504776463709416373',
    'W12th(c0)': '274.526908919834905602292802736225340379805418417220',
    'V13th(c0)': '-4.090050931792670638954050105370253955801881655189',
    # NEW (n=27): the 15 K2812 published prec130 values, extracted
    # MECHANICALLY from outputs/prec130-e27-values.txt at 48 decimals
    # (no hand transcription).
    'E27': '-12688810.982460320923061466010170178806941052559303484568',
    'EH(c0)': '4823.939234878962628618690622233073359122458939301250',
    "EG'(c0)": '-14779.645511397879077140154279770561320171898151480',
    'EF"(c0)': '37628.766207429417508634051259901860862847239562126',
    'EE3rd(c0)': '-79251.489509958679044697972662015565250899755810376',
    'ED4th(c0)': '135874.594198743510568468808280979427142790831184253',
    'EC5th(c0)': '-184197.567509029249579156921128883294610273982783755',
    'EB6th(c0)': '187664.785054438546867525105385926363789556496792802',
    'EA7th(c0)': '-129450.523739565105556588319843518485670155720736095',
    'E8th(c0)': '42462.071956815633300399339728887033345236841816933',
    'J9th(c0)': '15306.638756849649646397110521109647385710361047894',
    'Z10th(c0)': '-23314.073471770608978576768627253868603168822948019',
    'Y11th(c0)': '9835.530063585112021960150929822093849965554360610',
    'X12th(c0)': '-1625.144155623309413926153239288414615291236233935',
    'W13th(c0)': '70.769521915909992683848625378730763156274367689373',
    # NEW (n=28): the 16 K2814 published prec130 values, extracted
    # MECHANICALLY from outputs/prec130-e28-values.txt at 48 decimals
    # (no hand transcription).
    'E28': '26973613.089562368141390816819585352505948407784658078917',
    'EI(c0)': '-6190.250071862994468976978103855024078884584020943366',
    "EH'(c0)": '20539.209974464242208306039457240671198794045218480237',
    'EG"(c0)': '-56327.866507769805032004078081086310218120868883936174',
    'EF3rd(c0)': '128089.084140006452587131337181438531297605354965334197',
    'EE4th(c0)': '-239096.800538308968548126384657754986506615571569928903',
    'ED5th(c0)': '358514.781036375591319023541889029034465648217408950670',
    'EC6th(c0)': '-416049.342120145730343341707072126881846875197745550254',
    'EB7th(c0)': '349205.088806313105580803741195062667445743605407441468',
    'EA8th(c0)': '-180611.189136044018239403814167709124048673002682197218',
    'E9th(c0)': '21548.037603342464698733150200597339342615984415256177',
    'J10th(c0)': '40879.888179137591209965788043737684101763101919325492',
    'Z11th(c0)': '-28405.825633455748579593246382666013367019421928234566',
    'Y12th(c0)': '7275.347312379270914756227410558828492247698831656361',
    'X13th(c0)': '-624.794796972949209304336563294806874530062124073992',
    'W14th(c0)': '7.155534537693397117481173792486742762905646604402',
    # NEW (n=29): the 16 K2816 published prec130 values, extracted
    # MECHANICALLY from outputs/prec130-e29-values.txt at 48 decimals
    # (no hand transcription).
    'E29': '-57456048.942247047221151156600329442883485623582120237959',
    'EJ(c0)': '7695.425036272078877218382666665816198718877628404305',
    "EI'(c0)": '-27942.725741055742487408998828207943893195653954136829',
    "EH''(c0)": '82837.764817261245498243323759386489765215931942352353',
    'EG3rd(c0)': '-203370.657435711715770189974032020638060569431174502164',
    'EF4th(c0)': '412071.893809754948177129333270861016542761677069572611',
    'EE5th(c0)': '-678753.715180205783501393379422842787378414776027127079',
    'ED6th(c0)': '884239.537368090175454383835253276022959342206757086208',
    'EC7th(c0)': '-869442.238138698224260611608882709164467631167039544395',
    'EB8th(c0)': '589700.258602488857061610273123784415002996904428973000',
    'EA9th(c0)': '-213752.863019849526795434441651318920546843028825236532',
    'E10th(c0)': '-22459.835247662480318889862510497678363550849022490736',
    'J11th(c0)': '62329.748086859642501450836134029048459577451487555302',
    'Z12th(c0)': '-25242.531123418184531106154357748475066036649696956296',
    'Y13th(c0)': '3651.158816279735860747554368053012264499732861608999',
    'X14th(c0)': '-121.257563982421932003424621063566426185270692888991',
    # NEW (n=30): the 17 K2818 published prec130 values, extracted
    # MECHANICALLY from outputs/prec130-e30-values.txt at 48 decimals
    # (no hand transcription).
    'E30': '122617202.100901236525741801228157819029382623151305834852',
    'EK(c0)': '-9140.296496607427412604890242315667553574677494809874',
    "EJ'(c0)": '37010.244983063936795413929969845592314860586954207740',
    "EI''(c0)": '-119395.923139853091872967393837638986347119889581688082',
    'EH3rd(c0)': '316966.510023879844068969859639339773892142154671021379',
    'EG4th(c0)': '-695996.508790335820401972349805321528879049569417246147',
    'EF5th(c0)': '1253084.102090589814798590829888607642666106649386127102',
    'EE6th(c0)': '-1813497.317068939117832392789424517327085067536910982939',
    'ED7th(c0)': '2040339.946153792245383054453148815855397208290886622116',
    'EC8th(c0)': '-1685804.404064498425347515776770714070451514214527723003',
    'EB9th(c0)': '911225.066624824531349566693665743880460121599190249595',
    'EA10th(c0)': '-216664.600878853386343939804797822773443887064498368227',
    'E11th(c0)': '-69607.019766215719601176557458048757082888273798520132',
    'J12th(c0)': '63991.980408112597764887072888018664387731109476195871',
    'Z13th(c0)': '-14994.376625097566060898279250564459690846271771752187',
    'Y14th(c0)': '957.381999673389316829342856382492292085268528368513',
    'X15th(c0)': '-2.043806491598424231148777180460212492759256353240',
    # NEW (n=31): the 17 K2820 published prec130 values, extracted
    # MECHANICALLY from outputs/prec130-e31-values.txt at 48 decimals
    # (no hand transcription).
    'E31': '-262139473.778591867413060649243788248955046852574659823315',
    'EL(c0)': '10099.359934794718270801561835400904267074238102272206',
    "EK'(c0)": '-47297.815658980778065164682137444729863045875887019347',
    "EJ''(c0)": '168027.205862593665354487512000645512208897127883046572',
    'EI3rd(c0)': '-484240.522859720077000747953226632095159476913011764390',
    'EH4th(c0)': '1152132.486313033461430972009009375722867754836002425770',
    'EG5th(c0)': '-2259613.974109548991185446299084071265356776849616291390',
    'EF6th(c0)': '3605262.326274887440903707549061814512039508120351153369',
    'EE7th(c0)': '-4568377.742618998949691449020974856134336783468343768832',
    'ED8th(c0)': '4422988.739029821430016754222592489912177648024202605102',
    'EC9th(c0)': '-3065671.251158804575954099155030751619500500706061572939',
    'EB10th(c0)': '1332070.043517231886466995901184773295549113358910751252',
    'EA11th(c0)': '-223837.156225502091349329480652123652315051940522026611',
    'E12th(c0)': '-74858.409710940271808307370957133856753320356576385548',
    'J13th(c0)': '38509.665026108188001089211183732282232889921844882730',
    'Z14th(c0)': '-3876.972974905432852447597226643704859178264540439582',
    'Y15th(c0)': '-51.222174159127844885267284058368326819542674778226',
    # NEW (n=32): the 18 K2822 published prec130 values, extracted
    # MECHANICALLY from outputs/prec130-e32-values.txt at 48 decimals
    # (no hand transcription).
    'E32': '561345510.205155104023901692328882550058135293658310923451',
    'EM(c0)': '-9750.230642295889753199410301251603547707738555459052',
    "EL'(c0)": '57403.250573033300042055343014616110779041284429436523',
    "EK''(c0)": '-229516.955940263308115621866545244032129692797549479277',
    'EJ3rd(c0)': '723408.575979201441239726273903362480643282717169960921',
    'EI4th(c0)': '-1868171.297389713348844847483656267406460004930287014931',
    'EH5th(c0)': '3983814.546719383003976504244779307967314061485443166609',
    'EG6th(c0)': '-6969211.979611532544058351394696358991177605488371222468',
    'EF7th(c0)': '9835489.229217689326588693198912594950946070869628951967',
    'EE8th(c0)': '-10896983.395151991338902475045195414596424474735824767587',
    'ED9th(c0)': '9092723.251799796234302333348028593934508437224345346537',
    'EC10th(c0)': '-5352194.222461868625234741408205472719708737229640755742',
    'EB11th(c0)': '1979518.351535127801409467362933543985321997331041350439',
    'EA12th(c0)': '-352810.766597481484465879578164088064751859132648439690',
    'E13th(c0)': '5979.280909093597700702269182083165135556534514210083',
    'J14th(c0)': '-2058.142933381539941784418400967132869816375820174146',
    'Z15th(c0)': '2070.111501971383407608546543890271350448171261734586',
    'Y16th(c0)': '-82.243920493472575924648763853771082366116303186498',
    # NEW (n=33): the 18 K2824 published prec130 values, extracted
    # MECHANICALLY from outputs/prec130-e33-values.txt at 48 decimals
    # (no hand transcription; e33 at 46: the prec62 ladder floor at
    # NMAX=34 -- clean through 46 decimals, decimal 47 differs, the
    # one-digit-per-order law).
    'E33': '-1203928713.7487738231200470039240950407967754898632825139',
    'EN(c0)': '6592.949244268440242815054838674916404300380597823564',
    "EM'(c0)": '-64087.179283079860968414516075338401158142544157489515',
    "EL''(c0)": '301288.823581297091514732111058677102644321973775317282',
    'EK3rd(c0)': '-1052674.978282674662047749487008928767032927654346530857',
    'EJ4th(c0)': '2963307.491981042819232788118076356761518679842588510277',
    'EI5th(c0)': '-6869438.493279298226018911221505710813651865797538205486',
    'EH6th(c0)': '13127438.889558151069571850761559094215161887538708556202',
    'EG7th(c0)': '-20468335.841014349250520679280715280644274208720977945742',
    'EF8th(c0)': '25544005.861371579301776738252824239797730612975279716982',
    'EE9th(c0)': '-24800205.858581911603149158791284517733086644434211147283',
    'ED10th(c0)': '18008672.739597486351457741645978262954026457991078143870',
    'EC11th(c0)': '-9290423.160829394227187115734732867961856509410326552604',
    'EB12th(c0)': '3230237.107070879424781911221949592673479963880798123030',
    'EA13th(c0)': '-774382.130922306030993628285225715448917276771709206435',
    'E14th(c0)': '166473.651890007993203405449308591080452139927902250807',
    'J15th(c0)': '-31978.360903842116964854664137856625007555794525617167',
    'Z16th(c0)': '2308.297673488484430792062346145280625187391287702583',
    # NEW (n=34): the 19 K2826 published prec130 values, extracted
    # MECHANICALLY from outputs/prec130-e34-values.txt at 48 decimals
    # (no hand transcription; e34 at 45: the prec62 ladder floor at
    # NMAX=35 -- clean through 45 decimals, one digit below the
    # NMAX=34 floor of 46, the one-digit-per-order law).
    'E34': '2585852702.210967904223716505622021206004473350121398023',
    'EO(c0)': '2006.210740148500221975748057483398972688959574958608',
    "EN'(c0)": '60748.066799693465875728892576452718280984998987612988',
    "EM''(c0)": '-373295.434351473854904133210782645675708777883362257203',
    'EL3rd(c0)': '1482686.933269092039645246528739641178487466169072259865',
    'EK4th(c0)': '-4587303.014102634036020232410698250900812982882673732112',
    'EJ5th(c0)': '11581204.797911383413009703318196824224496147942792023041',
    'EI6th(c0)': '-24127076.849859361983800750548751306061659141323039459900',
    'EH7th(c0)': '41323919.695249115954175424391023434533781963683953483081',
    'EG8th(c0)': '-57449684.303018705408520842576074917780343129190163639861',
    'EF9th(c0)': '63538973.617018902746346884463063742739149728413726944858',
    'EE10th(c0)': '-54439065.845564427559509241218654297832485138691885024722',
    'ED11th(c0)': '35037274.671490504503801524083678321567460235458777161450',
    'EC12th(c0)': '-16515083.187425930519178579810767974108502894741621938204',
    'EB13th(c0)': '5742485.972443316120424126206404774145070393890620779826',
    'EA14th(c0)': '-1563808.333659689841567587200224858217142574655237252075',
    'E15th(c0)': '323641.346675089159342237242210033690702356177123822019',
    'J16th(c0)': '-34801.536173184497691955322544581282546635512862643277',
    'Z17th(c0)': '695.513853368914167423727730462096180223321488743321',

    # NEW (n=35): the 19 K2829 published prec130 values, extracted
    # MECHANICALLY from outputs/prec130-e35-values.txt at 48 decimals
    # (no hand transcription; the NMAX=36 prec62 floor touches the
    # newest block: e35 clean through 46 and the 7 deepest letter
    # derivatives through 47, so the 8 floor-touched constants regress
    # at 46 -- measured, one digit of margin; every other constant
    # stays at 48).
    'E35': '-5561635935.8584305992813738609782899195921694165315245910',
    'EP(c0)': '-20548.433644551353994685985755533821937127387993982647',
    "EO'(c0)": '-34826.141303029107732379307893841554312470745742755172',
    "EN''(c0)": '420390.757960871572723990367683056434747232858839180428',
    'EM3rd(c0)': '-1999732.263164806789518139850944646536404058314510318202',
    'EL4th(c0)': '6903251.052521601642670366829818132512751210660898346648',
    'EK5th(c0)': '-19067785.231028641975999621690441796152056554763133267253',
    'EJ6th(c0)': '43294228.147567834974959044652122966350015627137259360168',
    'EI7th(c0)': '-81141790.286807282660324458871295166500190727217243692504',
    'EH8th(c0)': '124666202.9369359682982158322472927902786893530653061014',
    'EG9th(c0)': '-154836932.2225019633180505179057768432541025770879298141',
    'EF10th(c0)': '152523654.4894717703694327936513563211398747267385562662',
    'EE11th(c0)': '-116605647.7863025769951600618785053741400557893084847725',
    'ED12th(c0)': '67908318.0183093746389295523223289085540564590392046731',
    'EC13th(c0)': '-29964195.939801240676392436214230083823939449460702395865',
    'EB14th(c0)': '10100979.1699581288809063648683227561173116275754832936',
    'EA15th(c0)': '-2504655.9019069079103099160910300787460656027707669203',
    'E16th(c0)': '369692.720734016208901242397066648033690658282569733255',
    'J17th(c0)': '-18898.223967935360020812053528008734162638625436614529',

    # NEW (n=36): the 20 K2832 published prec130 values, extracted
    # MECHANICALLY from outputs/prec130-e36-values.txt at 48 decimals
    # (no hand transcription; the NMAX=37 prec62 floor touches the
    # newest block one digit per order below the NMAX=36 floors: e36
    # clean through 45 and the 8 touched letter derivatives (EI8th,
    # EH9th, EG10th, EF11th, EE12th, ED13th, EC14th, EB15th) through
    # 46..47, so e36 regresses at 45 and the touched block at 46 --
    # measured, one digit of margin; every other constant stays at 48).
    'E36': '11977424756.390058825557849945849302904722324471349710566',
    'EQ(c0)': '56571.934300291838887112611961646234928718189705831796',
    "EP'(c0)": '-36549.614996640400091486938645322923335878711211861354',
    "EO''(c0)": '-388590.558261491676903827868858266492416791307099236483',
    'EN3rd(c0)': '2531386.961318633140655417720084296419527390086136288010',
    'EM4th(c0)': '-10033074.779192384575143962978024421795744446867369114465',
    'EL5th(c0)': '30591248.804303982659545316483568233875067068562471934768',
    'EK6th(c0)': '-75843512.571647380774246672516620774566383796898668997195',
    'EJ7th(c0)': '155212709.803837833631226233892519601173419082720314839174',
    'EI8th(c0)': '-262047717.9100686460933603782500996350997313443254644790',
    'EH9th(c0)': '361798748.1911866584775332969132787172924405628789112532',
    'EG10th(c0)': '-402873341.9783019473614091962997203020027370355454571154',
    'EF11th(c0)': '355880834.2680226363794501233002812254588617490174221702',
    'EE12th(c0)': '-245462040.5510638331113477960879111901384927653539620253',
    'ED13th(c0)': '130725551.0483055018361135078886327817239411580914226489',
    'EC14th(c0)': '-53257687.4257784979781345402615869021549265645840974700',
    'EB15th(c0)': '15977269.5341173116679376730159672748401865031678379608',
    'EA16th(c0)': '-3082119.504600146549376280413391717007728464252169667958',
    'E17th(c0)': '275326.566673125553495591957234242668520454020855132471',
    'J18th(c0)': '-4512.767301183190250756176195635836538548382541593702',

    # NEW (n=37): the 20 K2835 published prec130 values, extracted
    # MECHANICALLY from outputs/prec130-e37-values.txt at 48 decimals
    # (no hand transcription; the NMAX=38 prec62 floor touches an
    # 8-letter block of the newest constants, on the pos+order = 37
    # diagonal: e37 clean through 45 and the 8 touched letter
    # derivatives (EK7th, EJ8th, EI9th, EH10th, EG11th, EF12th,
    # EE13th, ED14th) through 46..47, so e37 regresses at 45 and the
    # touched block at 46 -- measured, one digit of margin; every
    # other constant stays at 48).
    'E37': '-25825906345.966046941882723162299523110732662416186939389',
    'ER(c0)': '-122502.187989955177747825618657538812189471939921824774',
    "EQ'(c0)": '193770.231594962717063409335200827577522812671899081062',
    "EP''(c0)": '170876.669387263538256118399896935749350807320564481371',
    'EO3rd(c0)': '-2879873.647345776855205722388549599101147021339212331630',
    'EN4th(c0)': '13924916.857210758645506982648444780212417801934162189519',
    'EM5th(c0)': '-47641669.440852082965068491872536227969065392389337104136',
    'EL6th(c0)': '129591582.792999041316460888055283182561204859970219262686',
    'EK7th(c0)': '-289495540.7153617743792484099466249661283504788889917473',
    'EJ8th(c0)': '535034783.4574846411959567506392623244311523434534251158',
    'EI9th(c0)': '-815130208.6004422621411637886117489152851305941422115619',
    'EH10th(c0)': '1013931729.5708698202837551867303773427087996853039673876',
    'EG11th(c0)': '-1016532724.5089640517807005974587370746717957316150400555',
    'EF12th(c0)': '810040993.4683592780725159825591426054017051960141163592',
    'EE13th(c0)': '-506267890.8109759455778390719729423057111916954754418206',
    'ED14th(c0)': '244298096.5017331095835143699050490847393507951140148274',
    'EC15th(c0)': '-87828270.725556555235361453271595178608332834648464052961',
    'EB16th(c0)': '21384566.165275169301746529133487430603545049246917564987',
    'EA17th(c0)': '-2842472.060569181067687030090649141835096789115876969616',
    'E18th(c0)': '125818.051232582371511779841813516899232909106726153468',

    # NEW (n=38): the 21 K2838 published prec130 values, extracted
    # MECHANICALLY from outputs/prec130-e38-values.txt at 48 decimals
    # (no hand transcription; the NMAX=39 prec62 floor touches a
    # 12-letter block of the newest constants, the whole pos+order =
    # 38 diagonal from order 6 to order 17: e38 clean through 45 and
    # the 12 touched letter derivatives (EM6th..EB17th) through
    # 46..47, so e38 regresses at 45 and the touched block at 46 --
    # measured, one digit of margin; every other constant stays at
    # 48).
    'E38': '55750720107.102482928123501914460753491702585240890483215',
    'ES(c0)': '238559.482541793223113921725187877578455411394694521832',
    "ER'(c0)": '-506560.665527444698374640831916138149393866858555115188',
    "EQ''(c0)": '434661.552408484554944836860460676272179882114536254747',
    'EP3rd(c0)': '2597354.625056561155263536054264840009935897852814518618',
    'EO4th(c0)': '-18065340.185616587636775596179631344615163885664492284352',
    'EN5th(c0)': '71559978.584327176294549168139454605341800348016914577045',
    'EM6th(c0)': '-215550740.2848064498571359506558296191034498124113844018',
    'EL7th(c0)': '526582959.3178968256790460403912822593844556644043224001',
    'EK8th(c0)': '-1063085581.4478796343635065369086619060475928315720728427',
    'EJ9th(c0)': '1777731563.5054441579087476210782750169735275732904823382',
    'EI10th(c0)': '-2448831437.4433798071845933790439268289260466949209427184',
    'EH11th(c0)': '2751516826.3702162344684128338339886644753798874139007139',
    'EG12th(c0)': '-2491304333.2351718975248388343142079300976729886308622965',
    'EF13th(c0)': '1793073945.9431682356816219395626788844363105318998119505',
    'EE14th(c0)': '-1007961040.2909868362374582818203680101159386954569793731',
    'ED15th(c0)': '428425696.4920041969772633078977583692425799868432991242',
    'EC16th(c0)': '-128171446.9857941894687131361161656050831837047865806937',
    'EB17th(c0)': '23226167.8819821121114813660088345289271825531123954633',
    'EA18th(c0)': '-1868982.135086791364533244425622539767904603387904454177',
    'E19th(c0)': '27185.472421953112015538835949586628115185195619923912',

    # NEW (n=39): the 21 K2841 published prec130 values, extracted
    # MECHANICALLY from outputs/prec130-e39-values.txt at 48 decimals
    # (no hand transcription; the NMAX=40 prec62 floor touches an
    # ELEVEN-letter block of the newest constants, the pos+order = 39
    # diagonal from order 7 to order 17: e39 clean through 45, EH12th
    # through 44, EJ10th/EG13th/EF14th through 45, EM7th/EL8th/EK9th/
    # EI11th/EE15th/ED16th through 46, EC17th through 47, so e39
    # regresses at 45, EH12th at 44, EJ10th/EG13th/EF14th at 45,
    # EM7th/EL8th/EK9th/EI11th/EE15th/ED16th at 46, EC17th at 47 --
    # measured, one digit of margin; every other constant (incl.
    # EB18th and EA19th, clean at 48) stays at 48).
    'E39': '-120481938845.429032547263923174397692287807469592089274676',
    'ET(c0)': '-437301.121298193313274093833277190355586511840723698329',
    "ES'(c0)": '1093168.267651954703412404284028489945159434068626984744',
    "ER''(c0)": '-1796203.442213604069168382839767972084203499577649920030',
    'EQ3rd(c0)': '-758678.418007068071883117669027205402779122650509175271',
    'EP4th(c0)': '20894351.398171075415814195330946578165059375803910647989',
    'EO5th(c0)': '-102506192.221998526299776494301569550040689855638536918695',
    'EN6th(c0)': '347783180.017563907046006809764917844923968502685322686631',
    'EM7th(c0)': '-933541082.6968001951246590823694768785358867422341860392',
    'EL8th(c0)': '2057932275.0833636355029213176513001182012058504815232765',
    'EK9th(c0)': '-3763684414.6863850559457148893065487797300170769866610391',
    'EJ10th(c0)': '5704508902.636815171822384490853725463349338147070207829',
    'EI11th(c0)': '-7116662149.6114626206185934862722158749402115083386693036',
    'EH12th(c0)': '7233195424.72060067152348355068987857846614494446608284',
    'EG13th(c0)': '-5912123878.624306207312016697713523655243038463525553198',
    'EF14th(c0)': '3818701727.577655068311557252051233532962394058057894201',
    'EE15th(c0)': '-1893261830.9205297221040410619804338445273996846375306047',
    'ED16th(c0)': '681066268.2963429017811906762275978785975916965776067385',
    'EC17th(c0)': '-159305942.95999461997215025282968760805902280452508812569',
    'EB18th(c0)': '19609544.769348383826155503342452042784792256006171871253',
    'EA19th(c0)': '-787374.299744113868083977934763189298696489838609539710',
}

MINE = {
    'GAMMA': GAMMA, 'DELTA': DELTA,
    **{f'E{k}': E[k] for k in range(4, 41)},
    'EA(c0)': LETVAL[20], "E'(c0)": LETDER[19][1], "J''(c0)": LETDER[18][2],
    'Z3rd(c0)': LETDER[17][3], 'Y4th(c0)': LETDER[16][4],
    'X5th(c0)': LETDER[15][5], 'W6th(c0)': LETDER[14][6],
    'V7th(c0)': LETDER[13][7], 'U8th(c0)': LETDER[12][8],
    'T9th(c0)': LETDER[11][9], 'S10th(c0)': LETDER[10][10],
    'E(c0)': LETVAL[19], "J'(c0)": LETDER[18][1], "Z''(c0)": LETDER[17][2],
    'Y3rd(c0)': LETDER[16][3], 'X4th(c0)': LETDER[15][4],
    'W5th(c0)': LETDER[14][5], 'V6th(c0)': LETDER[13][6],
    'U7th(c0)': LETDER[12][7], 'T8th(c0)': LETDER[11][8],
    'S9th(c0)': LETDER[10][9],
    'R9th(c0)': LETDER[9][9], 'Q8th(c0)': LETDER[8][8],
    "G'(c0)": Gp, 'c0': C0,
    'EB(c0)': LETVAL[21], "EA'(c0)": LETDER[20][1],
    'E"(c0)': LETDER[19][2], 'J3rd(c0)': LETDER[18][3],
    'Z4th(c0)': LETDER[17][4], 'Y5th(c0)': LETDER[16][5],
    'X6th(c0)': LETDER[15][6], 'W7th(c0)': LETDER[14][7],
    'V8th(c0)': LETDER[13][8], 'U9th(c0)': LETDER[12][9],
    'T10th(c0)': LETDER[11][10],
    'EC(c0)': LETVAL[22], "EB'(c0)": LETDER[21][1],
    'EA"(c0)': LETDER[20][2], 'E3rd(c0)': LETDER[19][3],
    'J4th(c0)': LETDER[18][4], 'Z5th(c0)': LETDER[17][5],
    'Y6th(c0)': LETDER[16][6], 'X7th(c0)': LETDER[15][7],
    'W8th(c0)': LETDER[14][8], 'V9th(c0)': LETDER[13][9],
    'U10th(c0)': LETDER[12][10], 'T11th(c0)': LETDER[11][11],
    'ED(c0)': LETVAL[23], "EC'(c0)": LETDER[22][1],
    'EB"(c0)': LETDER[21][2], 'EA3rd(c0)': LETDER[20][3],
    'E4th(c0)': LETDER[19][4], 'J5th(c0)': LETDER[18][5],
    'Z6th(c0)': LETDER[17][6], 'Y7th(c0)': LETDER[16][7],
    'X8th(c0)': LETDER[15][8], 'W9th(c0)': LETDER[14][9],
    'V10th(c0)': LETDER[13][10], 'U11th(c0)': LETDER[12][11],
    'EE(c0)': LETVAL[24], "ED'(c0)": LETDER[23][1],
    'EC"(c0)': LETDER[22][2], 'EB3rd(c0)': LETDER[21][3],
    'EA4th(c0)': LETDER[20][4], 'E5th(c0)': LETDER[19][5],
    'J6th(c0)': LETDER[18][6], 'Z7th(c0)': LETDER[17][7],
    'Y8th(c0)': LETDER[16][8], 'X9th(c0)': LETDER[15][9],
    'W10th(c0)': LETDER[14][10], 'V11th(c0)': LETDER[13][11],
    'U12th(c0)': LETDER[12][12],
    'EF(c0)': LETVAL[25], "EE'(c0)": LETDER[24][1],
    'ED"(c0)': LETDER[23][2], 'EC3rd(c0)': LETDER[22][3],
    'EB4th(c0)': LETDER[21][4], 'EA5th(c0)': LETDER[20][5],
    'E6th(c0)': LETDER[19][6], 'J7th(c0)': LETDER[18][7],
    'Z8th(c0)': LETDER[17][8], 'Y9th(c0)': LETDER[16][9],
    'X10th(c0)': LETDER[15][10], 'W11th(c0)': LETDER[14][11],
    'V12th(c0)': LETDER[13][12],
    'EG(c0)': LETVAL[26], "EF'(c0)": LETDER[25][1],
    'EE"(c0)': LETDER[24][2], 'ED3rd(c0)': LETDER[23][3],
    'EC4th(c0)': LETDER[22][4], 'EB5th(c0)': LETDER[21][5],
    'EA6th(c0)': LETDER[20][6], 'E7th(c0)': LETDER[19][7],
    'J8th(c0)': LETDER[18][8], 'Z9th(c0)': LETDER[17][9],
    'Y10th(c0)': LETDER[16][10], 'X11th(c0)': LETDER[15][11],
    'W12th(c0)': LETDER[14][12], 'V13th(c0)': LETDER[13][13],
    'EH(c0)': LETVAL[27], "EG'(c0)": LETDER[26][1],
    'EF"(c0)': LETDER[25][2], 'EE3rd(c0)': LETDER[24][3],
    'ED4th(c0)': LETDER[23][4], 'EC5th(c0)': LETDER[22][5],
    'EB6th(c0)': LETDER[21][6], 'EA7th(c0)': LETDER[20][7],
    'E8th(c0)': LETDER[19][8], 'J9th(c0)': LETDER[18][9],
    'Z10th(c0)': LETDER[17][10], 'Y11th(c0)': LETDER[16][11],
    'X12th(c0)': LETDER[15][12], 'W13th(c0)': LETDER[14][13],
    'EI(c0)': LETVAL[28], "EH'(c0)": LETDER[27][1],
    'EG"(c0)': LETDER[26][2], 'EF3rd(c0)': LETDER[25][3],
    'EE4th(c0)': LETDER[24][4], 'ED5th(c0)': LETDER[23][5],
    'EC6th(c0)': LETDER[22][6], 'EB7th(c0)': LETDER[21][7],
    'EA8th(c0)': LETDER[20][8], 'E9th(c0)': LETDER[19][9],
    'J10th(c0)': LETDER[18][10], 'Z11th(c0)': LETDER[17][11],
    'Y12th(c0)': LETDER[16][12], 'X13th(c0)': LETDER[15][13],
    'W14th(c0)': LETDER[14][14],
    'EJ(c0)': LETVAL[29], "EI'(c0)": LETDER[28][1],
    "EH''(c0)": LETDER[27][2], 'EG3rd(c0)': LETDER[26][3],
    'EF4th(c0)': LETDER[25][4], 'EE5th(c0)': LETDER[24][5],
    'ED6th(c0)': LETDER[23][6], 'EC7th(c0)': LETDER[22][7],
    'EB8th(c0)': LETDER[21][8], 'EA9th(c0)': LETDER[20][9],
    'E10th(c0)': LETDER[19][10], 'J11th(c0)': LETDER[18][11],
    'Z12th(c0)': LETDER[17][12], 'Y13th(c0)': LETDER[16][13],
    'X14th(c0)': LETDER[15][14],
    'EK(c0)': LETVAL[30], "EJ'(c0)": LETDER[29][1],
    "EI''(c0)": LETDER[28][2], 'EH3rd(c0)': LETDER[27][3],
    'EG4th(c0)': LETDER[26][4], 'EF5th(c0)': LETDER[25][5],
    'EE6th(c0)': LETDER[24][6], 'ED7th(c0)': LETDER[23][7],
    'EC8th(c0)': LETDER[22][8], 'EB9th(c0)': LETDER[21][9],
    'EA10th(c0)': LETDER[20][10], 'E11th(c0)': LETDER[19][11],
    'J12th(c0)': LETDER[18][12], 'Z13th(c0)': LETDER[17][13],
    'Y14th(c0)': LETDER[16][14], 'X15th(c0)': LETDER[15][15],
    'EL(c0)': LETVAL[31], "EK'(c0)": LETDER[30][1],
    "EJ''(c0)": LETDER[29][2], 'EI3rd(c0)': LETDER[28][3],
    'EH4th(c0)': LETDER[27][4], 'EG5th(c0)': LETDER[26][5],
    'EF6th(c0)': LETDER[25][6], 'EE7th(c0)': LETDER[24][7],
    'ED8th(c0)': LETDER[23][8], 'EC9th(c0)': LETDER[22][9],
    'EB10th(c0)': LETDER[21][10], 'EA11th(c0)': LETDER[20][11],
    'E12th(c0)': LETDER[19][12], 'J13th(c0)': LETDER[18][13],
    'Z14th(c0)': LETDER[17][14], 'Y15th(c0)': LETDER[16][15],
    'EM(c0)': LETVAL[32], "EL'(c0)": LETDER[31][1],
    "EK''(c0)": LETDER[30][2], 'EJ3rd(c0)': LETDER[29][3],
    'EI4th(c0)': LETDER[28][4], 'EH5th(c0)': LETDER[27][5],
    'EG6th(c0)': LETDER[26][6], 'EF7th(c0)': LETDER[25][7],
    'EE8th(c0)': LETDER[24][8], 'ED9th(c0)': LETDER[23][9],
    'EC10th(c0)': LETDER[22][10], 'EB11th(c0)': LETDER[21][11],
    'EA12th(c0)': LETDER[20][12], 'E13th(c0)': LETDER[19][13],
    'J14th(c0)': LETDER[18][14], 'Z15th(c0)': LETDER[17][15],
    'Y16th(c0)': LETDER[16][16],
    'EN(c0)': LETVAL[33], "EM'(c0)": LETDER[32][1],
    "EL''(c0)": LETDER[31][2], 'EK3rd(c0)': LETDER[30][3],
    'EJ4th(c0)': LETDER[29][4], 'EI5th(c0)': LETDER[28][5],
    'EH6th(c0)': LETDER[27][6], 'EG7th(c0)': LETDER[26][7],
    'EF8th(c0)': LETDER[25][8], 'EE9th(c0)': LETDER[24][9],
    'ED10th(c0)': LETDER[23][10], 'EC11th(c0)': LETDER[22][11],
    'EB12th(c0)': LETDER[21][12], 'EA13th(c0)': LETDER[20][13],
    'E14th(c0)': LETDER[19][14], 'J15th(c0)': LETDER[18][15],
    'Z16th(c0)': LETDER[17][16],
    'EO(c0)': LETVAL[34], "EN'(c0)": LETDER[33][1],
    "EM''(c0)": LETDER[32][2], 'EL3rd(c0)': LETDER[31][3],
    'EK4th(c0)': LETDER[30][4], 'EJ5th(c0)': LETDER[29][5],
    'EI6th(c0)': LETDER[28][6], 'EH7th(c0)': LETDER[27][7],
    'EG8th(c0)': LETDER[26][8], 'EF9th(c0)': LETDER[25][9],
    'EE10th(c0)': LETDER[24][10], 'ED11th(c0)': LETDER[23][11],
    'EC12th(c0)': LETDER[22][12], 'EB13th(c0)': LETDER[21][13],
    'EA14th(c0)': LETDER[20][14], 'E15th(c0)': LETDER[19][15],
    'J16th(c0)': LETDER[18][16], 'Z17th(c0)': LETDER[17][17],

    'EP(c0)': LETVAL[35], "EO'(c0)": LETDER[34][1],
    "EN''(c0)": LETDER[33][2], 'EM3rd(c0)': LETDER[32][3],
    'EL4th(c0)': LETDER[31][4], 'EK5th(c0)': LETDER[30][5],
    'EJ6th(c0)': LETDER[29][6], 'EI7th(c0)': LETDER[28][7],
    'EH8th(c0)': LETDER[27][8], 'EG9th(c0)': LETDER[26][9],
    'EF10th(c0)': LETDER[25][10], 'EE11th(c0)': LETDER[24][11],
    'ED12th(c0)': LETDER[23][12], 'EC13th(c0)': LETDER[22][13],
    'EB14th(c0)': LETDER[21][14], 'EA15th(c0)': LETDER[20][15],
    'E16th(c0)': LETDER[19][16], 'J17th(c0)': LETDER[18][17],

    'EQ(c0)': LETVAL[36], "EP'(c0)": LETDER[35][1],
    "EO''(c0)": LETDER[34][2], 'EN3rd(c0)': LETDER[33][3],
    'EM4th(c0)': LETDER[32][4], 'EL5th(c0)': LETDER[31][5],
    'EK6th(c0)': LETDER[30][6], 'EJ7th(c0)': LETDER[29][7],
    'EI8th(c0)': LETDER[28][8], 'EH9th(c0)': LETDER[27][9],
    'EG10th(c0)': LETDER[26][10], 'EF11th(c0)': LETDER[25][11],
    'EE12th(c0)': LETDER[24][12], 'ED13th(c0)': LETDER[23][13],
    'EC14th(c0)': LETDER[22][14], 'EB15th(c0)': LETDER[21][15],
    'EA16th(c0)': LETDER[20][16], 'E17th(c0)': LETDER[19][17],
    'J18th(c0)': LETDER[18][18],

    'ER(c0)': LETVAL[37], "EQ'(c0)": LETDER[36][1],
    "EP''(c0)": LETDER[35][2], 'EO3rd(c0)': LETDER[34][3],
    'EN4th(c0)': LETDER[33][4], 'EM5th(c0)': LETDER[32][5],
    'EL6th(c0)': LETDER[31][6], 'EK7th(c0)': LETDER[30][7],
    'EJ8th(c0)': LETDER[29][8], 'EI9th(c0)': LETDER[28][9],
    'EH10th(c0)': LETDER[27][10], 'EG11th(c0)': LETDER[26][11],
    'EF12th(c0)': LETDER[25][12], 'EE13th(c0)': LETDER[24][13],
    'ED14th(c0)': LETDER[23][14], 'EC15th(c0)': LETDER[22][15],
    'EB16th(c0)': LETDER[21][16], 'EA17th(c0)': LETDER[20][17],
    'E18th(c0)': LETDER[19][18],

    'ES(c0)': LETVAL[38], "ER'(c0)": LETDER[37][1],
    "EQ''(c0)": LETDER[36][2], 'EP3rd(c0)': LETDER[35][3],
    'EO4th(c0)': LETDER[34][4], 'EN5th(c0)': LETDER[33][5],
    'EM6th(c0)': LETDER[32][6], 'EL7th(c0)': LETDER[31][7],
    'EK8th(c0)': LETDER[30][8], 'EJ9th(c0)': LETDER[29][9],
    'EI10th(c0)': LETDER[28][10], 'EH11th(c0)': LETDER[27][11],
    'EG12th(c0)': LETDER[26][12], 'EF13th(c0)': LETDER[25][13],
    'EE14th(c0)': LETDER[24][14], 'ED15th(c0)': LETDER[23][15],
    'EC16th(c0)': LETDER[22][16], 'EB17th(c0)': LETDER[21][17],
    'EA18th(c0)': LETDER[20][18], 'E19th(c0)': LETDER[19][19],

    'ET(c0)': LETVAL[39], "ES'(c0)": LETDER[38][1],
    "ER''(c0)": LETDER[37][2], 'EQ3rd(c0)': LETDER[36][3],
    'EP4th(c0)': LETDER[35][4], 'EO5th(c0)': LETDER[34][5],
    'EN6th(c0)': LETDER[33][6], 'EM7th(c0)': LETDER[32][7],
    'EL8th(c0)': LETDER[31][8], 'EK9th(c0)': LETDER[30][9],
    'EJ10th(c0)': LETDER[29][10], 'EI11th(c0)': LETDER[28][11],
    'EH12th(c0)': LETDER[27][12], 'EG13th(c0)': LETDER[26][13],
    'EF14th(c0)': LETDER[25][14], 'EE15th(c0)': LETDER[24][15],
    'ED16th(c0)': LETDER[23][16], 'EC17th(c0)': LETDER[22][17],
    'EB18th(c0)': LETDER[21][18], 'EA19th(c0)': LETDER[20][19],

    'EU(c0)': LETVAL[40], "ET'(c0)": LETDER[39][1],
    "ES''(c0)": LETDER[38][2], 'ER3rd(c0)': LETDER[37][3],
    'EQ4th(c0)': LETDER[36][4], 'EP5th(c0)': LETDER[35][5],
    'EO6th(c0)': LETDER[34][6], 'EN7th(c0)': LETDER[33][7],
    'EM8th(c0)': LETDER[32][8], 'EL9th(c0)': LETDER[31][9],
    'EK10th(c0)': LETDER[30][10], 'EJ11th(c0)': LETDER[29][11],
    'EI12th(c0)': LETDER[28][12], 'EH13th(c0)': LETDER[27][13],
    'EG14th(c0)': LETDER[26][14], 'EF15th(c0)': LETDER[25][15],
    'EE16th(c0)': LETDER[24][16], 'ED17th(c0)': LETDER[23][17],
    'EC18th(c0)': LETDER[22][18], 'EB19th(c0)': LETDER[21][19],
    'EA20th(c0)': LETDER[20][20],
}


def main():
    out = []
    P = out.append
    P(f"pi = {str(PI)[:50]} err<={PI_ERR:.1E}")
    P(f"t*     = {str(TAU)[:55]}")
    P(f"alpha* = {str(ALPHA)[:55]}")
    P(f"S      = {str(S)[:50]}")
    P(f"c0     = {str(C0)[:55]}")
    P(f"G'(c0) = {str(Gp)[:55]}   (two ways: poly -G_b/alpha == -2 t* S/alpha)")
    P(f"F      = {str(F)[:55]}")
    P("")

    # (1) two-path letters G..EU (poly path vs Decimal-value DP path)
    # Threshold model: the poly path evaluates a degree-40 polynomial in b
    # whose coefficients carry ~1e-58 truncation noise; at |b| != |b0| the
    # top-degree monomials amplify that noise by (|b|/|b0|)^39.  At amp = 1
    # the accumulated per-coefficient noise is observed ~2.3e-54 at order
    # 40 (the SAME worst the e39 kit measured at ET -- the top-letter
    # noise growth STALLS at order 40, the second stall after order 38's),
    # so the threshold carries a x512 headroom over TOL at amp = 1 --
    # still a real wall (a genuine coefficient bug shows up at
    # >>> 1e-53).
    P("(1) polynomial path vs Decimal-value DP path (G..EU at b0, b0+-1):")
    ok = True
    for db in (-1, 0, 1):
        b = B0 + db
        amp = max(ONE, (abs(b) / abs(B0)) ** 40)
        thr = TOL * amp * 512
        vals = letter_values(b)
        worst = ZERO
        for k in range(1, NMAX + 1):
            worst = max(worst, abs(peval(LET[k], b) - vals[k]))
        ok = ok and worst < thr
        P(f"    b0{db:+d}: worst |diff| = {worst:.1E}"
          f"  (thr {thr:.1E}, amp x{float(amp):.1e})")
    P(f"    two-path agreement: {'PASS' if ok else 'FAIL'}")
    P("")

    # (2) ladder summary
    P("(2) closed-form ladder (n = 2..40, NMAX=40 extension of K2841):")
    P(f"    gamma = {str(GAMMA)[:55]}")
    P(f"    delta = {str(DELTA)[:55]}")
    for k in range(4, 41):
        P(f"    e{k}{' ' if k < 10 else ''}  = {str(E[k])[:55]}")
    P("")

    # (3) regression vs published constants (K2764..K2810)
    P("(3) regression vs K2764..K2841 published values (48-50-digit prefix):")
    allok = True
    for name, val in PUB.items():
        mine = str(MINE[name])
        okk = mine[:len(val)] == val
        if not okk:
            # published value may be a ROUNDED display: accept a
            # correctly-rounded match at the published length.
            d = len(val.split('.')[1]) if '.' in val else 0
            q = MINE[name].quantize(D(10) ** -d, rounding=ROUND_HALF_UP)
            okk = str(q) == val
        allok = allok and okk
        if not okk:
            P(f"    {name:12s}: FAIL  (mine: {mine[:60]}...)")
    P(f"    {len(PUB)} constants cross-validation: {'PASS' if allok else 'FAIL'}"
      "  (e40 itself is NEW: no published target)")
    P("")

    # (4) n=26 D-form structural check vs the published dform (wall (a))
    import os
    cands = [os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          'dform-e39-final.txt'),
             '/home/user/work/e39kit/dform-e39-final.txt']
    pubpath = next((p for p in cands if os.path.exists(p)), None)
    assert pubpath, 'dform-e39-final.txt not found'
    P("(4) n=39 equation display vs published D-form (dform-e39-final.txt):")
    pub = open(pubpath).read().rstrip('\n')
    mine39 = gen_dform_unicode(39)
    nlines_pub = len(pub.split('\n'))
    nlines_mine = len(mine39.split('\n'))
    exact = pub == mine39
    P(f"    published: {nlines_pub} lines; mine: {nlines_mine} lines")
    if not exact:
        pl, ml = pub.split('\\n'), mine39.split('\\n')
        for i in range(min(len(pl), len(ml))):
            if pl[i] != ml[i]:
                P(f"    first mismatch line {i+1}:")
                P(f"      pub : {pl[i][:100]}")
                P(f"      mine: {ml[i][:100]}")
                break
    P(f"    n=39 D-form token-exact match: {'PASS' if exact else 'FAIL'}")
    P("")

    # (5) n=40 equation structure
    P("(5) n=40 equation structure (survival table):")
    g40 = eq_groups(40)
    counts = {}
    nterms = 0
    for p, r, mss in g40:
        counts[p] = counts.get(p, 0) + len(mss)
        nterms += len(mss)
    for p in range(2, 41):
        P(f"    {LSEQ[p]:>2s} (pos {p:>2}): {counts.get(p, 0)}")
    P(f"    rest-side terms = {nterms}; + G'd39 = {nterms + 1}"
      "  (p(40) = 37338, machine-confirmed by the K2810/K2812/K2814/K2816/"
      "K2818/K2820/K2822/K2824/K2826/K2829/K2832/K2835/K2838/K2841"
      " independent partition DP)")

    # independent partition-count DP (no multiset machinery): every
    # group's item count must equal p_exact(27-p, r) = the number of
    # partitions of 27-p into exactly r parts.
    def p_at_most(m, k):
        dp = [1] + [0] * m
        for part in range(1, k + 1):
            for s in range(part, m + 1):
                dp[s] += dp[s - part]
        return dp[m]

    def p_exact(m, r):
        if r == 0:
            return 1 if m == 0 else 0
        if m < r:
            return 0
        return p_at_most(m - r, r)

    cnt_ok = True
    for p, r, mss in g40:
        want = p_exact(40 - p, r) if not (p == 40 and r == 0) else 1
        if len(mss) != want:
            cnt_ok = False
            P(f"    COUNT FAIL pos {p} r {r}: {len(mss)} vs {want}")
    P(f"    per-group counts vs independent partition DP"
      f" ({len(g40)} groups): {'PASS' if cnt_ok else 'FAIL'}")
    P(f"    p(40) via independent DP = {p_at_most(40, 40)}"
      f"  (rest {nterms} + G'd39 = {nterms + 1})")

    # group-level checks vs the K2802/K2841 machine prediction
    # (multisets from the partition math: E19th 3rd time has 2 items,
    # J18th 5th time has 5 items, Y16th 9th time has 22 items, X15th
    # 11th time has 42 items, W14th 13th time has 77 items, V13th 15th
    # time has 134 items, U12th 17th time has 224 items -- the machine
    # is the authority)
    def grp(p, r):
        for pp, rr, mss in g40:
            if pp == p and rr == r:
                return mss
        return None
    checks = []
    checks.append(("EU(c0) new letter (pos 40, r=0)",
                   grp(40, 0) == [()]))
    checks.append(("ET'(c0) first alive: d1 -- the NINETEENTH two-char letter derivative",
                   grp(39, 1) == [(1,)]))
    checks.append(("ES''(c0) first alive: d1^2/2 -- the 16th two-char letter with a 2nd"
                   " derivative",
                   grp(38, 2) == [(1, 1)]))
    checks.append(("ER3rd(c0) first alive: d1^3/6",
                   grp(37, 3) == [(1,) * 3]))
    checks.append(("EQ4th(c0) first alive: d1^4/24",
                   grp(36, 4) == [(1,) * 4]))
    checks.append(("EP5th(c0) first alive: d1^5/120",
                   grp(35, 5) == [(1,) * 5]))
    checks.append(("EO6th(c0) first alive: d1^6/720",
                   grp(34, 6) == [(1,) * 6]))
    checks.append(("EN7th(c0) first alive: d1^7/5040",
                   grp(33, 7) == [(1,) * 7]))
    checks.append(("EM8th(c0) first alive: d1^8/40320",
                   grp(32, 8) == [(1,) * 8]))
    checks.append(("EL9th(c0) first alive: d1^9/362880",
                   grp(31, 9) == [(1,) * 9]))
    checks.append(("EK10th(c0) first alive: d1^10/3628800",
                   grp(30, 10) == [(1,) * 10]))
    checks.append(("EJ11th(c0) first alive: d1^11/39916800",
                   grp(29, 11) == [(1,) * 11]))
    checks.append(("EI12th(c0) first alive: d1^12/479001600",
                   grp(28, 12) == [(1,) * 12]))
    checks.append(("EH13th(c0) first alive: d1^13/6227020800",
                   grp(27, 13) == [(1,) * 13]))
    checks.append(("EG14th(c0) first alive: d1^14/87178291200",
                   grp(26, 14) == [(1,) * 14]))
    checks.append(("EF15th first alive: d1^15/1307674368000 -- the TENTH two-char letter"
                   " with a FIFTEENTH derivative",
                   grp(25, 15) == [(1,) * 15]))
    checks.append(("EE16th first alive: d1^16/20922789888000 -- the NINTH two-char letter"
                   " with a SIXTEENTH derivative",
                   grp(24, 16) == [(1,) * 16]))
    checks.append(("ED17th first alive: d1^17/355687428096000 -- the EIGHTH two-char letter"
                   " with a SEVENTEENTH derivative",
                   grp(23, 17) == [(1,) * 17]))
    checks.append(("EC18th first alive: d1^18/6402373705728000 -- the SEVENTH two-char"
                   " letter with an EIGHTEENTH derivative",
                   grp(22, 18) == [(1,) * 18]))
    checks.append(("EB19th first alive: d1^19/121645100408832000 -- the SECOND two-char"
                   " letter with a NINETEENTH derivative",
                   grp(21, 19) == [(1,) * 19]))
    checks.append(("EA20th first alive: d1^20/2432902008176640000 -- the TRUE TOP first"
                   " alive AT n=40=2p (the K2802 general law 10th verification point,"
                   " denominator 20!)",
                   grp(20, 20) == [(1,) * 20]))
    checks.append(("E19th THIRD time 2 items: partitions of 21 into exactly 19 parts"
                   " (1^18,3),(1^17,2^2) -- the NINTH NON-first-alive consumption of a TRUE"
                   " TOP letter (after X15th 2nd at n=31, Y16th 2nd at n=33, Y16th 3rd at"
                   " n=34, Z17th 2nd at n=35, Z17th 3rd at n=36, J18th 2nd at n=37, J18th"
                   " 3rd at n=38, E19th 2nd at n=39); the TRUE TOP EA20th first alive AT"
                   " THIS ORDER n=40=2p",
                   grp(19, 19) == [(1,) * 18 + (3,), (1,) * 17 + (2, 2)]))
    checks.append(("J18th FIFTH time 5 items: partitions of 22 into exactly 18 parts"
                   " (1^17,5),(1^16,2,4),(1^16,3^2),(1^15,2^2,3),(1^14,2^4)",
                   grp(18, 18) == [(1,) * 17 + (5,), (1,) * 16 + (2, 4), (1,) * 16 + (3, 3), (1,) * 15 + (2, 2, 3), (1,) * 14 + (2, 2, 2, 2)]))
    checks.append(("Y16th NINTH time 22 items: partitions of 24 into exactly 16 parts"
                   " (1^15,9),(1^14,2,8),(1^14,3,7),(1^14,4,6),(1^14,5^2),(1^13,2^2,7),"
                   "(1^13,2,3,6),(1^13,2,4,5),(1^13,3^2,5),(1^13,3,4^2),(1^12,2^3,6),"
                   "(1^12,2^2,3,5),(1^12,2^2,4^2),(1^12,2,3^2,4),(1^12,3^4),(1^11,2^4,5),"
                   "(1^11,2^3,3,4),(1^11,2^2,3^3),(1^10,2^5,4),(1^10,2^4,3^2),(1^9,2^6,3),"
                   "(1^8,2^8)",
                   grp(16, 16) == [(1,) * 15 + (9,),(1,) * 14 + (2, 8),
                                  (1,) * 14 + (3, 7),(1,) * 14 + (4, 6),
                                  (1,) * 14 + (5, 5),(1,) * 13 + (2, 2, 7),
                                  (1,) * 13 + (2, 3, 6),(1,) * 13 + (2, 4, 5),
                                  (1,) * 13 + (3, 3, 5),(1,) * 13 + (3, 4, 4),
                                  (1,) * 12 + (2, 2, 2, 6),
                                  (1,) * 12 + (2, 2, 3, 5),
                                  (1,) * 12 + (2, 2, 4, 4),
                                  (1,) * 12 + (2, 3, 3, 4),
                                  (1,) * 12 + (3, 3, 3, 3),
                                  (1,) * 11 + (2, 2, 2, 2, 5),
                                  (1,) * 11 + (2, 2, 2, 3, 4),
                                  (1,) * 11 + (2, 2, 3, 3, 3),
                                  (1,) * 10 + (2, 2, 2, 2, 2, 4),
                                  (1,) * 10 + (2, 2, 2, 2, 3, 3),
                                  (1,) * 9 + (2, 2, 2, 2, 2, 2, 3),
                                  (1,) * 8 + (2, 2, 2, 2, 2, 2, 2, 2)]))
    checks.append(("X15th ELEVENTH time 42 items: partitions of 25 into exactly 15 parts"
                   " (1^14,11),(1^13,2,10),(1^13,3,9),(1^13,4,8),(1^13,5,7),(1^13,6^2),"
                   "(1^12,2^2,9),(1^12,2,3,8),(1^12,2,4,7),(1^12,2,5,6),(1^12,3^2,7),"
                   "(1^12,3,4,6),(1^12,3,5^2),(1^12,4^2,5),(1^11,2^3,8),(1^11,2^2,3,7),"
                   "(1^11,2^2,4,6),(1^11,2^2,5^2),(1^11,2,3^2,6),(1^11,2,3,4,5),"
                   "(1^11,2,4^3),(1^11,3^3,5),(1^11,3^2,4^2),(1^10,2^4,7),(1^10,2^3,3,6),"
                   "(1^10,2^3,4,5),(1^10,2^2,3^2,5),(1^10,2^2,3,4^2),(1^10,2,3^3,4),"
                   "(1^10,3^5),(1^9,2^5,6),(1^9,2^4,3,5),(1^9,2^4,4^2),(1^9,2^3,3^2,4),"
                   "(1^9,2^2,3^4),(1^8,2^6,5),(1^8,2^5,3,4),(1^8,2^4,3^3),(1^7,2^7,4),"
                   "(1^7,2^6,3^2),(1^6,2^8,3),(1^5,2^10)",
                   grp(15, 15) == [(1,) * 14 + (11,),(1,) * 13 + (2, 10),
                                  (1,) * 13 + (3, 9),(1,) * 13 + (4, 8),
                                  (1,) * 13 + (5, 7),(1,) * 13 + (6, 6),
                                  (1,) * 12 + (2, 2, 9),(1,) * 12 + (2, 3, 8),
                                  (1,) * 12 + (2, 4, 7),(1,) * 12 + (2, 5, 6),
                                  (1,) * 12 + (3, 3, 7),(1,) * 12 + (3, 4, 6),
                                  (1,) * 12 + (3, 5, 5),(1,) * 12 + (4, 4, 5),
                                  (1,) * 11 + (2, 2, 2, 8),
                                  (1,) * 11 + (2, 2, 3, 7),
                                  (1,) * 11 + (2, 2, 4, 6),
                                  (1,) * 11 + (2, 2, 5, 5),
                                  (1,) * 11 + (2, 3, 3, 6),
                                  (1,) * 11 + (2, 3, 4, 5),
                                  (1,) * 11 + (2, 4, 4, 4),
                                  (1,) * 11 + (3, 3, 3, 5),
                                  (1,) * 11 + (3, 3, 4, 4),
                                  (1,) * 10 + (2, 2, 2, 2, 7),
                                  (1,) * 10 + (2, 2, 2, 3, 6),
                                  (1,) * 10 + (2, 2, 2, 4, 5),
                                  (1,) * 10 + (2, 2, 3, 3, 5),
                                  (1,) * 10 + (2, 2, 3, 4, 4),
                                  (1,) * 10 + (2, 3, 3, 3, 4),
                                  (1,) * 10 + (3, 3, 3, 3, 3),
                                  (1,) * 9 + (2, 2, 2, 2, 2, 6),
                                  (1,) * 9 + (2, 2, 2, 2, 3, 5),
                                  (1,) * 9 + (2, 2, 2, 2, 4, 4),
                                  (1,) * 9 + (2, 2, 2, 3, 3, 4),
                                  (1,) * 9 + (2, 2, 3, 3, 3, 3),
                                  (1,) * 8 + (2, 2, 2, 2, 2, 2, 5),
                                  (1,) * 8 + (2, 2, 2, 2, 2, 3, 4),
                                  (1,) * 8 + (2, 2, 2, 2, 3, 3, 3),
                                  (1,) * 7 + (2, 2, 2, 2, 2, 2, 2, 4),
                                  (1,) * 7 + (2, 2, 2, 2, 2, 2, 3, 3),
                                  (1,) * 6 + (2, 2, 2, 2, 2, 2, 2, 2, 3),
                                  (1,) * 5 + (2, 2, 2, 2, 2, 2, 2, 2, 2, 2)]))
    checks.append(("W14th THIRTEENTH time 77 items: partitions of 26 into 14 parts"
                   " (1^13,13),(1^12,2,12),(1^12,3,11),(1^12,4,10),(1^12,5,9),(1^12,6,8),"
                   "(1^12,7^2),(1^11,2^2,11),(1^11,2,3,10),(1^11,2,4,9),(1^11,2,5,8),"
                   "(1^11,2,6,7),(1^11,3^2,9),(1^11,3,4,8),(1^11,3,5,7),(1^11,3,6^2),"
                   "(1^11,4^2,7),(1^11,4,5,6),(1^11,5^3),(1^10,2^3,10),(1^10,2^2,3,9),"
                   "(1^10,2^2,4,8),(1^10,2^2,5,7),(1^10,2^2,6^2),(1^10,2,3^2,8),"
                   "(1^10,2,3,4,7),(1^10,2,3,5,6),(1^10,2,4^2,6),(1^10,2,4,5^2),"
                   "(1^10,3^3,7),(1^10,3^2,4,6),(1^10,3^2,5^2),(1^10,3,4^2,5),(1^10,4^4),"
                   "(1^9,2^4,9),(1^9,2^3,3,8),(1^9,2^3,4,7),(1^9,2^3,5,6),(1^9,2^2,3^2,7),"
                   "(1^9,2^2,3,4,6),(1^9,2^2,3,5^2),(1^9,2^2,4^2,5),(1^9,2,3^3,6),"
                   "(1^9,2,3^2,4,5),(1^9,2,3,4^3),(1^9,3^4,5),(1^9,3^3,4^2),(1^8,2^5,8),"
                   "(1^8,2^4,3,7),(1^8,2^4,4,6),(1^8,2^4,5^2),(1^8,2^3,3^2,6),"
                   "(1^8,2^3,3,4,5),(1^8,2^3,4^3),(1^8,2^2,3^3,5),(1^8,2^2,3^2,4^2),"
                   "(1^8,2,3^4,4),(1^8,3^6),(1^7,2^6,7),(1^7,2^5,3,6),(1^7,2^5,4,5),"
                   "(1^7,2^4,3^2,5),(1^7,2^4,3,4^2),(1^7,2^3,3^3,4),(1^7,2^2,3^5),"
                   "(1^6,2^7,6),(1^6,2^6,3,5),(1^6,2^6,4^2),(1^6,2^5,3^2,4),(1^6,2^4,3^4),"
                   "(1^5,2^8,5),(1^5,2^7,3,4),(1^5,2^6,3^3),(1^4,2^9,4),(1^4,2^8,3^2),"
                   "(1^3,2^10,3),(1^2,2^12)",
                   grp(14, 14) == [(1,) * 13 + (13,),(1,) * 12 + (2, 12),
                                  (1,) * 12 + (3, 11),(1,) * 12 + (4, 10),
                                  (1,) * 12 + (5, 9),(1,) * 12 + (6, 8),
                                  (1,) * 12 + (7, 7),(1,) * 11 + (2, 2, 11),
                                  (1,) * 11 + (2, 3, 10),
                                  (1,) * 11 + (2, 4, 9),(1,) * 11 + (2, 5, 8),
                                  (1,) * 11 + (2, 6, 7),(1,) * 11 + (3, 3, 9),
                                  (1,) * 11 + (3, 4, 8),(1,) * 11 + (3, 5, 7),
                                  (1,) * 11 + (3, 6, 6),(1,) * 11 + (4, 4, 7),
                                  (1,) * 11 + (4, 5, 6),(1,) * 11 + (5, 5, 5),
                                  (1,) * 10 + (2, 2, 2, 10),
                                  (1,) * 10 + (2, 2, 3, 9),
                                  (1,) * 10 + (2, 2, 4, 8),
                                  (1,) * 10 + (2, 2, 5, 7),
                                  (1,) * 10 + (2, 2, 6, 6),
                                  (1,) * 10 + (2, 3, 3, 8),
                                  (1,) * 10 + (2, 3, 4, 7),
                                  (1,) * 10 + (2, 3, 5, 6),
                                  (1,) * 10 + (2, 4, 4, 6),
                                  (1,) * 10 + (2, 4, 5, 5),
                                  (1,) * 10 + (3, 3, 3, 7),
                                  (1,) * 10 + (3, 3, 4, 6),
                                  (1,) * 10 + (3, 3, 5, 5),
                                  (1,) * 10 + (3, 4, 4, 5),
                                  (1,) * 10 + (4, 4, 4, 4),
                                  (1,) * 9 + (2, 2, 2, 2, 9),
                                  (1,) * 9 + (2, 2, 2, 3, 8),
                                  (1,) * 9 + (2, 2, 2, 4, 7),
                                  (1,) * 9 + (2, 2, 2, 5, 6),
                                  (1,) * 9 + (2, 2, 3, 3, 7),
                                  (1,) * 9 + (2, 2, 3, 4, 6),
                                  (1,) * 9 + (2, 2, 3, 5, 5),
                                  (1,) * 9 + (2, 2, 4, 4, 5),
                                  (1,) * 9 + (2, 3, 3, 3, 6),
                                  (1,) * 9 + (2, 3, 3, 4, 5),
                                  (1,) * 9 + (2, 3, 4, 4, 4),
                                  (1,) * 9 + (3, 3, 3, 3, 5),
                                  (1,) * 9 + (3, 3, 3, 4, 4),
                                  (1,) * 8 + (2, 2, 2, 2, 2, 8),
                                  (1,) * 8 + (2, 2, 2, 2, 3, 7),
                                  (1,) * 8 + (2, 2, 2, 2, 4, 6),
                                  (1,) * 8 + (2, 2, 2, 2, 5, 5),
                                  (1,) * 8 + (2, 2, 2, 3, 3, 6),
                                  (1,) * 8 + (2, 2, 2, 3, 4, 5),
                                  (1,) * 8 + (2, 2, 2, 4, 4, 4),
                                  (1,) * 8 + (2, 2, 3, 3, 3, 5),
                                  (1,) * 8 + (2, 2, 3, 3, 4, 4),
                                  (1,) * 8 + (2, 3, 3, 3, 3, 4),
                                  (1,) * 8 + (3, 3, 3, 3, 3, 3),
                                  (1,) * 7 + (2, 2, 2, 2, 2, 2, 7),
                                  (1,) * 7 + (2, 2, 2, 2, 2, 3, 6),
                                  (1,) * 7 + (2, 2, 2, 2, 2, 4, 5),
                                  (1,) * 7 + (2, 2, 2, 2, 3, 3, 5),
                                  (1,) * 7 + (2, 2, 2, 2, 3, 4, 4),
                                  (1,) * 7 + (2, 2, 2, 3, 3, 3, 4),
                                  (1,) * 7 + (2, 2, 3, 3, 3, 3, 3),
                                  (1,) * 6 + (2, 2, 2, 2, 2, 2, 2, 6),
                                  (1,) * 6 + (2, 2, 2, 2, 2, 2, 3, 5),
                                  (1,) * 6 + (2, 2, 2, 2, 2, 2, 4, 4),
                                  (1,) * 6 + (2, 2, 2, 2, 2, 3, 3, 4),
                                  (1,) * 6 + (2, 2, 2, 2, 3, 3, 3, 3),
                                  (1,) * 5 + (2, 2, 2, 2, 2, 2, 2, 2, 5),
                                  (1,) * 5 + (2, 2, 2, 2, 2, 2, 2, 3, 4),
                                  (1,) * 5 + (2, 2, 2, 2, 2, 2, 3, 3, 3),
                                  (1,) * 4 + (2, 2, 2, 2, 2, 2, 2, 2, 2, 4),
                                  (1,) * 4 + (2, 2, 2, 2, 2, 2, 2, 2, 3, 3),
                                  (1,) * 3 + (2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3),
                                  (1,) * 2 + (2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2)]))
    checks.append(("V13th FIFTEENTH time 134 items: partitions of 27 into 13 parts"
                   " (1^12,15),(1^11,2,14),(1^11,3,13),(1^11,4,12),(1^11,5,11),(1^11,6,10),"
                   "(1^11,7,9),(1^11,8^2),(1^10,2^2,13),(1^10,2,3,12),(1^10,2,4,11),"
                   "(1^10,2,5,10),(1^10,2,6,9),(1^10,2,7,8),(1^10,3^2,11),(1^10,3,4,10),"
                   "(1^10,3,5,9),(1^10,3,6,8),(1^10,3,7^2),(1^10,4^2,9),(1^10,4,5,8),"
                   "(1^10,4,6,7),(1^10,5^2,7),(1^10,5,6^2),(1^9,2^3,12),(1^9,2^2,3,11),"
                   "(1^9,2^2,4,10),(1^9,2^2,5,9),(1^9,2^2,6,8),(1^9,2^2,7^2),(1^9,2,3^2,10),"
                   "(1^9,2,3,4,9),(1^9,2,3,5,8),(1^9,2,3,6,7),(1^9,2,4^2,8),(1^9,2,4,5,7),"
                   "(1^9,2,4,6^2),(1^9,2,5^2,6),(1^9,3^3,9),(1^9,3^2,4,8),(1^9,3^2,5,7),"
                   "(1^9,3^2,6^2),(1^9,3,4^2,7),(1^9,3,4,5,6),(1^9,3,5^3),(1^9,4^3,6),"
                   "(1^9,4^2,5^2),(1^8,2^4,11),(1^8,2^3,3,10),(1^8,2^3,4,9),(1^8,2^3,5,8),"
                   "(1^8,2^3,6,7),(1^8,2^2,3^2,9),(1^8,2^2,3,4,8),(1^8,2^2,3,5,7),"
                   "(1^8,2^2,3,6^2),(1^8,2^2,4^2,7),(1^8,2^2,4,5,6),(1^8,2^2,5^3),"
                   "(1^8,2,3^3,8),(1^8,2,3^2,4,7),(1^8,2,3^2,5,6),(1^8,2,3,4^2,6),"
                   "(1^8,2,3,4,5^2),(1^8,2,4^3,5),(1^8,3^4,7),(1^8,3^3,4,6),(1^8,3^3,5^2),"
                   "(1^8,3^2,4^2,5),(1^8,3,4^4),(1^7,2^5,10),(1^7,2^4,3,9),(1^7,2^4,4,8),"
                   "(1^7,2^4,5,7),(1^7,2^4,6^2),(1^7,2^3,3^2,8),(1^7,2^3,3,4,7),"
                   "(1^7,2^3,3,5,6),(1^7,2^3,4^2,6),(1^7,2^3,4,5^2),(1^7,2^2,3^3,7),"
                   "(1^7,2^2,3^2,4,6),(1^7,2^2,3^2,5^2),(1^7,2^2,3,4^2,5),(1^7,2^2,4^4),"
                   "(1^7,2,3^4,6),(1^7,2,3^3,4,5),(1^7,2,3^2,4^3),(1^7,3^5,5),(1^7,3^4,4^2),"
                   "(1^6,2^6,9),(1^6,2^5,3,8),(1^6,2^5,4,7),(1^6,2^5,5,6),(1^6,2^4,3^2,7),"
                   "(1^6,2^4,3,4,6),(1^6,2^4,3,5^2),(1^6,2^4,4^2,5),(1^6,2^3,3^3,6),"
                   "(1^6,2^3,3^2,4,5),(1^6,2^3,3,4^3),(1^6,2^2,3^4,5),(1^6,2^2,3^3,4^2),"
                   "(1^6,2,3^5,4),(1^6,3^7),(1^5,2^7,8),(1^5,2^6,3,7),(1^5,2^6,4,6),"
                   "(1^5,2^6,5^2),(1^5,2^5,3^2,6),(1^5,2^5,3,4,5),(1^5,2^5,4^3),"
                   "(1^5,2^4,3^3,5),(1^5,2^4,3^2,4^2),(1^5,2^3,3^4,4),(1^5,2^2,3^6),"
                   "(1^4,2^8,7),(1^4,2^7,3,6),(1^4,2^7,4,5),(1^4,2^6,3^2,5),(1^4,2^6,3,4^2),"
                   "(1^4,2^5,3^3,4),(1^4,2^4,3^5),(1^3,2^9,6),(1^3,2^8,3,5),(1^3,2^8,4^2),"
                   "(1^3,2^7,3^2,4),(1^3,2^6,3^4),(1^2,2^10,5),(1^2,2^9,3,4),(1^2,2^8,3^3),"
                   "(1,2^11,4),(1,2^10,3^2),(2^12,3)",
                   grp(13, 13) == [(1,) * 12 + (15,),(1,) * 11 + (2, 14),
                                  (1,) * 11 + (3, 13),(1,) * 11 + (4, 12),
                                  (1,) * 11 + (5, 11),(1,) * 11 + (6, 10),
                                  (1,) * 11 + (7, 9),(1,) * 11 + (8, 8),
                                  (1,) * 10 + (2, 2, 13),
                                  (1,) * 10 + (2, 3, 12),
                                  (1,) * 10 + (2, 4, 11),
                                  (1,) * 10 + (2, 5, 10),
                                  (1,) * 10 + (2, 6, 9),(1,) * 10 + (2, 7, 8),
                                  (1,) * 10 + (3, 3, 11),
                                  (1,) * 10 + (3, 4, 10),
                                  (1,) * 10 + (3, 5, 9),(1,) * 10 + (3, 6, 8),
                                  (1,) * 10 + (3, 7, 7),(1,) * 10 + (4, 4, 9),
                                  (1,) * 10 + (4, 5, 8),(1,) * 10 + (4, 6, 7),
                                  (1,) * 10 + (5, 5, 7),(1,) * 10 + (5, 6, 6),
                                  (1,) * 9 + (2, 2, 2, 12),
                                  (1,) * 9 + (2, 2, 3, 11),
                                  (1,) * 9 + (2, 2, 4, 10),
                                  (1,) * 9 + (2, 2, 5, 9),
                                  (1,) * 9 + (2, 2, 6, 8),
                                  (1,) * 9 + (2, 2, 7, 7),
                                  (1,) * 9 + (2, 3, 3, 10),
                                  (1,) * 9 + (2, 3, 4, 9),
                                  (1,) * 9 + (2, 3, 5, 8),
                                  (1,) * 9 + (2, 3, 6, 7),
                                  (1,) * 9 + (2, 4, 4, 8),
                                  (1,) * 9 + (2, 4, 5, 7),
                                  (1,) * 9 + (2, 4, 6, 6),
                                  (1,) * 9 + (2, 5, 5, 6),
                                  (1,) * 9 + (3, 3, 3, 9),
                                  (1,) * 9 + (3, 3, 4, 8),
                                  (1,) * 9 + (3, 3, 5, 7),
                                  (1,) * 9 + (3, 3, 6, 6),
                                  (1,) * 9 + (3, 4, 4, 7),
                                  (1,) * 9 + (3, 4, 5, 6),
                                  (1,) * 9 + (3, 5, 5, 5),
                                  (1,) * 9 + (4, 4, 4, 6),
                                  (1,) * 9 + (4, 4, 5, 5),
                                  (1,) * 8 + (2, 2, 2, 2, 11),
                                  (1,) * 8 + (2, 2, 2, 3, 10),
                                  (1,) * 8 + (2, 2, 2, 4, 9),
                                  (1,) * 8 + (2, 2, 2, 5, 8),
                                  (1,) * 8 + (2, 2, 2, 6, 7),
                                  (1,) * 8 + (2, 2, 3, 3, 9),
                                  (1,) * 8 + (2, 2, 3, 4, 8),
                                  (1,) * 8 + (2, 2, 3, 5, 7),
                                  (1,) * 8 + (2, 2, 3, 6, 6),
                                  (1,) * 8 + (2, 2, 4, 4, 7),
                                  (1,) * 8 + (2, 2, 4, 5, 6),
                                  (1,) * 8 + (2, 2, 5, 5, 5),
                                  (1,) * 8 + (2, 3, 3, 3, 8),
                                  (1,) * 8 + (2, 3, 3, 4, 7),
                                  (1,) * 8 + (2, 3, 3, 5, 6),
                                  (1,) * 8 + (2, 3, 4, 4, 6),
                                  (1,) * 8 + (2, 3, 4, 5, 5),
                                  (1,) * 8 + (2, 4, 4, 4, 5),
                                  (1,) * 8 + (3, 3, 3, 3, 7),
                                  (1,) * 8 + (3, 3, 3, 4, 6),
                                  (1,) * 8 + (3, 3, 3, 5, 5),
                                  (1,) * 8 + (3, 3, 4, 4, 5),
                                  (1,) * 8 + (3, 4, 4, 4, 4),
                                  (1,) * 7 + (2, 2, 2, 2, 2, 10),
                                  (1,) * 7 + (2, 2, 2, 2, 3, 9),
                                  (1,) * 7 + (2, 2, 2, 2, 4, 8),
                                  (1,) * 7 + (2, 2, 2, 2, 5, 7),
                                  (1,) * 7 + (2, 2, 2, 2, 6, 6),
                                  (1,) * 7 + (2, 2, 2, 3, 3, 8),
                                  (1,) * 7 + (2, 2, 2, 3, 4, 7),
                                  (1,) * 7 + (2, 2, 2, 3, 5, 6),
                                  (1,) * 7 + (2, 2, 2, 4, 4, 6),
                                  (1,) * 7 + (2, 2, 2, 4, 5, 5),
                                  (1,) * 7 + (2, 2, 3, 3, 3, 7),
                                  (1,) * 7 + (2, 2, 3, 3, 4, 6),
                                  (1,) * 7 + (2, 2, 3, 3, 5, 5),
                                  (1,) * 7 + (2, 2, 3, 4, 4, 5),
                                  (1,) * 7 + (2, 2, 4, 4, 4, 4),
                                  (1,) * 7 + (2, 3, 3, 3, 3, 6),
                                  (1,) * 7 + (2, 3, 3, 3, 4, 5),
                                  (1,) * 7 + (2, 3, 3, 4, 4, 4),
                                  (1,) * 7 + (3, 3, 3, 3, 3, 5),
                                  (1,) * 7 + (3, 3, 3, 3, 4, 4),
                                  (1,) * 6 + (2, 2, 2, 2, 2, 2, 9),
                                  (1,) * 6 + (2, 2, 2, 2, 2, 3, 8),
                                  (1,) * 6 + (2, 2, 2, 2, 2, 4, 7),
                                  (1,) * 6 + (2, 2, 2, 2, 2, 5, 6),
                                  (1,) * 6 + (2, 2, 2, 2, 3, 3, 7),
                                  (1,) * 6 + (2, 2, 2, 2, 3, 4, 6),
                                  (1,) * 6 + (2, 2, 2, 2, 3, 5, 5),
                                  (1,) * 6 + (2, 2, 2, 2, 4, 4, 5),
                                  (1,) * 6 + (2, 2, 2, 3, 3, 3, 6),
                                  (1,) * 6 + (2, 2, 2, 3, 3, 4, 5),
                                  (1,) * 6 + (2, 2, 2, 3, 4, 4, 4),
                                  (1,) * 6 + (2, 2, 3, 3, 3, 3, 5),
                                  (1,) * 6 + (2, 2, 3, 3, 3, 4, 4),
                                  (1,) * 6 + (2, 3, 3, 3, 3, 3, 4),
                                  (1,) * 6 + (3, 3, 3, 3, 3, 3, 3),
                                  (1,) * 5 + (2, 2, 2, 2, 2, 2, 2, 8),
                                  (1,) * 5 + (2, 2, 2, 2, 2, 2, 3, 7),
                                  (1,) * 5 + (2, 2, 2, 2, 2, 2, 4, 6),
                                  (1,) * 5 + (2, 2, 2, 2, 2, 2, 5, 5),
                                  (1,) * 5 + (2, 2, 2, 2, 2, 3, 3, 6),
                                  (1,) * 5 + (2, 2, 2, 2, 2, 3, 4, 5),
                                  (1,) * 5 + (2, 2, 2, 2, 2, 4, 4, 4),
                                  (1,) * 5 + (2, 2, 2, 2, 3, 3, 3, 5),
                                  (1,) * 5 + (2, 2, 2, 2, 3, 3, 4, 4),
                                  (1,) * 5 + (2, 2, 2, 3, 3, 3, 3, 4),
                                  (1,) * 5 + (2, 2, 3, 3, 3, 3, 3, 3),
                                  (1,) * 4 + (2, 2, 2, 2, 2, 2, 2, 2, 7),
                                  (1,) * 4 + (2, 2, 2, 2, 2, 2, 2, 3, 6),
                                  (1,) * 4 + (2, 2, 2, 2, 2, 2, 2, 4, 5),
                                  (1,) * 4 + (2, 2, 2, 2, 2, 2, 3, 3, 5),
                                  (1,) * 4 + (2, 2, 2, 2, 2, 2, 3, 4, 4),
                                  (1,) * 4 + (2, 2, 2, 2, 2, 3, 3, 3, 4),
                                  (1,) * 4 + (2, 2, 2, 2, 3, 3, 3, 3, 3),
                                  (1,) * 3 + (2, 2, 2, 2, 2, 2, 2, 2, 2, 6),
                                  (1,) * 3 + (2, 2, 2, 2, 2, 2, 2, 2, 3, 5),
                                  (1,) * 3 + (2, 2, 2, 2, 2, 2, 2, 2, 4, 4),
                                  (1,) * 3 + (2, 2, 2, 2, 2, 2, 2, 3, 3, 4),
                                  (1,) * 3 + (2, 2, 2, 2, 2, 2, 3, 3, 3, 3),
                                  (1,) * 2 + (2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 5),
                                  (1,) * 2 + (2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 4),
                                  (1,) * 2 + (2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3),
                                  (1,) + (2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4),
                                  (1,) + (2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3),
                                  (2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3)]))
    checks.append(("U12th SEVENTEENTH time 224 items: partitions of 28 into 12 parts"
                   " (1^11,17),(1^10,2,16),(1^10,3,15),(1^10,4,14),(1^10,5,13),(1^10,6,12),"
                   "(1^10,7,11),(1^10,8,10),(1^10,9^2),(1^9,2^2,15),(1^9,2,3,14),"
                   "(1^9,2,4,13),(1^9,2,5,12),(1^9,2,6,11),(1^9,2,7,10),(1^9,2,8,9),"
                   "(1^9,3^2,13),(1^9,3,4,12),(1^9,3,5,11),(1^9,3,6,10),(1^9,3,7,9),"
                   "(1^9,3,8^2),(1^9,4^2,11),(1^9,4,5,10),(1^9,4,6,9),(1^9,4,7,8),"
                   "(1^9,5^2,9),(1^9,5,6,8),(1^9,5,7^2),(1^9,6^2,7),(1^8,2^3,14),"
                   "(1^8,2^2,3,13),(1^8,2^2,4,12),(1^8,2^2,5,11),(1^8,2^2,6,10),"
                   "(1^8,2^2,7,9),(1^8,2^2,8^2),(1^8,2,3^2,12),(1^8,2,3,4,11),"
                   "(1^8,2,3,5,10),(1^8,2,3,6,9),(1^8,2,3,7,8),(1^8,2,4^2,10),(1^8,2,4,5,9),"
                   "(1^8,2,4,6,8),(1^8,2,4,7^2),(1^8,2,5^2,8),(1^8,2,5,6,7),(1^8,2,6^3),"
                   "(1^8,3^3,11),(1^8,3^2,4,10),(1^8,3^2,5,9),(1^8,3^2,6,8),(1^8,3^2,7^2),"
                   "(1^8,3,4^2,9),(1^8,3,4,5,8),(1^8,3,4,6,7),(1^8,3,5^2,7),(1^8,3,5,6^2),"
                   "(1^8,4^3,8),(1^8,4^2,5,7),(1^8,4^2,6^2),(1^8,4,5^2,6),(1^8,5^4),"
                   "(1^7,2^4,13),(1^7,2^3,3,12),(1^7,2^3,4,11),(1^7,2^3,5,10),(1^7,2^3,6,9),"
                   "(1^7,2^3,7,8),(1^7,2^2,3^2,11),(1^7,2^2,3,4,10),(1^7,2^2,3,5,9),"
                   "(1^7,2^2,3,6,8),(1^7,2^2,3,7^2),(1^7,2^2,4^2,9),(1^7,2^2,4,5,8),"
                   "(1^7,2^2,4,6,7),(1^7,2^2,5^2,7),(1^7,2^2,5,6^2),(1^7,2,3^3,10),"
                   "(1^7,2,3^2,4,9),(1^7,2,3^2,5,8),(1^7,2,3^2,6,7),(1^7,2,3,4^2,8),"
                   "(1^7,2,3,4,5,7),(1^7,2,3,4,6^2),(1^7,2,3,5^2,6),(1^7,2,4^3,7),"
                   "(1^7,2,4^2,5,6),(1^7,2,4,5^3),(1^7,3^4,9),(1^7,3^3,4,8),(1^7,3^3,5,7),"
                   "(1^7,3^3,6^2),(1^7,3^2,4^2,7),(1^7,3^2,4,5,6),(1^7,3^2,5^3),"
                   "(1^7,3,4^3,6),(1^7,3,4^2,5^2),(1^7,4^4,5),(1^6,2^5,12),(1^6,2^4,3,11),"
                   "(1^6,2^4,4,10),(1^6,2^4,5,9),(1^6,2^4,6,8),(1^6,2^4,7^2),"
                   "(1^6,2^3,3^2,10),(1^6,2^3,3,4,9),(1^6,2^3,3,5,8),(1^6,2^3,3,6,7),"
                   "(1^6,2^3,4^2,8),(1^6,2^3,4,5,7),(1^6,2^3,4,6^2),(1^6,2^3,5^2,6),"
                   "(1^6,2^2,3^3,9),(1^6,2^2,3^2,4,8),(1^6,2^2,3^2,5,7),(1^6,2^2,3^2,6^2),"
                   "(1^6,2^2,3,4^2,7),(1^6,2^2,3,4,5,6),(1^6,2^2,3,5^3),(1^6,2^2,4^3,6),"
                   "(1^6,2^2,4^2,5^2),(1^6,2,3^4,8),(1^6,2,3^3,4,7),(1^6,2,3^3,5,6),"
                   "(1^6,2,3^2,4^2,6),(1^6,2,3^2,4,5^2),(1^6,2,3,4^3,5),(1^6,2,4^5),"
                   "(1^6,3^5,7),(1^6,3^4,4,6),(1^6,3^4,5^2),(1^6,3^3,4^2,5),(1^6,3^2,4^4),"
                   "(1^5,2^6,11),(1^5,2^5,3,10),(1^5,2^5,4,9),(1^5,2^5,5,8),(1^5,2^5,6,7),"
                   "(1^5,2^4,3^2,9),(1^5,2^4,3,4,8),(1^5,2^4,3,5,7),(1^5,2^4,3,6^2),"
                   "(1^5,2^4,4^2,7),(1^5,2^4,4,5,6),(1^5,2^4,5^3),(1^5,2^3,3^3,8),"
                   "(1^5,2^3,3^2,4,7),(1^5,2^3,3^2,5,6),(1^5,2^3,3,4^2,6),(1^5,2^3,3,4,5^2),"
                   "(1^5,2^3,4^3,5),(1^5,2^2,3^4,7),(1^5,2^2,3^3,4,6),(1^5,2^2,3^3,5^2),"
                   "(1^5,2^2,3^2,4^2,5),(1^5,2^2,3,4^4),(1^5,2,3^5,6),(1^5,2,3^4,4,5),"
                   "(1^5,2,3^3,4^3),(1^5,3^6,5),(1^5,3^5,4^2),(1^4,2^7,10),(1^4,2^6,3,9),"
                   "(1^4,2^6,4,8),(1^4,2^6,5,7),(1^4,2^6,6^2),(1^4,2^5,3^2,8),"
                   "(1^4,2^5,3,4,7),(1^4,2^5,3,5,6),(1^4,2^5,4^2,6),(1^4,2^5,4,5^2),"
                   "(1^4,2^4,3^3,7),(1^4,2^4,3^2,4,6),(1^4,2^4,3^2,5^2),(1^4,2^4,3,4^2,5),"
                   "(1^4,2^4,4^4),(1^4,2^3,3^4,6),(1^4,2^3,3^3,4,5),(1^4,2^3,3^2,4^3),"
                   "(1^4,2^2,3^5,5),(1^4,2^2,3^4,4^2),(1^4,2,3^6,4),(1^4,3^8),(1^3,2^8,9),"
                   "(1^3,2^7,3,8),(1^3,2^7,4,7),(1^3,2^7,5,6),(1^3,2^6,3^2,7),"
                   "(1^3,2^6,3,4,6),(1^3,2^6,3,5^2),(1^3,2^6,4^2,5),(1^3,2^5,3^3,6),"
                   "(1^3,2^5,3^2,4,5),(1^3,2^5,3,4^3),(1^3,2^4,3^4,5),(1^3,2^4,3^3,4^2),"
                   "(1^3,2^3,3^5,4),(1^3,2^2,3^7),(1^2,2^9,8),(1^2,2^8,3,7),(1^2,2^8,4,6),"
                   "(1^2,2^8,5^2),(1^2,2^7,3^2,6),(1^2,2^7,3,4,5),(1^2,2^7,4^3),"
                   "(1^2,2^6,3^3,5),(1^2,2^6,3^2,4^2),(1^2,2^5,3^4,4),(1^2,2^4,3^6),"
                   "(1,2^10,7),(1,2^9,3,6),(1,2^9,4,5),(1,2^8,3^2,5),(1,2^8,3,4^2),"
                   "(1,2^7,3^3,4),(1,2^6,3^5),(2^11,6),(2^10,3,5),(2^10,4^2),(2^9,3^2,4),"
                   "(2^8,3^4)",
                   grp(12, 12) == [(1,) * 11 + (17,),(1,) * 10 + (2, 16),
                                  (1,) * 10 + (3, 15),(1,) * 10 + (4, 14),
                                  (1,) * 10 + (5, 13),(1,) * 10 + (6, 12),
                                  (1,) * 10 + (7, 11),(1,) * 10 + (8, 10),
                                  (1,) * 10 + (9, 9),(1,) * 9 + (2, 2, 15),
                                  (1,) * 9 + (2, 3, 14),(1,) * 9 + (2, 4, 13),
                                  (1,) * 9 + (2, 5, 12),(1,) * 9 + (2, 6, 11),
                                  (1,) * 9 + (2, 7, 10),(1,) * 9 + (2, 8, 9),
                                  (1,) * 9 + (3, 3, 13),(1,) * 9 + (3, 4, 12),
                                  (1,) * 9 + (3, 5, 11),(1,) * 9 + (3, 6, 10),
                                  (1,) * 9 + (3, 7, 9),(1,) * 9 + (3, 8, 8),
                                  (1,) * 9 + (4, 4, 11),(1,) * 9 + (4, 5, 10),
                                  (1,) * 9 + (4, 6, 9),(1,) * 9 + (4, 7, 8),
                                  (1,) * 9 + (5, 5, 9),(1,) * 9 + (5, 6, 8),
                                  (1,) * 9 + (5, 7, 7),(1,) * 9 + (6, 6, 7),
                                  (1,) * 8 + (2, 2, 2, 14),
                                  (1,) * 8 + (2, 2, 3, 13),
                                  (1,) * 8 + (2, 2, 4, 12),
                                  (1,) * 8 + (2, 2, 5, 11),
                                  (1,) * 8 + (2, 2, 6, 10),
                                  (1,) * 8 + (2, 2, 7, 9),
                                  (1,) * 8 + (2, 2, 8, 8),
                                  (1,) * 8 + (2, 3, 3, 12),
                                  (1,) * 8 + (2, 3, 4, 11),
                                  (1,) * 8 + (2, 3, 5, 10),
                                  (1,) * 8 + (2, 3, 6, 9),
                                  (1,) * 8 + (2, 3, 7, 8),
                                  (1,) * 8 + (2, 4, 4, 10),
                                  (1,) * 8 + (2, 4, 5, 9),
                                  (1,) * 8 + (2, 4, 6, 8),
                                  (1,) * 8 + (2, 4, 7, 7),
                                  (1,) * 8 + (2, 5, 5, 8),
                                  (1,) * 8 + (2, 5, 6, 7),
                                  (1,) * 8 + (2, 6, 6, 6),
                                  (1,) * 8 + (3, 3, 3, 11),
                                  (1,) * 8 + (3, 3, 4, 10),
                                  (1,) * 8 + (3, 3, 5, 9),
                                  (1,) * 8 + (3, 3, 6, 8),
                                  (1,) * 8 + (3, 3, 7, 7),
                                  (1,) * 8 + (3, 4, 4, 9),
                                  (1,) * 8 + (3, 4, 5, 8),
                                  (1,) * 8 + (3, 4, 6, 7),
                                  (1,) * 8 + (3, 5, 5, 7),
                                  (1,) * 8 + (3, 5, 6, 6),
                                  (1,) * 8 + (4, 4, 4, 8),
                                  (1,) * 8 + (4, 4, 5, 7),
                                  (1,) * 8 + (4, 4, 6, 6),
                                  (1,) * 8 + (4, 5, 5, 6),
                                  (1,) * 8 + (5, 5, 5, 5),
                                  (1,) * 7 + (2, 2, 2, 2, 13),
                                  (1,) * 7 + (2, 2, 2, 3, 12),
                                  (1,) * 7 + (2, 2, 2, 4, 11),
                                  (1,) * 7 + (2, 2, 2, 5, 10),
                                  (1,) * 7 + (2, 2, 2, 6, 9),
                                  (1,) * 7 + (2, 2, 2, 7, 8),
                                  (1,) * 7 + (2, 2, 3, 3, 11),
                                  (1,) * 7 + (2, 2, 3, 4, 10),
                                  (1,) * 7 + (2, 2, 3, 5, 9),
                                  (1,) * 7 + (2, 2, 3, 6, 8),
                                  (1,) * 7 + (2, 2, 3, 7, 7),
                                  (1,) * 7 + (2, 2, 4, 4, 9),
                                  (1,) * 7 + (2, 2, 4, 5, 8),
                                  (1,) * 7 + (2, 2, 4, 6, 7),
                                  (1,) * 7 + (2, 2, 5, 5, 7),
                                  (1,) * 7 + (2, 2, 5, 6, 6),
                                  (1,) * 7 + (2, 3, 3, 3, 10),
                                  (1,) * 7 + (2, 3, 3, 4, 9),
                                  (1,) * 7 + (2, 3, 3, 5, 8),
                                  (1,) * 7 + (2, 3, 3, 6, 7),
                                  (1,) * 7 + (2, 3, 4, 4, 8),
                                  (1,) * 7 + (2, 3, 4, 5, 7),
                                  (1,) * 7 + (2, 3, 4, 6, 6),
                                  (1,) * 7 + (2, 3, 5, 5, 6),
                                  (1,) * 7 + (2, 4, 4, 4, 7),
                                  (1,) * 7 + (2, 4, 4, 5, 6),
                                  (1,) * 7 + (2, 4, 5, 5, 5),
                                  (1,) * 7 + (3, 3, 3, 3, 9),
                                  (1,) * 7 + (3, 3, 3, 4, 8),
                                  (1,) * 7 + (3, 3, 3, 5, 7),
                                  (1,) * 7 + (3, 3, 3, 6, 6),
                                  (1,) * 7 + (3, 3, 4, 4, 7),
                                  (1,) * 7 + (3, 3, 4, 5, 6),
                                  (1,) * 7 + (3, 3, 5, 5, 5),
                                  (1,) * 7 + (3, 4, 4, 4, 6),
                                  (1,) * 7 + (3, 4, 4, 5, 5),
                                  (1,) * 7 + (4, 4, 4, 4, 5),
                                  (1,) * 6 + (2, 2, 2, 2, 2, 12),
                                  (1,) * 6 + (2, 2, 2, 2, 3, 11),
                                  (1,) * 6 + (2, 2, 2, 2, 4, 10),
                                  (1,) * 6 + (2, 2, 2, 2, 5, 9),
                                  (1,) * 6 + (2, 2, 2, 2, 6, 8),
                                  (1,) * 6 + (2, 2, 2, 2, 7, 7),
                                  (1,) * 6 + (2, 2, 2, 3, 3, 10),
                                  (1,) * 6 + (2, 2, 2, 3, 4, 9),
                                  (1,) * 6 + (2, 2, 2, 3, 5, 8),
                                  (1,) * 6 + (2, 2, 2, 3, 6, 7),
                                  (1,) * 6 + (2, 2, 2, 4, 4, 8),
                                  (1,) * 6 + (2, 2, 2, 4, 5, 7),
                                  (1,) * 6 + (2, 2, 2, 4, 6, 6),
                                  (1,) * 6 + (2, 2, 2, 5, 5, 6),
                                  (1,) * 6 + (2, 2, 3, 3, 3, 9),
                                  (1,) * 6 + (2, 2, 3, 3, 4, 8),
                                  (1,) * 6 + (2, 2, 3, 3, 5, 7),
                                  (1,) * 6 + (2, 2, 3, 3, 6, 6),
                                  (1,) * 6 + (2, 2, 3, 4, 4, 7),
                                  (1,) * 6 + (2, 2, 3, 4, 5, 6),
                                  (1,) * 6 + (2, 2, 3, 5, 5, 5),
                                  (1,) * 6 + (2, 2, 4, 4, 4, 6),
                                  (1,) * 6 + (2, 2, 4, 4, 5, 5),
                                  (1,) * 6 + (2, 3, 3, 3, 3, 8),
                                  (1,) * 6 + (2, 3, 3, 3, 4, 7),
                                  (1,) * 6 + (2, 3, 3, 3, 5, 6),
                                  (1,) * 6 + (2, 3, 3, 4, 4, 6),
                                  (1,) * 6 + (2, 3, 3, 4, 5, 5),
                                  (1,) * 6 + (2, 3, 4, 4, 4, 5),
                                  (1,) * 6 + (2, 4, 4, 4, 4, 4),
                                  (1,) * 6 + (3, 3, 3, 3, 3, 7),
                                  (1,) * 6 + (3, 3, 3, 3, 4, 6),
                                  (1,) * 6 + (3, 3, 3, 3, 5, 5),
                                  (1,) * 6 + (3, 3, 3, 4, 4, 5),
                                  (1,) * 6 + (3, 3, 4, 4, 4, 4),
                                  (1,) * 5 + (2, 2, 2, 2, 2, 2, 11),
                                  (1,) * 5 + (2, 2, 2, 2, 2, 3, 10),
                                  (1,) * 5 + (2, 2, 2, 2, 2, 4, 9),
                                  (1,) * 5 + (2, 2, 2, 2, 2, 5, 8),
                                  (1,) * 5 + (2, 2, 2, 2, 2, 6, 7),
                                  (1,) * 5 + (2, 2, 2, 2, 3, 3, 9),
                                  (1,) * 5 + (2, 2, 2, 2, 3, 4, 8),
                                  (1,) * 5 + (2, 2, 2, 2, 3, 5, 7),
                                  (1,) * 5 + (2, 2, 2, 2, 3, 6, 6),
                                  (1,) * 5 + (2, 2, 2, 2, 4, 4, 7),
                                  (1,) * 5 + (2, 2, 2, 2, 4, 5, 6),
                                  (1,) * 5 + (2, 2, 2, 2, 5, 5, 5),
                                  (1,) * 5 + (2, 2, 2, 3, 3, 3, 8),
                                  (1,) * 5 + (2, 2, 2, 3, 3, 4, 7),
                                  (1,) * 5 + (2, 2, 2, 3, 3, 5, 6),
                                  (1,) * 5 + (2, 2, 2, 3, 4, 4, 6),
                                  (1,) * 5 + (2, 2, 2, 3, 4, 5, 5),
                                  (1,) * 5 + (2, 2, 2, 4, 4, 4, 5),
                                  (1,) * 5 + (2, 2, 3, 3, 3, 3, 7),
                                  (1,) * 5 + (2, 2, 3, 3, 3, 4, 6),
                                  (1,) * 5 + (2, 2, 3, 3, 3, 5, 5),
                                  (1,) * 5 + (2, 2, 3, 3, 4, 4, 5),
                                  (1,) * 5 + (2, 2, 3, 4, 4, 4, 4),
                                  (1,) * 5 + (2, 3, 3, 3, 3, 3, 6),
                                  (1,) * 5 + (2, 3, 3, 3, 3, 4, 5),
                                  (1,) * 5 + (2, 3, 3, 3, 4, 4, 4),
                                  (1,) * 5 + (3, 3, 3, 3, 3, 3, 5),
                                  (1,) * 5 + (3, 3, 3, 3, 3, 4, 4),
                                  (1,) * 4 + (2, 2, 2, 2, 2, 2, 2, 10),
                                  (1,) * 4 + (2, 2, 2, 2, 2, 2, 3, 9),
                                  (1,) * 4 + (2, 2, 2, 2, 2, 2, 4, 8),
                                  (1,) * 4 + (2, 2, 2, 2, 2, 2, 5, 7),
                                  (1,) * 4 + (2, 2, 2, 2, 2, 2, 6, 6),
                                  (1,) * 4 + (2, 2, 2, 2, 2, 3, 3, 8),
                                  (1,) * 4 + (2, 2, 2, 2, 2, 3, 4, 7),
                                  (1,) * 4 + (2, 2, 2, 2, 2, 3, 5, 6),
                                  (1,) * 4 + (2, 2, 2, 2, 2, 4, 4, 6),
                                  (1,) * 4 + (2, 2, 2, 2, 2, 4, 5, 5),
                                  (1,) * 4 + (2, 2, 2, 2, 3, 3, 3, 7),
                                  (1,) * 4 + (2, 2, 2, 2, 3, 3, 4, 6),
                                  (1,) * 4 + (2, 2, 2, 2, 3, 3, 5, 5),
                                  (1,) * 4 + (2, 2, 2, 2, 3, 4, 4, 5),
                                  (1,) * 4 + (2, 2, 2, 2, 4, 4, 4, 4),
                                  (1,) * 4 + (2, 2, 2, 3, 3, 3, 3, 6),
                                  (1,) * 4 + (2, 2, 2, 3, 3, 3, 4, 5),
                                  (1,) * 4 + (2, 2, 2, 3, 3, 4, 4, 4),
                                  (1,) * 4 + (2, 2, 3, 3, 3, 3, 3, 5),
                                  (1,) * 4 + (2, 2, 3, 3, 3, 3, 4, 4),
                                  (1,) * 4 + (2, 3, 3, 3, 3, 3, 3, 4),
                                  (1,) * 4 + (3, 3, 3, 3, 3, 3, 3, 3),
                                  (1,) * 3 + (2, 2, 2, 2, 2, 2, 2, 2, 9),
                                  (1,) * 3 + (2, 2, 2, 2, 2, 2, 2, 3, 8),
                                  (1,) * 3 + (2, 2, 2, 2, 2, 2, 2, 4, 7),
                                  (1,) * 3 + (2, 2, 2, 2, 2, 2, 2, 5, 6),
                                  (1,) * 3 + (2, 2, 2, 2, 2, 2, 3, 3, 7),
                                  (1,) * 3 + (2, 2, 2, 2, 2, 2, 3, 4, 6),
                                  (1,) * 3 + (2, 2, 2, 2, 2, 2, 3, 5, 5),
                                  (1,) * 3 + (2, 2, 2, 2, 2, 2, 4, 4, 5),
                                  (1,) * 3 + (2, 2, 2, 2, 2, 3, 3, 3, 6),
                                  (1,) * 3 + (2, 2, 2, 2, 2, 3, 3, 4, 5),
                                  (1,) * 3 + (2, 2, 2, 2, 2, 3, 4, 4, 4),
                                  (1,) * 3 + (2, 2, 2, 2, 3, 3, 3, 3, 5),
                                  (1,) * 3 + (2, 2, 2, 2, 3, 3, 3, 4, 4),
                                  (1,) * 3 + (2, 2, 2, 3, 3, 3, 3, 3, 4),
                                  (1,) * 3 + (2, 2, 3, 3, 3, 3, 3, 3, 3),
                                  (1,) * 2 + (2, 2, 2, 2, 2, 2, 2, 2, 2, 8),
                                  (1,) * 2 + (2, 2, 2, 2, 2, 2, 2, 2, 3, 7),
                                  (1,) * 2 + (2, 2, 2, 2, 2, 2, 2, 2, 4, 6),
                                  (1,) * 2 + (2, 2, 2, 2, 2, 2, 2, 2, 5, 5),
                                  (1,) * 2 + (2, 2, 2, 2, 2, 2, 2, 3, 3, 6),
                                  (1,) * 2 + (2, 2, 2, 2, 2, 2, 2, 3, 4, 5),
                                  (1,) * 2 + (2, 2, 2, 2, 2, 2, 2, 4, 4, 4),
                                  (1,) * 2 + (2, 2, 2, 2, 2, 2, 3, 3, 3, 5),
                                  (1,) * 2 + (2, 2, 2, 2, 2, 2, 3, 3, 4, 4),
                                  (1,) * 2 + (2, 2, 2, 2, 2, 3, 3, 3, 3, 4),
                                  (1,) * 2 + (2, 2, 2, 2, 3, 3, 3, 3, 3, 3),
                                  (1,) + (2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 7),
                                  (1,) + (2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 6),
                                  (1,) + (2, 2, 2, 2, 2, 2, 2, 2, 2, 4, 5),
                                  (1,) + (2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 5),
                                  (1,) + (2, 2, 2, 2, 2, 2, 2, 2, 3, 4, 4),
                                  (1,) + (2, 2, 2, 2, 2, 2, 2, 3, 3, 3, 4),
                                  (1,) + (2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3),
                                  (2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 6),
                                  (2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 5),
                                  (2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4, 4),
                                  (2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 4),
                                  (2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3)]))
    checks.append(("T11th 19th time 355 items (partitions of 29 into exactly 11 parts)",
                   len(grp(11, 11)) == 355))
    checks.append(("S10th 21st time 530 items (partitions of 30 into exactly 10 parts)",
                   len(grp(10, 10)) == 530))
    checks.append(("R9th 23rd time 732 items (partitions of 31 into exactly 9 parts)",
                   len(grp(9, 9)) == 732))
    checks.append(("Q8th 25th time 919 items (partitions of 32 into exactly 8 parts)",
                   len(grp(8, 8)) == 919))
    checks.append(("P8th/N7th never appear (r <= deg)",
                   grp(7, 8) is None and grp(6, 7) is None))
    checks.append(("total 37337 + 1 = 37338 = p(40)",
                   nterms == 37337))
    for label, good in checks:
        P(f"    [{'OK ' if good else 'BAD'}] {label}")
    P(f"    survival prediction check: "
      f"{'PASS' if all(g for _, g in checks) else 'FAIL'}")
    P("")

    # (6) route (b): ordered-tuple convolution vs multiset route
    P("(6) route (b): ordered-tuple Decimal convolution (no multiset table):")
    for n in (38, 39, 40):
        rb = route_b(n)
        mult = ZERO
        for p in range(2, n + 1):
            mult += C_p(n, p)
        d = abs(rb - mult)
        P(f"    n={n}: route_b - multiset-route = {float(d):.2e}"
          f"  (prec62 noise floor ~1e-51)")
    P("")

    # (7) new constants of the fortieth order (prec62 in-run;
    #     prec130 in outputs/prec130-e40-values.txt via gen_prec130_e40.py)
    P("(7) new constants of the fortieth order:")
    P(f"    EU(c0)    = {str(LETVAL[40])[:55]}   (new letter, position 40,"
      " degree-40 poly, two-letter naming 21st application)")
    P(f"    ET'(c0)   = {str(LETDER[39][1])[:55]}   (ET deg 39, first alive;"
      " the NINETEENTH two-char letter derivative)")
    P(f"    ES''(c0)  = {str(LETDER[38][2])[:55]}   (ES deg 38, first alive;"
      " the 16th two-char letter with a 2nd derivative)")
    P(f"    ER3rd(c0) = {str(LETDER[37][3])[:55]}   (ER deg 37, first alive)")
    P(f"    EQ4th(c0) = {str(LETDER[36][4])[:55]}   (EQ deg 36, first alive)")
    P(f"    EP5th(c0) = {str(LETDER[35][5])[:55]}   (EP deg 35, first alive)")
    P(f"    EO6th(c0) = {str(LETDER[34][6])[:55]}   (EO deg 34, first alive)")
    P(f"    EN7th(c0) = {str(LETDER[33][7])[:55]}   (EN deg 33, first alive)")
    P(f"    EM8th(c0) = {str(LETDER[32][8])[:55]}   (EM deg 32, first alive)")
    P(f"    EL9th(c0) = {str(LETDER[31][9])[:55]}   (EL deg 31, first alive)")
    P(f"    EK10th(c0) = {str(LETDER[30][10])[:55]}   (EK deg 30, first"
      " alive)")
    P(f"    EJ11th(c0) = {str(LETDER[29][11])[:55]}   (EJ deg 29, first"
      " alive)")
    P(f"    EI12th(c0) = {str(LETDER[28][12])[:55]}   (EI deg 28, first"
      " alive)")
    P(f"    EH13th(c0) = {str(LETDER[27][13])[:55]}   (EH deg 27, first"
      " alive)")
    P(f"    EG14th(c0) = {str(LETDER[26][14])[:55]}   (EG deg 26, first"
      " alive)")
    P(f"    EF15th(c0) = {str(LETDER[25][15])[:55]}   (EF deg 25 -- the"
      " TENTH two-char letter with a FIFTEENTH derivative)")
    P(f"    EE16th(c0) = {str(LETDER[24][16])[:55]}   (EE deg 24 -- the"
      " NINTH two-char letter with a SIXTEENTH derivative)")
    P(f"    ED17th(c0) = {str(LETDER[23][17])[:55]}   (ED deg 23 -- the"
      " EIGHTH two-char letter with a SEVENTEENTH derivative)")
    P(f"    EC18th(c0) = {str(LETDER[22][18])[:55]}   (EC deg 22 -- the"
      " SEVENTH two-char letter with an EIGHTEENTH derivative)")
    P(f"    EB19th(c0) = {str(LETDER[21][19])[:55]}   (EB deg 21 -- the"
      " SECOND two-char letter with a NINETEENTH derivative)")
    P(f"    EA20th(c0) = {str(LETDER[20][20])[:55]}   (EA deg 20 -- the"
      " TRUE TOP first alive AT n=40=2p, the K2802 general law 10th"
      " verification point, denominator 20!)")
    P("    E19th(c0) 3rd time (2 items: (1^18,3),(1^17,2^2); the NINTH")
    P("    NON-first-alive consumption of a TRUE TOP letter; the TRUE")
    P("    TOP EA20th first alive AT THIS ORDER n=40=2p; E20th is NOT")
    P("    alive at n=40 (E is degree 19; E20th DOES NOT EXIST -- the")
    P("    2p law exact); J18th(c0) 5th time (5 items:")
    P("    (1^17,5),(1^16,2,4),(1^16,3^2),(1^15,2^2,3),(1^14,2^4));")
    P("    Y16th(c0) 9th time (22 items); X15th(c0) 11th time (42 items);")
    P("    W14th(c0) 13th time (77 items); V13th(c0) 15th time (134 items);")
    P("    U12th(c0) 17th time (224 items);")
    P("    T11th(c0) 19th / S10th(c0) 21st appearance (constants already")
    P("    computed at n=24..n=38); R9th(c0) 23rd / Q8th(c0) 25th")
    P("    appearance (constants recomputed fresh here); P8th = 0 and")
    P("    N7th = 0 identically (never appear: r <= min(p, n-p)).")
    P("")

    # (8) residuals R27/R28 (noise law; same tLoX noise fingerprint 7.2148)
    P("(8) residuals Rn = (T_lo - F - sum_{k<n} letter_k/j^k)*j^n at j=1e4:")
    for n in (40, 41):
        for dc in (-2, 0, 2):
            j = 10 ** 4
            c = C0 + dc
            b = beta_of(c)
            lv = letter_values(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = T - F
            for k in range(1, n):
                R -= lv[k] / j ** k
            R *= j ** n
            P(f"    R{n} j=1e4 c=c0{dc:+d}: {float(R):+.6e}"
              f"   (noise law 7.2e-59*1e{4 * n} ~ 7.2e{4 * n - 59 + 3:.0f})")
    P("")

    # (9) Newton e39_j/e40_j/e41_j at prec62 (informational; the real
    # extraction is dbg_eq40.py at prec130/prec200 with multi-j fits).
    # sub carries the series only through e38/j^36, so that
    # e39_j = (gj - sub)*j^37 = e39 + e40/j + e41/j^2 + ...
    # Noise model (observed fingerprint at j=1e4): noise(gj) ~ 1.9e-49*(j/1e4)^2
    # so noise(e_n_j) ~ 1.9e-49*(j/1e4)^2*j^(n-2).
    P("(9) Newton crossings at prec62 (informational; noise model"
      " 1.9e-49*(j/1e4)^2*j^(n-2)):")
    e39j100 = None
    for j in (10 ** 2, 10 ** 3, 10 ** 4):
        x, res = newton_crossing(j)
        gj = -j * (x - ALPHA * j - C0)
        sub = GAMMA + DELTA / j
        for k in range(4, 39):
            sub += E[k] / j ** (k - 2)
        e39j = (gj - sub) * j ** 37
        e40j = (gj - sub - E[39] / j ** 37) * j ** 38
        e41j = (gj - sub - E[39] / j ** 37 - E[40] / j ** 38) * j ** 39
        if j == 10 ** 2:
            e39j100 = e39j
        nz = D('1.9e-49') * (D(j) / D(10) ** 4) ** 2
        P(f"    j={j:>11}: e39_j = {float(e39j):+.4f}"
          f"  e40_j = {float(e40j):+.2f}  e41_j = {float(e41j):+.2e}"
          f"   (noise bound ~{float(nz * j ** 37):.1e}"
          f" / ~{float(nz * j ** 38):.1e} / ~{float(nz * j ** 39):.1e})")
    P(f"    closed forms: e39 = {float(E[39]):+.4f}  e40 = {float(E[40]):+.2f}")
    dev100 = e39j100 - E[39] - E[40] / D(100)
    P(f"    (j=1e2 row: e39_j(100) - e39 - e40/100 ="
      f" {float(dev100):+.4f}")
    P("     = e41/10^4 + e42/10^6 + ...; at this order the j=1e2 signal"
      " is BELOW the noise bound: the clean-row disappearance law -- the"
      " j=1e2 row died for the e40 channel at order 39 and stays dead"
      " for the e41 channel;")
    P("     the sharp e41 estimate is the raw-deviation law in section"
      " (10) and the noise-free prec200 multi-j fits in dbg_eq40.py"
      " (the K2828 operational rule: order-40 prec130 fits at j <= 1000"
      " or prec200)")
    P(f"    first e41 estimate from the j=1e2 row: e41 ~"
      f" {float(dev100 * D(10) ** 4):+.3e}  [noise-dominated witness]")
    P("")

    # (10) e40 cross-checks vs the K2843 CLEAN PIN + drift +
    #      the K2791 relation CLOSED AT n=39
    P("(10) e40 cross-checks (K2843 clean pin + K2791 relation):")
    P(f"    closed form e40 = {str(E[40])[:55]}")
    P(f"    vs the K2843 CLEAN PIN +2.606428e11 (three prec200 routes):"
      f" diff = {float(E[40] - D('260642800000')):+.2f}"
      "  (the pin rounds at +-5e4: the closed form is the sharp side)")
    P(f"    vs K2843 route-1 d39 Newton 7-fit +260642793779.7173:"
      f" diff = {float(E[40] - D('260642793779.7173')):+.2f}"
      "  (the prec200 fit floor; the closed form lands inside it)")
    P(f"    vs K2843 route-2 identity route d39(j) = j*d38(j) - e39"
      f" +260642793778.6586: diff = {float(E[40] - D('260642793778.6586')):+.2f}")
    P(f"    vs K2843 route-3 H'-route Cfit4 (C39 - H'(c0)e39)/G' ="
      f" +260642793698.2246: diff = {float(E[40] - D('260642793698.2246')):+.2f}"
      "  (with the noise-free Cfit4 C39 = -32619670090.36; the"
      " K2843 dual-route |diff| was 81.49/1.06 -- the K2791 relation closed"
      " at n=39 the TWELFTH WAY: the Newton deviation channel and the"
      " rest-side C39 constant channel, and the closed form is the"
      " sharp anchor)")
    P(f"    vs K2843 raw e40_j(1e3) +260079598476.9505: diff ="
      f" {float(E[40] - D('260079598476.9505')):+.2e}"
      " = -e41/1e3 - ... (the raw deviation e40_j - e40 ~ e41/1e3 ="
      " -5.6e8: the raw-deviation law, e41 first estimate ~"
      " -5.644160e11, the K2843 pin)")
    dl40 = -D('2.161083') * E[39]
    P(f"    vs K2843 clean-pin ratio law e39*(-2.161083) ~"
      f" {float(dl40):+.3e}: diff = {float(E[40] - dl40):+.2e}"
      "  (order-of-magnitude agreement)")
    r3940 = E[40] / E[39]
    P(f"    ratio e40/e39 = {float(r3940):+.6f}"
      "  (e34/e33 -2.147845, e35/e34 -2.150794, e36/e35 -2.153579,"
      " e37/e36 -2.156215, e38/e37 -2.158713, e39/e38 -2.161083)")
    P(f"    ratio drift: -0.002370 -> {float(r3940 + D('2.161083')):+.6f}"
      " (new)  (drift law ~ x0.94/step predicted ~ -0.002228; the"
      " K2843 clean-pin measurement was -0.002252 (28th ON) -- the"
      " closed-form re-measurement is the e40 kit verification point;"
      " the order-25 stall stays one-off,"
      " K2806/K2808/K2810/K2812/K2814/K2816/K2818/K2820/K2822/K2824/"
      "K2826/K2829/K2832/K2835/K2838/K2841 next-task)")
    # K2791 relation CLOSED AT n=39: with e40 now in closed form,
    # C39 = G'e40 + H'(c0)*e39 must reproduce the K2843 noise-free
    # Cfit4 extraction -32619670090.357037.
    Hc0 = LETDER[2][1]
    C39_closed = Gp * E[40] + Hc0 * E[39]
    C39_R = D('-32619670090.357037')
    dC39 = abs(C39_closed - C39_R)
    P(f"    K2791 relation at n=39 CLOSED: C39 = G'e40 + H'(c0)*e39")
    P(f"      = {float(C39_closed):+.6f}  vs K2843 noise-free Cfit4"
      f" {float(C39_R):+.6f}  |diff| = {float(dC39):.2f}  -> "
      f"{'PASS' if dC39 < D('4000.0') else 'FAIL'}"
      " (the Cfit4 extraction carries C39-fit truncation units)")
    P(f"      [H'(c0) = {str(Hc0)[:24]}...; C_n ~ -3.5 G' e_n (K2789):"
      f" -3.5*G'*e39 = {float(D('-3.5') * Gp * E[39]):+.1f} vs C39"
      " -- the -3.83-percent law at n=39 (the K2843 measurement);"
      " the n=40 gap lands with the C40 extraction in dbg_eq40.py]")
    P("")
    P("")

    P(f"SUMMARY: e40 = {str(E[40])[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d39/j^39 + O(j^-40),")
    P(f"  d39 = -e40 = {float(-E[40]):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + ... + e39/j^37 + e40/j^38"
      " + O(j^-39)  [PROVED-level derivation, NMAX=40 extension of the"
      " K2841 independent reimplementation, 60-digit]")
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    main()
