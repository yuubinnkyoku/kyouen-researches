#!/usr/bin/env python3
"""k6bounds.py — Sturm certification of the k=6 failure-region boundaries
(conjecture C6; K2649/K2651-style protocol: the float map is discovery-only;
each boundary is certified as a unique irrational root of a machine-derived
crossing polynomial, with a sign check on both sides).

Model (Corollary Tka extended to k=6, m = p^6 u; scale uB^12):
  z_j = (t-i)^(12-j)(t+i)^j, rung r = 6-j, x_r^s = Im z_j, H_r^s = Re z_j.

Failure subsets (W = D identically on the failure pieces; machine-checked
at every Farey failure point by k6farey.py):
  S1 = {0, +-(x3,-H3), +-(x6,+H6)}   value 2*max(|x3|,|x6|)  (interval 1)
  S2 = {0, +-(x5,-H5), +-(x6,-H6)}   value 2*max(|x5|,|x6|)  (interval 2)

Boundary structure (W-winner outside, D-winner inside; exact probes):
  a1: W(C1L) = D(S1);  C1L = {x1H1+, x2H2-, -x4H4-, -x5H5+, x6H6+}
      (CORRECTED in the k6roots addendum: third point is -x4H4-, not
      -x3H3-; established by exact winner enumeration. The crossing
      POLYNOMIAL f_a1 = (H6+H4)+2x6 was always correct.)
      W(C1L) = H6+H4 (y-span), D(S1) = -2*x6 (x6<0 near a1)
      f_a1 = (H6+H4) + 2*x6
  b1: W(C1R) = D(S1);  C1R = {x1H1+, x2H2-, -x4H4-, -x5H5+, -x6H6+}
      W(C1R) = H6-H5 (y-span), D(S1) = 2*x6 (x6>0 near b1)
      f_b1 = (H6-H5) - 2*x6
  a2, b2: the SAME competitor C2 = {x1H1+, x2H2+, x4H4-, x5H5-, -x6H6-}
      on both sides of each boundary.  W(C2) = max(x5-x2, -x2-x6) (x-span;
      the two branches swap exactly at the internal point sigma6 where
      x5+x6=0), D(S2) = 2*max(|x5|,|x6|) (also switching at sigma6).
      f_a2 = (x5-x2) - 2*x6     (x6>0 near a2)
      f_b2 = (-x2-x6) + 2*x5   (x5<0 near b2)

Internal structure:
  rho1 = sqrt(3) is an exact root of BOTH x3^s and x6^s (shared factor
  3t^4-10t^2+3): rungs 3 and 6 collapse onto the y-axis inside interval 1.
  The degeneration at rho1 is total: exact Q(sqrt3) evaluation shows the 26
  model indices collapse to only 6 distinct points — (0,+-4096) 5-fold each
  (H0 = H6 = -H3 = 4096 exactly) and (+-2048*sqrt3, +-2048) 4-fold each
  (|x1|=|x2|=|x4|=|x5|=2048*sqrt3, |H1|=|H2|=|H4|=|H5|=2048) — so the
  index-extension of the model has W(sqrt3) = D(sqrt3) = 0 (a 5-fold
  coincident index subset has zero span).  No rational class sits there.
  sigma6 = unique root of x5+x6 in (3.40,3.41): the |x5| <-> |x6| switch.
"""
import sys, json
from fractions import Fraction as Fr
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from poly import (padd, psub, pmul, pneg, peval, isolate_roots, count_roots,
                  sturm_chain, squarefree, cauchy_bound, to_int_poly,
                  refine_interval, pdivmod)
from k6core import MP, PX, PY, NPTS, DEG

def P(key): return [Fr(c) for c in MP[key]]
x2, x3, x5, x6 = P('x2'), P('x3'), P('x5'), P('x6')
H4, H5, H6 = P('H4'), P('H5'), P('H6')

def mulc(c, p): return [Fr(c) * q for q in p]
def addp(*ps):
    r = [Fr(0)]
    for p in ps: r = padd(r, p)
    return r

F = {
    'a1': addp(H6, H4, mulc(2, x6)),
    'b1': addp(H6, mulc(-1, H5), mulc(-2, x6)),
    'a2': addp(x5, mulc(-1, x2), mulc(-2, x6)),
    'b2': addp(mulc(-1, x2), mulc(-1, x6), mulc(2, x5)),
}
# brackets containing exactly the binding root (from refined Sturm isolation)
BRACKET = {
    'a1': (Fr(16272, 10000), Fr(16273, 10000)),
    'b1': (Fr(18611, 10000), Fr(18612, 10000)),
    'a2': (Fr(33363, 10000), Fr(33364, 10000)),
    'b2': (Fr(34977, 10000), Fr(34978, 10000)),
}
# (outside, inside) sample points; sign convention: f = W(competitor) - D(S),
# so f < 0 outside the failure interval and f > 0 inside
SAMPLE = {
    'a1': (Fr(16270, 10000), Fr(16280, 10000)),
    'b1': (Fr(18700, 10000), Fr(18600, 10000)),
    'a2': (Fr(33300, 10000), Fr(33400, 10000)),
    'b2': (Fr(35000, 10000), Fr(34900, 10000)),
}

print("== crossing polynomials (integer, low->high) ==")
for nm in ('a1', 'b1', 'a2', 'b2'):
    fi = to_int_poly(F[nm])
    print(f"f_{nm} (deg {len(fi)-1}): {fi}")

results = {}
print("\n== Sturm certification ==")
for nm in ('a1', 'b1', 'a2', 'b2'):
    f = F[nm]
    fi = to_int_poly(f)
    sf = squarefree([Fr(c) for c in fi]); sfi = to_int_poly(sf)
    ch = sturm_chain([Fr(c) for c in sfi])
    B = cauchy_bound(sfi)
    irr, rat = isolate_roots(f, Fr(-B), Fr(B))
    bad = [r for r in rat if Fr(1) < r < Fr(40)]
    assert not bad, f"rational root of f_{nm} in (1,40): {bad}"
    ref = [refine_interval(ch, a, b, Fr(1, 10**9)) for (a, b) in irr]
    lo, hi = BRACKET[nm]
    n_in = count_roots(ch, lo, hi)
    inr = [(a, b) for (a, b) in ref if lo <= (a + b) / 2 <= hi]
    assert n_in == 1 and len(inr) == 1, f"certification failed for {nm}"
    so = peval(f, SAMPLE[nm][0]); si = peval(f, SAMPLE[nm][1])
    assert so < 0 and si > 0, (nm, so, si)
    results[nm] = inr[0]
    print(f"[{nm}] unique root in ({float(lo)},{float(hi)}), no rational roots in (1,40)")
    print(f"     zone = ({float(inr[0][0]):.12f}, {float(inr[0][1]):.12f}) width={float(inr[0][1]-inr[0][0]):.2e}")
    print(f"     sign: outside {float(so):.4e} < 0 < inside {float(si):.4e} OK")
    irr1, _ = isolate_roots(f, Fr(1), Fr(40))
    n_beyond = count_roots(ch, Fr(40), B) if B > 40 else 0
    print(f"     roots in (1,40): {[str((a+b)/2)[:10] for (a,b) in irr1]}, roots in (40, Cauchy {float(B):.1f}): {n_beyond}")

mids = {k: (v[0] + v[1]) / 2 for k, v in results.items()}
order = ['a1', 'b1', 'a2', 'b2']
vals = [mids[k] for k in order]
assert vals[0] < vals[1] < vals[2] < vals[3], "ordering violated"
print("\nordering: a1 < b1 < a2 < b2  OK")
for k in order:
    print(f"  {k} = {float(mids[k]):.12f}")

# ---- internal structure certificates ----
print("\n== internal structure ==")
for nm, p in (('x3', x3), ('x6', x6)):
    q, r = pdivmod(p, [Fr(-3), Fr(0), Fr(1)])
    assert not r, (nm, r)
    print(f"{nm}^s divisible by (t^2-3): quotient deg {len(q)-1} OK  (rho1 = sqrt(3) exact)")
for nm in ('H0+H3', 'H0-H6'):
    if '+' in nm:
        a, b = nm.split('+'); h = addp(P(a), P(b)); rel = f"{a} = -{b}"
    else:
        a, b = nm.split('-'); h = addp(P(a), mulc(-1, P(b))); rel = f"{a} = {b}"
    q, r = pdivmod(h, [Fr(-3), Fr(0), Fr(1)])
    assert not r, (nm, r)
    print(f"{nm} at sqrt(3): zero ({rel} exactly) OK")

def ev_sqrt3(p):
    a = Fr(0); b = Fr(0)
    for i, c in enumerate(p):
        if i % 2 == 0: a += Fr(c) * 3 ** (i // 2)
        else: b += Fr(c) * 3 ** ((i - 1) // 2)
    return (a, b)  # value = a + b*sqrt(3)

def qsign(e, f):
    """sign of e + f*sqrt(3)."""
    if f == 0: return (1 if e > 0 else (-1 if e < 0 else 0))
    if e == 0: return (1 if f > 0 else -1)
    if f > 0:
        g = Fr(-e, f)  # s>0 iff sqrt3 > g
        return 1 if (g < 0 or g * g < 3) else -1
    else:
        g = Fr(e, -f)  # s>0 iff sqrt3 < g
        return 1 if (g > 0 and g * g > 3) else -1

X3 = [ev_sqrt3(p) for p in PX]
Y3 = [ev_sqrt3(p) for p in PY]
from itertools import combinations
W3 = None; D3 = None
for idx in combinations(range(NPTS), 5):
    xs = [X3[i] for i in idx]; ys = [Y3[i] for i in idx]
    def span(vals):
        mx = vals[0]; mn = vals[0]
        for v in vals[1:]:
            if qsign(v[0]-mx[0], v[1]-mx[1]) > 0: mx = v
            if qsign(v[0]-mn[0], v[1]-mn[1]) < 0: mn = v
        return (mx[0]-mn[0], mx[1]-mn[1])
    sx = span(xs); sy = span(ys)
    if qsign(sx[0]-sy[0], sx[1]-sy[1]) >= 0: ws = sx
    else: ws = sy
    if W3 is None or qsign(ws[0]-W3[0], ws[1]-W3[1]) < 0: W3 = ws
    us = [(X3[i][0]-Y3[i][0], X3[i][1]-Y3[i][1]) for i in idx]
    vs = [(X3[i][0]+Y3[i][0], X3[i][1]+Y3[i][1]) for i in idx]
    su = span(us); sv = span(vs)
    if qsign(su[0]-sv[0], su[1]-sv[1]) >= 0: ds = su
    else: ds = sv
    if D3 is None or qsign(ds[0]-D3[0], ds[1]-D3[1]) < 0: D3 = ds
assert W3 == (Fr(0), Fr(0)) and D3 == (Fr(0), Fr(0)), (W3, D3)
print("index-extension at sqrt(3): W = D = 0  OK (5-fold coincident indices give zero span)")
# full multiset certificate: the 26 indices collapse to 6 distinct points
from collections import Counter
Z = Fr(0); R2048 = Fr(2048); R4096 = Fr(4096)
expect = Counter({
    ((Z, Z), (R4096, Z)): 5, ((Z, Z), (-R4096, Z)): 5,
    (((Z, R2048), (R2048, Z))): 4, (((Z, R2048), (-R2048, Z))): 4,
    (((Z, -R2048), (R2048, Z))): 4, (((Z, -R2048), (-R2048, Z))): 4,
})
got = Counter()
for i in range(NPTS):
    got[(X3[i], Y3[i])] += 1
assert got == expect, (got)
print("multiset certificate at sqrt(3): 26 indices -> {(0,+-4096) x5 each, (+-2048*sqrt3,+-2048) x4 each} OK")
print("             exact: H0=H6=-H3=4096, |x1|=|x2|=|x4|=|x5|=2048*sqrt3, |H1|=|H2|=|H4|=|H5|=2048")

s6 = addp(x5, x6)
irr6, rat6 = isolate_roots(s6, Fr(1), Fr(40))
assert not rat6, rat6
sf6 = to_int_poly(squarefree([Fr(c) for c in to_int_poly(s6)]))
ch6 = sturm_chain([Fr(c) for c in sf6])
n6 = count_roots(ch6, Fr(340, 100), Fr(341, 100))
in6 = [(a, b) for (a, b) in irr6 if a < Fr(341, 100) and b > Fr(340, 100)]
assert n6 == 1 and len(in6) == 1, (n6, in6)
a6, b6 = refine_interval(ch6, *in6[0], Fr(1, 10**9))
assert Fr(340, 100) < a6 and b6 < Fr(341, 100), "refined sigma6 outside (3.40,3.41)" 
print(f"sigma6 (x5+x6=0): unique root in (3.40,3.41) = {float((a6+b6)/2):.12f}, no rational roots")
print(f"     roots of x5+x6 in (1,40): {[str((a+b)/2)[:10] for (a,b) in irr6]}")
assert results['a2'][1] < a6 and b6 < results['b2'][0], "sigma6 not inside interval 2"
print("     sigma6 strictly inside (a2,b2) OK")
SQRT3_LO = Fr(1732050807, 1000000000)  # 1.732050807 < sqrt3
SQRT3_HI = Fr(1732050808, 1000000000)  # sqrt3 < 1.732050808
assert results['a1'][1] < SQRT3_LO and SQRT3_HI < results['b1'][0]
print("rho1 = sqrt(3) strictly inside (a1,b1) OK (certified: 1.732050807 < sqrt3 < 1.732050808)")

ZONES = {k: [str(v[0]), str(v[1])] for k, v in results.items()}
ZONES['sigma6'] = [str(a6), str(b6)]
with open(__file__.rsplit('/', 1)[0] + '/../outputs/k6bounds-zones.json', 'w') as f:
    json.dump(ZONES, f, indent=1)
    f.write("\n")
print("\nzones written to outputs/k6bounds-zones.json")
print("K6BOUNDS OK")
