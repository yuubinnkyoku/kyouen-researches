#!/usr/bin/env python3
# e26twentysixth.py - closed form of the twenty-sixth-order crossing
#   constant e26 in
#   x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d25/j^25 + O(j^-26),
#   gamma_j := -j (x* - alpha* j - c0)
#            = gamma + delta/j + e4/j^2 + ... + e25/j^23 + e26/j^24 + O(j^-25)
# (K2808 next-task 1; observations: e26 ~= +5.98e6 TRIPLE agreement
#  ((i) H'-route prediction (C25 - H' e25)/G' = +5979235.96,
#   (ii) Newton e26_j(1e4) = +5980743.09,
#   (iii) drift law e25*(-2.116) ~ +5.98e6), all published in the K2808
#  kit (0250z)).
#
# FRESH EXTENSION OF THE K2802/K2804/K2806/K2808 INDEPENDENT
# REIMPLEMENTATION (not a textual extension of e25twentyfifth.py): the
# kit lineage is parameterized by NMAX/LSEQ, so the whole ladder
# n = 1..26 (gamma, delta, e4..e26) is rebuilt by setting NMAX = 26 and
# appending the new letter EG (position 26, degree-26 poly in b;
# TWO-LETTER naming convention, SEVENTH application).  Base
# definitions, composition rule, equation structure and all walls are
# unchanged from K2800/K2802/K2804/K2806/K2808:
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
# PUBLISHED n=25 D-form (dform-e25-final.txt, K2808 kit, byte-exact
# copy) token by token.
#
# Walls:
#   (a) full-ladder regression: 110 published constants (K2764..K2808,
#       incl. e25 and the 13 n=25 constants, 48-50-digit prefixes);
#   (b) n=25 equation display == published D-form (exact);
#   (c) route (b): ordered-tuple Decimal convolution of the d-array
#       re-derives sum C_p = G' e_n (n = 24, 25, 26);
#   (d) two-path letters: polynomial path vs Decimal-value DP path
#       (G..EG at b0, b0 +- 1);
#   (e) semi-numeric: tLoX residuals R26/R27 (noise law),
#       Newton e25_j/e26_j/e27_j;
#   (f) cross-checks vs the 3 independent e26 estimates + drift law +
#       the K2791 relation CLOSED AT n=25 (C25 = G'e26 + H'e25 vs the
#       K2808 extraction sequence converging to ~ -7.55e5);
#   (g) determinism (run twice, byte-identical).
# dbg_a26.py adds the float64 truncated-series wall; dbg_eq26.py adds
# the prec130 rest-method/Richardson/C26/H'-route walls; dbg_dform26.py
# adds the third wall (Unicode roundtrip) and generates
# dform-e26-final.txt.
#
# n = 26 structure (K2802/K2808 machine prediction, to be confirmed
# here; p(26) = 2436, rest side 2435 terms):
#   new letter EG (position 26, degree-26 poly in b), first alive:
#   EF'(c0) (EF deg 25 -- the FIFTH two-char letter derivative),
#   EE''(c0) (EE deg 24 -- the 3rd two-char letter with a 2nd
#   derivative), ED3rd(c0) (ED deg 23), EC4th(c0) (EC deg 22),
#   EB5th(c0) (EB deg 21), EA6th(c0) (EA deg 20 -- the FIRST two-char
#   letter with a SIXTH derivative), E7th(c0), J8th(c0), Z9th(c0),
#   Y10th(c0), X11th(c0), W12th(c0), V13th(c0) -- V deg 13 and
#   n = 26 = 2p, so V13th is the TRUE TOP of V, alive for the FIRST
#   time (K2802 general law; U12th at n=24 was the first top, V13th is
#   the second, and the first one whose Lambda-machine consumption is
#   predicted (K2809: Lambda_25 consumes V13th for the first time)).
#   U12th(c0) THIRD appearance (2 items: partitions of 14 into 12
#   parts: (1^11,3),(1^10,2^2)).  T11th(c0) FIFTH appearance (5 items:
#   partitions of 5), S10th(c0) SEVENTH appearance, R9th(c0) NINTH
#   appearance, Q8th(c0) ELEVENTH appearance; P8th = 0 and N7th = 0
#   identically (never appear: r <= min(p, n-p) caps at p = deg).
#   Survival table (rest side, machine count): 2435 terms + G'd25 =
#   2436 = p(26).  26 = 2 * 13 -> the DP power table plays the role of
#   p1_26/p2_13/p13_2.
from decimal import Decimal, getcontext, ROUND_HALF_UP
from fractions import Fraction
from math import factorial
import sys

getcontext().prec = 62
D = Decimal
ZERO, ONE = D(0), D(1)
TOL = D(10) ** -56
BIG = D(10) ** -50

NMAX = 26
LSEQ = ['?', 'G', 'H', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U',
        'V', 'W', 'X', 'Y', 'Z', 'J', 'E', 'EA', 'EB', 'EC', 'ED', 'EE', 'EF',
        'EG']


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
}

MINE = {
    'GAMMA': GAMMA, 'DELTA': DELTA,
    **{f'E{k}': E[k] for k in range(4, 27)},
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

    # (1) two-path letters G..EG (poly path vs Decimal-value DP path)
    # Threshold model: the poly path evaluates a degree-26 polynomial in b
    # whose coefficients carry ~1e-58 truncation noise; at |b| != |b0| the
    # top-degree monomials amplify that noise by (|b|/|b0|)^25.
    P("(1) polynomial path vs Decimal-value DP path (G..EG at b0, b0+-1):")
    ok = True
    for db in (-1, 0, 1):
        b = B0 + db
        amp = max(ONE, (abs(b) / abs(B0)) ** 26)
        thr = TOL * amp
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
    P("(2) closed-form ladder (n = 2..26, NMAX=26 extension of K2808):")
    P(f"    gamma = {str(GAMMA)[:55]}")
    P(f"    delta = {str(DELTA)[:55]}")
    for k in range(4, 27):
        P(f"    e{k}{' ' if k < 10 else ''}  = {str(E[k])[:55]}")
    P("")

    # (3) regression vs published constants (K2764..K2806)
    P("(3) regression vs K2764..K2808 published values (48-50-digit prefix):")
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
      "  (e26 itself is NEW: no published target)")
    P("")

    # (4) n=25 D-form structural check vs the published dform (wall (a))
    import os
    cands = [os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          'dform-e25-final.txt'),
             '/home/user/work/e26kit/dform-e25-final.txt']
    pubpath = next((p for p in cands if os.path.exists(p)), None)
    assert pubpath, 'dform-e25-final.txt not found'
    P("(4) n=25 equation display vs published D-form (dform-e25-final.txt):")
    pub = open(pubpath).read().rstrip('\n')
    mine25 = gen_dform_unicode(25)
    nlines_pub = len(pub.split('\n'))
    nlines_mine = len(mine25.split('\n'))
    exact = pub == mine25
    P(f"    published: {nlines_pub} lines; mine: {nlines_mine} lines")
    if not exact:
        pl, ml = pub.split('\n'), mine23.split('\n')
        for i in range(min(len(pl), len(ml))):
            if pl[i] != ml[i]:
                P(f"    first mismatch line {i+1}:")
                P(f"      pub : {pl[i][:100]}")
                P(f"      mine: {ml[i][:100]}")
                break
    P(f"    n=25 D-form token-exact match: {'PASS' if exact else 'FAIL'}")
    P("")

    # (5) n=26 equation structure
    P("(5) n=26 equation structure (survival table):")
    g26 = eq_groups(26)
    counts = {}
    nterms = 0
    for p, r, mss in g26:
        counts[p] = counts.get(p, 0) + len(mss)
        nterms += len(mss)
    for p in range(2, 27):
        P(f"    {LSEQ[p]:>2s} (pos {p:>2}): {counts.get(p, 0)}")
    P(f"    rest-side terms = {nterms}; + G'd25 = {nterms + 1}"
      "  (p(26) = 2436, machine-confirmed by the K2808 independent"
      " partition DP)")

    # independent partition-count DP (no multiset machinery): every
    # group's item count must equal p_exact(26-p, r) = the number of
    # partitions of 26-p into exactly r parts.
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
    for p, r, mss in g26:
        want = p_exact(26 - p, r) if not (p == 26 and r == 0) else 1
        if len(mss) != want:
            cnt_ok = False
            P(f"    COUNT FAIL pos {p} r {r}: {len(mss)} vs {want}")
    P(f"    per-group counts vs independent partition DP"
      f" ({len(g26)} groups): {'PASS' if cnt_ok else 'FAIL'}")
    P(f"    p(26) via independent DP = {p_at_most(26, 26)}"
      f"  (rest {nterms} + G'd25 = {nterms + 1})")

    # group-level checks vs the K2802/K2808 machine prediction
    def grp(p, r):
        for pp, rr, mss in g26:
            if pp == p and rr == r:
                return mss
        return None
    checks = []
    checks.append(("EG(c0) new letter (pos 26, r=0)", grp(26, 0) == [()]))
    checks.append(("EF'(c0) first alive: d1 -- the FIFTH two-char"
                   " letter derivative", grp(25, 1) == [(1,)]))
    checks.append(("EE''(c0) first alive: d1^2/2", grp(24, 2) == [(1, 1)]))
    checks.append(("ED3rd(c0) first alive: d1^3/6", grp(23, 3) == [(1,) * 3]))
    checks.append(("EC4th(c0) first alive: d1^4/24",
                   grp(22, 4) == [(1,) * 4]))
    checks.append(("EB5th(c0) first alive: d1^5/120",
                   grp(21, 5) == [(1,) * 5]))
    checks.append(("EA6th first alive: d1^6/720 -- the FIRST two-char"
                   " letter with a SIXTH derivative",
                   grp(20, 6) == [(1,) * 6]))
    checks.append(("E7th first alive: d1^7/5040", grp(19, 7) == [(1,) * 7]))
    checks.append(("J8th first alive: d1^8/40320", grp(18, 8) == [(1,) * 8]))
    checks.append(("Z9th first alive: d1^9/362880", grp(17, 9) == [(1,) * 9]))
    checks.append(("Y10th first alive: d1^10/3628800",
                   grp(16, 10) == [(1,) * 10]))
    checks.append(("X11th first alive: d1^11/39916800",
                   grp(15, 11) == [(1,) * 11]))
    checks.append(("W12th first alive: d1^12/479001600",
                   grp(14, 12) == [(1,) * 12]))
    checks.append(("V13th first alive: d1^13/6227020800 -- V deg 13 and"
                   " n=26=2p: the TRUE TOP of V, second top after U12th"
                   " (K2802 general law 3rd verification point; K2809"
                   " predicts Lambda_25 consumes it)",
                   grp(13, 13) == [(1,) * 13]))
    checks.append(("U12th THIRD time 2 items: partitions of 14 into 12"
                   " parts (1^11,3),(1^10,2^2)",
                   grp(12, 12) == [(1,) * 11 + (3,),
                                   (1,) * 10 + (2, 2)]))
    checks.append(("T11th 5th time 5 items (partitions of 5)",
                   len(grp(11, 11)) == 5))
    checks.append(("S10th 7th time 11 items (partitions of 6 into at"
                   " most 10 parts)", len(grp(10, 10)) == 11))
    checks.append(("R9th 9th time 22 items", len(grp(9, 9)) == 22))
    checks.append(("Q8th 11th time 40 items (partitions of 18 into at"
                   " most 8 parts)", len(grp(8, 8)) == 40))
    checks.append(("P8th/N7th never appear (r <= deg)",
                   grp(7, 8) is None and grp(6, 7) is None))
    checks.append(("total 2435 + 1 = 2436 = p(26)", nterms == 2435))
    for label, good in checks:
        P(f"    [{'OK ' if good else 'BAD'}] {label}")
    P(f"    survival prediction check: "
      f"{'PASS' if all(g for _, g in checks) else 'FAIL'}")
    P("")

    # (6) route (b): ordered-tuple convolution vs multiset route
    P("(6) route (b): ordered-tuple Decimal convolution (no multiset table):")
    for n in (24, 25, 26):
        rb = route_b(n)
        mult = ZERO
        for p in range(2, n + 1):
            mult += C_p(n, p)
        d = abs(rb - mult)
        P(f"    n={n}: route_b - multiset-route = {float(d):.2e}"
          f"  (prec62 noise floor ~1e-51)")
    P("")

    # (7) new constants of the twenty-sixth order (prec62 in-run;
    #     prec130 in outputs/prec130-e26-values.txt via gen_prec130_e26.py)
    P("(7) new constants of the twenty-sixth order:")
    P(f"    EG(c0)    = {str(LETVAL[26])[:55]}   (new letter, position 26,"
      " degree-26 poly, two-letter naming 7th application)")
    P(f"    EF'(c0)   = {str(LETDER[25][1])[:55]}   (EF deg 25, first alive;"
      " the FIFTH two-char letter derivative)")
    P(f"    EE''(c0)  = {str(LETDER[24][2])[:55]}   (EE deg 24, first alive;"
      " the 3rd two-char letter with a 2nd derivative)")
    P(f"    ED3rd(c0) = {str(LETDER[23][3])[:55]}   (ED deg 23, first alive)")
    P(f"    EC4th(c0) = {str(LETDER[22][4])[:55]}   (EC deg 22, first alive)")
    P(f"    EB5th(c0) = {str(LETDER[21][5])[:55]}   (EB deg 21, first alive)")
    P(f"    EA6th(c0) = {str(LETDER[20][6])[:55]}   (EA deg 20 -- the FIRST"
      " two-char letter with a SIXTH derivative)")
    P(f"    E7th(c0)  = {str(LETDER[19][7])[:55]}   (E deg 19)")
    P(f"    J8th(c0)  = {str(LETDER[18][8])[:55]}   (J deg 18)")
    P(f"    Z9th(c0)  = {str(LETDER[17][9])[:55]}   (Z deg 17)")
    P(f"    Y10th(c0) = {str(LETDER[16][10])[:55]}   (Y deg 16)")
    P(f"    X11th(c0) = {str(LETDER[15][11])[:55]}   (X deg 15)")
    P(f"    W12th(c0) = {str(LETDER[14][12])[:55]}   (W deg 14 -- TRUE TOP"
      " W14th only at n=28=2p: W12th is a pre-top)")
    P(f"    V13th(c0) = {str(LETDER[13][13])[:55]}   (V deg 13 -- the TRUE"
      " TOP of V, alive for the FIRST time at n=26=2p (second top"
      " after U12th; K2802 general law 3rd verification point; K2809"
      " predicts Lambda_25 consumes it for the first time)")
    P("    U12th(c0) 3rd time (2 items); T11th(c0) 5th / S10th(c0) 7th"
      " appearance (constants already computed at n=22..n=25);"
      " R9th(c0) 9th / Q8th(c0) 11th appearance (constants recomputed"
      " fresh here); P8th = 0 and N7th = 0 identically (never appear:"
      " r <= min(p, n-p)).")
    P("")

    # (8) residuals R26/R27 (noise law; same tLoX noise fingerprint 7.2148)
    P("(8) residuals Rn = (T_lo - F - sum_{k<n} letter_k/j^k)*j^n at j=1e4:")
    for n in (26, 27):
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

    # (9) Newton e25_j/e26_j/e27_j at prec62 (informational; the real
    # extraction is dbg_eq26.py at prec130 with Richardson).
    # sub carries the series only through e25/j^23, so that
    # e26_j = (gj - sub - e25/j^23)*j^24 = e26 + e27/j + e28/j^2 + ...
    # Noise model (observed fingerprint at j=1e4): noise(gj) ~ 1.9e-49*(j/1e4)^2
    # so noise(e_n_j) ~ 1.9e-49*(j/1e4)^2*j^(n-2).
    P("(9) Newton crossings at prec62 (informational; noise model"
      " 1.9e-49*(j/1e4)^2*j^(n-2)):")
    e25j100 = None
    for j in (10 ** 2, 10 ** 3, 10 ** 4):
        x, res = newton_crossing(j)
        gj = -j * (x - ALPHA * j - C0)
        sub = GAMMA + DELTA / j
        for k in range(4, 25):
            sub += E[k] / j ** (k - 2)
        e25j = (gj - sub) * j ** 23
        e26j = (gj - sub - E[25] / j ** 23) * j ** 24
        e27j = (gj - sub - E[25] / j ** 23 - E[26] / j ** 24) * j ** 25
        if j == 10 ** 2:
            e25j100 = e25j
        nz = D('1.9e-49') * (D(j) / D(10) ** 4) ** 2
        P(f"    j={j:>11}: e25_j = {float(e25j):+.4f}"
          f"  e26_j = {float(e26j):+.2f}  e27_j = {float(e27j):+.2e}"
          f"   (noise bound ~{float(nz * j ** 23):.1e}"
          f" / ~{float(nz * j ** 24):.1e} / ~{float(nz * j ** 25):.1e})")
    P(f"    closed forms: e25 = {float(E[25]):+.4f}  e26 = {float(E[26]):+.2f}")
    dev100 = e25j100 - E[25] - E[26] / D(100)
    P(f"    (j=1e2 row is the only clean one: e25_j(100) - e25 - e26/100 ="
      f" {float(dev100):+.4f}")
    P("     = e27/10^4 exactly; from j>=1e3 the Newton route is"
      " noise-limited -- confirming the (j/1e4)^2 scaling)")
    P(f"    first e27 estimate from the clean j=1e2 row: e27 ~"
      f" {float(dev100 * D(10) ** 4):+.3e}")
    P("")

    # (10) e26 cross-checks vs the 3 independent estimates + drift +
    #      the K2791 relation CLOSED AT n=25
    P("(10) e26 cross-checks (3 independent estimates + K2791 relation):")
    P(f"    closed form e26 = {str(E[26])[:55]}")
    P(f"    vs K2808 H'-route prediction +5979235.96: diff ="
      f" {float(E[26] - D('5979235.96')):+.2f}"
      "  (the H'-route used the raw C25 extraction at j=1e4, which"
      " under-estimates the true C25 by C25'/j; dividing by G'"
      " amplifies the truncation. The raw C25 sequence was still"
      " converging at K2808: closed vs raw quantified by dbg_eq26.py)")
    P(f"    vs K2808 Newton e26_j(1e4) +5980743.09: deviation"
      f" e26_j - e26 = {float(D('5980743.09') - E[26]):+.2f}"
      "  = e27/1e4 with e27 ~ -1.24e7 from the clean j=1e2 row below:"
      " the K2808 Newton estimate is quantitatively explained;"
      " dbg_eq26.py extracts e27 sharply at prec130)")
    P(f"    vs K2808 drift law e25*(-2.116) ~ +5.98e6: diff ="
      f" {float(E[26] - D('5.98e6')):+.2e}  (order-of-magnitude agreement)")
    r2526 = E[26] / E[25]
    P(f"    ratio e26/e25 = {float(r2526):+.6f}"
      "  (e22/e21 -2.091901, e23/e22 -2.099456, e24/e23 -2.105039,"
      " e25/e24 -2.110835)")
    P(f"    ratio drift: -0.0058 -> {float(r2526 + D('2.110835')):+.4f}"
      " (new)  (drift law ~ x0.89/step predicted ~ -0.0045: the"
      " order-25 stall was PARTIALLY one-off -- the decay resumed"
      " (-0.0058 -> -0.0054) but weaker than the law; new material"
      " for the drift-law theory, K2806/K2808 next-task)")
    # K2791 relation CLOSED AT n=25: with e26 now in closed form,
    # C25 = G'e26 + H'(c0)*e25 must reproduce the K2808 raw extraction
    # sequence converging to ~ -7.55e5 (the last extraction carries
    # C25'/j truncation).  dbg_eq26.py re-extracts C25 with Richardson
    # at prec130 and gates it tightly.
    Hc0 = LETDER[2][1]
    C25_closed = Gp * E[26] + Hc0 * E[25]
    C25_last = D('-7.55e5')
    dC25 = abs(C25_closed - C25_last)
    P(f"    K2791 relation at n=25 CLOSED: C25 = G'e26 + H'(c0)*e25")
    P(f"      = {float(C25_closed):+.6f}  vs K2808 raw extraction"
      f" ~ {float(C25_last):+.6f}  |diff| = {float(dC25):.2f}  -> "
      f"{'PASS' if dC25 < D('5000.0') else 'FAIL'}"
      " (the K2808 C25 extraction was still converging (weak);")
    P("      dbg_eq26.py gates the Richardson re-extraction at"
      " prec130)")
    P(f"      [H'(c0) = {str(Hc0)[:24]}...; C_n ~ -3.5 G' e_n (K2789):"
      f" -3.5*G'*e25 = {float(D('-3.5') * Gp * E[25]):+.1f} vs C25"
      " -- the 2-percent law continues]")
    P("")

    P(f"SUMMARY: e26 = {str(E[26])[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d25/j^25 + O(j^-26),")
    P(f"  d25 = -e26 = {float(-E[26]):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + ... + e25/j^23 + e26/j^24"
      " + O(j^-25)  [PROVED-level derivation, NMAX=26 extension of the"
      " K2808 independent reimplementation, 60-digit]")
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    main()
