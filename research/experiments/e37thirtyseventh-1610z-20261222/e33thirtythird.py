#!/usr/bin/env python3
# e33thirtythird.py - closed form of the thirty-third-order crossing
#   constant e33 in
#   x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d32/j^32 + O(j^-33),
#   gamma_j := -j (x* - alpha* j - c0)
#            = gamma + delta/j + e4/j^2 + ... + e32/j^30 + e33/j^31 + O(j^-32)
# (K2822 next-task; observations: e33 ~= -1.203929e9 DUAL-ROUTE agreement
#  ((i) Newton noise-free multi-j 4-fit -1203928713.74,
#   (ii) H'-route Cfit4 (C32 - H' e32)/G' = -1203928713.38), both
#  published in the K2822 kit (0950z); |diff| 0.36 at the same stage
#  as the K2820 e32 triple 389.61 -- the small-j multi-fit method
#  (j <= 5e3) restored the cross-route closure).
#
# FRESH EXTENSION OF THE K2802/K2804/K2806/K2808/K2810/K2812/K2814/
# K2816/K2818/K2820/K2822 INDEPENDENT REIMPLEMENTATION (not a textual
# extension of e32thirtysecond.py): the kit lineage is parameterized by
# NMAX/LSEQ, so the whole ladder n = 1..33 (gamma, delta, e4..e33) is
# rebuilt by setting NMAX = 33 and appending the new letter EN
# (position 33, degree-33 poly in b; TWO-LETTER naming convention,
# FOURTEENTH application).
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
# PUBLISHED n=32 D-form (dform-e32-final.txt, K2822 kit, byte-exact
# copy) token by token.
#
# Walls:
#   (a) full-ladder regression: 224 published constants (K2764..K2822,
#       incl. e32 and the 17 n=32 constants, 48-50-digit prefixes);
#   (b) n=32 equation display == published D-form (exact);
#   (c) route (b): ordered-tuple Decimal convolution of the d-array
#       re-derives sum C_p = G' e_n (n = 31, 32, 33);
#   (d) two-path letters: polynomial path vs Decimal-value DP path
#       (G..EN at b0, b0 +- 1);
#   (e) semi-numeric: tLoX residuals R33/R34 (noise law),
#       Newton e32_j/e33_j/e34_j;
#   (f) cross-checks vs the 2 independent e33 estimates (the K2822
#       DUAL ROUTE: Newton 4-fit vs H'-route Cfit4) + drift law + the
#       K2791 relation CLOSED AT n=32 (C32 = G'e33 + H'e32 vs the
#       K2822 Cfit4 extraction +151203089.51);
#   (g) determinism (run twice, byte-identical).
# dbg_a33.py adds the float64 truncated-series wall; dbg_eq33.py adds
# the prec130 rest-method/Richardson/C33/H'-route walls; dbg_dform33.py
# adds the third wall (Unicode roundtrip) and generates
# dform-e33-final.txt.
#
# n = 33 structure (K2802/K2822 machine prediction; p(33) = 10143,
#   rest side 10142 terms, 272 groups):
#   new letter EN (position 33, degree-33 poly in b), first alive:
#   EM'(c0) (EM deg 32 -- the TWELFTH two-char letter derivative),
#   EL''(c0) (EL deg 31 -- the 9th two-char letter with a 2nd
#   derivative), EK3rd(c0) (EK deg 30), EJ4th(c0) (EJ deg 29),
#   EI5th(c0) (EI deg 28), EH6th(c0) (EH deg 27), EG7th(c0) (EG deg
#   26), EF8th(c0) (EF deg 25), EE9th(c0) (EE deg 24), ED10th(c0)
#   (ED deg 23 -- the FOURTH two-char letter with a TENTH derivative),
#   EC11th(c0) (EC deg 22 -- the THIRD two-char letter with an
#   ELEVENTH derivative), EB12th(c0) (EB deg 21 -- the SECOND two-char
#   letter with a TWELFTH derivative), EA13th(c0) (EA deg 20 -- the
#   FIRST two-char letter with a THIRTEENTH derivative, a new record),
#   E14th(c0), J15th(c0), Z16th(c0) -- Z deg 17: pre-top #5, the TRUE
#   TOP Z17th is predicted FIRST ALIVE at n=34=2p (K2802 general law
#   7th verification point, denominator 17! = 355687428096000).
#   Y16th(c0) SECOND appearance (1 item: (1^15,2) -- partitions of 17
#   into exactly 16 parts; the TRUE TOP Y16th was FIRST ALIVE at
#   n=32=2p, K2802 general law 6th verification point, denominator
#   16! = 20922789888000) -- the second NON-first-alive consumption of
#   a TRUE TOP letter (the first was X15th 2nd time at n=31).
#   X15th(c0) FOURTH appearance (3 items: (1^14,4),(1^13,2,3),(1^12,2^3)
#   -- partitions of 18 into exactly 15 parts).  W14th(c0) SIXTH
#   appearance (7 items: (1^13,6),(1^12,2,5),(1^12,3,4),(1^11,2^2,4),(1^11,2,3^2),(1^10,2^3,3),(1^9,2^5) -- partitions of 19 into exactly
#   14 parts).  V13th(c0) EIGHTH appearance (15 items: (1^12,8),(1^11,2,7),(1^11,3,6),(1^11,4,5),(1^10,2^2,6),(1^10,2,3,5),(1^10,2,4^2),(1^10,3^2,4),(1^9,2^3,5),(1^9,2^2,3,4),(1^9,2,3^3),(1^8,2^4,4),(1^8,2^3,3^2),(1^7,2^5,3),(1^6,2^7)
#   -- partitions of 20 into exactly 13 parts).  U12th(c0) TENTH
#   appearance (30 items: (1^11,10),(1^10,2,9),(1^10,3,8),(1^10,4,7),(1^10,5,6),(1^9,2^2,8),(1^9,2,3,7),(1^9,2,4,6),(1^9,2,5^2),(1^9,3^2,6),(1^9,3,4,5),(1^9,4^3),(1^8,2^3,7),(1^8,2^2,3,6),(1^8,2^2,4,5),(1^8,2,3^2,5),(1^8,2,3,4^2),(1^8,3^3,4),(1^7,2^4,6),(1^7,2^3,3,5),(1^7,2^3,4^2),(1^7,2^2,3^2,4),(1^7,2,3^4),(1^6,2^5,5),(1^6,2^4,3,4),(1^6,2^3,3^3),(1^5,2^6,4),(1^5,2^5,3^2),(1^4,2^7,3),(1^3,2^9) -- partitions of 21 into
#   exactly 12 parts).  T11th(c0) 12th appearance (56), S10th(c0) 14th
#   appearance (97), R9th(c0) 16th appearance (157), Q8th(c0) 18th
#   appearance (230); P8th = 0 and N7th = 0 identically (never appear:
#   r <= min(p, n-p) caps at p = deg).
#   Survival table (rest side, machine count): 10142 terms + G'd32 =
#   10143 = p(33).
from decimal import Decimal, getcontext, ROUND_HALF_UP
from fractions import Fraction
from math import factorial
import sys

getcontext().prec = 62
D = Decimal
ZERO, ONE = D(0), D(1)
TOL = D(10) ** -56
BIG = D(10) ** -50

NMAX = 33
LSEQ = ['?', 'G', 'H', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U',
        'V', 'W', 'X', 'Y', 'Z', 'J', 'E', 'EA', 'EB', 'EC', 'ED', 'EE', 'EF', 'EG',
        'EH', 'EI', 'EJ', 'EK', 'EL', 'EM', 'EN']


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
}

MINE = {
    'GAMMA': GAMMA, 'DELTA': DELTA,
    **{f'E{k}': E[k] for k in range(4, 34)},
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

    # (1) two-path letters G..EN (poly path vs Decimal-value DP path)
    # Threshold model: the poly path evaluates a degree-33 polynomial in b
    # whose coefficients carry ~1e-58 truncation noise; at |b| != |b0| the
    # top-degree monomials amplify that noise by (|b|/|b0|)^32.  At amp = 1
    # the accumulated per-coefficient noise of the top letter is observed
    # ~1.6e-55 at EM / predicted ~3.1e-55 at EN (the ~x1.9/order law; the
    # e27 kit measured 6.6e-57 at EH), so the threshold carries a x128
    # headroom over TOL at amp = 1 -- still a real wall (a genuine
    # coefficient bug shows up at >>> 1e-55).
    P("(1) polynomial path vs Decimal-value DP path (G..EN at b0, b0+-1):")
    ok = True
    for db in (-1, 0, 1):
        b = B0 + db
        amp = max(ONE, (abs(b) / abs(B0)) ** 33)
        thr = TOL * amp * 128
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
    P("(2) closed-form ladder (n = 2..33, NMAX=33 extension of K2822):")
    P(f"    gamma = {str(GAMMA)[:55]}")
    P(f"    delta = {str(DELTA)[:55]}")
    for k in range(4, 34):
        P(f"    e{k}{' ' if k < 10 else ''}  = {str(E[k])[:55]}")
    P("")

    # (3) regression vs published constants (K2764..K2810)
    P("(3) regression vs K2764..K2822 published values (48-50-digit prefix):")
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
      "  (e33 itself is NEW: no published target)")
    P("")

    # (4) n=26 D-form structural check vs the published dform (wall (a))
    import os
    cands = [os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          'dform-e32-final.txt'),
             '/home/user/work/e33kit/dform-e32-final.txt']
    pubpath = next((p for p in cands if os.path.exists(p)), None)
    assert pubpath, 'dform-e32-final.txt not found'
    P("(4) n=32 equation display vs published D-form (dform-e32-final.txt):")
    pub = open(pubpath).read().rstrip('\n')
    mine32 = gen_dform_unicode(32)
    nlines_pub = len(pub.split('\n'))
    nlines_mine = len(mine32.split('\n'))
    exact = pub == mine32
    P(f"    published: {nlines_pub} lines; mine: {nlines_mine} lines")
    if not exact:
        pl, ml = pub.split('\n'), mine32.split('\n')
        for i in range(min(len(pl), len(ml))):
            if pl[i] != ml[i]:
                P(f"    first mismatch line {i+1}:")
                P(f"      pub : {pl[i][:100]}")
                P(f"      mine: {ml[i][:100]}")
                break
    P(f"    n=32 D-form token-exact match: {'PASS' if exact else 'FAIL'}")
    P("")

    # (5) n=33 equation structure
    P("(5) n=33 equation structure (survival table):")
    g33 = eq_groups(33)
    counts = {}
    nterms = 0
    for p, r, mss in g33:
        counts[p] = counts.get(p, 0) + len(mss)
        nterms += len(mss)
    for p in range(2, 34):
        P(f"    {LSEQ[p]:>2s} (pos {p:>2}): {counts.get(p, 0)}")
    P(f"    rest-side terms = {nterms}; + G'd32 = {nterms + 1}"
      "  (p(33) = 10143, machine-confirmed by the K2810/K2812/K2814/K2816/"
      "K2818/K2820/K2822 independent partition DP)")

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
    for p, r, mss in g33:
        want = p_exact(33 - p, r) if not (p == 33 and r == 0) else 1
        if len(mss) != want:
            cnt_ok = False
            P(f"    COUNT FAIL pos {p} r {r}: {len(mss)} vs {want}")
    P(f"    per-group counts vs independent partition DP"
      f" ({len(g33)} groups): {'PASS' if cnt_ok else 'FAIL'}")
    P(f"    p(33) via independent DP = {p_at_most(33, 33)}"
      f"  (rest {nterms} + G'd32 = {nterms + 1})")

    # group-level checks vs the K2802/K2822 machine prediction
    # (multisets from the partition math: Y16th 2nd time has 1 item,
    # X15th 4th time has 3 items, W14th 6th time has 7 items, V13th
    # 8th time has 15 items, U12th 10th time has 30 items -- the
    # machine is the authority)
    def grp(p, r):
        for pp, rr, mss in g33:
            if pp == p and rr == r:
                return mss
        return None
    checks = []
    checks.append(("EN(c0) new letter (pos 33, r=0)",
                   grp(33, 0) == [()]))
    checks.append(("EM'(c0) first alive: d1 -- the TWELFTH two-char letter derivative",
                   grp(32, 1) == [(1,)]))
    checks.append(("EL''(c0) first alive: d1^2/2",
                   grp(31, 2) == [(1, 1)]))
    checks.append(("EK3rd(c0) first alive: d1^3/6",
                   grp(30, 3) == [(1,) * 3]))
    checks.append(("EJ4th(c0) first alive: d1^4/24",
                   grp(29, 4) == [(1,) * 4]))
    checks.append(("EI5th(c0) first alive: d1^5/120",
                   grp(28, 5) == [(1,) * 5]))
    checks.append(("EH6th(c0) first alive: d1^6/720",
                   grp(27, 6) == [(1,) * 6]))
    checks.append(("EG7th(c0) first alive: d1^7/5040",
                   grp(26, 7) == [(1,) * 7]))
    checks.append(("EF8th(c0) first alive: d1^8/40320",
                   grp(25, 8) == [(1,) * 8]))
    checks.append(("EE9th(c0) first alive: d1^9/362880",
                   grp(24, 9) == [(1,) * 9]))
    checks.append(("ED10th first alive: d1^10/3628800 -- the FOURTH two-char letter with a"
                   " TENTH derivative",
                   grp(23, 10) == [(1,) * 10]))
    checks.append(("EC11th first alive: d1^11/39916800 -- the THIRD two-char letter with an"
                   " ELEVENTH derivative",
                   grp(22, 11) == [(1,) * 11]))
    checks.append(("EB12th first alive: d1^12/479001600 -- the SECOND two-char letter with a"
                   " TWELFTH derivative",
                   grp(21, 12) == [(1,) * 12]))
    checks.append(("EA13th first alive: d1^13/6227020800 -- the FIRST two-char letter with a"
                   " THIRTEENTH derivative (a new record)",
                   grp(20, 13) == [(1,) * 13]))
    checks.append(("E14th first alive: d1^14/87178291200",
                   grp(19, 14) == [(1,) * 14]))
    checks.append(("J15th first alive: d1^15/1307674368000",
                   grp(18, 15) == [(1,) * 15]))
    checks.append(("Z16th first alive: d1^16/20922789888000 -- Z deg 17: pre-top #5, the"
                   " TRUE TOP Z17th is predicted FIRST ALIVE at n=34=2p (K2802 general law"
                   " 7th verification point)",
                   grp(17, 16) == [(1,) * 16]))
    checks.append(("Y16th SECOND time 1 item: partitions of 17 into exactly 16 parts"
                   " (1^15,2) -- the TRUE TOP Y16th was FIRST ALIVE at n=32=2p (K2802 6th"
                   " verification point); second NON-first-alive consumption of a TRUE TOP"
                   " letter (the first was X15th 2nd time at n=31)",
                   grp(16, 16) == [(1,) * 15 + (2,)]))
    checks.append(("X15th FOURTH time 3 items: partitions of 18 into exactly 15 parts"
                   " (1^14,4),(1^13,2,3),(1^12,2^3)",
                   grp(15, 15) == [(1,) * 14 + (4,),
                                   (1,) * 13 + (2, 3),
                                   (1,) * 12 + (2, 2, 2)]))
    checks.append(("W14th SIXTH time 7 items: partitions of 19 into exactly 14 parts"
                   " (1^13,6),(1^12,2,5),(1^12,3,4),(1^11,2^2,4),(1^11,2,3^2),(1^10,2^3,3),"
                   "(1^9,2^5)",
                   grp(14, 14) == [(1,) * 13 + (6,),(1,) * 12 + (2, 5),
                                  (1,) * 12 + (3, 4),(1,) * 11 + (2, 2, 4),
                                  (1,) * 11 + (2, 3, 3),
                                  (1,) * 10 + (2, 2, 2, 3),
                                  (1,) * 9 + (2, 2, 2, 2, 2)]))
    checks.append(("V13th EIGHTH time 15 items: partitions of 20 into 13 parts (1^12,8),"
                   "(1^11,2,7),(1^11,3,6),(1^11,4,5),(1^10,2^2,6),(1^10,2,3,5),(1^10,2,4^2),"
                   "(1^10,3^2,4),(1^9,2^3,5),(1^9,2^2,3,4),(1^9,2,3^3),(1^8,2^4,4),"
                   "(1^8,2^3,3^2),(1^7,2^5,3),(1^6,2^7)",
                   grp(13, 13) == [(1,) * 12 + (8,),(1,) * 11 + (2, 7),
                                  (1,) * 11 + (3, 6),(1,) * 11 + (4, 5),
                                  (1,) * 10 + (2, 2, 6),(1,) * 10 + (2, 3, 5),
                                  (1,) * 10 + (2, 4, 4),(1,) * 10 + (3, 3, 4),
                                  (1,) * 9 + (2, 2, 2, 5),
                                  (1,) * 9 + (2, 2, 3, 4),
                                  (1,) * 9 + (2, 3, 3, 3),
                                  (1,) * 8 + (2, 2, 2, 2, 4),
                                  (1,) * 8 + (2, 2, 2, 3, 3),
                                  (1,) * 7 + (2, 2, 2, 2, 2, 3),
                                  (1,) * 6 + (2, 2, 2, 2, 2, 2, 2)]))
    checks.append(("U12th TENTH time 30 items: partitions of 21 into 12 parts (1^11,10),"
                   "(1^10,2,9),(1^10,3,8),(1^10,4,7),(1^10,5,6),(1^9,2^2,8),(1^9,2,3,7),"
                   "(1^9,2,4,6),(1^9,2,5^2),(1^9,3^2,6),(1^9,3,4,5),(1^9,4^3),(1^8,2^3,7),"
                   "(1^8,2^2,3,6),(1^8,2^2,4,5),(1^8,2,3^2,5),(1^8,2,3,4^2),(1^8,3^3,4),"
                   "(1^7,2^4,6),(1^7,2^3,3,5),(1^7,2^3,4^2),(1^7,2^2,3^2,4),(1^7,2,3^4),"
                   "(1^6,2^5,5),(1^6,2^4,3,4),(1^6,2^3,3^3),(1^5,2^6,4),(1^5,2^5,3^2),"
                   "(1^4,2^7,3),(1^3,2^9)",
                   grp(12, 12) == [(1,) * 11 + (10,),(1,) * 10 + (2, 9),
                                  (1,) * 10 + (3, 8),(1,) * 10 + (4, 7),
                                  (1,) * 10 + (5, 6),(1,) * 9 + (2, 2, 8),
                                  (1,) * 9 + (2, 3, 7),(1,) * 9 + (2, 4, 6),
                                  (1,) * 9 + (2, 5, 5),(1,) * 9 + (3, 3, 6),
                                  (1,) * 9 + (3, 4, 5),(1,) * 9 + (4, 4, 4),
                                  (1,) * 8 + (2, 2, 2, 7),
                                  (1,) * 8 + (2, 2, 3, 6),
                                  (1,) * 8 + (2, 2, 4, 5),
                                  (1,) * 8 + (2, 3, 3, 5),
                                  (1,) * 8 + (2, 3, 4, 4),
                                  (1,) * 8 + (3, 3, 3, 4),
                                  (1,) * 7 + (2, 2, 2, 2, 6),
                                  (1,) * 7 + (2, 2, 2, 3, 5),
                                  (1,) * 7 + (2, 2, 2, 4, 4),
                                  (1,) * 7 + (2, 2, 3, 3, 4),
                                  (1,) * 7 + (2, 3, 3, 3, 3),
                                  (1,) * 6 + (2, 2, 2, 2, 2, 5),
                                  (1,) * 6 + (2, 2, 2, 2, 3, 4),
                                  (1,) * 6 + (2, 2, 2, 3, 3, 3),
                                  (1,) * 5 + (2, 2, 2, 2, 2, 2, 4),
                                  (1,) * 5 + (2, 2, 2, 2, 2, 3, 3),
                                  (1,) * 4 + (2, 2, 2, 2, 2, 2, 2, 3),
                                  (1,) * 3 + (2, 2, 2, 2, 2, 2, 2, 2, 2)]))
    checks.append(("T11th 12th time 56 items (partitions of 22 into exactly 11 parts)",
                   len(grp(11, 11)) == 56))
    checks.append(("S10th 14th time 97 items (partitions of 23 into at most 10 parts)",
                   len(grp(10, 10)) == 97))
    checks.append(("R9th 16th time 157 items (partitions of 24 into exactly 9 parts)",
                   len(grp(9, 9)) == 157))
    checks.append(("Q8th 18th time 230 items (partitions of 25 into exactly 8 parts)",
                   len(grp(8, 8)) == 230))
    checks.append(("P8th/N7th never appear (r <= deg)",
                   grp(7, 8) is None and grp(6, 7) is None))
    checks.append(("total 10142 + 1 = 10143 = p(33)",
                   nterms == 10142))
    for label, good in checks:
        P(f"    [{'OK ' if good else 'BAD'}] {label}")
    P(f"    survival prediction check: "
      f"{'PASS' if all(g for _, g in checks) else 'FAIL'}")
    P("")

    # (6) route (b): ordered-tuple convolution vs multiset route
    P("(6) route (b): ordered-tuple Decimal convolution (no multiset table):")
    for n in (31, 32, 33):
        rb = route_b(n)
        mult = ZERO
        for p in range(2, n + 1):
            mult += C_p(n, p)
        d = abs(rb - mult)
        P(f"    n={n}: route_b - multiset-route = {float(d):.2e}"
          f"  (prec62 noise floor ~1e-51)")
    P("")

    # (7) new constants of the thirty-third order (prec62 in-run;
    #     prec130 in outputs/prec130-e33-values.txt via gen_prec130_e33.py)
    P("(7) new constants of the thirty-third order:")
    P(f"    EN(c0)    = {str(LETVAL[33])[:55]}   (new letter, position 33,"
      " degree-33 poly, two-letter naming 14th application)")
    P(f"    EM'(c0)   = {str(LETDER[32][1])[:55]}   (EM deg 32, first alive;"
      " the TWELFTH two-char letter derivative)")
    P(f"    EL''(c0)  = {str(LETDER[31][2])[:55]}   (EL deg 31, first alive;"
      " the 9th two-char letter with a 2nd derivative)")
    P(f"    EK3rd(c0) = {str(LETDER[30][3])[:55]}   (EK deg 30, first alive)")
    P(f"    EJ4th(c0) = {str(LETDER[29][4])[:55]}   (EJ deg 29, first alive)")
    P(f"    EI5th(c0) = {str(LETDER[28][5])[:55]}   (EI deg 28, first alive)")
    P(f"    EH6th(c0) = {str(LETDER[27][6])[:55]}   (EH deg 27, first alive)")
    P(f"    EG7th(c0) = {str(LETDER[26][7])[:55]}   (EG deg 26, first alive)")
    P(f"    EF8th(c0) = {str(LETDER[25][8])[:55]}   (EF deg 25, first alive)")
    P(f"    EE9th(c0) = {str(LETDER[24][9])[:55]}   (EE deg 24, first alive)")
    P(f"    ED10th(c0) = {str(LETDER[23][10])[:55]}   (ED deg 23 -- the"
      " FOURTH two-char letter with a TENTH derivative)")
    P(f"    EC11th(c0) = {str(LETDER[22][11])[:55]}   (EC deg 22 -- the"
      " THIRD two-char letter with an ELEVENTH derivative)")
    P(f"    EB12th(c0) = {str(LETDER[21][12])[:55]}   (EB deg 21 -- the"
      " SECOND two-char letter with a TWELFTH derivative)")
    P(f"    EA13th(c0) = {str(LETDER[20][13])[:55]}   (EA deg 20 -- the"
      " FIRST two-char letter with a THIRTEENTH derivative, a new record)")
    P(f"    E14th(c0) = {str(LETDER[19][14])[:55]}   (E deg 19)")
    P(f"    J15th(c0) = {str(LETDER[18][15])[:55]}   (J deg 18)")
    P(f"    Z16th(c0) = {str(LETDER[17][16])[:55]}   (Z deg 17 -- pre-top"
      " #5; the TRUE TOP Z17th is predicted first alive at n=34=2p, the"
      " K2802 general law 7th verification point)")
    P("    Y16th(c0) 2nd time (1 item: (1^15,2); the TRUE TOP was first")
    P("    alive at n=32=2p -- second NON-first-alive consumption of a")
    P("    TRUE TOP letter, the first was X15th 2nd time at n=31);")
    P("    X15th(c0) 4th time (3 items); W14th(c0) 6th time (7 items);")
    P("    V13th(c0) 8th time (15 items); U12th(c0) 10th time (30 items);")
    P("    T11th(c0) 12th / S10th(c0) 14th appearance (constants already")
    P("    computed at n=24..n=31); R9th(c0) 16th / Q8th(c0) 18th")
    P("    appearance (constants recomputed fresh here); P8th = 0 and")
    P("    N7th = 0 identically (never appear: r <= min(p, n-p)).")
    P("")

    # (8) residuals R27/R28 (noise law; same tLoX noise fingerprint 7.2148)
    P("(8) residuals Rn = (T_lo - F - sum_{k<n} letter_k/j^k)*j^n at j=1e4:")
    for n in (33, 34):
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

    # (9) Newton e32_j/e33_j/e34_j at prec62 (informational; the real
    # extraction is dbg_eq33.py at prec130 with Richardson).
    # sub carries the series only through e32/j^30, so that
    # e33_j = (gj - sub)*j^31 = e33 + e34/j + e35/j^2 + ...
    # Noise model (observed fingerprint at j=1e4): noise(gj) ~ 1.9e-49*(j/1e4)^2
    # so noise(e_n_j) ~ 1.9e-49*(j/1e4)^2*j^(n-2).
    P("(9) Newton crossings at prec62 (informational; noise model"
      " 1.9e-49*(j/1e4)^2*j^(n-2)):")
    e32j100 = None
    for j in (10 ** 2, 10 ** 3, 10 ** 4):
        x, res = newton_crossing(j)
        gj = -j * (x - ALPHA * j - C0)
        sub = GAMMA + DELTA / j
        for k in range(4, 32):
            sub += E[k] / j ** (k - 2)
        e32j = (gj - sub) * j ** 30
        e33j = (gj - sub - E[32] / j ** 30) * j ** 31
        e34j = (gj - sub - E[32] / j ** 30 - E[33] / j ** 31) * j ** 32
        if j == 10 ** 2:
            e32j100 = e32j
        nz = D('1.9e-49') * (D(j) / D(10) ** 4) ** 2
        P(f"    j={j:>11}: e32_j = {float(e32j):+.4f}"
          f"  e33_j = {float(e33j):+.2f}  e34_j = {float(e34j):+.2e}"
          f"   (noise bound ~{float(nz * j ** 30):.1e}"
          f" / ~{float(nz * j ** 31):.1e} / ~{float(nz * j ** 32):.1e})")
    P(f"    closed forms: e32 = {float(E[32]):+.4f}  e33 = {float(E[33]):+.2f}")
    dev100 = e32j100 - E[32] - E[33] / D(100)
    P(f"    (j=1e2 row: e32_j(100) - e32 - e33/100 ="
      f" {float(dev100):+.4f}")
    P("     = e34/10^4 + e35/10^6 + ...; at this order the j=1e2 signal"
      " (~+2.6e5) is BELOW the noise bound (~1.9e7) by a factor ~73:"
      " the clean-row disappearance law -- the j=1e2 row died for the"
      " e33 channel at order 32 and stays dead for the e34 channel; the"
      " sharp e34 estimate is the raw-deviation law in section (10)")
    P(f"    first e34 estimate from the j=1e2 row: e34 ~"
      f" {float(dev100 * D(10) ** 4):+.3e}")
    P("")

    # (10) e33 cross-checks vs the K2822 DUAL-ROUTE estimates + drift +
    #      the K2791 relation CLOSED AT n=32
    P("(10) e33 cross-checks (K2822 dual route + K2791 relation):")
    P(f"    closed form e33 = {str(E[33])[:55]}")
    P(f"    vs K2822 Newton noise-free multi-j 4-fit -1203928713.7418:"
      f" diff = {float(E[33] - D('-1203928713.7418')):+.2f}"
      "  (the fits converge: 3fit -1203928712.5538, 5fit/6fit"
      " -1203928713.7468, spread ~1 unit on 1.2e9; the closed form is"
      " the sharp side)")
    P(f"    vs K2822 H'-route Cfit4 -1203928713.3794: diff ="
      f" {float(E[33] - D('-1203928713.3794')):+.2f}"
      "  (e33 = (C32 - H'(c0)e32)/G' with the noise-free small-j Cfit4"
      " C32 = +151203089.509657; DUAL-ROUTE |diff| 0.36 -- two"
      " independent routes, the Newton deviation channel and the"
      " rest-side C32 constant channel)")
    P(f"    vs K2822 Newton raw e33_j(1e3) -1201348410.73: diff ="
      f" {float(E[33] - D('-1201348410.73')):+.2f}"
      " = -e34/1e3 (the raw deviation e33_j - e33 = +2580303 ~"
      " e34/1e3 = +2585853: the raw-deviation law continues, e34"
      " first estimate ~ +2.585853e9)")
    P(f"    vs K2822 drift law e32*(-2.14472) ~ -1.204e9: diff ="
      f" {float(E[33] - D('-1.204e9')):+.2e}  (order-of-magnitude"
      " agreement)")
    r3233 = E[33] / E[32]
    P(f"    ratio e33/e32 = {float(r3233):+.6f}"
      "  (e29/e28 -2.130084, e30/e29 -2.134104, e31/e30 -2.137869,"
      " e32/e31 -2.141400)")
    P(f"    ratio drift: -0.0035 -> {float(r3233 + D('2.141400')):+.4f}"
      " (new)  (drift law ~ x0.94/step predicted ~ -0.0033: the"
      " order-33 decay -0.0033 is ON the law; the order-25 stall"
      " stays one-off, K2806/K2808/K2810/K2812/K2814/K2816/K2818/"
      "K2820/K2822 next-task)")
    # K2791 relation CLOSED AT n=32: with e33 now in closed form,
    # C32 = G'e33 + H'(c0)*e32 must reproduce the K2822 Cfit4
    # extraction +151203089.51.
    Hc0 = LETDER[2][1]
    C32_closed = Gp * E[33] + Hc0 * E[32]
    C32_R = D('151203089.51')
    dC32 = abs(C32_closed - C32_R)
    P(f"    K2791 relation at n=32 CLOSED: C32 = G'e33 + H'(c0)*e32")
    P(f"      = {float(C32_closed):+.6f}  vs K2822 Cfit4"
      f" {float(C32_R):+.6f}  |diff| = {float(dC32):.2f}  -> "
      f"{'PASS' if dC32 < D('2000.0') else 'FAIL'}"
      " (the Cfit4 extraction carries C32-fit truncation ~ C32'''''"
      " units)")
    P(f"      [H'(c0) = {str(Hc0)[:24]}...; C_n ~ -3.5 G' e_n (K2789):"
      f" -3.5*G'*e32 = {float(D('-3.5') * Gp * E[32]):+.1f} vs C32"
      " -- the 3.45-percent law continues]")
    P("")

    P(f"SUMMARY: e33 = {str(E[33])[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d32/j^32 + O(j^-33),")
    P(f"  d32 = -e33 = {float(-E[33]):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + ... + e32/j^30 + e33/j^31"
      " + O(j^-32)  [PROVED-level derivation, NMAX=33 extension of the"
      " K2822 independent reimplementation, 60-digit]")
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    main()
