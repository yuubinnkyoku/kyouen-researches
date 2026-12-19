#!/usr/bin/env python3
"""k5bounds.py — Sturm certification of the k=5 failure-region boundaries
(conjecture C5, K2649-style protocol: float map is discovery-only; boundaries
are certified as unique irrational roots of machine-derived crossing
polynomials).

Model (Corollary Tka + explicit k=5 polynomials, scale uB^10):
  z_j = (t-i)^(10-j)(t+i)^j, rung r = 5-j, x_r^s = Im z_j, H_r^s = Re z_j.
Failure subsets (W = D identically on the failure pieces):
  S1 = {0, +-(x3, -H3), +-(x5, +H5)}    value 2*max(x3^s, x5^s)  (interval 1)
  S2 = {0, +-(x4, -H4), +-(x5, -H5)}    value 2*max(x5^s, -x4^s)  (interval 2)
Boundaries (all W-side crossings; D winner invariant on both sides):
  a1: W(C1L) = 2*x3^s     C1L = {x1+H1+, x2+H2-, x3-H3-, x4-H4+, x5-H5+}
  b1: W(C1R) = 2*x5^s     C1R = {x1+H1+, x2+H2-, x3-H3-, x4-H4-, x5-H5+}
  a2: W(C2R) = 2*x5^s     C2R = {x1+H1+, x2+H2+, x3+H3-, x4+H4-, x5-H5-}
      (the W winner left of 2.69 is C2L = {0, x1+H1+, x3+H3-, x4+H4-, x5-H5-};
       C2L -> C2R crossing happens before a2, outside the failure region)
  b2: W(C2R) = -2*x4^s    (same competitor C2R on both sides of interval 2)
"""
import sys
from fractions import Fraction as Fr
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from poly import (padd, psub, pmul, pneg, peval, isolate_roots, count_roots,
                  sturm_chain, squarefree, cauchy_bound, to_int_poly,
                  refine_interval)
import k5map

PXp = k5map.PXp; PYp = k5map.PYp

def resolveW(idx, t0):
    pts = [(PXp[i], PYp[i]) for i in idx]
    A = [p[0] for p in pts]; Bv = [p[1] for p in pts]
    av = [peval(a, t0) for a in A]; bv = [peval(b, t0) for b in Bv]
    ia = av.index(max(av)); ib = av.index(min(av))
    ja = bv.index(max(bv)); jb = bv.index(min(bv))
    spanA = psub(A[ia], A[ib]); spanB = psub(Bv[ja], Bv[jb])
    return (spanA if av[ia]-av[ib] >= bv[ja]-bv[jb] else spanB,
            av[ia]-av[ib], bv[ja]-bv[jb])

def pid(r, sx, sy):
    k = {(1,1):0,(1,-1):1,(-1,1):2,(-1,-1):3}[(sx,sy)]
    return 2 + 4*(r-1) + k

x3 = PXp[pid(3,1,1)]; x4 = PXp[pid(4,1,1)]; x5 = PXp[pid(5,1,1)]
V = {'a1': pmul([2], x3), 'b1': pmul([2], x5),
     'a2': pmul([2], x5), 'b2': pmul([-2], x4)}

C = {'a1': (2, 7, 13, 16, 20), 'b1': (2, 7, 13, 17, 20),
     'a2': (2, 6, 11, 15, 21), 'b2': (2, 6, 11, 15, 21)}

# sample points strictly between the float boundaries and the outside
SAMPLE = {'a1': Fr(14641, 10000), 'b1': Fr(15182, 10000),
          'a2': Fr(26904, 10000), 'b2': Fr(27930, 10000)}
BRACKET = {'a1': (Fr(14640,10000), Fr(14642,10000)),
           'b1': (Fr(15181,10000), Fr(15183,10000)),
           'a2': (Fr(26904,10000), Fr(26906,10000)),
           'b2': (Fr(27928,10000), Fr(27930,10000))}

results = {}
for name in ['a1', 'b1', 'a2', 'b2']:
    wc, xa, ya = resolveW(C[name], SAMPLE[name])
    cross = psub(wc, V[name])
    lead = [c for c in cross if c != 0]
    if lead and lead[-1] < 0: cross = pneg(cross)
    ip = to_int_poly(cross)
    sf = squarefree([Fr(c) for c in ip]); sfi = to_int_poly(sf)
    ch = sturm_chain([Fr(c) for c in sfi])
    B = cauchy_bound(sfi)
    irr, rat = isolate_roots(cross, Fr(-B), Fr(B))
    # refine all intervals to width 1e-9
    ref = [refine_interval(ch, a, b, Fr(1, 10**9)) for (a, b) in irr]
    lo, hi = BRACKET[name]
    n_in = count_roots(ch, lo, hi)
    inr = [(a, b) for (a, b) in ref if lo <= (a+b)/2 <= hi]
    print(f"[{name}] crossing poly (deg {len(cross)-1}):")
    print(f"  {cross}")
    print(f"  rational roots: {rat} (must be empty)")
    print(f"  real roots (refined): {[str((a+b)/2)[:12] for (a,b) in ref]}")
    print(f"  roots in bracket ({float(lo)},{float(hi)}): {n_in}, refined there: {len(inr)}")
    assert n_in == 1 and len(inr) == 1 and not rat, f"certification failed for {name}"
    results[name] = (inr[0], cross)
    # sign convention: outside must be < 0, inside > 0 (after lead-normalize)
    # determine by evaluating at a point just outside toward the interval interior
    print()

# ordering
mids = {k: (v[0][0]+v[0][1])/2 for k, v in results.items()}
order = ['a1', 'b1', 'a2', 'b2']
vals = [mids[k] for k in order]
assert vals[0] < vals[1] < vals[2] < vals[3], "ordering violated"
print("ordering: a1 < b1 < a2 < b2  OK")
print("float values:")
for k in order:
    print(f"  {k} = {float(mids[k]):.12f}")

# internal switch points (analog of sigma_4): x3=x5 in interval 1, x5=-x4 in interval 2
sw1 = psub(x5, x3)   # x5 - x3
sw2 = padd(x5, x4)   # x5 + x4
for (nm, sw, br) in [('sigma_1 (x3=x5)', sw1, (Fr(147,100), Fr(3,2))),
                     ('sigma_2 (x5=-x4)', sw2, (Fr(27,10), Fr(11,4)))]:
    ip = to_int_poly(sw); sf = squarefree([Fr(c) for c in ip]); sfi = to_int_poly(sf)
    ch = sturm_chain([Fr(c) for c in sfi])
    n = count_roots(ch, br[0], br[1])
    print(f"{nm}: roots in ({float(br[0])},{float(br[1])}): {n}")
    irr, rat = isolate_roots(sw, br[0], br[1])
    if irr:
        a, b = refine_interval(ch, *irr[0], Fr(1, 10**9))
        print(f"  = {float((a+b)/2):.12f}, rational roots: {rat}")

# certified root zones (width < 1e-9): interval membership for rational t is
# decidable by comparing t against the zone endpoints (no Farey point with
# B <= 10^4 can fall inside a zone of width 1e-9... safe for B <= 1000).
ZONES = {}
for name in ['a1', 'b1', 'a2', 'b2']:
    (a, b) = results[name][0]
    ZONES[name] = (a, b)
    print(f"zone {name}: ({float(a):.12f}, {float(b):.12f}) width={float(b-a):.2e}")

def in_failure(t):
    """Exact interval criterion for rational t outside the zones."""
    (a1lo, a1hi) = ZONES['a1']; (b1lo, b1hi) = ZONES['b1']
    (a2lo, a2hi) = ZONES['a2']; (b2lo, b2hi) = ZONES['b2']
    for (lo, hi) in ZONES.values():
        assert not (lo < t < hi), f"rational t={t} inside a boundary zone!"
    in1 = (t > a1hi) and (t < b1lo)
    in2 = (t > a2hi) and (t < b2lo)
    return in1 or in2

# sanity samples
samples = [(Fr(146,100), False), (Fr(147,100), True), (Fr(151,100), True),
           (Fr(152,100), False), (Fr(269,100), False), (Fr(27,10), True),
           (Fr(279,100), True), (Fr(28,10), False), (Fr(3,2), True),
           (Fr(11,4), True), (Fr(2,1), False), (Fr(11,10), False),
           (Fr(101,100), False), (Fr(5,1), False)]
ok = True
for (t, want) in samples:
    got = in_failure(t)
    st = "OK" if got == want else "MISMATCH"
    if got != want: ok = False
    print(f"  t={float(t)}: criterion={got} expected={want} {st}")
print("K5BOUNDS", "OK" if ok else "FAIL")
import json
with open(__file__.rsplit('/',1)[0] + '/k5bounds-zones.json', 'w') as f:
    json.dump({k: [str(v[0]), str(v[1])] for (k, v) in ZONES.items()}, f, indent=1)
    f.write("\n")
