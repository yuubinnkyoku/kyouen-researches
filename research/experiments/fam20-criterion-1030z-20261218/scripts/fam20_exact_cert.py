#!/usr/bin/env python3
"""
fam20_exact_cert.py — Exact certification of the completeness lemma for the size-20
family (m = p^2, p = 1 mod 4 prime), scaled to a = 1.

  Config (20 points): units(k=0..3) x orbits {m, AT, TA, BS, SB} with
    m = (1+t^2, 0), AT = (s, ts), TA = (ts, s), BS = (2t, t^2-1), SB = (t^2-1, 2t),
    s = sqrt(1+t^2), unit k = rot90^k applied to the orbit representative.
  Completeness claim: for every 5-subset X of the 20 points and every real t > 1,
    max(span_x(X), span_y(X)) >= mu(t) = min(2B, max(T,B), T+S),
    B = 2t, T = ts, S = t^2-1 (scaled A = s, m = 1+t^2).

  Together with the achievers F, St1, St3 (spans 2B, max(T,B), T+S, verified here)
  this gives W(X_20) = mu(t) exactly, where W = min over 5-subsets of max range.

  Certification per V-order regime piece:
    R1 = (1, sqrt3):        mu = min(B, T+S); per subset certify C = B or C = T+S
                            (global disjunct; numeric screen says NEITHER = 0)
    R2 = (sqrt3, 1+sqrt2):  mu = T
    R3a = (1+sqrt2, sqrt15): mu = T
    R3b = (sqrt15, inf):    mu = 2B
  plus special points t in {sqrt3, 1+sqrt2, sqrt15} by exact algebraic evaluation.

  On a piece, xs and ys are fixed expressions a + bt + ct^2 + (d+et)s (regime
  rank selection). max(xs,ys) >= C is certified exactly:
   quick pass: xs - C = u + v s with u quadratic, v linear; u >= 0 and v >= 0 on
     the piece (exact endpoint signs incl. algebraic endpoints, vertex check)
     implies xs - C >= 0 since s > 0;
   cell route: zeros of xs-C lie among real roots of the quartic
     P = u^2 - v^2(1+t^2); isolate all roots of L = lcm(sqfree(P_xs), sqfree(P_ys))
     in a rational bracket containing the piece (exact Sturm chain over Q,
     bisection, rational roots extracted exactly first); on each open cell between
     consecutive roots that intersects the piece, evaluate both signs exactly at
     a rational sample and require the disjunction. Roots are covered by
     continuity: at a root r of L, either f_xs(r) = 0 (pass) or f_xs has constant
     sign near r, and then the adjacent certified cells force f_ys(r) >= 0.
   Openness: {t in piece : xs < C and ys < C} is open, so any real counterexample
   has a rational neighborhood witness; signs are constant on cells, so rational
   samples certify the whole cell.

All arithmetic exact (fractions.Fraction / int). No floating point.
"""
import sys, json, time
from fractions import Fraction as Fr
from itertools import combinations
from math import gcd

sys.setrecursionlimit(10000)

# ---------------- Expr: (a,b,c,d,e) = a + b t + c t^2 + (d + e t) s, s^2 = 1+t^2
def eadd(p, q): return (p[0]+q[0], p[1]+q[1], p[2]+q[2], p[3]+q[3], p[4]+q[4])
def esub(p, q): return (p[0]-q[0], p[1]-q[1], p[2]-q[2], p[3]-q[3], p[4]-q[4])
E0 = (0, 0, 0, 0, 0)

BASE = {
    'm':  ((1, 0, 1, 0, 0), E0),
    'AT': ((0, 0, 0, 1, 0), (0, 0, 0, 0, 1)),
    'TA': ((0, 0, 0, 0, 1), (0, 0, 0, 1, 0)),
    'BS': ((0, 2, 0, 0, 0), (-1, 0, 1, 0, 0)),
    'SB': ((-1, 0, 1, 0, 0), (0, 2, 0, 0, 0)),
}
ORD = ['m', 'AT', 'TA', 'BS', 'SB']

def unit(bx, by, k):
    if k == 0: return (bx, by)
    if k == 1: return (tuple(-v for v in by), bx)
    if k == 2: return (tuple(-v for v in bx), tuple(-v for v in by))
    return (by, tuple(-v for v in bx))

PTS = []
for name in ORD:
    bx, by = BASE[name]
    for k in range(4):
        PTS.append(unit(bx, by, k))

RANK = {
    'R1': {'0': 0, 'S': 1, 'A': 2, 'T': 3, 'B': 4, 'm': 5},
    'R2': {'0': 0, 'A': 1, 'S': 2, 'B': 3, 'T': 4, 'm': 5},
    'R3': {'0': 0, 'A': 1, 'B': 2, 'S': 3, 'T': 4, 'm': 5},
}
VALEXPR = {
    '0': E0, 'A': (0,0,0,1,0), 'T': (0,0,0,0,1), 'B': (0,2,0,0,0),
    'S': (-1,0,1,0,0), 'm': (1,0,1,0,0),
}

def classify(e):
    for v, ve in VALEXPR.items():
        if e == ve: return ('+', v)
        if e == tuple(-x for x in ve): return ('-', v)
    raise ValueError('not a base value: %r' % (e,))

def regime_tables(reg):
    rk = RANK[reg]
    tabs = ([], [])
    for idx, (xe, ye) in enumerate(PTS):
        for coord, e in ((0, xe), (1, ye)):
            sg, v = classify(e)
            key = rk[v] if sg == '+' else -rk[v]
            tabs[coord].append((key, idx))
    tabs[0].sort(); tabs[1].sort()
    return tabs

TABLES = {reg: regime_tables(reg) for reg in ('R1', 'R2', 'R3')}

def span_expr(subset, table, coord):
    sel = {}
    for key, idx in table:
        if idx in subset and (idx not in sel or key > sel[idx][0]):
            sel[idx] = (key, idx)
    kmax = max(k for k, _ in sel.values())
    kmin = min(k for k, _ in sel.values())
    xmax = PTS[[i for i, (k, _) in sel.items() if k == kmax][0]][coord]
    xmin = PTS[[i for i, (k, _) in sel.items() if k == kmin][0]][coord]
    return esub(xmax, xmin)

# ---------------- polynomial helpers (Fraction lists, index = degree) --------
def ptrim(p):
    n = len(p)
    while n > 1 and p[n-1] == 0: n -= 1
    return p[:n]

def pval(p, x):
    acc = 0
    for c in reversed(p):
        acc = acc * x + c
    return acc

def pderiv(p):
    if len(p) <= 1: return [Fr(0)]
    return ptrim([Fr(i) * p[i] for i in range(1, len(p))])

def pdivrem(a, b):
    a = [Fr(c) for c in a]; b = [Fr(c) for c in b]
    db = len(b) - 1
    assert b[db] != 0
    r = a[:]
    q = [Fr(0)] * max(len(a) - db, 1)
    for i in range(len(a) - 1, db - 1, -1):
        f = r[i] / b[db]
        q[i - db] = f
        if f:
            for j in range(db + 1):
                r[i - db + j] -= f * b[j]
        r[i] = Fr(0)
    return ptrim(q), ptrim(r)

def pprimitive(p):
    """clear denominators, divide by |content|; SIGN PRESERVED (positive scaling)."""
    p = [Fr(c) for c in p]
    if ptrim(p) == [Fr(0)]: return [0]
    p = ptrim(p)
    den = 1
    for c in p:
        den = den * c.denominator // gcd(den, c.denominator)
    p = [int(c * den) for c in p]
    g = 0
    for c in p: g = gcd(g, abs(c))
    return ptrim([c // g for c in p])

def pgcd(a, b):
    a = pprimitive(a); b = pprimitive(b)
    while b != [0]:
        _, r = pdivrem(a, b)
        a, b = b, pprimitive(r)
    return a

def squarefree(p):
    p = pprimitive(p)
    if len(p) == 1: return [1]
    d = pderiv(p)
    g = pgcd(p, d)
    if len(g) == 1: return p
    q, r = pdivrem(p, g)
    assert r == [0]
    return pprimitive(q)

def plcm(a, b):
    a = pprimitive(a); b = pprimitive(b)
    if len(a) == 1: return b
    if len(b) == 1: return a
    g = pgcd(a, b)
    q, r = pdivrem(pmul(a, b), g)
    assert r == [0]
    return pprimitive(q)

def pmul(p, q):
    if ptrim(p) == [0] or ptrim(q) == [0]: return [Fr(0)]
    r = [Fr(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                r[i+j] += a * b
    return ptrim(r)

def sturm_chain(p):
    """Sturm chain over Q: q0 = p (squarefree), q1 = p', q_{i+1} = -rem(q_{i-1},q_i),
    each step scaled by a POSITIVE rational only (sign preserved)."""
    p = [Fr(c) for c in p]
    chain = [p]
    d = [Fr(c) for c in pderiv(p)]
    chain.append(d)
    while len(chain[-1]) > 1:
        a, b = chain[-2], chain[-1]
        _, r = pdivrem(a, b)
        if ptrim(r) == [Fr(0)]: break
        nxt = [Fr(-c) for c in ptrim(r)]
        chain.append(pprimitive(nxt))
    return chain

def variations(chain, x):
    signs = []
    for p in chain:
        v = pval(p, x)
        if v != 0: signs.append(1 if v > 0 else -1)
    n = 0
    for i in range(1, len(signs)):
        if signs[i] != signs[i-1]: n += 1
    return n

def cauchy_bound(p):
    p = [Fr(c) for c in p]
    if len(p) == 1: return Fr(1)
    lead = abs(p[-1])
    mx = max(abs(c) for c in p[:-1])
    return 1 + mx / lead

def divisors(n):
    n = abs(int(n))
    ds = set()
    i = 1
    while i * i <= n:
        if n % i == 0:
            ds.add(i); ds.add(n // i)
        i += 1
    return sorted(ds)

def rational_roots(p):
    """exact rational roots of int poly p (primitive or not)."""
    p = [int(c) for c in p]
    if len(p) == 1: return []
    roots = []
    while len(p) > 1 and p[0] == 0:  # factor out t
        roots.append(Fr(0)); p = p[1:]
    if len(p) == 1: return sorted(set(roots))
    cands = set()
    for d in divisors(p[0]):
        for c in divisors(p[-1]):
            for sgn in (1, -1):
                cands.add(Fr(sgn * d, c))
    return sorted(set(roots) | {q for q in cands if pval(p, q) == 0})

def isolate_roots(p, lo, hi):
    """roots of squarefree p (no rational roots) in open rational (lo, hi);
    returns isolating intervals, one root each."""
    chain = sturm_chain(p)
    def cnt(a, b):
        return variations(chain, a) - variations(chain, b)
    total = cnt(lo, hi)
    if total == 0: return []
    work = [(lo, hi, total)]
    out = []
    while work:
        a, b, k = work.pop()
        if k == 1:
            out.append((a, b)); continue
        m = (a + b) / 2
        kl = cnt(a, m); kr = cnt(m, b)
        if kl: work.append((a, m, kl))
        if kr: work.append((m, b, kr))
    out.sort()
    return out

# ---------------- algebraic endpoint tags ------------------------------------
# ('rat', q) | 'sqrt3' | '1psqrt2' | 'sqrt15' | 'inf'
def alg_cmp_rat(tag, q):
    """sign of (q - alpha) for rational q vs algebraic alpha (or ('rat', r))."""
    if isinstance(tag, tuple):
        r = tag[1]
        return (q > r) - (q < r)
    if tag == 'inf': return -1
    if tag == 'sqrt3':
        v = q * q - 3
    elif tag == '1psqrt2':
        v = q * q - 2 * q - 1
    elif tag == 'sqrt15':
        v = q * q - 15
    else:
        raise ValueError(tag)
    return (v > 0) - (v < 0)

def q2_sign(x, y):  # sign of x + y*sqrt(2)
    if y == 0: return (x > 0) - (x < 0)
    if x == 0: return (y > 0) - (y < 0)
    if (x > 0) == (y > 0): return 1 if x > 0 else -1
    lhs, rhs = x * x, 2 * y * y
    if lhs > rhs: return 1 if x > 0 else -1
    if lhs < rhs: return -1 if x > 0 else 1
    return 0

def q2_mul(a, b):
    x1, y1 = a; x2, y2 = b
    return (x1 * x2 + 2 * y1 * y2, x1 * y2 + y1 * x2)

def q2_pair_sign(alpha, beta):
    """sign of alpha + beta*S, S = sqrt(4+2*sqrt2), alpha,beta in Q(sqrt2)."""
    sa = q2_sign(*alpha); sb = q2_sign(*beta)
    if alpha == (0, 0): return sb
    if beta == (0, 0): return sa
    if sa == sb: return sa
    a2 = q2_mul(alpha, alpha)
    b2 = q2_mul(beta, beta)
    b2S = (4 * b2[0] + 2 * b2[1], 2 * b2[0] + 4 * b2[1])  # b^2*(4+2sqrt2)
    sd = q2_sign(a2[0] - b2S[0], a2[1] - b2S[1])
    if sd > 0: return sa
    if sd < 0: return sb
    return 0

def expr_sign_at(f, tag):
    """exact sign of Expr f at ('rat', q) | 'sqrt3' | '1psqrt2' | 'sqrt15'."""
    a, b, c, d, e = (Fr(v) for v in f)
    if isinstance(tag, tuple):
        q = tag[1]
        u = a + b * q + c * q * q
        v = d + e * q
        w = 1 + q * q
        if v == 0: return (u > 0) - (u < 0)
        if u == 0: return (v > 0) - (v < 0)
        if (u > 0) == (v > 0): return 1 if u > 0 else -1
        lhs, rhs = u * u, v * v * w
        if lhs > rhs: return 1 if u > 0 else -1
        if lhs < rhs: return -1 if u > 0 else 1
        # |u| = |v| sqrt(w): f = u + v s = (sgn-matched? 2v s : 0)
        return (1 if v > 0 else -1) if (u > 0) == (v > 0) else 0
    if tag == 'sqrt3':
        p, q = a + 3 * c + 2 * d, b + 2 * e
        if q == 0: return (p > 0) - (p < 0)
        if p == 0: return (q > 0) - (q < 0)
        if (p > 0) == (q > 0): return 1 if p > 0 else -1
        lhs, rhs = p * p, 3 * q * q
        if lhs > rhs: return 1 if p > 0 else -1
        if lhs < rhs: return -1 if p > 0 else 1
        return 0
    if tag == 'sqrt15':
        p, q = a + 15 * c + 4 * d, b + 4 * e
        if q == 0: return (p > 0) - (p < 0)
        if p == 0: return (q > 0) - (q < 0)
        if (p > 0) == (q > 0): return 1 if p > 0 else -1
        lhs, rhs = p * p, 15 * q * q
        if lhs > rhs: return 1 if p > 0 else -1
        if lhs < rhs: return -1 if p > 0 else 1
        return 0
    if tag == '1psqrt2':
        alpha = (a + b + 3 * c, b + 2 * c)
        beta = (d + e, e)
        return q2_pair_sign(alpha, beta)
    raise ValueError(tag)

def quad_nonneg_on(u, lo, hi):
    """quadratic u = (a,b,c) >= 0 on closed piece [lo, hi] (hi may be 'inf')."""
    a, b, c = (Fr(v) for v in u)
    if hi == 'inf':
        lead = c
        if lead < 0: return False
        if lead == 0:
            if b < 0: return False
            if b == 0 and a < 0: return False
    else:
        if expr_sign_at((a, b, c, 0, 0), hi) < 0: return False
    if expr_sign_at((a, b, c, 0, 0), lo) < 0: return False
    if c != 0:
        tstar = -b / (2 * c)
        if alg_cmp_rat(lo, tstar) > 0 and (hi == 'inf' or alg_cmp_rat(hi, tstar) > 0):
            if a + b * tstar + c * tstar * tstar < 0: return False
    return True

def lin_nonneg_on(v, lo, hi):
    d, e = (Fr(x) for x in v)
    if hi == 'inf':
        if e < 0: return False
        if e == 0 and d < 0: return False
    else:
        if expr_sign_at((d, e, 0, 0, 0), hi) < 0: return False
    if expr_sign_at((d, e, 0, 0, 0), lo) < 0: return False
    return True

def quick_pass(f, lo, hi):
    """True => f = u + v s >= 0 on the piece (via u >= 0 and v >= 0)."""
    if all(x == 0 for x in f): return True
    u = (f[0], f[1], f[2]); v = (f[3], f[4])
    if v == (0, 0): return quad_nonneg_on(u, lo, hi)
    if u == (0, 0, 0): return lin_nonneg_on(v, lo, hi)
    return quad_nonneg_on(u, lo, hi) and lin_nonneg_on(v, lo, hi)

def quartic_P(f):
    a, b, c, d, e = f
    return ptrim([
        a*a - d*d,
        2*a*b - 2*d*e,
        b*b + 2*a*c - e*e - d*d,
        2*b*c - 2*d*e,
        c*c - e*e,
    ])

BRACKET = {
    'R1':  (Fr(1), Fr(2)),
    'R2':  (Fr(7, 4), Fr(5, 2)),
    'R3a': (Fr(12, 5), Fr(4)),
    'R3b': (Fr(77, 20), None),
}

ALGDEF = {'sqrt3': [Fr(-3), 0, 1], '1psqrt2': [Fr(-1), Fr(-2), 1],
          'sqrt15': [Fr(-15), 0, 1]}  # defining polys (ascending coeffs)

def alg_inside(tag, l, u):
    """is the algebraic point tag strictly inside rational interval (l, u)?
    (def has exactly one root > 1, and l, u > 1 in all uses)"""
    if isinstance(tag, tuple):
        return l < tag[1] < u
    d = ALGDEF[tag]
    return pval(d, l) * pval(d, u) < 0

def alg_is_root(tag, poly):
    """is the algebraic point tag a root of poly? (def | poly over Q)"""
    if isinstance(tag, tuple):
        return pval(poly, tag[1]) == 0
    _, r = pdivrem([Fr(c) for c in poly], ALGDEF[tag])
    return ptrim(r) == [Fr(0)]

def cell_certify(fx, fy, lo, hi, bracket):
    """certify max(fx, fy) >= 0 on open piece (lo, hi); returns (ok, failinfo)."""
    if all(x == 0 for x in fx) or all(x == 0 for x in fy):
        return True, None
    Psx = squarefree(quartic_P(fx)); Psy = squarefree(quartic_P(fy))
    if len(Psx) > 1 and len(Psy) > 1:
        L = plcm(Psx, Psy)
    else:
        L = Psx if len(Psx) > 1 else Psy
    loB, hiB = bracket
    algs = [a for a in (lo, hi) if not isinstance(a, tuple) and a != 'inf']
    roots_exact, intervals = [], []
    Lirr = [Fr(1)]
    if len(L) > 1:
        Lp = pprimitive(L)
        rr = rational_roots(Lp)
        roots_exact = [q for q in rr if q > loB and (hiB is None or q < hiB)]
        Lirr = Lp
        for q in rr:
            Lirr = pdivrem(Lirr, [-q, 1])[0]
            Lirr = pprimitive(Lirr)
        ub = (cauchy_bound(Lp) + 1) if hiB is None else hiB
        if len(Lirr) > 1:
            ivs = isolate_roots(Lirr, loB, ub)
            chain = sturm_chain(Lirr)
            def need_refine(l, u):
                if any(l <= q <= u for q in roots_exact):
                    return True
                for a in algs:
                    if alg_inside(a, l, u) and not alg_is_root(a, Lirr):
                        return True
                return False
            def refine(l, u):
                for _ in range(300):
                    if not need_refine(l, u):
                        return (l, u)
                    m = (l + u) / 2
                    if variations(chain, l) - variations(chain, m) == 1:
                        u = m
                    else:
                        l = m
                raise RuntimeError('refine failed')
            intervals = [refine(l, u) for (l, u) in ivs]
    else:
        ub = hiB if hiB is not None else loB + 1
    entries = [('x', q) for q in roots_exact] + [('i', l, u) for (l, u) in intervals]
    def en_lo(en): return en[1]
    def en_hi(en): return en[1] if en[0] == 'x' else en[2]
    entries.sort(key=en_lo)
    for i in range(1, len(entries)):
        assert en_hi(entries[i-1]) <= en_lo(entries[i]), ('overlap', entries)
    cells = []
    if not entries:
        if hiB is None:
            cells.append(((loB + ub) / 2, loB, None))
            cells.append((ub + 1, ub, 'inf'))
        else:
            cells.append(((loB + hiB) / 2, loB, hiB))
    else:
        first = entries[0]
        g = loB
        s = (g + en_lo(first)) / 2 if g < en_lo(first) else g
        cells.append((s, loB, first))
        for i in range(len(entries) - 1):
            a, b = entries[i], entries[i+1]
            ga, gb = en_hi(a), en_lo(b)
            if ga < gb: s = (ga + gb) / 2
            elif ga == gb: s = ga
            else: raise RuntimeError('unexpected overlap')
            cells.append((s, a, b))
        last = entries[-1]
        if hiB is None:
            cells.append((ub + 1, last, 'inf'))
        else:
            ga = en_hi(last); gb = hiB
            s = (ga + gb) / 2 if ga < gb else gb
            cells.append((s, last, hiB))
    def skip_right(cel):
        """cell's left end at/after hi => cell entirely right of open piece"""
        if hi == 'inf': return False
        if isinstance(cel, tuple) and cel[0] == 'i':
            l, u = cel[1], cel[2]
            if alg_cmp_rat(hi, l) >= 0: return True       # l >= hi => root >= hi
            if not isinstance(hi, tuple) and alg_inside(hi, l, u) and alg_is_root(hi, Lirr):
                return True                                # root == hi
            return False
        q = cel[1] if isinstance(cel, tuple) and cel[0] == 'x' else cel
        return alg_cmp_rat(hi, q) >= 0
    def skip_left(ceu):
        """cell's right end at/before lo => cell entirely left of open piece"""
        if lo == 'inf' or ceu is None or ceu == 'inf': return False
        if isinstance(ceu, tuple) and ceu[0] == 'i':
            l, u = ceu[1], ceu[2]
            if alg_cmp_rat(lo, u) <= 0: return True       # u <= lo => root <= lo
            if not isinstance(lo, tuple) and alg_inside(lo, l, u) and alg_is_root(lo, Lirr):
                return True                                # root == lo
            return False
        q = ceu[1] if isinstance(ceu, tuple) and ceu[0] == 'x' else ceu
        return alg_cmp_rat(lo, q) <= 0
    for (q, cel, ceu) in cells:
        if skip_right(cel): continue
        if skip_left(ceu): continue
        sx = expr_sign_at(fx, ('rat', q))
        sy = expr_sign_at(fy, ('rat', q))
        if sx < 0 and sy < 0:
            return False, {'sample': str(q), 'cell': (str(cel), str(ceu))}
    return True, None

PIECES = [
    ('R1',  'R1', ('rat', Fr(1)), 'sqrt3', None),
    ('R2',  'R2', 'sqrt3', '1psqrt2', (0, 0, 0, 0, 1)),
    ('R3a', 'R3', '1psqrt2', 'sqrt15', (0, 0, 0, 0, 1)),
    ('R3b', 'R3', 'sqrt15', 'inf', (0, 4, 0, 0, 0)),
]
C_B  = (0, 2, 0, 0, 0)
C_TS = (-1, 0, 1, 0, 1)

def certify_subset(subset):
    res = {}
    for (name, reg, lo, hi, C) in PIECES:
        xs = span_expr(subset, TABLES[reg][0], 0)
        ys = span_expr(subset, TABLES[reg][1], 1)
        if name == 'R1':
            verdicts = []
            for Ctry in (C_B, C_TS):
                fx = esub(xs, Ctry); fy = esub(ys, Ctry)
                ok = quick_pass(fx, lo, hi) or quick_pass(fy, lo, hi)
                if not ok:
                    ok, _ = cell_certify(fx, fy, lo, hi, BRACKET['R1'])
                verdicts.append(ok)
            res[name] = verdicts
        else:
            fx = esub(xs, C); fy = esub(ys, C)
            ok = quick_pass(fx, lo, hi) or quick_pass(fy, lo, hi)
            if not ok:
                ok, _ = cell_certify(fx, fy, lo, hi, BRACKET[name])
            res[name] = ok
    return res

def special_points(subset):
    out = {}
    for (tag, reg, C) in (('sqrt3', 'R2', (0, 0, 0, 0, 1)),
                         ('1psqrt2', 'R3', (0, 0, 0, 0, 1)),
                         ('sqrt15', 'R3', (0, 4, 0, 0, 0))):
        xs = span_expr(subset, TABLES[reg][0], 0)
        ys = span_expr(subset, TABLES[reg][1], 1)
        sx = expr_sign_at(esub(xs, C), tag)
        sy = expr_sign_at(esub(ys, C), tag)
        out[tag] = (sx >= 0) or (sy >= 0)
    return out

def verify_achievers():
    F   = frozenset([1, 4, 9, 12, 17])
    St1 = frozenset([1, 4, 8, 12, 16])
    St3 = frozenset([1, 4, 8, 13, 16])
    ok = []
    for reg in ('R1', 'R2', 'R3'):
        xF = span_expr(F, TABLES[reg][0], 0);   yF = span_expr(F, TABLES[reg][1], 1)
        x1 = span_expr(St1, TABLES[reg][0], 0); y1 = span_expr(St1, TABLES[reg][1], 1)
        x3 = span_expr(St3, TABLES[reg][0], 0); y3 = span_expr(St3, TABLES[reg][1], 1)
        ok.append(('F_xs=2B', reg, xF == (0, 4, 0, 0, 0)))
        ok.append(('F_ys=2', reg, yF == (2, 0, 0, 0, 0)))
        if reg == 'R1':
            ok.append(('St1_xs=B', reg, x1 == (0, 2, 0, 0, 0)))
            ok.append(('St1_ys=2', reg, y1 == (2, 0, 0, 0, 0)))
        else:
            ok.append(('St1_xs=T', reg, x1 == (0, 0, 0, 0, 1)))
            ok.append(('St1_ys=m-A', reg, y1 == (1, 0, 1, -1, 0)))
        ok.append(('St3_xs=T+S', reg, x3 == (-1, 0, 1, 0, 1)))
        ok.append(('St3_ys=m-A', reg, y3 == (1, 0, 1, -1, 0)))
    # supporting inequalities (exact, per piece): 2B-2 >= 0 everywhere;
    # T-(m-A) >= 0 everywhere; (T+S)-(m-A) >= 0 everywhere.
    ineq = []
    for (name, reg, lo, hi, C) in PIECES:
        ineq.append(('2B>=2', name, quick_pass((-2, 4, 0, 0, 0), lo, hi) or
                     cell_certify((-2, 4, 0, 0, 0), (-2, 4, 0, 0, 0), lo, hi, BRACKET[name])[0]))
        fT = esub((0, 0, 0, 0, 1), (1, 0, 1, -1, 0))  # T - (m - A)
        ineq.append(('T>=m-A', name, quick_pass(fT, lo, hi) or
                    cell_certify(fT, fT, lo, hi, BRACKET[name])[0]))
        fTS = esub((-1, 0, 1, 0, 1), (1, 0, 1, -1, 0))  # (T+S) - (m - A)
        ineq.append(('T+S>=m-A', name, quick_pass(fTS, lo, hi) or
                    cell_certify(fTS, fTS, lo, hi, BRACKET[name])[0]))
    return ok, ineq

def main():
    t0 = time.time()
    ach, ineq = verify_achievers()
    bad_ach = [a for a in ach if not a[2]]
    bad_ineq = [a for a in ineq if not a[2]]
    print('achiever identity checks: %d ok / %d bad' % (len(ach) - len(bad_ach), len(bad_ach)))
    for a in bad_ach: print('  BAD:', a)
    print('supporting inequalities: %d ok / %d bad' % (len(ineq) - len(bad_ineq), len(bad_ineq)))
    for a in bad_ineq: print('  BAD:', a)

    subsets = list(combinations(range(20), 5))
    print('subsets:', len(subsets))
    stats = {'R1_both': 0, 'R1_Bonly': 0, 'R1_TSonly': 0, 'R1_NEITHER': 0}
    piece_fail, special_fail = [], []
    for n, sub in enumerate(subsets, 1):
        if n % 2000 == 0:
            print('  ...%d subsets, %.1fs' % (n, time.time() - t0))
        S = frozenset(sub)
        r = certify_subset(S)
        b, ts = r['R1']
        if b and ts: stats['R1_both'] += 1
        elif b: stats['R1_Bonly'] += 1
        elif ts: stats['R1_TSonly'] += 1
        else:
            stats['R1_NEITHER'] += 1
            piece_fail.append(('R1', sub))
        for pn in ('R2', 'R3a', 'R3b'):
            if r[pn] is not True:
                piece_fail.append((pn, sub))
        for tag, v in special_points(S).items():
            if not v: special_fail.append((tag, sub))
    print('=== RESULT ===')
    print('R1 disjuncts:', stats)
    print('piece failures:', len(piece_fail))
    for f in piece_fail[:20]: print('  FAIL', f)
    print('special-point failures:', len(special_fail))
    for f in special_fail[:20]: print('  FAIL', f)
    print('elapsed: %.1fs' % (time.time() - t0))
    out = {'achievers_bad': [list(a) for a in bad_ach],
           'inequalities_bad': [list(a) for a in bad_ineq],
           'R1': stats,
           'piece_failures': [list(map(list, f)) for f in piece_fail],
           'special_failures': [list(map(str, f)) for f in special_fail],
           'n_subsets': len(subsets), 'elapsed_s': time.time() - t0}
    with open('fam20-exact-cert.json', 'w') as fh:
        json.dump(out, fh, indent=1)
    print('wrote fam20-exact-cert.json')

if __name__ == '__main__':
    main()
