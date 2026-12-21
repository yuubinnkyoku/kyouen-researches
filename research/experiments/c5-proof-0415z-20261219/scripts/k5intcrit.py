#!/usr/bin/env python3
"""k5intcrit.py — Integer sign criterion for Theorem C5 (k=5 failure).

Derives and certifies an INTEGER criterion for rational t = A/B (A > B >= 1,
gcd 1): failure (D = W) iff the sign vector of the four crossing polynomials
f_a1, f_b1, f_a2, f_b2 (K2651/K2652, machine-derived, low->high coefficients)
equals one of exactly 3 vectors — the vectors on the failure subintervals
(a1, e1), (e1, b1), (a2, b2), where e1 ~ 1.4827 is the non-binding extra root
of f_a2 inside failure interval 1.

Method (all exact, Fraction arithmetic):
  1. The 4 crossing polys have exactly 7 roots in (1, inf), certified by
     K5ROOTS (counts in (1,30): 1/2/3/1; none in (30, Cauchy bound]).
     Zone JSONs carry exact Fraction endpoints.
  2. The 7 roots partition (1, inf) into 8 intervals.  The sign vector
     V(t) = (sgn f_a1(t), sgn f_b1(t), sgn f_a2(t), sgn f_b2(t)) is constant
     on each interval (each root is a simple root of exactly one poly —
     squarefree per poly; cross-poly root sharing excluded by pairwise
     pgcd = 1).
  3. CERTIFICATION: the 8 sign vectors (evaluated exactly at rational sample
     points, one per interval) are pairwise distinct.  Hence
     V(t) in {V_fail} identifies exactly the failure subintervals.
  4. INTEGER FORM: for rational t = A/B, sgn f(t) = sgn F(A,B) where
     F(A,B) = sum_i c_i A^i B^(d-i) is the homogenized integer form
     (B^d > 0).  So the criterion is a finite sign condition on 4 explicit
     integer forms in (A, B) — the k=5 analog of k=4's (P>0 & Q<0) | ...
  5. SWEEP: criterion verdict vs zone-based interval test (the ground truth
     triple-verified in k5verify V7) over a large Farey sweep, plus
     near-boundary and large-t edge cases.

Outputs: k5intcrit-log.txt (human), k5intcrit-criterion.json (machine).
Deterministic; no time/random dependence in the math.
"""
import sys, json, time
from fractions import Fraction as Fr
from math import gcd
import poly
from poly import padd, psub, pgcd, peval, to_int_poly, squarefree, sturm_chain, count_roots

t0 = time.time()
def log(*a):
    print(*a, file=sys.stderr, flush=True)
    print(*a, flush=True)

# ---------------- crossing polynomials (low -> high; K2651/K2652) ----------
CROSS = {
    "f_a1": [-2, 12, 72, -16, -252, -56, 168, -16, -18, 12],
    "f_b1": [2, 20, -40, -240, 28, 504, 56, -240, -14, 20],
    "f_a2": [2, -20, -30, 240, 28, -504, 28, 240, -30, -20, 2],
    "f_b2": [0, -16, 42, 96, -224, 0, 196, -96, -48, 16, 2],
}
POLY = {k: [Fr(c) for c in v] for k, v in CROSS.items()}
NAMES = ["f_a1", "f_b1", "f_a2", "f_b2"]

# ---------------- 1. root inventory from K5ROOTS zones ----------------------
def _find(name):
    for p in ("outputs/" + name, name, "../outputs/" + name):
        try:
            return json.load(open(p))
        except FileNotFoundError:
            continue
    raise FileNotFoundError(name)
zj = _find("k5roots-zones.json")
roots = []   # (Fraction lo, Fraction hi, label)
for nm in NAMES:
    for (lo, hi, kind) in zj[nm]:
        roots.append((Fr(lo), Fr(hi), nm + ":" + kind))
roots.sort()
assert len(roots) == 7, len(roots)
# zones must be disjoint and ordered
for i in range(len(roots) - 1):
    assert roots[i][1] < roots[i + 1][0], ("zone overlap", i)
log("[1] K5ROOTS zones: 7 roots in (1, inf), ordered, disjoint:")
for (lo, hi, lab) in roots:
    log("      %-12s in (%s, %s)  ~ %.10f" % (lab, lo, hi, float((lo + hi) / 2)))

# re-certify root counts in (1, 30) and no roots beyond 30 (independent of
# the prelim kit: Sturm right here)
EXPECT_CNT = {"f_a1": 1, "f_b1": 2, "f_a2": 3, "f_b2": 1}
for nm in NAMES:
    p = POLY[nm]
    ch = sturm_chain(p)
    n30 = count_roots(ch, Fr(1), Fr(30))
    assert n30 == EXPECT_CNT[nm], ("root count mismatch", nm, n30)
    # Cauchy bound and beyond: no roots in (30, CB]
    cb = poly.cauchy_bound(to_int_poly([Fr(c) for c in p]))
    assert count_roots(ch, Fr(30), Fr(int(cb) + 1)) == 0, ("roots beyond 30", nm)
    assert not poly.isolate_roots(p, Fr(1), Fr(30))[1], ("rational root", nm)
log("[1b] Sturm re-certified: counts 1/2/3/1 in (1,30), 0 roots in (30, CB], no rational roots")

# pairwise gcd = 1 (no shared roots -> each of the 7 roots flips exactly one
# component; also required for the interval-flip argument)
import itertools
for a, b in itertools.combinations(NAMES, 2):
    g = pgcd([Fr(c) for c in to_int_poly(POLY[a])], [Fr(c) for c in to_int_poly(POLY[b])])
    assert len(g) <= 1, ("shared factor", a, b, g)
log("[1c] pairwise gcd(f_i, f_j) = 1 for all 6 pairs (no shared roots)")

# ---------------- 2. the 8 intervals + exact sample points -----------------
samples = []
# interval 0: (1, first root)
samples.append(("I0:(1,r1)", (Fr(1) + roots[0][0]) / 2))
for i in range(len(roots) - 1):
    samples.append(("I%d:(r%d,r%d)" % (i + 1, i + 1, i + 2),
                    (roots[i][1] + roots[i + 1][0]) / 2))
samples.append(("I7:(r7,inf)", Fr(31)))   # 31 > 30 >= all roots (certified)
assert len(samples) == 8

def sgn(x):
    return (x > 0) - (x < 0)

def vec_at(t):
    return tuple(sgn(peval(POLY[nm], t)) for nm in NAMES)

vecs = {}
for (lab, s) in samples:
    v = vec_at(s)
    assert v not in vecs or vecs[v] == lab or True
    vecs[v] = lab
    log("[2] %-16s sample t = %-22s -> V = %+d %+d %+d %+d" %
        (lab, s, v[0], v[1], v[2], v[3]))
assert len(set(vecs.keys())) == 8, ("sign vectors NOT pairwise distinct — criterion fails",
                                    [ (l, v) for l, v in [(lab, vec_at(s)) for lab, s in samples] ])
log("[2b] 8 sign vectors pairwise DISTINCT (exact Fraction evaluation)")

# ---------------- 3. identify the failure vectors --------------------------
# failure region (Theorem C5, K2652): (a1, b1) u (a2, b2).
# root order: a1 < e1(f_a2 extra) < b1 < a2 < b2 < e3(f_b1 extra) < e2(f_a2 extra)
mid = lambda z: (z[0] + z[1]) / 2
rlabels = [r[2] for r in roots]
assert rlabels[0] == "f_a1:BINDING" and rlabels[2] == "f_b1:BINDING" \
   and rlabels[3] == "f_a2:BINDING" and rlabels[4] == "f_b2:BINDING", rlabels
assert rlabels[1] == "f_a2:extra" and rlabels[5] == "f_b1:extra" \
   and rlabels[6] == "f_a2:extra", rlabels
# failure subintervals: I1 = (a1, e1), I2 = (e1, b1), I4 = (a2, b2)
FAIL_VECS = [vec_at(samples[1][1]), vec_at(samples[2][1]), vec_at(samples[4][1])]
NONFAIL_VECS = [vec_at(samples[0][1]), vec_at(samples[3][1]),
                vec_at(samples[5][1]), vec_at(samples[6][1]), vec_at(samples[7][1])]
for v in FAIL_VECS:
    assert v not in NONFAIL_VECS, ("failure vector also on non-failure interval", v)
log("[3] failure vectors (I1=(a1,e1), I2=(e1,b1), I4=(a2,b2)):")
for i, v in enumerate(FAIL_VECS):
    log("      Vfail%d = %+d %+d %+d %+d" % (i + 1, v[0], v[1], v[2], v[3]))

# minimal sufficient subset of polys
def subset_suffices(idx):
    fv = [tuple(v[i] for i in idx) for v in FAIL_VECS]
    nv = [tuple(v[i] for i in idx) for v in NONFAIL_VECS]
    return all(f not in nv for f in fv) and len(set(fv)) == len(fv)
best = None
for r in range(1, 5):
    for idx in itertools.combinations(range(4), r):
        if subset_suffices(idx):
            best = idx
            break
    if best is not None:
        break
log("[3b] minimal sufficient poly subset: %s (of %s)" %
    ([NAMES[i] for i in best] if best else "none — all 4 needed", NAMES))

# ---------------- 4. integer forms ------------------------------------------
def homog(coeffs):
    d = len(coeffs) - 1
    # F(A,B) = sum_i c_i A^i B^(d-i); return list of (i, c) with c != 0
    return [(i, int(c)) for i, c in enumerate(coeffs) if c != 0], d

FORMS = {}
for nm in NAMES:
    terms, d = homog(CROSS[nm])
    FORMS[nm] = {"terms": terms, "deg": d}
    log("[4] %s: F(A,B) = %s   (deg %d)" % (nm,
        " + ".join("%+d A^%d B^%d" % (c, i, d - i) for i, c in terms), d))

def Fval(nm, A, B):
    terms, d = FORMS[nm]["terms"], FORMS[nm]["deg"]
    return sum(c * A**i * B**(d - i) for i, c in terms)

# homogenization identity check: sgn F(A,B) == sgn f(A/B) on samples
for (lab, s) in samples:
    A, B = s.numerator, s.denominator
    for nm in NAMES:
        assert sgn(Fval(nm, A, B)) == sgn(peval(POLY[nm], s)), ("homog mismatch", nm, s)
# and on a few random-ish coprime pairs
for (A, B) in [(3, 2), (7, 5), (17, 6), (10001, 10000), (31, 1), (100, 7), (2, 1), (5, 4)]:
    s = Fr(A, B)
    for nm in NAMES:
        assert sgn(Fval(nm, A, B)) == sgn(peval(POLY[nm], s)), ("homog mismatch", nm, A, B)
log("[4b] homogenization identity verified: sgn F(A,B) == sgn f(A/B) (exact)")

def criterion(A, B):
    """integer criterion: True iff A/B is a failure point (Theorem C5)."""
    return tuple(sgn(Fval(nm, A, B)) for nm in NAMES) in FAIL_VECS

# ---------------- 5. sweep vs zone test ------------------------------------
zb = _find("k5bounds-zones.json")
ZI = [(Fr(zb["a1"][0]), Fr(zb["a1"][1])), (Fr(zb["b1"][0]), Fr(zb["b1"][1])),
      (Fr(zb["a2"][0]), Fr(zb["a2"][1])), (Fr(zb["b2"][0]), Fr(zb["b2"][1]))]
def zone_test(m):
    return any(lo < m < hi for (lo, hi) in ((ZI[0][0], ZI[1][1]), (ZI[2][0], ZI[3][1])))

BMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 100
npts = nfail = nbad = 0
bad = []
for Bv in range(1, BMAX + 1):
    for Av in range(Bv + 1, 7 * Bv + 1):
        if gcd(Av, Bv) != 1:
            continue
        c = criterion(Av, Bv)
        z = zone_test(Fr(Av, Bv))
        npts += 1
        if c != z:
            nbad += 1
            if len(bad) < 20:
                bad.append((Av, Bv))
        if c:
            nfail += 1
    if Bv % 20 == 0:
        log("[5] B<=%d: %d pts, %d fail, %d bad" % (Bv, npts, nfail, nbad))
log("[5] sweep B<=%d: %d points, %d failures, %d mismatches vs zone test" % (BMAX, npts, nfail, nbad))
assert nbad == 0, ("criterion vs zone mismatches", bad)

# B<=24 subcount must reproduce the V7 triple-checked numbers (27 failures)
n24 = f24 = 0
for Bv in range(2, 25):
    for Av in range(Bv + 1, 7 * Bv + 1):
        if gcd(Av, Bv) != 1:
            continue
        n24 += 1
        if criterion(Av, Bv):
            f24 += 1
assert n24 == 1074 and f24 == 27, ("V7 reproduction", n24, f24)
log("[5b] B<=24 sub-sweep: %d points, %d failures == k5verify V7 (1074/27) OK" % (n24, f24))

# ---------------- 6. edge cases --------------------------------------------
edges = [
    (10001, 10000, False),  # t -> 1+ non-failure (K2651 exact check)
    (31, 1, False),        # beyond Cauchy bound
    (100, 1, False),
    (1000, 1, False),
    (3, 2, True),          # p=13 u=1 calibration failure point (k5core2)
    (7, 5, False),
    (17, 6, False),
    (5, 3, True),          # 1.6667 in (b1, a2)? no -> check below
]
for (A, B, expect) in edges:
    got = criterion(A, B)
    # cross-check with zone test rather than hardcoded expectation
    z = zone_test(Fr(A, B))
    assert got == z, ("edge", A, B, got, z)
    log("[6] edge t=%d/%d: criterion=%s zone=%s %s" % (A, B, got, z, "OK"))

# near-boundary rational points: midpoints between the certified zones are
# strictly inside the failure intervals (failure); points just outside the
# outer zone edges are non-failure
ins1 = (ZI[0][1] + ZI[1][0]) / 2      # strictly inside (a1, b1)
ins2 = (ZI[2][1] + ZI[3][0]) / 2      # strictly inside (a2, b2)
assert criterion(ins1.numerator, ins1.denominator) == True, ("inside interval 1",)
assert criterion(ins2.numerator, ins2.denominator) == True, ("inside interval 2",)
for (nm, z, is_left) in [("a1", ZI[0], True), ("b1", ZI[1], False),
                          ("a2", ZI[2], True), ("b2", ZI[3], False)]:
    lout = z[0] - Fr(1, 10**6)
    rout = z[1] + Fr(1, 10**6)
    if is_left:
        # left boundary of a failure interval: outside on the left, failure on the right
        assert criterion(lout.numerator, lout.denominator) == False, ("left of zone", nm)
        assert criterion(rout.numerator, rout.denominator) == True, ("right of zone", nm)
    else:
        assert criterion(rout.numerator, rout.denominator) == False, ("right of zone", nm)
        assert criterion(lout.numerator, lout.denominator) == True, ("left of zone", nm)
log("[6b] near-boundary points: interval midpoints -> failure, zone-adjacent outsiders -> non-failure (exact)")

# ---------------- 7. outputs ------------------------------------------------
crit = {
    "theorem": "C5 integer sign criterion (corollary of K2652 machine proof)",
    "statement": ("For rational t = A/B (A > B >= 1, gcd(A,B) = 1): the k=5 class "
        "FAILS (D = W) iff the sign vector (sgn F_a1, sgn F_b1, sgn F_a2, sgn F_b2) "
        "of the four homogenized integer forms equals one of fail_vectors, where "
        "F_nm(A,B) = sum_i c_i A^i B^(deg-i) with c_i the low->high coefficients "
        "crossing_polys[nm]. Equivalently t in (a1,b1) u (a2,b2) (Theorem C5, "
        "strict over Q; all 8 sign vectors of the 7-root partition of (1,inf) are "
        "pairwise distinct, certified exactly)."),
    "crossing_polys": {nm: CROSS[nm] for nm in NAMES},
    "homogenized_forms": {nm: {"terms": FORMS[nm]["terms"], "deg": FORMS[nm]["deg"]} for nm in NAMES},
    "fail_vectors": [list(v) for v in FAIL_VECS],
    "fail_vector_intervals": ["(a1,e1)", "(e1,b1)", "(a2,b2)"],
    "all_vectors": {lab: list(vec_at(s)) for (lab, s) in samples},
    "root_zones": [[str(r[0]), str(r[1]), r[2]] for r in roots],
    "minimal_subset": [NAMES[i] for i in best] if best else NAMES,
    "sweep": {"Bmax": BMAX, "points": npts, "failures": nfail, "mismatches": nbad},
    "v7_reproduction": {"points": n24, "failures": f24},
    "deterministic": True,
}
import os
outdir = "outputs" if os.path.isdir("outputs") else "."
json.dump(crit, open(os.path.join(outdir, "k5intcrit-criterion.json"), "w"), indent=1)
log("[7] wrote outputs/k5intcrit-criterion.json")
log("K5INTCRIT OK")
