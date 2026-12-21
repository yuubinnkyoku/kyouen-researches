#!/usr/bin/env python3
"""k6cot.py — sigma6 = cot(pi/11): rigorous identification + complete
exchange-point census of the rung pairs (3,6) and (5,6) (k=6 model).

Theorem A (identification).  sigma6 := the unique root of x5+x6 in the
certified failure interval (a2,b2) (K2657, Sturm).  Then

    sigma6 = cot(pi/11).

Assembly (machine parts M*, hand parts H*):
  M1. x5+x6 = -2t * Im((t+i)^11)                    [exact identity]
  M2. D11 := Im((t+i)^11) has exactly ONE root in (a2,b2) [Sturm], and
      its refined zone overlaps K2657's published sigma6 zone -> the
      same root; exactly one more root in (1,a2), none in (a1,b1),
      (b1,a2) or (b2,40]; no rational roots; no roots beyond 40.
  H1. t = cot(phi)  =>  (t+i) = e^{i phi}/sin(phi)  =>
      Im((t+i)^11)|_{t=cot phi} = sin(11 phi)/sin^11(phi); the roots of
      D11 are exactly cot(m pi/11), m = 1..10.
  H2. cot is strictly decreasing on (0,pi/2); cot(pi/4) = 1;
      cot(m pi/11) > 1 iff 4m < 11, so the roots of D11 in (1,inf) are
      exactly cot(pi/11) and cot(2pi/11) (m = 1, 2).
  H3. 2pi/11 > pi/6 (12 > 11)  =>  cot(2pi/11) < cot(pi/6) = sqrt3;
      sqrt3 in (a1,b1) [K2657 certified] and b1 < a2 [K2657 ordering].
  Since t > 1 > 0 on (a2,b2), the roots of x5+x6 there coincide with
  the roots of D11; the unique one is not cot(2pi/11) (H3), hence it is
  cot(pi/11).  QED

Theorem B (exchange-point census; machine census + hand labels).
  With the four exact TIE-type identities (M1 and)
      x6-x5 = -2 * Re((t+i)^11)                                   (M1b)
      x3+x6 = -2 * (t^3-3t) * Im((t+i)^9)                          (M1c)
      x6-x3 = -2 * (3t^2-1) * Re((t+i)^9)                          (M1d)
  (independently re-derived here; 4 of the 144 TIE identities of
  K2656), the exchange points |xa| = |xb| of the failure-value pairs
  (3,6), (5,6) in (1,40] are machine-censused (Sturm, 1e-9 zones,
  placement vs the certified boundary zones) and hand-labelled via H1
  plus the integer comparisons 4m<11, 4(2m+1)<22, 4m<9, 4(2m+1)<18:

    x5+x6 = 0:  cot(2pi/11)=1.556030 (< a1),  cot(pi/11)=sigma6 (in (a2,b2))
    x6-x5 = 0:  cot(5pi/22)=1.154062 (< a1), cot(3pi/22)=2.189695 (in (b1,a2)),
                cot(pi/22)=6.955153 (> b2)
    x3+x6 = 0:  cot(2pi/9)=1.191754 (< a1),  sqrt3=cot(pi/6) (in (a1,b1)),
                cot(pi/9)=2.747477 (in (b1,a2))
    x6-x3 = 0:  sqrt3=cot(pi/6) (in (a1,b1)), cot(pi/18)=5.671282 (> b2)

  Consequences (machine-certified):
    (i) the ONLY exchange point inside the certified failure interval
        (a1,b1) is sqrt3 — and there BOTH x3+x6 and x6-x3 vanish
        (x3 = x6 = 0, the collapse point; zone-overlap certified);
    (ii) the ONLY exchange point inside (a2,b2) is sigma6 = cot(pi/11)
        (sum only: x6-x5 has NO root in (a2,b2));
    (iii) no exchange point is rational (rational-root tests on all
        factors) -> for rational t > 1 the pairs (3,6), (5,6) never
        exchange (consistent with the Olmsted corollary, K2656).

All arithmetic exact (int / Fraction). Deterministic. Outputs:
k6cot-log.txt, k6cot-zones.json.
"""
import sys, json
from fractions import Fraction as Fr

sys.path.insert(0, __file__.rsplit('/', 1)[0])
from poly import (peval, isolate_roots, count_roots, sturm_chain,
                  squarefree, cauchy_bound, to_int_poly, refine_interval,
                  pmul, padd, psub, trim)
from k6core import MP

HERE = __file__.rsplit('/', 1)[0]

# ---------------------------------------------------------------- model
x3 = [Fr(c) for c in MP['x3']]
x5 = [Fr(c) for c in MP['x5']]
x6 = [Fr(c) for c in MP['x6']]

def cmul(p, q):
    """(re, im) coefficient-list multiplication (low -> high)."""
    pr, pi = p; qr, qi = q
    n = len(pr) + len(qr) - 1
    re = [0] * n; im = [0] * n
    for i, a in enumerate(pr):
        for j, b in enumerate(qr): re[i + j] += a * b
        for j, b in enumerate(qi): im[i + j] += a * b
    for i, a in enumerate(pi):
        for j, b in enumerate(qr): im[i + j] += a * b
        for j, b in enumerate(qi): re[i + j] -= a * b
    return (re, im)

def tipow(s):
    z = ([1], [0]); base = ([0, 1], [1, 0])
    for _ in range(s):
        z = cmul(z, base)
    return z

RE11, IM11 = tipow(11)
RE9, IM9 = tipow(9)
RE11 = [Fr(c) for c in RE11]; IM11 = [Fr(c) for c in IM11]
RE9 = [Fr(c) for c in RE9]; IM9 = [Fr(c) for c in IM9]

# independent hardcoded constants (published decic/octic lists)
IM11_PUB = [-1, 0, 55, 0, -330, 0, 462, 0, -165, 0, 11, 0]       # 11t^10-165t^8+462t^6-330t^4+55t^2-1
RE11_PUB = [0, -11, 0, 165, 0, -462, 0, 330, 0, -55, 0, 1]        # t^11-55t^9+330t^7-462t^5+165t^3-11t
IM9_PUB = [1, 0, -36, 0, 126, 0, -84, 0, 9, 0]                    # 9t^8-84t^6+126t^4-36t^2+1
RE9_PUB = [0, 9, 0, -84, 0, 126, 0, -36, 0, 1]                    # t^9-36t^7+126t^5-84t^3+9t

T = [Fr(0), Fr(1)]                       # t
T2M3 = [Fr(0), Fr(-3), Fr(0), Fr(1)]     # t^3 - 3t = Re((t+i)^3)
M3T2M1 = [Fr(-1), Fr(0), Fr(3)]          # 3t^2 - 1 = Im((t+i)^3)
T2M3_POLY = [Fr(-3), Fr(0), Fr(1)]       # t^2 - 3

def mulc(c, p): return [Fr(c) * q for q in p]

S65 = padd(x5, x6)          # x5+x6
D65 = psub(x6, x5)          # x6-x5
S36 = padd(x3, x6)          # x3+x6
D36 = psub(x6, x3)          # x6-x3

# ---------------------------------------------------------------- zones
with open(HERE + '/../outputs/k6bounds-zones.json') as f:
    ZB = json.load(f)
Z = {k: [Fr(v[0]), Fr(v[1])] for k, v in ZB.items()}
for k in ('a1', 'b1', 'a2', 'b2', 'sigma6'):
    assert k in Z, k
MID = {k: (Z[k][0] + Z[k][1]) / 2 for k in Z}
assert MID['a1'] < MID['b1'] < MID['a2'] < MID['b2']
# sqrt3 bracket (K2657: 1.732050807 < sqrt3 < 1.732050808, certified in (a1,b1))
SQ3_LO = Fr(1732050807, 10 ** 9)
SQ3_HI = Fr(1732050808, 10 ** 9)
assert MID['a1'] < SQ3_LO and SQ3_HI < MID['b1'], "sqrt3 bracket inside (a1,b1)"

# ---------------------------------------------------------------- helpers
def census(name, poly, hi=Fr(40)):
    """Complete Sturm root census of poly on (1, hi]: count, 1e-9 zones,
    placement vs boundary midpoints, no roots beyond hi (Cauchy check),
    no rational roots. Returns list of (zone_lo, zone_hi, placement)."""
    ip = to_int_poly(poly)
    cb = cauchy_bound(ip)
    ch = sturm_chain(squarefree(poly))
    n_total = count_roots(ch, Fr(1), cb)
    n_beyond = count_roots(ch, hi, cb)
    assert n_beyond == 0, (name, "roots beyond", hi)
    irr, rat = isolate_roots(poly, Fr(1), hi)
    assert rat == [], (name, "rational roots in range", rat)
    zones = []
    for (lo, hi_z) in irr:
        zl, zh = refine_interval(ch, lo, hi_z, Fr(1, 10 ** 9))
        mid = (zl + zh) / 2
        if mid < MID['a1']: place = "below_a1"
        elif mid < MID['b1']: place = "in_(a1,b1)"
        elif mid < MID['a2']: place = "in_(b1,a2)"
        elif mid < MID['b2']: place = "in_(a2,b2)"
        else: place = "above_b2"
        zones.append((zl, zh, place))
    # rational roots: candidates p/q, p | const, q | lead (nonzero const only)
    q = trim(poly[:])
    while q and q[0] == 0:
        q = q[1:]                       # deflate t factors (root 0, not in (1,hi])
    if q:
        ip2 = to_int_poly(q)
        const = int(ip2[0]); lead = int(ip2[-1])
        pdiv = [d for d in range(1, abs(const) + 1) if const % d == 0]
        qdiv = [d for d in range(1, abs(lead) + 1) if lead % d == 0]
        for pd in pdiv:
            for qd in qdiv:
                for sp in (1, -1):
                    for sq in (1, -1):
                        c = Fr(sp * pd, sq * qd)
                        assert peval(q, c) != 0, (name, "rational root", c)
    return zones, n_total

def zones_overlap(z1, z2):
    return z1[0] < z2[1] and z2[0] < z1[1]

LOG = []
def log(s=""):
    print(s)
    LOG.append(s)

# ================================================================ M1: identities
log("== TIE-type identities (exact, int/Fraction) ==")
assert S65 == mulc(-2, pmul(T, IM11)), "x5+x6 == -2t*Im11 FAILED"
log("x5+x6  == -2t*Im((t+i)^11)  OK")
assert D65 == mulc(-2, RE11), "x6-x5 == -2*Re11 FAILED"
log("x6-x5  == -2*Re((t+i)^11)  OK")
assert S36 == mulc(-2, pmul(IM9, T2M3)), "x3+x6 identity FAILED"
log("x3+x6  == -2*(t^3-3t)*Im((t+i)^9)  OK")
assert D36 == mulc(-2, pmul(RE9, M3T2M1)), "x6-x3 identity FAILED"
log("x6-x3  == -2*(3t^2-1)*Re((t+i)^9)  OK")
assert IM11 == [Fr(c) for c in IM11_PUB], "Im11 constant list mismatch"
assert RE11 == [Fr(c) for c in RE11_PUB], "Re11 constant list mismatch"
assert IM9 == [Fr(c) for c in IM9_PUB], "Im9 constant list mismatch"
assert RE9 == [Fr(c) for c in RE9_PUB], "Re9 constant list mismatch"
log("independent constant lists (decic/octic) match OK")
assert T2M3 == [Fr(c) for c in [0, -3, 0, 1]] and M3T2M1 == [Fr(c) for c in [-1, 0, 3]]
re3, im3 = tipow(3)
assert [Fr(c) for c in re3] == T2M3 and trim([Fr(c) for c in im3]) == M3T2M1
log("Re/Im((t+i)^3) = t^3-3t / 3t^2-1 cross-derivation OK")

# ================================================================ M2: censuses
log("")
log("== complete exchange-point censuses on (1,40] (Sturm, 1e-9 zones) ==")
EXPECT = {
    "x5+x6": { "below_a1": 1, "in_(a1,b1)": 0, "in_(b1,a2)": 0,
               "in_(a2,b2)": 1, "above_b2": 0 },
    "x6-x5": { "below_a1": 1, "in_(a1,b1)": 0, "in_(b1,a2)": 1,
               "in_(a2,b2)": 0, "above_b2": 1 },
    "x3+x6": { "below_a1": 1, "in_(a1,b1)": 1, "in_(b1,a2)": 1,
               "in_(a2,b2)": 0, "above_b2": 0 },
    "x6-x3": { "below_a1": 0, "in_(a1,b1)": 1, "in_(b1,a2)": 0,
               "in_(a2,b2)": 0, "above_b2": 1 },
}
POLY = {"x5+x6": S65, "x6-x5": D65, "x3+x6": S36, "x6-x3": D36}
RESULT = {}
for nm in ("x5+x6", "x6-x5", "x3+x6", "x6-x3"):
    zones, ntot = census(nm, POLY[nm])
    cnt = {}
    for (zl, zh, place) in zones:
        cnt[place] = cnt.get(place, 0) + 1
    for place, c in EXPECT[nm].items():
        assert cnt.get(place, 0) == c, (nm, place, cnt.get(place, 0), c)
    log(f"[{nm}] roots in (1,40]: {len(zones)} (total on (1,Cauchy): {ntot}), "
        f"no rational roots, none beyond 40")
    for (zl, zh, place) in sorted(zones, key=lambda z: z[0]):
        log(f"     zone [{float(zl):.9f}, {float(zh):.9f}]  {place}")
    RESULT[nm] = [(str(zl), str(zh), place) for (zl, zh, place) in zones]

# sqrt3 from t^2-3: isolate, place in (a1,b1), bracket containment
sq_zones, _ = census("t^2-3", T2M3_POLY)
assert len(sq_zones) == 1 and sq_zones[0][2] == "in_(a1,b1)", sq_zones
sq3_zone = (sq_zones[0][0], sq_zones[0][1])
assert zones_overlap(sq3_zone, (SQ3_LO, SQ3_HI)), "sqrt3 zone vs published bracket"
log(f"[t^2-3] sqrt3 zone [{float(sq3_zone[0]):.9f}, {float(sq3_zone[1]):.9f}] in (a1,b1), "
    "overlaps K2657's published bracket (same root) OK")

# both x3+x6 and x6-x3 vanish at sqrt3 (zone overlap)
z36s = [z for z in RESULT["x3+x6"] if z[2] == "in_(a1,b1)"]
z36d = [z for z in RESULT["x6-x3"] if z[2] == "in_(a1,b1)"]
assert len(z36s) == 1 and len(z36d) == 1
assert zones_overlap((Fr(z36s[0][0]), Fr(z36s[0][1])), sq3_zone), "x3+x6 sqrt3 overlap"
assert zones_overlap((Fr(z36d[0][0]), Fr(z36d[0][1])), sq3_zone), "x6-x3 sqrt3 overlap"
log("x3+x6 and x6-x3 both vanish at sqrt3 (zone overlap certified) — the collapse point OK")

# sigma6: Im11's (a2,b2) root is the same root as K2657's sigma6
z55 = [z for z in RESULT["x5+x6"] if z[2] == "in_(a2,b2)"]
assert len(z55) == 1
sig_zone = (Fr(z55[0][0]), Fr(z55[0][1]))
assert zones_overlap(sig_zone, (Z['sigma6'][0], Z['sigma6'][1])), "sigma6 zone overlap"
log("x5+x6's (a2,b2) root zone overlaps K2657's published sigma6 zone — same root OK")

# cross-check: x5+x6 unique root in the published sigma6 bracket (3.40,3.41)
ch65 = sturm_chain(squarefree(S65))
assert count_roots(ch65, Fr(340, 100), Fr(341, 100)) == 1
log("x5+x6 has exactly 1 root in (3.40,3.41) (K2657 bracket re-verified) OK")

# ================================================================ summary
log("")
log("== Theorem A (sigma6 = cot(pi/11)) assembly ==")
log("M1  x5+x6 = -2t*Im((t+i)^11)                          [machine, exact]")
log("M2  Im11: unique root in (a2,b2) = sigma6's zone; 1 more in (1,a1);")
log("    none in (a1,b1)/(b1,a2)/(b2,40]; no rational roots [machine, Sturm]")
log("H1  roots of Im11 are exactly cot(m*pi/11), m=1..10   [hand: (cot phi + i)")
log("    = e^{i phi}/sin phi  =>  Im = sin(11 phi)/sin^11 phi]")
log("H2  cot decreasing; cot(m pi/11) > 1 iff 4m < 11      [hand: integers]")
log("    => roots in (1,inf) are exactly cot(pi/11), cot(2pi/11)")
log("H3  2pi/11 > pi/6 (12>11) => cot(2pi/11) < sqrt3;     [hand: integers]")
log("    sqrt3 in (a1,b1) and b1 < a2                       [K2657, machine]")
log("=>  the unique root of x5+x6 in (a2,b2), sigma6, is cot(pi/11).  QED")
log("")
log("== Theorem B (exchange census) labels (hand, via H1 + integer checks) ==")
LABELS = {
    "x5+x6": [("below_a1", "cot(2pi/11)"), ("in_(a2,b2)", "cot(pi/11) = sigma6")],
    "x6-x5": [("below_a1", "cot(5pi/22)"), ("in_(b1,a2)", "cot(3pi/22)"),
              ("above_b2", "cot(pi/22)")],
    "x3+x6": [("below_a1", "cot(2pi/9)"), ("in_(a1,b1)", "sqrt3 = cot(pi/6)"),
              ("in_(b1,a2)", "cot(pi/9)")],
    "x6-x3": [("in_(a1,b1)", "sqrt3 = cot(pi/6)"), ("above_b2", "cot(pi/18)")],
}
for nm, labs in LABELS.items():
    places = [z[2] for z in RESULT[nm]]
    for place, lab in labs:
        assert place in places, (nm, place)
    log(f"[{nm}] " + "; ".join(f"{p} -> {l}" for p, l in labs))
log("")
log("consequences: (i) only exchange point in (a1,b1) is sqrt3 (both sum and")
log("diff — the collapse); (ii) only exchange point in (a2,b2) is sigma6 =")
log("cot(pi/11) (sum only); (iii) no rational exchange points (all factors")
log("rational-root-free) — consistent with the Olmsted corollary (K2656).")
log("")
log("K6COT OK")

# ---------------------------------------------------------------- outputs
with open(HERE + '/../outputs/k6cot-zones.json', 'w') as f:
    json.dump({
        "identities": {
            "x5+x6": "-2t*Im((t+i)^11)",
            "x6-x5": "-2*Re((t+i)^11)",
            "x3+x6": "-2*(t^3-3t)*Im((t+i)^9)",
            "x6-x3": "-2*(3t^2-1)*Re((t+i)^9)",
        },
        "sqrt3_zone": [str(sq3_zone[0]), str(sq3_zone[1])],
        "sigma6": {
            "zone": [str(sig_zone[0]), str(sig_zone[1])],
            "identification": "cot(pi/11)",
            "k2657_published_zone": [str(Z['sigma6'][0]), str(Z['sigma6'][1])],
        },
        "censuses": RESULT,
        "labels": LABELS,
    }, f, indent=1)
print("\nzones written to outputs/k6cot-zones.json")
