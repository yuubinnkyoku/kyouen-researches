"""D2 universal verification (k=2 classes) via univariate reduction + Sturm.

Setup (from the 2100z kit, k=2 classes m = p^2 u, p = A^2+B^2 prime, t=A/B>1):
all rotated coordinates equal (poly in t) * u * B^4 with
  M     = (t^2+1)^2
  alpha = (t^2+1)(-t^2+2t+1)
  beta  = (t^2+1)(t^2+2t-1)
  x2    = 4t^3-4t
  s     = t^4-6t^2+1            (signed; s<0 iff 1<t<1+sqrt2)
Region Rminus (1 < t < 1+sqrt2): gamma = x2+s, delta = x2-s
Region Rplus  (t > 1+sqrt2):    gamma = x2-s, delta = x2+s
  d1 = max(alpha,gamma) + max(M,beta,delta)   (6 sums)
  d2 = 2*max(M,delta)                          (lemma L1: on each region delta>M)
Points: a+ = (-M,M), a- = (M,-M), 1a = (alpha,beta), 1b = (beta,alpha),
        1a-,1b- their negatives, 2a = (gamma,delta), 2b = (delta,gamma),
        2a-,2b- their negatives.
Claims (for all real t in the region):
  (A) every 5-subset S of the 10 points: span(S) >= min(d1,d2)
  (B) span(W1) <= d1 with W1 = {a+,1a,1b-,2a,2b-}
      span(W2) <= d2 with W2 = {a+,a-,2a,2b,2b-}
Method: exact Sturm root isolation of all atom polynomials
(coord_p - coord_q - X for ordered pairs, 2 axes, X in 8 variants), rational
sampling of every sign-constant cell, exact evaluation at rational roots.
Valid classes have rational t, so irrational breakpoints only need one
rational sample on each side. All arithmetic in exact Fractions.

L1 (delta > M on each region) is proven analytically here:
  Rminus: delta - M = -2(t^2-1)(t^2-2t-1) > 0 for 1 < t < 1+sqrt2
  Rplus : delta - M =  4t(t^2-2t-1)     > 0 for t > 1+sqrt2
(t^2-2t-1 has roots 1+-sqrt2; machine-checked by coefficient comparison.)
"""
import sys
import os
import time
from fractions import Fraction
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from poly import (padd, psub, pmul, pneg, peval, isolate_roots, to_int_poly,
                  squarefree, sturm_chain, count_roots, pgcd, cauchy_bound)

F = Fraction
NAMES = ['a+', 'a-', '1a', '1b', '1a-', '1b-', '2a', '2b', '2a-', '2b-']


def region_data(region):
    t2 = [F(0), F(0), F(1)]
    one = [F(1)]
    M = pmul(padd(t2, one), padd(t2, one))
    alpha = pmul(padd(t2, one), [F(1), F(2), F(-1)])    # (t^2+1)(-t^2+2t+1) = x1-h1 scale
    beta = pmul(padd(t2, one), [F(-1), F(2), F(1)])     # (t^2+1)(t^2+2t-1)  = x1+h1 scale
    x2 = [F(0), F(-4), F(0), F(4)]
    s = [F(1), F(0), F(-6), F(0), F(1)]
    if region == 'Rminus':
        gamma = padd(x2, s)
        delta = psub(x2, s)
    elif region == 'Rplus':
        gamma = psub(x2, s)
        delta = padd(x2, s)
    else:
        raise ValueError(region)
    pts = {
        'a+': (pneg(M), M),
        'a-': (M, pneg(M)),
        '1a': (alpha, beta),
        '1b': (beta, alpha),
        '1a-': (pneg(alpha), pneg(beta)),
        '1b-': (pneg(beta), pneg(alpha)),
        '2a': (gamma, delta),
        '2b': (delta, gamma),
        '2a-': (pneg(gamma), pneg(delta)),
        '2b-': (pneg(delta), pneg(gamma)),
    }
    sums = [padd(alpha, M), padd(alpha, beta), padd(alpha, delta),
            padd(gamma, M), padd(gamma, beta), padd(gamma, delta)]
    two_delta = pmul([F(2)], delta)
    two_M = pmul([F(2)], M)
    return pts, sums, two_delta, two_M, dict(M=M, alpha=alpha, beta=beta,
                                             gamma=gamma, delta=delta, x2=x2, s=s)


def build_atoms(region):
    """Atom polynomials (Fractions): key (p,q,axis,xi) -> coord_p - coord_q - X.
    xi in 0..5: the six d1 sums; xi=6: 2*delta; xi=7: 2*M."""
    pts, sums, two_delta, two_M, _ = region_data(region)
    Xs = sums + [two_delta, two_M]
    atoms = {}
    for p in NAMES:
        for q in NAMES:
            if p == q:
                continue
            for axis in (0, 1):
                diff = psub(pts[p][axis], pts[q][axis])
                for xi in range(8):
                    atoms[(p, q, axis, xi)] = psub(diff, Xs[xi])
    return atoms


def check_L1_factorizations():
    """Machine-check the analytic L1 factorizations."""
    ok = {}
    for region in ('Rminus', 'Rplus'):
        _, _, _, _, ex = region_data(region)
        L1 = psub(ex['delta'], ex['M'])
        if region == 'Rminus':
            # delta - M = -2(t^2-1)(t^2-2t-1)
            target = pmul([F(-2)], pmul([F(-1), F(0), F(1)], [F(-1), F(-2), F(1)]))
        else:
            # delta - M = 4t(t^2-2t-1)
            target = pmul([F(0), F(4)], [F(-1), F(-2), F(1)])
        ok[region] = (psub(L1, target) == [])
    return ok


G_POLY = [F(-1), F(-2), F(1)]   # t^2 - 2t - 1, roots 1 +- sqrt2


def gsign(c):
    """Sign of t^2-2t-1 at rational c: <0 iff c < 1+sqrt2 (for c > 1)."""
    return peval(G_POLY, c)


def rat_below(a):
    """Rational c with a < c < 1+sqrt2 (assumes a < 1+sqrt2)."""
    hi = F(3)   # g(3) = 2 > 0
    while True:
        m = (a + hi) / 2
        if gsign(m) < 0:
            return m
        hi = m


def rat_above(b):
    """Rational c with 1+sqrt2 < c < b (assumes b > 1+sqrt2)."""
    lo = F(2)   # g(2) = -1 < 0
    while True:
        m = (lo + b) / 2
        if gsign(m) > 0:
            return m
        lo = m


def shrink_interval(chain, a, b, width, rat, lo, hi):
    """Refine isolating interval (a,b) (exactly one root w.r.t. chain, which
    counts distinct roots of the ORIGINAL poly; interval contains no root of
    that poly other than the isolated one) to width, keeping endpoints > lo,
    < hi, and not equal to any rational root in `rat` (a set)."""
    while b - a > width:
        m = (a + b) / 2
        if count_roots(chain, a, m) == 1:
            b = m
        else:
            a = m
    if a <= lo or a in rat:
        l_, h_ = a, b
        while l_ <= lo or l_ in rat:
            m = (l_ + h_) / 2
            if count_roots(chain, m, h_) == 1:
                l_ = m
            else:
                h_ = m
        a = l_
    if b >= hi or b in rat:
        l_, h_ = a, b
        while h_ >= hi or h_ in rat:
            m = (l_ + h_) / 2
            if count_roots(chain, l_, m) == 1:
                h_ = m
            else:
                l_ = m
        b = h_
    return a, b


def cluster_roots(polys, lo, hi, verbose=True):
    """Decompose (lo, hi) w.r.t. all roots of all (int) polys.
    Returns (zones, rat_roots): zones = sorted list of (l, r) rational
    intervals, pairwise STRICTLY disjoint, strictly disjoint from the
    rational roots, with l > lo and r < hi, each containing EXACTLY ONE
    distinct root (possibly shared by several polys). rat_roots = sorted
    exact rational roots in (lo, hi). Then the open gaps between
    lo / zones / rat_roots / hi are sign-constant cells, and their midpoints
    plus the rational roots themselves cover every cell reachable by valid
    (rational) t."""
    irr = []   # (int poly tuple, l, r)
    rat = set()
    for ip in polys:
        ivs, rrs = isolate_roots(ip, lo, hi)
        rat.update(rrs)
        for (l, r) in ivs:
            irr.append((tuple(ip), l, r))
    if verbose:
        print(f'    raw: {len(irr)} irrational intervals, {len(rat)} rational roots')
    width = F(1, 64)
    chains = {}
    for it in range(60):
        new_irr = []
        for (pt, l, r) in irr:
            if pt not in chains:
                chains[pt] = sturm_chain([F(c) for c in pt])
            new_irr.append((pt,) + shrink_interval(chains[pt], l, r, width, rat, lo, hi))
        irr = new_irr
        # union-find over intervals sharing the same root (gcd-verified)
        n = len(irr)
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        items = sorted((l, r, i) for i, (pt, l, r) in enumerate(irr))
        for k in range(len(items) - 1):
            l1, r1, i1 = items[k]
            l2, r2, i2 = items[k + 1]
            if l2 < r1:  # strict overlap
                p1 = [F(c) for c in irr[i1][0]]
                p2 = [F(c) for c in irr[i2][0]]
                g = pgcd(squarefree(p1), squarefree(p2))
                same = False
                if len(g) > 1:
                    gchain = sturm_chain([F(c) for c in to_int_poly(g)])
                    if count_roots(gchain, max(l1, l2), min(r1, r2)) >= 1:
                        same = True
                if same:
                    parent[find(i1)] = find(i2)
        clusters = {}
        for i, (pt, l, r) in enumerate(irr):
            c = find(i)
            zl, zr = clusters.get(c, (l, r))
            clusters[c] = (min(zl, l), max(zr, r))
        zones = sorted(clusters.values())
        # ---- validation ----
        valid = True
        # strict pairwise disjointness
        for k in range(len(zones) - 1):
            if not zones[k][1] < zones[k + 1][0]:
                valid = False
        # strict disjointness from rational roots (closed zone)
        for (zl, zr) in zones:
            for rr in rat:
                if zl <= rr <= zr:
                    valid = False
        # boundary separation
        if zones:
            if not zones[0][0] > lo or not zones[-1][1] < hi:
                valid = False
        # each multi-member zone: every member has exactly 1 root in the zone,
        # and the gcd of all members has >= 1 root in the zone (=> all member
        # roots in the zone coincide; all intervals intersecting the zone are
        # members by zone disjointness)
        for c, (zl, zr) in clusters.items():
            members = [i for i in range(n) if find(i) == c]
            if len(members) == 1:
                continue
            allone = True
            for i in members:
                pt = irr[i][0]
                if count_roots(chains[pt], zl, zr) != 1:
                    allone = False
                    break
            gs = None
            for i in members:
                sf = squarefree([F(c2) for c2 in irr[i][0]])
                gs = sf if gs is None else pgcd(gs, sf)
            common = False
            if gs and len(gs) > 1:
                gchain = sturm_chain([F(c2) for c2 in to_int_poly(gs)])
                if count_roots(gchain, zl, zr) >= 1:
                    common = True
            if not (allone and common):
                valid = False
        if valid:
            if verbose:
                print(f'    clustered at iter {it+1}: {len(zones)} zones, '
                      f'{len(rat)} rational roots')
            zones_m = []
            for c, (zl, zr) in clusters.items():
                members = tuple(irr[i][0] for i in range(n) if find(i) == c)
                zones_m.append((zl, zr, members))
            return sorted(zones_m), sorted(rat)
        width = width / 4
    raise RuntimeError('clustering did not converge')


def classify_and_restrict(zones_m, rat_roots, region, verbose=True):
    """Restrict blocked items to the region's side of 1+sqrt2.
    Rminus keeps roots < 1+sqrt2, Rplus keeps roots > 1+sqrt2.
    A zone whose root IS 1+sqrt2 (gcd-verified) is dropped; a straddling
    zone with root != boundary is refined until g(t)=t^2-2t-1 has the same
    strict sign at both endpoints. Returns (kept_zones, kept_rat)."""
    chain_cache = {}

    def ch_of(mm):
        if mm not in chain_cache:
            chain_cache[mm] = sturm_chain([F(c) for c in mm])
        return chain_cache[mm]

    kept_zones = []
    for (zl, zr, members) in zones_m:
        sl, sr = gsign(zl), gsign(zr)
        side = None
        if sl < 0 and sr < 0:
            side = 'below'
        elif sl > 0 and sr > 0:
            side = 'above'
        else:
            # straddles the boundary: is the zone's root the boundary itself?
            h = None
            for m in members:
                sf = squarefree([F(c) for c in m])
                h = sf if h is None else pgcd(h, sf)
            h = pgcd(h, [F(c) for c in G_POLY])
            is_boundary = False
            if h and len(h) > 1:
                hchain = sturm_chain([F(c) for c in to_int_poly(h)])
                if count_roots(hchain, zl, zr) >= 1:
                    is_boundary = True
            if is_boundary:
                if verbose:
                    print(f'    boundary zone (root = 1+sqrt2) dropped: '
                          f'({float(zl):.9f},{float(zr):.9f})')
                continue
            # root != boundary: shrink member intervals until the zone's
            # bounding box lies strictly on one side of the boundary
            new_ivs = []
            for mm in members:
                ch = ch_of(mm)
                a_, b_ = zl, zr
                while b_ - a_ > F(1, 1024):
                    m_ = (a_ + b_) / 2
                    if count_roots(ch, a_, m_) == 1:
                        b_ = m_
                    else:
                        a_ = m_
                new_ivs.append([mm, a_, b_])
            while True:
                zl2 = min(iv[1] for iv in new_ivs)
                zr2 = max(iv[2] for iv in new_ivs)
                s2l, s2r = gsign(zl2), gsign(zr2)
                if s2l < 0 and s2r < 0:
                    side, zl, zr = 'below', zl2, zr2
                    break
                if s2l > 0 and s2r > 0:
                    side, zl, zr = 'above', zl2, zr2
                    break
                for iv in new_ivs:
                    ch = ch_of(iv[0])
                    m_ = (iv[1] + iv[2]) / 2
                    if count_roots(ch, iv[1], m_) == 1:
                        iv[2] = m_
                    else:
                        iv[1] = m_
        if (region == 'Rminus' and side == 'below') or \
           (region == 'Rplus' and side == 'above'):
            kept_zones.append((zl, zr))
    kept_rat = [rr for rr in rat_roots
                if (gsign(rr) < 0 if region == 'Rminus' else gsign(rr) > 0)]
    return sorted(kept_zones), sorted(kept_rat)


def verify_region(region, lo, hi, verbose=True, max_fails=20):
    """Verify claims (A),(B) for all t in the open interval (lo, hi).
    Returns (ok, fails, meta)."""
    pts, sums, two_delta, two_M, ex = region_data(region)
    atoms = build_atoms(region)
    # unique nonconstant atom polys (as int tuples) for root isolation
    uniq = {}
    for key, P in atoms.items():
        if len(P) > 1:
            uniq.setdefault(tuple(to_int_poly(P)), to_int_poly(P))
    polys = list(uniq.values())
    if verbose:
        print(f'[{region}] unique atom polys: {len(polys)}')
    W = max([cauchy_bound(ip) for ip in polys] + [F(2)])
    hi_eff = min(hi, W)
    if verbose:
        print(f'[{region}] hi_eff (Cauchy) = {hi_eff}')
    zones_m, rat_roots = cluster_roots(polys, lo, hi_eff, verbose=verbose)
    kept_zones, kept_rat = classify_and_restrict(zones_m, rat_roots, region,
                                                 verbose=verbose)
    blocked = sorted([(zl, zr) for (zl, zr) in kept_zones] +
                     [(rr, rr) for rr in kept_rat])
    samples = []
    if region == 'Rminus':
        # region = (1, 1+sqrt2): keep items below the boundary; final sample
        # strictly between the last item and the boundary
        prev = lo
        for (bl, br) in blocked:
            if prev < bl:
                samples.append((prev + bl) / 2)
            prev = max(prev, br)
        samples.append(rat_below(prev))
    else:
        # region = (1+sqrt2, hi_eff] + (hi_eff, inf): first sample strictly
        # between the boundary and the first item
        prev = None
        if blocked:
            prev = blocked[0][0]
            samples.append(rat_above(prev))
        else:
            prev = F(5, 2)   # g(5/2) = 1/4 > 0: above the boundary
            samples.append(prev)
        for (bl, br) in blocked:
            if prev < bl:
                samples.append((prev + bl) / 2)
            prev = max(prev, br)
        if prev < hi_eff:
            samples.append((prev + hi_eff) / 2)
        samples.append(hi_eff)  # > all roots; represents (last root, inf)
    check_points = samples + kept_rat
    if verbose:
        print(f'[{region}] check points: {len(check_points)} '
              f'({len(samples)} samples + {len(kept_rat)} rational roots)')
    # per-point evaluation: 5 base polys -> all coordinates and X values
    base = [ex['M'], ex['alpha'], ex['beta'], ex['gamma'], ex['delta']]
    fails = []
    nsub = 0
    for cpt in check_points:
        M, al, be, ga, de = (peval(bp, cpt) for bp in base)
        coord = {
            'a+': (-M, M), 'a-': (M, -M),
            '1a': (al, be), '1b': (be, al),
            '1a-': (-al, -be), '1b-': (-be, -al),
            '2a': (ga, de), '2b': (de, ga),
            '2a-': (-ga, -de), '2b-': (-de, -ga),
        }
        X = [al + M, al + be, al + de, ga + M, ga + be, ga + de,
             2 * de, 2 * M]

        def span_ge(S, xi):
            Xv = X[xi]
            for p in S:
                cp0, cp1 = coord[p]
                for q in S:
                    if p == q:
                        continue
                    cq0, cq1 = coord[q]
                    if cp0 - cq0 >= Xv or cp1 - cq1 >= Xv:
                        return True
            return False

        for S in combinations(NAMES, 5):
            nsub += 1
            ok1 = all(span_ge(S, xi) for xi in range(6))
            ok2 = span_ge(S, 6) and span_ge(S, 7)
            if not (ok1 or ok2):
                fails.append((S, cpt, 'domination'))
                if len(fails) >= max_fails:
                    return False, fails, dict(points=len(check_points))
        # witnesses
        W1 = ['a+', '1a', '1b-', '2a', '2b-']
        W2 = ['a+', 'a-', '2a', '2b', '2b-']
        max6 = max(X[:6])
        for W_ in (W1, W2):
            for p in W_:
                cp0, cp1 = coord[p]
                for q in W_:
                    if p == q:
                        continue
                    cq0, cq1 = coord[q]
                    d0 = cp0 - cq0
                    d1 = cp1 - cq1
                    if W_ is W1:
                        if not (d0 <= max6 and d1 <= max6):
                            fails.append((W_, cpt, f'witness1 ({p},{q})'))
                    else:
                        lim = max(2 * de, 2 * M)
                        if not (d0 <= lim and d1 <= lim):
                            fails.append((W_, cpt, f'witness2 ({p},{q})'))
        if len(fails) >= max_fails:
            return False, fails, dict(points=len(check_points))
    return (not fails), fails, dict(points=len(check_points), zones=len(kept_zones),
                                   rat_roots=len(kept_rat), subsets=nsub)


if __name__ == '__main__':
    t0 = time.time()
    print('L1 factorization checks (machine-verified coefficient identities):')
    print('  ', check_L1_factorizations())
    for region in ('Rminus', 'Rplus'):
        ok, fails, meta = verify_region(region, F(1), F(10) ** 6)
        print(f'== {region}: ok={ok} meta={meta} elapsed={time.time()-t0:.1f}s')
        for f in fails[:10]:
            print('   FAIL', f)
