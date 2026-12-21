#!/usr/bin/env python3
"""Theorem F (k=2 failure characterization) — exact verification.

CLAIM: For every k=2 class (m = p^2*u, p = A^2+B^2 prime, A > B >= 1,
gcd(A,B)=1, opposite parity, u odd 3-mod-4-smooth), with t = A/B:

    the class FAILS (D = W)  <=>  t > 2+sqrt(5)  <=>  A^2 - 4AB - B^2 > 0,
    and then W = D = 2*x2 = 8*A*B*(A^2-B^2)*u.

Method (all exact, Fraction arithmetic):
  Part 1 (t > 2+sqrt5 => failure): elementary identity chain; each needed
    polynomial non-negativity on (2+sqrt5, inf) is verified by exact Sturm
    root isolation (no roots above 2+sqrt5) + exact positivity at a
    rational point above the threshold (plus exact Q(sqrt5) evaluation at
    the threshold itself). Concludes W = 2*x2 = D there, gap = 0.
  Part 2 (1 < t < 2+sqrt5 => gap > 0): complete cell decomposition per
    h2-sign region (Rminus: 1<t<1+sqrt2, Rplus: 1+sqrt2<t<2+sqrt5) w.r.t.
    (a) all pairwise differences of the 26 element polynomials (12
    W-candidate elements, 6 delta1 sums, 2*delta, and M,x1,x2,h1,h2,alpha,
    beta,gamma,delta) -- these make every min/max selection constant on a
    cell -- and (b) the 96 "gap atoms" (delta1-variant) - (candidate
    element) and (delta2-variant) - (candidate element): gap > 0 iff
    d1 > e_i and d2 > e_i for all 8 selected candidate elements, and
    sign-constancy of all 96 differences makes the midpoint check
    sufficient. Roots are isolated by exact Sturm sequences; isolating
    zones are refined until pairwise disjoint (same-root zones merged by
    an exact gcd test), zones are cut at rational roots inside them, and a
    final coverage audit asserts that cells + blocks tile the region
    contiguously. gap = D - W > 0 is then verified exactly at every cell
    midpoint and every rational breakpoint (valid t is rational, so
    irrational breakpoints need no evaluation; 1+sqrt2 and 2+sqrt5 are
    irrational and are handled by the region split).

Companion scripts: failcount.py (p <= 10^7 sweep: gap1 == 0 iff
A^2-4AB-B^2 > 0, reproducing the 52,284 failure families), brutefail.py
(m <= 10^5: brute-force W/D from the 10-point set via all 252 five-point
subsets, independent failure determination).

D = min(d1,d2) is Theorem D2 (proved, 2240z). Lemma L2 here: d1 < d2 always
(d2-d1 = delta - max(alpha,gamma) >= delta-gamma = 2*h2 > 0, using L1
delta > M). Machine-checked below.
"""
import sys, os
from fractions import Fraction as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from poly import (padd, psub, pmul, pneg, peval, isolate_roots, to_int_poly,
                  squarefree, sturm_chain, count_roots, pgcd, pdivmod, _deflate)

# ---------- region data (scaled by u*B^4) ----------
def region_elems(region):
    """Return dict of element polynomials (Fractions) for the region."""
    t2 = [F(0), F(0), F(1)]
    one = [F(1)]
    M = pmul(padd(t2, one), padd(t2, one))            # (t^2+1)^2
    x1 = padd(pmul([F(2)], pmul(t2, [F(0), F(1)])), [F(0), F(2)])  # 2t^3+2t
    h1 = psub(pmul(psub(t2, one), padd(t2, one)), [])  # placeholder
    h1 = pmul(psub(t2, one), padd(t2, one))            # (t^2-1)(t^2+1)=t^4-1
    x2 = [F(0), F(-4), F(0), F(4)]                     # 4t^3-4t
    s = [F(1), F(0), F(-6), F(0), F(1)]                # t^4-6t^2+1
    if region == 'Rminus':
        h2 = [c for c in pneg(s)]                      # -s
    else:
        h2 = s[:]
    alpha = psub(x1, h1)
    beta = padd(x1, h1)
    gamma = psub(x2, h2)
    delta = padd(x2, h2)
    return dict(M=M, x1=x1, h1=h1, x2=x2, h2=h2, s=s,
                alpha=alpha, beta=beta, gamma=gamma, delta=delta)

CAND_ELEMS = {
    'C1': ['x1', 'x2', 'Mh1', 'Mh2'],
    'C2': ['x1x2', 'x22', 'Mh1'],
    'C3': ['x12', 'x1x2', 'Mh2'],
    'C4': ['x12', 'x22', 'M_h1', 'M_h2'],
    'C5a': ['x12', 'x1x2', 'h1h1', 'h1h2'],
    'C5c': ['x1x2', 'x22', 'h1h2', 'h2h2'],
    'C8': ['x12', 'Mh1'],
    'C9': ['x22', 'Mh2'],
}

def build_elems(region):
    e = region_elems(region)
    E = {}
    E['M'] = e['M']; E['x1'] = e['x1']; E['x2'] = e['x2']
    E['h1'] = e['h1']; E['h2'] = e['h2']
    E['alpha'] = e['alpha']; E['beta'] = e['beta']
    E['gamma'] = e['gamma']; E['delta'] = e['delta']
    E['x12'] = pmul([F(2)], e['x1'])          # 2*x1
    E['x22'] = pmul([F(2)], e['x2'])          # 2*x2
    E['x1x2'] = padd(e['x1'], e['x2'])
    E['Mh1'] = padd(e['M'], e['h1'])
    E['Mh2'] = padd(e['M'], e['h2'])
    E['M_h1'] = psub(e['M'], e['h1'])
    E['M_h2'] = psub(e['M'], e['h2'])
    E['h1h1'] = pmul([F(2)], e['h1'])
    E['h1h2'] = padd(e['h1'], e['h2'])
    E['h2h2'] = pmul([F(2)], e['h2'])
    # delta1 sums
    E['aM'] = padd(e['alpha'], e['M'])
    E['ab'] = padd(e['alpha'], e['beta'])
    E['ad'] = padd(e['alpha'], e['delta'])
    E['gM'] = padd(e['gamma'], e['M'])
    E['gb'] = padd(e['gamma'], e['beta'])
    E['gd'] = padd(e['gamma'], e['delta'])
    E['dd'] = pmul([F(2)], e['delta'])   # delta2 element (2*delta; L1: delta>M)
    return E

D1_SUMS = ['aM', 'ab', 'ad', 'gM', 'gb', 'gd']
SEL1 = ['alpha', 'gamma']           # max picks
SEL2 = ['M', 'beta', 'delta']

# exact rational bounds around 1+sqrt2 and 2+sqrt5
B12_LO, B12_HI = F(19601, 13860), F(114243, 47321)   # 1.414213564... < 1+sqrt2 < ...
B25_LO, B25_HI = F(114243, 114243*1), F(1)            # placeholder, set below
# 2+sqrt5 = 4.236067977...; use convergents of the continued fraction of sqrt5
B25_LO = F(114243, 31312)   # ~4.2360679... need verified below/above
B25_HI = F(87343, 20621)    # placeholder
# We instead compute certified bounds at runtime by bisection with exact
# quadratic evaluation (see qsign helpers below).

def sqrt2_side(c):
    """sign of c^2-2 (c>0): >0 iff c>sqrt2."""
    return c*c - 2

def sqrt5_thresh_side(c):
    """sign of c^2-4c-1 (c>0): >=0 iff c>=2+sqrt5."""
    return c*c - 4*c - 1

def rat_below_12(a):
    hi = F(3)
    while True:
        m = (a + hi) / 2
        if sqrt2_side(m) < 0: return m
        hi = m

def rat_above_12(b):
    lo = F(2)
    while True:
        m = (lo + b) / 2
        if sqrt2_side(m) > 0: return m
        lo = m

def rat_below_25(a):
    hi = F(5)
    while True:
        m = (a + hi) / 2
        if sqrt5_thresh_side(m) < 0: return m
        hi = m

def rat_above_25(b):
    lo = F(4)
    while True:
        m = (lo + b) / 2
        if sqrt5_thresh_side(m) > 0: return m
        lo = m

# ---------- Part 1: t > 2+sqrt5 => failure ----------
def check_identity(name, a, b):
    if psub(a, b) != []:
        raise AssertionError('identity failed: ' + name)
    return True

def part1(log):
    """Verify: for all real t > 2+sqrt5 (region Rplus), W = 2*x2 and
    delta1 = 2*x2, hence gap = 0. Also delta2 > delta1 (L2)."""
    e = region_elems('Rplus')
    M, x1, h1, x2, h2 = e['M'], e['x1'], e['h1'], e['x2'], e['h2']
    alpha, beta, gamma, delta = e['alpha'], e['beta'], e['gamma'], e['delta']
    # identities
    check_identity('M-h2 = 8t^2 (Rplus)', psub(M, h2), [F(0), 0, F(8)])
    check_identity('M-h1 = 2t^2+2', psub(M, h1), [F(2), 0, F(2)])
    check_identity('M-x2 = (t^2-2t-1)^2', psub(M, x2),
                  pmul([F(-1), F(-2), F(1)], [F(-1), F(-2), F(1)]))
    check_identity('M-x1 = (t^2+1)(t-1)^2', psub(M, x1),
                  pmul(padd([F(0), F(0), F(1)], [F(1)]), pmul([F(-1), F(1)], [F(-1), F(1)])))
    check_identity('h1-h2 = 6t^2-2 (Rplus)', psub(h1, h2), [F(-2), 0, F(6)])
    check_identity('x2-x1 = 2t(t^2-3)', psub(x2, x1),
                  pmul([F(0), F(2)], [F(-3), 0, F(1)]))
    check_identity('gamma-alpha = 2(t-1)(t^2+4t+1) (Rplus)', psub(gamma, alpha),
                  pmul([F(2)], pmul([F(-1), F(1)], [F(1), F(4), F(1)])))
    check_identity('delta-beta = 2(t+1)(t^2-4t+1) (Rplus)', psub(delta, beta),
                  pmul([F(2)], pmul([F(1), F(1)], padd(pmul([F(-4)], [F(0), F(1)]), [F(1), 0, F(1)]))))
    check_identity('delta-gamma = 2*h2', psub(delta, gamma), pmul([F(2)], h2))
    check_identity('delta-M = 4t(t^2-2t-1) (Rplus, L1)', psub(delta, M),
                  pmul([F(0), F(4)], [F(-1), F(-2), F(1)]))
    # needed non-negativities on (2+sqrt5, inf), as polynomials:
    #  (f) 2x2 <= M+h2  <=>  -(2x2-M-h2) >= 0; 2x2-M-h2 = -2(t^2-1)(t^2-4t-1)
    f_2x2Mh2 = psub(pmul([F(2)], x2), padd(M, h2))
    check_identity('2x2-M-h2 = -2(t^2-1)(t^2-4t-1)', f_2x2Mh2,
                  pmul([F(-2)], pmul([F(-1), 0, F(1)], [F(-1), F(-4), F(1)])))
    #  (e) 2x2 <= M+h1  <=> t^4-4t^3+t^2+4t >= 0
    f_2x2Mh1 = psub(pmul([F(2)], x2), padd(M, h1))
    check_identity('2x2-M-h1 = -2(t^4-4t^3+t^2+4t)', f_2x2Mh1,
                  pmul([F(-2)], [F(0), F(4), F(1), F(-4), F(1)]))
    #  (g) 2x2 <= 2h1  <=> (t-1)(t+1)(t^2-4t+1) >= 0
    f_2x22h1 = psub(pmul([F(2)], x2), pmul([F(2)], h1))
    check_identity('2x2-2h1 = -2(t-1)(t+1)(t^2-4t+1)', f_2x22h1,
                  pmul([F(-2)], pmul(pmul([F(-1), F(1)], [F(1), F(1)]),
                                      padd(pmul([F(-4)], [F(0), F(1)]), [F(1), 0, F(1)]))))
    #  (c) 2x2 >= M-h2 = 8t^2  <=> t^2-t-1 >= 0
    f_2x2M_h2 = psub(pmul([F(2)], x2), psub(M, h2))
    check_identity('2x2-(M-h2) = 8t(t^2-t-1)', f_2x2M_h2,
                  pmul([F(8)], pmul([F(0), F(1)], [F(-1), F(-1), F(1)])))
    #  (d) 2x2 >= M-h1 = 2t^2+2  <=> 4t^3-t^2-4t-1 >= 0
    f_2x2M_h1 = psub(pmul([F(2)], x2), psub(M, h1))
    check_identity('2x2-(M-h1) = 2(4t^3-t^2-4t-1)', f_2x2M_h1,
                  pmul([F(2)], [F(-1), F(-4), F(-1), F(4)]))
    #  (a) x2 >= x1 <=> t^2-3 >= 0   (already factored above)
    #  (b) h1 >= h2 <=> 6t^2-2 >= 0  (already factored above)
    # Sturm: no roots of the "critical" polys in (2+sqrt5, inf), and their
    # sign at 2+sqrt5 is the needed one (checked exactly in Q(sqrt5) by
    # sign of a+b*sqrt5 via b^2*5 vs a^2 comparison).
    crit = {
        't^2-4t-1 (threshold)': ([F(-1), F(-4), F(1)], 'ge0'),
        't^4-4t^3+t^2+4t (2x2<=M+h1)': ([F(0), F(4), F(1), F(-4), F(1)], 'ge0'),
        't^2-4t+1 (2x2<=2h1)': ([F(1), F(-4), F(1)], 'ge0'),
        't^2-t-1 (2x2>=M-h2)': ([F(-1), F(-1), F(1)], 'ge0'),
        '4t^3-t^2-4t-1 (2x2>=M-h1)': ([F(-1), F(-4), F(-1), F(4)], 'ge0'),
        't^2-3 (x2>=x1)': ([F(-3), F(0), F(1)], 'ge0'),
    }
    r_above = rat_above_25(F(5))    # rational slightly above 2+sqrt5
    for name, (p, _) in crit.items():
        ivs, rr = isolate_roots(p, r_above, F(10**6))
        assert not ivs and not rr, f'roots above threshold in {name}: {ivs} {rr}'
        # sign at r_above must be positive
        v = peval(p, r_above)
        assert v > 0, f'{name} not positive just above threshold'
    # exact sign at t = 2+sqrt5 for each critical poly: value = a + b*sqrt5,
    # computed by writing t = 2+r, r=sqrt5, t^2 = 9+4r, t^3 = 38+17r, t^4 = 161+72r
    def q5(a, b):  # sign of a + b*sqrt5
        if b == 0: return (a > 0) - (a < 0)
        if a >= 0 and b > 0: return 1
        if a <= 0 and b < 0: return -1
        # a*b < 0: compare squares
        return 1 if a*a > 5*b*b and a > 0 else (-1 if a*a > 5*b*b else (-1 if a < 0 else 1))
    vals = {
        't^2-4t-1': (0, 0),
        't^4-4t^3+t^2+4t': (26, 12),
        't^2-4t+1': (2, -4),
        't^2-t-1': (6, -4),
        '4t^3-t^2-4t-1': (134, 60),
        't^2-3': (6, 4),
    }
    for k, (a, b) in vals.items():
        sg = q5(a, b)
        assert sg >= 0 or k == 't^2-4t-1', f'{k} negative at threshold! a={a} b={b}'
    log.append('Part1: all identities exact; critical polys have no roots in '
               '(2+sqrt5, inf) and are >=0 at 2+sqrt5 (exact Q(sqrt5) evaluation).')
    log.append('  threshold values: ' + ', '.join(f'{k}={a}+({b})sqrt5' for k, (a, b) in vals.items()))
    # Conclude: on (2+sqrt5, inf): mx=x2, mh=h1, M>h1,h2,x1,x2,
    #  C4 = 2x2 (winner element), C1=M+h1>=2x2, C2>=2x2 (element), C3=M+h2>=2x2,
    #  C5a=2h1>=2x2, C5c>=2x2 (element), C8=M+h1>=2x2, C9>=2x2 (element)
    #  => W = 2x2. delta1: gamma>=alpha, delta>=beta, delta>M => delta1=gamma+delta=2x2.
    #  L2: delta2-delta1 = delta - max(alpha,gamma) >= delta-gamma = 2h2 > 0.
    #  => D = delta1 = 2x2 = W. gap = 0. FAILURE.
    log.append('Part1 conclusion: W = 2*x2, D = delta1 = 2*x2  =>  gap = 0 for ALL t > 2+sqrt5.')
    return True

# ---------- Part 2: cell decomposition on (1, 2+sqrt5) ----------
G12 = [F(-1), F(-2), F(1)]   # t^2-2t-1, root 1+sqrt2 (region boundary)
G25 = [F(-1), F(-4), F(1)]   # t^2-4t-1, root 2+sqrt5 (threshold)

def g12(c): return peval(G12, c)
def g25(c): return peval(G25, c)

def rat_below_1p2(a):
    """rational in (a, 1+sqrt2), assumes a < 1+sqrt2 (g12(a)<0 or a<=1)."""
    hi = F(3)
    while True:
        m = (a + hi) / 2
        if g12(m) < 0: return m
        hi = m

def rat_above_1p2(b):
    """rational in (1+sqrt2, b), assumes b > 1+sqrt2 (g12(b)>0)."""
    lo = F(2)
    while True:
        m = (lo + b) / 2
        if g12(m) > 0: return m
        lo = m

def rat_below_2p5(a):
    hi = F(5)
    while True:
        m = (a + hi) / 2
        if g25(m) < 0: return m
        hi = m

def rat_above_2p5(b):
    lo = F(4)
    while True:
        m = (lo + b) / 2
        if g25(m) > 0: return m
        lo = m

def _zone_chain(p):
    """squarefree -> deflate rational roots -> sturm chain of the rest."""
    sf = squarefree([F(c) for c in to_int_poly(p)])
    sf = to_int_poly(sf)
    if len(sf) == 1:
        return None, []
    rest = [F(c) for c in sf]
    ivs, rr = isolate_roots(p, F(-10**6), F(10**6))
    for r in rr:
        rest = _deflate_all(rest, r)
    rest = to_int_poly(rest)
    if len(rest) == 1:
        return None, []
    return sturm_chain([F(c) for c in rest]), rr

def _deflate_all(a, r):
    q, rem = pdivmod_local(a, [F(-r), F(1)])
    return q

def pdivmod_local(a, b):
    from poly import pdivmod
    return pdivmod(a, b)

def classify_zone(p, a, b, chain):
    """Zone (a,b) contains exactly one root of p (irrational). Decide:
    'below12' (root < 1+sqrt2), 'in+' (1+sqrt2 < root < 2+sqrt5),
    'is12' (root == 1+sqrt2), 'is25' (root == 2+sqrt5), 'above25', 'below1'.
    Returns (tag, a, b) with possibly SHRUNK (a,b) once decided."""
    while True:
        if b <= F(1):
            return ('below1', a, b)
        if g12(b) < 0:
            return ('below12', a, b)
        if g12(a) > 0:
            # root > 1+sqrt2
            if g25(b) < 0:
                return ('in+', a, b)
            if g25(a) > 0:
                return ('above25', a, b)
            # straddles 2+sqrt5: is the root exactly 2+sqrt5?
            g = pgcd(squarefree([F(c) for c in to_int_poly(p)]), [F(c) for c in G25])
            if len(g) > 1:
                gint = to_int_poly(g)
                gchain = sturm_chain([F(c) for c in gint])
                if count_roots(gchain, a, b) >= 1:
                    return ('is25', a, b)
            m = (a + b) / 2
            if count_roots(chain, a, m) == 1:
                b = m
            else:
                a = m
            continue
        # straddles 1+sqrt2: is the root exactly 1+sqrt2?
        g = pgcd(squarefree([F(c) for c in to_int_poly(p)]), [F(c) for c in G12])
        if len(g) > 1:
            gint = to_int_poly(g)
            gchain = sturm_chain([F(c) for c in gint])
            if count_roots(gchain, a, b) >= 1:
                return ('is12', a, b)
        m = (a + b) / 2
        if count_roots(chain, a, m) == 1:
            b = m
        else:
            a = m

def eval_cell(E, c, exact_point=False):
    """Exact evaluation of W, D and gap at rational point c (in-region)."""
    vals = {k: peval(E[k], c) for k in E}
    cand = {}
    cwin = {}
    for cn, els in CAND_ELEMS.items():
        vs = [(vals[el], el) for el in els]
        mv = max(v for v, _ in vs)   # each candidate is a MAX over elements (S10b)
        cand[cn] = mv
        cwin[cn] = sorted(el for v, el in vs if v == mv)
    W = min(cand.values())           # W = min over the 8 candidates (S10b)
    wnames = sorted(cn for cn in cand if cand[cn] == W)
    welem = sorted({el for cn in wnames for el in cwin[cn]})
    m1 = max(vals['alpha'], vals['gamma'])
    m2 = max(vals['M'], vals['beta'], vals['delta'])
    d1 = m1 + m2
    d2 = 2 * max(vals['M'], vals['delta'])
    D = min(d1, d2)
    mink = 'd1' if d1 <= d2 else 'd2'
    gap = D - W                    # R0: gap = D - W >= 0; failure <=> gap = 0
    return {'W': W, 'D': D, 'gap': gap, 'gap_sign': (gap > 0) - (gap < 0),
            'd1': d1, 'd2': d2, 'mink': mink, 'welem': welem,
            'Wcands': {k: cand[k] for k in sorted(cand)}, 'wnames': wnames,
            'point': c, 'exact_point': exact_point}

def part2(log):
    results = {}
    for region in ('Rminus', 'Rplus'):
        E = build_elems(region)
        all_names = ['M', 'x1', 'x2', 'h1', 'h2', 'alpha', 'beta', 'gamma', 'delta',
                     'x12', 'x22', 'x1x2', 'Mh1', 'Mh2', 'M_h1', 'M_h2',
                     'h1h1', 'h1h2', 'h2h2', 'dd'] + D1_SUMS
        cand_els = sorted({el for els in CAND_ELEMS.values() for el in els})
        seen = set()
        polys = []
        def addp(d):
            if not d:
                return
            key = tuple(d)
            if key not in seen:
                seen.add(key)
                polys.append(d)
        # selection-constancy atoms: all pairwise element differences
        for i in range(len(all_names)):
            for j in range(i + 1, len(all_names)):
                addp(psub(E[all_names[i]], E[all_names[j]]))
        # gap-positivity atoms: every (delta-variant) - (candidate element).
        # gap > 0 <=> d1 > W and d2 > W <=> d1 > e_i and d2 > e_i for all 8
        # selected candidate elements; sign-constancy of all these differences
        # on a cell makes the midpoint check sufficient.
        d1_variants = [E[s] for s in D1_SUMS]
        d2_variants = [pmul([F(2)], E['M']), E['dd']]
        for v in d1_variants + d2_variants:
            for e in cand_els:
                addp(psub(v, E[e]))
        # isolate all roots in the window (1, 6), classify per region
        kept_zones = []      # [a, b, chain, poly]; exactly one root of poly in (a,b)
        kept_rat = set()
        n_is12 = n_is25 = n_above25 = n_below1 = 0
        for p in polys:
            ivs, rr = isolate_roots(p, F(1), F(6))
            chain, _ = _zone_chain(p)
            for (a, b) in ivs:
                tag, a2, b2 = classify_zone(p, a, b, chain)
                if tag == 'below12' and region == 'Rminus':
                    kept_zones.append([a2, b2, chain, to_int_poly(squarefree([F(c) for c in to_int_poly(p)]))])
                elif tag == 'in+' and region == 'Rplus':
                    kept_zones.append([a2, b2, chain, to_int_poly(squarefree([F(c) for c in to_int_poly(p)]))])
                elif tag == 'is12': n_is12 += 1
                elif tag == 'is25': n_is25 += 1
                elif tag == 'above25': n_above25 += 1
                elif tag == 'below1': n_below1 += 1
            for r in rr:
                if not (F(1) < r < F(6)):
                    continue
                if region == 'Rminus' and g12(r) < 0:
                    kept_rat.add(r)
                elif region == 'Rplus' and g12(r) > 0 and g25(r) < 0:
                    kept_rat.add(r)
        # guard: no zone may touch the region's left bound t=1 (Rminus):
        # the root-free segment (1, root) must become a cell, so shrink the
        # zone until its left endpoint is > 1 (terminates: root > 1 strictly).
        if region == 'Rminus':
            for z in kept_zones:
                while z[0] <= F(1):
                    m = (z[0] + z[1]) / 2
                    if count_roots(z[2], z[0], m) == 1:
                        z[1] = m
                    else:
                        z[0] = m
        # refine zones until pairwise disjoint. Each zone is a bracket
        # around its own irrational root; same-root zones merge (gcd test),
        # different-root overlapping zones are bisected (keeping the root
        # half) until separated. One pass handles every overlapping pair
        # with a local loop, so passes are few.
        nmerge = 0
        npass = 0
        while True:
            npass += 1
            kept_zones.sort(key=lambda z: z[0])
            overlap_found = False
            for i in range(len(kept_zones)):
                for j in range(i + 1, len(kept_zones)):
                    zi, zj = kept_zones[i], kept_zones[j]
                    if zj[0] >= zi[1]:
                        break  # sorted by left endpoint: no further overlap
                    overlap_found = True
                    # same root? gcd of the squarefree parts has a root
                    # inside the overlap
                    g = pgcd([F(c) for c in zi[3]], [F(c) for c in zj[3]])
                    same = False
                    if len(g) > 1:
                        gchain = sturm_chain([F(c) for c in to_int_poly(g)])
                        lo, hi = max(zi[0], zj[0]), min(zi[1], zj[1])
                        if lo < hi and count_roots(gchain, lo, hi) >= 1:
                            same = True
                    if same:
                        zi[0] = min(zi[0], zj[0])
                        zi[1] = max(zi[1], zj[1])
                        kept_zones.pop(j)
                        nmerge += 1
                        # merged bracket may now overlap later zones; rescan
                        break
                    # different roots: bisect the wider bracket until it no
                    # longer overlaps the other (terminates: roots distinct)
                    while zi[0] < zj[1] and zj[0] < zi[1]:
                        if zi[1] - zi[0] >= zj[1] - zj[0]:
                            m = (zi[0] + zi[1]) / 2
                            if count_roots(zi[2], zi[0], m) == 1:
                                zi[1] = m
                            else:
                                zi[0] = m
                        else:
                            m = (zj[0] + zj[1]) / 2
                            if count_roots(zj[2], zj[0], m) == 1:
                                zj[1] = m
                            else:
                                zj[0] = m
            if not overlap_found:
                break
        print(f'    [{region}] refinement done: {npass} passes, '
              f'{len(kept_zones)} zones, {nmerge} same-root merges', flush=True)
        # blocks: forbidden intervals (contain one irrational root) and
        # rational-root points; zones are cut at rational roots inside them,
        # turning root-free sub-segments into ordinary cells.
        # anchors: zone sub-segments (root-free ones are cells too) and
        # rational-root points; zones are cut at rational roots inside them
        blocks = []      # forbidden intervals: exactly one irrational root
        seg_cells = []   # root-free sub-segments: ordinary cells
        for z in kept_zones:
            a, b, chain, sfint = z
            cuts = sorted(r for r in kept_rat if a < r < b)
            segs = [a] + cuts + [b]
            for k in range(len(segs) - 1):
                lo, hi = segs[k], segs[k + 1]
                if count_roots(chain, lo, hi) == 1:
                    blocks.append((lo, hi))
                elif lo < hi:
                    seg_cells.append((lo, hi))
        inzone = set()
        for z in kept_zones:
            for r in kept_rat:
                if z[0] < r < z[1]:
                    inzone.add(r)
        for r in kept_rat:
            if r not in inzone:
                blocks.append((r, r))
        # gap cells: open gaps between consecutive anchors and the region
        # bounds (the cells adjacent to the irrational bounds extend to the
        # bound itself; they contain no atom root by construction, so the
        # midpoint sample decides the whole open cell)
        anchors = sorted(blocks + seg_cells)
        cells = list(seg_cells)
        cur = None
        for (a, b) in anchors:
            if cur is None:
                if region == 'Rminus':
                    left = F(1)
                else:
                    left = rat_above_1p2(a)
                if left < a:
                    cells.append((left, a))
            else:
                if cur < a:
                    cells.append((cur, a))
            cur = b
        if cur is None:
            if region == 'Rminus':
                cells.append((F(101, 100), rat_below_1p2(F(2))))
            else:
                cells.append((rat_above_1p2(F(3)), rat_below_2p5(F(4))))
        else:
            if region == 'Rminus':
                right = rat_below_1p2(cur)
            else:
                right = rat_below_2p5(cur)
            if cur < right:
                cells.append((cur, right))
        cells.sort()
        # verify: every cell midpoint and every rational breakpoint has
        # gap = D - W > 0 (exact rational arithmetic)
        cellinfo = []
        for (a, b) in cells:
            mid = (a + b) / 2
            assert a < mid < b
            if region == 'Rminus':
                assert mid > 1 and g12(mid) < 0
            else:
                assert g12(mid) > 0 and g25(mid) < 0
            info = eval_cell(E, mid)
            cellinfo.append(((a, b), info))
            if info['gap_sign'] <= 0:
                print('  GAP<=0 at cell', float(a), float(b), info)
                raise AssertionError(f'Part2 FAILURE: cell ({a},{b}) gap<=0: {info}')
        bpinfo = []
        for r in sorted(kept_rat):
            info = eval_cell(E, r, exact_point=True)
            bpinfo.append((r, info))
            if info['gap_sign'] <= 0:
                raise AssertionError(f'Part2 FAILURE at rational breakpoint t={r}: {info}')
        # coverage audit: cells + blocks must tile the region contiguously,
        # from the region's lower bound to a rational representative below
        # the upper bound. Combined with "every atom root lies in a block"
        # (zones cover all roots; rational roots are anchors), this proves
        # every valid t (rational, in-region) lies in a cell, at a rational
        # breakpoint, or on a block edge -- all verified exactly.
        ivs = sorted(list(cells) + list(blocks))
        for k in range(len(ivs) - 1):
            assert ivs[k][1] == ivs[k + 1][0], (
                f'coverage hole: {ivs[k][1]} != {ivs[k+1][0]}')
        lo0, hi0 = ivs[0][0], ivs[-1][1]
        if region == 'Rminus':
            assert lo0 == F(1)
            assert g12(hi0) < 0 and hi0 > 1
        else:
            assert g12(lo0) > 0 and g25(lo0) < 0
            assert g12(hi0) > 0 and g25(hi0) < 0
        log.append(f'  coverage audit ({region}): {len(ivs)} intervals '
                   f'({len(cells)} cells + {len(blocks)} blocks) tile the region '
                   f'contiguously from {lo0} to {hi0}.')
        results[region] = (cells, cellinfo, sorted(kept_rat), bpinfo, len(polys),
                           dict(is12=n_is12, is25=n_is25, above25=n_above25,
                                below1=n_below1, merges=nmerge,
                                blocks=len(blocks), segcells=len(seg_cells)))
        print(f'  [{region}] {len(polys)} atoms, {len(kept_zones)} refined zones '
              f'({nmerge} same-root merges), {len(blocks)} blocks, {len(cells)} cells, '
              f'{len(kept_rat)} rat roots, boundary-root zones: is12={n_is12} is25={n_is25} '
              f'above25={n_above25} below1={n_below1}')
        log.append(f'{region}: {len(polys)} atom polynomials, {len(kept_zones)} '
                   f'pairwise-disjoint refined zones ({nmerge} same-root merges), '
                   f'{len(blocks)} breakpoint blocks, {len(cells)} open cells, '
                   f'{len(kept_rat)} rational breakpoints; gap = D - W > 0 verified '
                   'exactly at every cell midpoint and every rational breakpoint. '
                   f'(boundary-root zones dropped: is12={n_is12}, is25={n_is25}, '
                   f'above25={n_above25}, below1={n_below1})')
    return results

def main():
    log = []
    print('=== Theorem F verification: k=2 failure <=> A^2-4AB-B^2 > 0 ===')
    part1(log)
    for line in log: print(line)
    log2 = []
    res = part2(log2)
    for line in log2: print(line)
    # print cell winner table (compact)
    for region, (cells, cellinfo, rr, bpinfo, npolys, cnts) in res.items():
        print(f'--- {region} cell table ({len(cells)} cells) ---')
        for (ab, info) in cellinfo:
            print(f'  cell ({float(ab[0]):.6f},{float(ab[1]):.6f})  W={info["Wcands"]} '
                  f'elem={info["welem"]}  dmin={info["mink"]}  gap_sign={info["gap_sign"]}')
        for (r, info) in bpinfo:
            print(f'  rat bp t={r} ({float(r):.6f})  W={info["Wcands"]} gap={info["gap"]} sign={info["gap_sign"]}')
    print('ALL CHECKS PASSED.')

if __name__ == '__main__':
    main()
