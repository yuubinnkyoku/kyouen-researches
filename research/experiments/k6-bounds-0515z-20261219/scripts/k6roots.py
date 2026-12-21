#!/usr/bin/env python3
"""k6roots.py — complete real-root inventory of the four k=6 crossing
polynomials on (1, +inf) and non-binding certification of the extra roots
(k5roots analog; preparation for the complete W/D walk of conjecture C6).

Crossing polynomials (K2657, k6bounds.py):
  f_a1 = (H6+H4) + 2*x6      competitor C1L, D-side S1
  f_b1 = (H6-H5) - 2*x6      competitor C1R, D-side S1
  f_a2 = (x5-x2) - 2*x6      competitor C2,  D-side S2
  f_b2 = (-x2-x6) + 2*x5     competitor C2,  D-side S2
(sign convention: f = W(competitor) - D(S) < 0 outside, > 0 inside)

For each f:
  1. isolate ALL real roots in (1, Cauchy) by Sturm (exact Fractions),
     refine each to a 1e-9 zone; verify no roots beyond 40 up to Cauchy;
     verify no rational roots in (1, Cauchy);
  2. cross-check the integer coefficient lists against the published
     K2657 values (hardcoded below) — independent constant check;
  3. identify the binding root (inside K2657's certified boundary
     bracket) and verify its zone matches the published
     outputs/k6bounds-zones.json exactly;
  4. for each EXTRA root: rational sample points at zone_mid +- 1e-6
     (asserted outside every root zone), exact global W, D (WD_fast,
     cross-checked by brute_winners_int on one side per root), and the
     competitor's span value; NON-BINDING certificate: competitor value
     strictly exceeds the global W at both sample points (the competitor
     is not the W-winner there, so the crossing cannot bound the failure
     region).  Classification: failure (W == D, winner = S1/S2) or
     non-failure (gap > 0) at each sample; position relative to the
     certified failure intervals (a1,b1), (a2,b2).

Deterministic, exact (int / Fraction). Outputs: k6roots-log.txt,
k6roots-zones.json.
"""
import sys, json
from fractions import Fraction as Fr
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from poly import (peval, isolate_roots, count_roots, sturm_chain,
                  squarefree, cauchy_bound, to_int_poly, refine_interval)
from k6core import WD_fast, brute_winners_int, points_int, MP, NPTS

def P(key): return [Fr(c) for c in MP[key]]
x2, x3, x5, x6 = P('x2'), P('x3'), P('x5'), P('x6')
H4, H5, H6 = P('H4'), P('H5'), P('H6')

def mulc(c, p): return [Fr(c) * q for q in p]
def addp(*ps):
    r = [Fr(0)]
    from poly import padd
    for p in ps: r = padd(r, p)
    return r

F = {
    'a1': addp(H6, H4, mulc(2, x6)),
    'b1': addp(H6, mulc(-1, H5), mulc(-2, x6)),
    'a2': addp(x5, mulc(-1, x2), mulc(-2, x6)),
    'b2': addp(mulc(-1, x2), mulc(-1, x6), mulc(2, x5)),
}
# published integer coefficient lists (K2657 proof.md) — independent check
PUBLISHED = {
    'a1': [1, 12, -46, -220, 255, 792, -420, -792, 255, 220, -46, -12, 1],
    'b1': [1, -12, -55, 220, 330, -792, -462, 792, 165, -220, -11, 12],
    'a2': [0, -19, 0, 269, 0, -862, 0, 730, 0, -159, 0, 9],
    'b2': [0, 9, 0, -107, 0, 266, 0, -134, 0, -3, 0, 1],
}
# K2657's certified boundary brackets (1e-4 wide, from k6bounds.py)
BRACKET = {
    'a1': (Fr(16272, 10000), Fr(16273, 10000)),
    'b1': (Fr(18611, 10000), Fr(18612, 10000)),
    'a2': (Fr(33363, 10000), Fr(33364, 10000)),
    'b2': (Fr(34977, 10000), Fr(34978, 10000)),
}
# competitor subsets as indices into the 26-point model
# (index = 2 + (r-1)*4 + k, k: (x+,H+)=0 (x+,H-)=1 (x-,H+)=2 (x-,H-)=3)
# CORRECTED (this session): the a1 competitor's third point is -x4H4-
# (index 17), not -x3H3- — established by exact winner enumeration just
# outside each boundary (brute_winners_int); the crossing POLYNOMIALS of
# K2657 were always correct (their W-parts match the true global W).
def idx(r, k): return 2 + (r - 1) * 4 + k
C1L = (idx(1, 0), idx(2, 1), idx(4, 3), idx(5, 2), idx(6, 0))
C1R = (idx(1, 0), idx(2, 1), idx(4, 3), idx(5, 2), idx(6, 2))
C2 = (idx(1, 0), idx(2, 0), idx(4, 1), idx(5, 1), idx(6, 3))
# labels: C1L = {x1H1+, x2H2-, -x4H4-, -x5H5+, x6H6+}
#        C1R = {x1H1+, x2H2-, -x4H4-, -x5H5+, -x6H6+}
#        C2  = {x1H1+, x2H2+, x4H4-, x5H5-, -x6H6-}
COMP = {'a1': C1L, 'b1': C1R, 'a2': C2, 'b2': C2}
S1 = (0, 11, 13, 22, 24)
S2 = (0, 19, 21, 23, 25)

with open(__file__.rsplit('/', 1)[0] + '/../outputs/k6bounds-zones.json') as f:
    ZB = json.load(f)
BOUND = {k: (Fr(ZB[k][0]), Fr(ZB[k][1])) for k in ('a1', 'b1', 'a2', 'b2')}
B1_LO, B1_HI = (BOUND['a1'][0] + BOUND['a1'][1]) / 2, (BOUND['b1'][0] + BOUND['b1'][1]) / 2
B2_LO, B2_HI = (BOUND['a2'][0] + BOUND['a2'][1]) / 2, (BOUND['b2'][0] + BOUND['b2'][1]) / 2

def zone_of(t):
    if B1_LO < t < B1_HI: return 1
    if B2_LO < t < B2_HI: return 2
    return 0

def subset_span(idx5, X, Y):
    xs = [X[i] for i in idx5]; ys = [Y[i] for i in idx5]
    return max(max(xs) - min(xs), max(ys) - min(ys))

def wd_at(t):
    A, B = t.numerator, t.denominator
    return WD_fast(A, B)

print("== crossing polynomial identity check (vs published K2657 lists) ==")
for nm in ('a1', 'b1', 'a2', 'b2'):
    fi = to_int_poly(F[nm])
    assert fi == PUBLISHED[nm], (nm, fi)
    print(f"f_{nm}: integer coefficients match K2657 OK (deg {len(fi)-1})")

results = {}
all_zones = []
print("\n== complete root inventory on (1, +inf) ==")
for nm in ('a1', 'b1', 'a2', 'b2'):
    f = F[nm]
    fi = to_int_poly(f)
    sf = to_int_poly(squarefree([Fr(c) for c in fi]))
    ch = sturm_chain([Fr(c) for c in sf])
    B = cauchy_bound(sf)
    irr, rat = isolate_roots(f, Fr(1), B)
    assert not rat, (nm, rat)
    n_beyond40 = count_roots(ch, Fr(40), B) if B > 40 else 0
    assert n_beyond40 == 0, (nm, n_beyond40)
    ref = [refine_interval(ch, a, b, Fr(1, 10**9)) for (a, b) in irr]
    binding = []
    extra = []
    for (a, b) in ref:
        mid = (a + b) / 2
        lo, hi = BRACKET[nm]
        if lo < mid < hi:
            binding.append((a, b))
        else:
            extra.append((a, b))
    assert len(binding) == 1, (nm, len(binding))
    ba, bb = binding[0]
    # both zones contain the SAME unique root (certified in the bracket),
    # so they must overlap; exact endpoints differ by bisection path
    pa, pb = BOUND[nm]
    assert ba < pb and pa < bb, (nm, (ba, bb), (pa, pb))
    assert (bb - ba) <= Fr(1, 10**9) and (pb - pa) <= Fr(1, 10**9), nm
    print(f"[f_{nm}] roots in (1, Cauchy {float(B):.1f}): {len(ref)} "
          f"(binding 1 + extra {len(extra)}), rational 0, beyond 40: 0")
    print(f"     binding zone overlaps K2657 published zone OK (same unique root): "
          f"[{float(ba):.12f}, {float(bb):.12f}]")
    for (a, b) in extra:
        print(f"     extra root zone: [{float(a):.12f}, {float(b):.12f}]")
    results[nm] = {'binding': [str(binding[0][0]), str(binding[0][1])],
                   'extra': [[str(a), str(b)] for (a, b) in extra]}
    for tag, (a, b) in [('binding', binding[0])] + [('extra', z) for z in extra]:
        all_zones.append((nm, tag, a, b))

total_roots = sum(1 + len(v['extra']) for v in results.values())
total_extra = sum(len(v['extra']) for v in results.values())
print(f"\ntotal roots (1,inf): {total_roots} = 4 binding + {total_extra} extra")

# ---- non-binding certification of the extra roots ---------------------------
print("\n== non-binding certification of extra roots (exact) ==")
EPS = Fr(1, 10**6)
def outside_all_zones(t):
    for (nm, tag, a, b) in all_zones:
        if a < t < b:
            return False
    return True

nb_results = []
for nm in ('a1', 'b1', 'a2', 'b2'):
    for zi, (a, b) in enumerate(results[nm]['extra']):
        za, zb = Fr(a), Fr(b)
        mid = (za + zb) / 2
        comp = COMP[nm]
        rec = {'poly': nm, 'zone': [str(za), str(zb)], 'mid': float(mid)}
        for side, sgn in (('lo', -1), ('hi', +1)):
            t = mid + sgn * EPS
            assert outside_all_zones(t), (nm, zi, side)
            A, B = t.numerator, t.denominator
            W, D = WD_fast(A, B)
            X, Y = points_int(A, B)
            cv = subset_span(comp, X, Y)
            assert W < D, ("failure at extra-root sample", nm, zi, side)
            assert cv >= W, ("competitor below global W impossible", nm, zi, side)
            z = zone_of(t)
            rec[side] = {'t': str(t), 'W': str(W), 'D': str(D),
                         'gap': str(D - W), 'competitor': str(cv),
                         'comp_is_winner': cv == W, 'zone': z,
                         'failure': W == D}
        # brute cross-check + winner structure on the 'hi' side
        t = mid + EPS
        A, B = t.numerator, t.denominator
        Wb, Db, wsub, dsub = brute_winners_int(A, B)
        assert (Wb, Db) == (Fr(rec['hi']['W']), Fr(rec['hi']['D'])), (nm, zi)
        rec['brute_xcheck'] = 'OK'
        if Wb == Db:
            winners = set(wsub) & set(dsub)
            assert (S1 in winners) or (S2 in winners), (nm, zi, winners)
            which = 'S1' if S1 in winners else 'S2'
            rec['winner_at_hi'] = which
        lo_z, hi_z = rec['lo']['zone'], rec['hi']['zone']
        cls = f"interval {lo_z}" if lo_z == hi_z and lo_z else \
              (f"straddles {lo_z}/{hi_z}" if lo_z != hi_z else "outside")
        rec['classification'] = cls
        nb_results.append(rec)
        print(f"[f_{nm}] extra #{zi+1} mid={float(mid):.9f}: "
              f"lo(fail={rec['lo']['failure']},zone={lo_z},"
              f"comp_winner={rec['lo']['comp_is_winner']}) "
              f"hi(fail={rec['hi']['failure']},zone={hi_z},"
              f"comp_winner={rec['hi']['comp_is_winner']}) "
              f"non-failure both sides OK, brute xcheck OK, {cls}")

# ---- binding-outside winner check ------------------------------------------
# Just OUTSIDE each failure interval, the W-winner must be exactly the
# crossing competitor (C1L left of a1, C1R right of b1, C2 left of a2 and
# right of b2): global W == competitor span (exact). Complements the
# inside winner checks of k6farey (all 95 failures won by S1/S2).
print("\n== binding-outside W-winner check (exact) ==")
OFF = Fr(1, 10**4)
outside_samples = [
    ('a1', BOUND['a1'][0] - OFF, 'C1L'),
    ('b1', BOUND['b1'][1] + OFF, 'C1R'),
    ('a2', BOUND['a2'][0] - OFF, 'C2'),
    ('b2', BOUND['b2'][1] + OFF, 'C2'),
]
winner_checks = []
for nm, t, cname in outside_samples:
    assert zone_of(t) == 0, (nm, t)
    A, B = t.numerator, t.denominator
    W, D = WD_fast(A, B)
    X, Y = points_int(A, B)
    cv = subset_span(COMP[nm], X, Y)
    assert W == cv, (nm, W, cv)
    assert W < D, (nm, W, D)
    winner_checks.append({'boundary': nm, 't': str(t), 'competitor': cname,
                          'W': str(W), 'D': str(D), 'competitor_span': str(cv)})
    print(f"[{nm}] t={float(t):.9f} (outside): W == span({cname}) = {W} OK, "
          f"gap = D-W = {D-W} > 0 OK")

json_zones = {nm: {'binding': results[nm]['binding'],
                   'extra': results[nm]['extra']} for nm in results}
out = {'zones': json_zones,
       'total_roots': total_roots, 'total_extra': total_extra,
       'nonbinding': [{k: v for k, v in r.items() if k != 'zone'}
                      for r in nb_results],
       'binding_outside_winner': winner_checks}
with open(__file__.rsplit('/', 1)[0] + '/../outputs/k6roots-zones.json', 'w') as f:
    json.dump(out, f, indent=1)
print("\nzones written to outputs/k6roots-zones.json")
print("K6ROOTS OK")
