"""S10f universal machine proof: (star) for k=2 classes — W/2 is never a
rung height, i.e. W not in {2M, 2h1, 2h2}, for ALL rational t = A/B > 1
(any coprime A > B >= 1, any u; primality of p = A^2+B^2 not needed).

Setup (k=2 classes m = p^2 u, p = A^2+B^2, t = A/B > 1; all quantities are
(poly in t) * u * B^4, so W = 2h_k is u,B-independent):
  M  = (t^2+1)^2, x1 = 2t(t^2+1), x2 = 4t^3-4t, h1 = t^4-1,
  s  = t^4-6t^2+1  (s < 0 iff 1 < t < 1+sqrt2)
  Region Rminus (1 < t < 1+sqrt2): h2 = -s
  Region Rplus  (t > 1+sqrt2):    h2 = +s
Theorem S10b (published, 2100z kit): W = min(C1,C2,C3,C4,C5a,C5c,C8,C9) with
  C1  = max(x1, x2, M+h1, M+h2)          [max(mx, M+mh) expanded]
  C2  = max(x1+x2, 2*x2, M+h1)
  C3  = max(2*x1, x1+x2, M+h2)
  C4  = max(2*x1, 2*x2, M-h1, M-h2)      [max(2mx, M-nh) expanded]
  C5a = max(2*x1, x1+x2, 2*h1, h1+h2)
  C5c = max(x1+x2, 2*x2, h1+h2, 2*h2)
  C8  = max(2*x1, M+h1)
  C9  = max(2*x2, M+h2)
Violation W = 2h_k (k in {1,2}) is the Boolean combination
  (all e in some candidate j: e <= 2h_k)  and  (every candidate j':
  some e in j': e >= 2h_k)
over atoms D_{e,k} = e - 2h_k.  Valid t is rational, so:
  - on every open cell between consecutive real roots the formula is
    constant -> one rational sample per cell decides it;
  - at a breakpoint the formula can only hold for rational t if the
    breakpoint itself is rational -> exact evaluation at the rational roots.
W != 2M is a hand lemma (machine-checked coefficient identities):
  M - x1 = (t^2+1)(t-1)^2 > 0,  M - x2 = (t^2-2t-1)^2 >= 0,
  M - h1 = 2t^2+2 > 0,  M - h2 = 2(t^2-1)^2 (Rminus) / 8t^2 (Rplus) > 0,
  hence C1 <= M + max(...) < 2M and W <= C1 < 2M for all t > 1.
Method: exact Sturm root isolation of all atom polynomials (poly.py),
gcd-identity clustering (d2verify.cluster_roots), boundary 1+sqrt2
separation (d2verify.classify_and_restrict), rational sampling of every
sign-constant cell + exact evaluation at rational breakpoints.
All arithmetic in exact Fractions. Deterministic.
"""
import sys
import os
import time
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from poly import (padd, psub, pmul, pneg, peval, isolate_roots, to_int_poly,
                  cauchy_bound)
from d2verify import (cluster_roots, classify_and_restrict, gsign,
                      rat_below, rat_above, G_POLY)

F = Fraction
CAND_NAMES = ['C1', 'C2', 'C3', 'C4', 'C5a', 'C5c', 'C8', 'C9']


def region_polys(region):
    t2 = [F(0), F(0), F(1)]
    one = [F(1)]
    M = pmul(padd(t2, one), padd(t2, one))
    x1 = pmul([F(0), F(2)], padd(t2, one))
    x2 = [F(0), F(-4), F(0), F(4)]
    h1 = psub(pmul(t2, t2), one)
    s = [F(1), F(0), F(-6), F(0), F(1)]
    h2 = pneg(s) if region == 'Rminus' else s
    two = [F(2)]
    cands = {
        'C1': [x1, x2, padd(M, h1), padd(M, h2)],
        'C2': [padd(x1, x2), pmul(two, x2), padd(M, h1)],
        'C3': [pmul(two, x1), padd(x1, x2), padd(M, h2)],
        'C4': [pmul(two, x1), pmul(two, x2), psub(M, h1), psub(M, h2)],
        'C5a': [pmul(two, x1), padd(x1, x2), pmul(two, h1), padd(h1, h2)],
        'C5c': [padd(x1, x2), pmul(two, x2), padd(h1, h2), pmul(two, h2)],
        'C8': [pmul(two, x1), padd(M, h1)],
        'C9': [pmul(two, x2), padd(M, h2)],
    }
    return dict(M=M, x1=x1, x2=x2, h1=h1, h2=h2, cands=cands)


def check_W2M_identities():
    """Machine-check the hand-lemma coefficient identities for W < 2M."""
    t2 = [F(0), F(0), F(1)]
    one = [F(1)]
    ok = {}
    for region in ('Rminus', 'Rplus'):
        P = region_polys(region)
        M, x1, x2, h1, h2 = P['M'], P['x1'], P['x2'], P['h1'], P['h2']
        # M - x1 = (t^2+1)(t-1)^2
        ok[(region, 'M-x1')] = psub(M, x1) == pmul(padd(t2, one), [F(1), F(-2), F(1)])
        # M - x2 = (t^2-2t-1)^2
        ok[(region, 'M-x2')] = psub(M, x2) == pmul(G_POLY, G_POLY)
        # M - h1 = 2t^2+2
        ok[(region, 'M-h1')] = psub(M, h1) == [F(2), F(0), F(2)]
        if region == 'Rminus':
            # M - h2 = 2(t^2-1)^2 = 2 - 4t^2 + 2t^4
            ok[(region, 'M-h2')] = psub(M, h2) == [F(2), F(0), F(-4), F(0), F(2)]
        else:
            # M - h2 = 8t^2
            ok[(region, 'M-h2')] = psub(M, h2) == [F(0), F(0), F(8)]
    return ok


def build_atoms(region):
    """Atom polynomials D_{e,k} = e - 2h_k for k in {1,2}, e over all
    candidate elements. Returns (atoms, ident0) where ident0 counts
    identically-zero atoms (e = 2h_k holds identically)."""
    P = region_polys(region)
    atoms = {}
    ident0 = 0
    for k, hk in ((1, P['h1']), (2, P['h2'])):
        two_hk = pmul([F(2)], hk)
        for j in CAND_NAMES:
            for idx, e in enumerate(P['cands'][j]):
                D = psub(e, two_hk)
                if len(trim(D)) <= 1:
                    if len(D) == 0 or D == [F(0)]:
                        ident0 += 1
                    continue
                atoms[(k, j, idx)] = D
    return atoms, ident0


def trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a


def viol_at(P, vals, k):
    """Evaluate the violation formula W = 2h_k at a point given precomputed
    expression values. vals = dict (j, idx) -> Fraction, h1, h2 Fractions."""
    hk = vals['h1'] if k == 1 else vals['h2']
    target = 2 * hk
    # (a) exists j: all elements of j <= 2h_k
    a = False
    for j in CAND_NAMES:
        if all(vals[(j, idx)] <= target for idx in range(len(P['cands'][j]))):
            a = True
            break
    if not a:
        return False
    # (b) every j': some element >= 2h_k
    for j in CAND_NAMES:
        if not any(vals[(j, idx)] >= target
                   for idx in range(len(P['cands'][j]))):
            return False
    return True


def verify_region(region, lo, hi, verbose=True):
    P = region_polys(region)
    atoms, ident0 = build_atoms(region)
    uniq = {}
    for key, D in atoms.items():
        uniq.setdefault(tuple(to_int_poly(D)), to_int_poly(D))
    polys = list(uniq.values())
    if verbose:
        print(f'[{region}] atoms: {len(atoms)} (identically-zero: {ident0}), '
              f'unique nonconstant polys: {len(polys)}')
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
        prev = lo
        for (bl, br) in blocked:
            if prev < bl:
                samples.append((prev + bl) / 2)
            prev = max(prev, br)
        samples.append(rat_below(prev))
    else:
        if blocked:
            prev = blocked[0][0]
            samples.append(rat_above(prev))
        else:
            prev = F(5, 2)
            samples.append(prev)
        for (bl, br) in blocked:
            if prev < bl:
                samples.append((prev + bl) / 2)
            prev = max(prev, br)
        if prev < hi_eff:
            samples.append((prev + hi_eff) / 2)
        samples.append(hi_eff)
    check_points = samples + kept_rat
    if verbose:
        print(f'[{region}] check points: {len(check_points)} '
              f'({len(samples)} samples + {len(kept_rat)} rational roots)')
    violations = []
    for cpt in check_points:
        vals = {}
        for name in ('M', 'x1', 'x2', 'h1', 'h2'):
            vals[name] = peval(P[name], cpt)
        for j in CAND_NAMES:
            for idx, e in enumerate(P['cands'][j]):
                vals[(j, idx)] = peval(e, cpt)
        for k in (1, 2):
            if viol_at(P, vals, k):
                violations.append((cpt, k, 'formula'))
        # independent direct evaluation: W = min over candidates of max
        Wdir = min(max(vals[(j, idx)] for idx in range(len(P['cands'][j])))
                   for j in CAND_NAMES)
        for k in (1, 2):
            hk = vals['h1'] if k == 1 else vals['h2']
            if Wdir == 2 * hk:
                violations.append((cpt, k, 'direct'))
        if not Wdir < 2 * vals['M']:
            violations.append((cpt, '-', 'W2M'))
    return (not violations), violations, dict(
        points=len(check_points), zones=len(kept_zones),
        rat_roots=len(kept_rat), atoms=len(atoms), ident0=ident0,
        polys=len(polys))


def rational_root_sanity():
    """Direct rational-root-theorem cross-check: every rational root of every
    atom poly in (1, inf) is enumerated and the violation formula evaluated
    (independent of clustering/sampling)."""
    bad = 0
    nroots = 0
    for region in ('Rminus', 'Rplus'):
        P = region_polys(region)
        atoms, _ = build_atoms(region)
        uniq = {}
        for key, D in atoms.items():
            uniq.setdefault(tuple(to_int_poly(D)), to_int_poly(D))
        hi = max([cauchy_bound(ip) for ip in uniq.values()] + [F(2)])
        for ipt in uniq.values():
            _, rrs = isolate_roots(ipt, F(1), hi)
            for rr in rrs:
                nroots += 1
                if region == 'Rminus' and not gsign(rr) < 0:
                    continue
                if region == 'Rplus' and not gsign(rr) > 0:
                    continue
                vals = {}
                for name in ('M', 'x1', 'x2', 'h1', 'h2'):
                    vals[name] = peval(P[name], rr)
                for j in CAND_NAMES:
                    for idx, e in enumerate(P['cands'][j]):
                        vals[(j, idx)] = peval(e, rr)
                for k in (1, 2):
                    if viol_at(P, vals, k):
                        bad += 1
                        print(f'  VIOLATION at rational root t={rr} '
                              f'({region}, k={k})')
    return bad, nroots


if __name__ == '__main__':
    t0 = time.time()
    print('W < 2M hand-lemma coefficient identities (machine-checked):')
    ident = check_W2M_identities()
    print('  ', all(ident.values()), ident)
    assert all(ident.values())
    all_ok = True
    for region in ('Rminus', 'Rplus'):
        ok, violations, meta = verify_region(region, F(1), F(10) ** 6)
        print(f'== {region}: ok={ok} meta={meta} elapsed={time.time()-t0:.1f}s')
        for v in violations[:10]:
            print('   VIOLATION', v)
        all_ok = all_ok and ok
    bad, nroots = rational_root_sanity()
    print(f'== rational-root cross-check: {nroots} rational roots examined, '
          f'{bad} violations')
    all_ok = all_ok and (bad == 0)
    print(f'== S10f (star for k=2, all rational t>1): '
          f'{"PROVED (no violation)" if all_ok else "FAILED"} '
          f'elapsed={time.time()-t0:.1f}s')
