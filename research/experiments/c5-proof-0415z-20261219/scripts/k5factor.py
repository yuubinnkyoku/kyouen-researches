#!/usr/bin/env python3
"""k5factor.py — O8 factorization, closed forms for sigma1/b43, and
gcd-certification of the structural boundary census (kit addendum 2).

New results (all exact, Fraction arithmetic; deterministic):

  1. O8 = t^8-28t^6+70t^4-28t^2+1 (k=4's H4, the k=5 alternation octic)
     is REDUCIBLE over Q:
        O8 = qp * qm,
        qp = t^4 + 4t^3 - 6t^2 - 4t + 1,
        qm = t^4 - 4t^3 - 6t^2 + 4t + 1   (qm(t) = qp(-t)).
     w-identities (w = t - 1/t):  qp = (t^2-1)^2 + 4t(t^2-1) - 4t^2 and
     qm = (t^2-1)^2 - 4t(t^2-1) - 4t^2, i.e. q_pm / t^2 = w^2 +- 4w - 4.
     Each quartic is irreducible over Z (monic; no integer-quadratic
     factorization with constant +-1) and has EXACTLY ONE root in (1, inf)
     (Sturm): qp's is sigma1, qm's is b43.

  2. CLOSED FORMS (exact field verification in Q(sqrt2, sqrt(4 -+ 2sqrt2))):
        sigma1 = (sqrt2 - 1) + sqrt(4 - 2*sqrt2)   ~ 1.496605762665489
        b43    = (1 + sqrt2)     + sqrt(4 + 2*sqrt2)   ~ 5.027339492125848
     sigma1 is a root of qp (minimal polynomial: qp, degree 4 — NOT the
     full octic); b43 is a root of qm.  Both verified exactly by evaluation
     in the biquadratic field (basis 1, a, b, ab; a^2 = 2, b^2 = 4 -+ 2a)
     and by float agreement with the Sturm-refined roots to < 1e-12.

  3. INHERITANCE MECHANISM (b43): the boundary-43 crossing polynomial
     z43 (from k5walk-state.json) is EXACTLY divisible by qm:
        z43 = qm * (4t^5 - 8t^4 - 8t^2 - 4t)  (cofactor roots noted).
     So the b43 boundary is gcd-certified as a qm (hence O8) root — the
     k=5 map inherits k=4's H4 structure through an explicit factor.

  4. CENSUS CERTIFICATION: for every boundary j of the 52-piece map and
     every named structural polynomial (sqrt3, 1+sqrt2, 2+sqrt3, 2+sqrt7,
     sigma4_k4, qp, qm, O8), we certify either
        (a) gcd(zpoly_j, struct) has a root in zone_j  -> CERTIFIED hit, or
        (b) struct has NO root in zone_j (Sturm)      -> no hit.
     This upgrades the k5verify census (zone-proximity observation) to
     gcd-certified status and proves completeness (no boundary other than
     the census hits carries any structural root).

  5. CROSS-MAP CHECK (k=4): the c4 kit's 31-piece walk state (fetched to
     c4walk-state.json if present) is checked for qp/qm/O8-root boundaries.
"""
import sys, json
from fractions import Fraction as Fr
from poly import (padd, psub, pmul, pdivmod, peval, pgcd, to_int_poly,
                  squarefree, sturm_chain, count_roots, isolate_roots,
                  cauchy_bound)

def _find_c4():
    for p in ("c4walk-state.json", "scripts/c4walk-state.json", "../scripts/c4walk-state.json"):
        try:
            open(p)
            return p
        except FileNotFoundError:
            continue
    raise FileNotFoundError("c4walk-state.json")


def _find_state():
    for p in ("outputs/k5walk-state.json", "k5walk-state.json", "../outputs/k5walk-state.json"):
        try:
            open(p)
            return p
        except FileNotFoundError:
            continue
    raise FileNotFoundError("k5walk-state.json")

def log(*a):
    print(*a, flush=True)

def chain_of(p):
    return sturm_chain([Fr(c) for c in p])

def sgn(x):
    return (x > 0) - (x < 0)

# ---------------- polynomials (poly[i] = coeff of t^i) ----------------------
O8 = [Fr(c) for c in [1, 0, -28, 0, 70, 0, -28, 0, 1]]
qp = [Fr(c) for c in [1, -4, -6, 4, 1]]    # t^4 + 4t^3 - 6t^2 - 4t + 1
qm = [Fr(c) for c in [1, 4, -6, -4, 1]]    # t^4 - 4t^3 - 6t^2 + 4t + 1
STRUCT = {
    "sqrt3":     [Fr(-3), Fr(0), Fr(1)],
    "1+sqrt2":   [Fr(-1), Fr(-2), Fr(1)],
    "2+sqrt3":   [Fr(1), Fr(-4), Fr(1)],
    "2+sqrt7":   [Fr(-3), Fr(-4), Fr(1)],
    "sigma4_k4": [Fr(-1), Fr(0), Fr(21), Fr(0), Fr(-35), Fr(0), Fr(7)],
    "qp": qp, "qm": qm, "O8": O8,
}

# ---------------- 1. factorization + w-identities --------------------------
log("[1] O8 factorization")
assert pmul(qp, qm) == O8, "qp*qm != O8"
log("    O8 = qp * qm  with qp = t^4+4t^3-6t^2-4t+1, qm = t^4-4t^3-6t^2+4t+1  [OK]")
# w-identities: qp = (t^2-1)^2 + 4t(t^2-1) - 4t^2 ; qm = ... - 4t(t^2-1) ...
base = [Fr(1), Fr(0), Fr(-2), Fr(0), Fr(1)]        # (t^2-1)^2 = t^4-2t^2+1
wp = base[:]; wp[3] += 4; wp[1] -= 4; wp[2] -= 4    # + 4t(t^2-1) - 4t^2
wm = base[:]; wm[3] -= 4; wm[1] += 4; wm[2] -= 4    # - 4t(t^2-1) - 4t^2
assert wp == qp and wm == qm, ("w-identity", wp, wm)
log("    w-identities: qp = (t^2-1)^2 + 4t(t^2-1) - 4t^2, qm = (t^2-1)^2 - 4t(t^2-1) - 4t^2  [OK]")
log("    i.e. with w = t - 1/t:  qp/t^2 = w^2 + 4w - 4,  qm/t^2 = w^2 - 4w - 4")
# irreducibility of the quartics over Z (monic: any proper factorization is
# (t^2+at+c)(t^2+bt+d) with c,d = +-1 integer, a,b integer)
import itertools
def irreducible_quartic_over_Z(p):
    # p monic quartic; check no factorization into monic integer quadratics
    for c in (1, -1):
        for d in (1, -1):
            # t^4 + (a+b)t^3 + (c+d+ab)t^2 + (ad+bc)t + cd
            # match p: p3 = a+b, p2 = c+d+ab, p1 = ad+bc, p0 = cd
            if p[4] != 1 or p[0] != c * d:
                continue
            for a in range(-20, 21):
                b = p[3] - a
                if p[2] == c + d + a * b and p[1] == a * d + b * c:
                    return False
    return True
assert irreducible_quartic_over_Z([int(c) for c in qp]), "qp reducible"
assert irreducible_quartic_over_Z([int(c) for c in qm]), "qm reducible"
log("    qp, qm irreducible over Z (no monic integer-quadratic factorization)  [OK]")
# unique root in (1, inf)
for nm, p in (("qp", qp), ("qm", qm)):
    ch = chain_of(p)
    cb = cauchy_bound(to_int_poly(p))
    n1 = count_roots(ch, Fr(1), Fr(int(cb) + 1))
    assert n1 == 1, ("root count", nm, n1)
    log("    %s has exactly 1 root in (1, Cauchy=%d]  [OK]" % (nm, int(cb) + 1))

# ---------------- 2. closed forms (exact field verification) ----------------
def fmul(x, y, c0, c1):
    # basis (1, a, b, ab), a^2 = 2, b^2 = c0 + c1*a
    T = {
    (0,0):[(0,1)], (0,1):[(1,1)], (0,2):[(2,1)], (0,3):[(3,1)],
    (1,0):[(1,1)], (1,1):[(0,2)], (1,2):[(3,1)], (1,3):[(2,2)],
    (2,0):[(2,1)], (2,1):[(3,1)], (2,2):[(0,c0),(1,c1)], (2,3):[(1,c0),(0,2*c1)],
    (3,0):[(3,1)], (3,1):[(2,2)], (3,2):[(1,c0),(0,2*c1)], (3,3):[(0,2*c0),(1,2*c1)],
    }
    r = [Fr(0)] * 4
    for i in range(4):
        for j in range(4):
            if x[i] == 0 or y[j] == 0:
                continue
            for (k, m) in T[(i, j)]:
                r[k] += x[i] * y[j] * m
    return r

def feval(p, x, c0, c1):
    res = [Fr(0)] * 4
    xp = [Fr(1), Fr(0), Fr(0), Fr(0)]
    for c in p:
        for k in range(4):
            res[k] += Fr(c) * xp[k]
        xp = fmul(xp, x, c0, c1)
    return res

def iszero(v):
    return all(c == 0 for c in v)

log("[2] closed forms (exact)")
# sanity of the field arithmetic: (a+b)^2 = 6 - 2a + 2b^2/... check t^2-2 at a
assert iszero(feval([Fr(-2), Fr(0), Fr(1)], [Fr(0), Fr(1), Fr(0), Fr(0)], Fr(4), Fr(-2)))
# sigma1 = (sqrt2-1) + sqrt(4-2sqrt2) = -1 + a + b, b^2 = 4 - 2a
sig1 = [Fr(-1), Fr(1), Fr(1), Fr(0)]
assert iszero(feval(qp, sig1, Fr(4), Fr(-2))), "qp(sigma1) != 0"
assert not iszero(feval(qm, sig1, Fr(4), Fr(-2))), "qm(sigma1) == 0?!"
# b43 = (1+sqrt2) + sqrt(4+2sqrt2) = 1 + a + b, b^2 = 4 + 2a
b43 = [Fr(1), Fr(1), Fr(1), Fr(0)]
assert iszero(feval(qm, b43, Fr(4), Fr(2))), "qm(b43) != 0"
assert not iszero(feval(qp, b43, Fr(4), Fr(2))), "qp(b43) == 0?!"
log("    sigma1 = (sqrt2-1) + sqrt(4-2sqrt2): qp(sigma1) = 0 exactly (qm(sigma1) != 0)  [OK]")
log("    b43    = (1+sqrt2) + sqrt(4+2sqrt2): qm(b43) = 0 exactly (qp(b43) != 0)  [OK]")
# float agreement with Sturm-refined roots
def refine(p, lo, hi, tol=Fr(1, 10**13)):
    while hi - lo > tol:
        mid = (lo + hi) / 2
        if sgn(peval(p, lo)) != sgn(peval(p, mid)):
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2
import math
f_sig1 = (math.sqrt(2) - 1) + math.sqrt(4 - 2 * math.sqrt(2))
f_b43 = (1 + math.sqrt(2)) + math.sqrt(4 + 2 * math.sqrt(2))
zs, _ = isolate_roots(qp, Fr(1), Fr(2))
r_qp = refine(qp, zs[0][0], zs[0][1])
zs2, _ = isolate_roots(qm, Fr(5), Fr(6))
r_qm = refine(qm, zs2[0][0], zs2[0][1])
assert abs(float(r_qp) - f_sig1) < 1e-12, ("sigma1 float", float(r_qp), f_sig1)
assert abs(float(r_qm) - f_b43) < 1e-12, ("b43 float", float(r_qm), f_b43)
log("    float agreement: qp-root %.15f == closed form %.15f (diff < 1e-12)" % (float(r_qp), f_sig1))
log("                  qm-root %.15f == closed form %.15f (diff < 1e-12)" % (float(r_qm), f_b43))
# sigma1 is the k=5 interior alternation point (b13); b43 is boundary 43
st = json.load(open(_find_state()))
B = st["boundaries"]
assert count_roots(chain_of(qp), Fr(B[13]["l"]), Fr(B[13]["r"])) == 1, "qp root not in b13 zone"
assert count_roots(chain_of(qm), Fr(B[43]["l"]), Fr(B[43]["r"])) == 1, "qm root not in b43 zone"
log("    qp's (1,inf) root lies in boundary-13 zone (sigma1); qm's in boundary-43 zone  [OK]")

# ---------------- 3. inheritance mechanism at b43 ---------------------------
log("[3] b43 crossing factorization")
z43 = [Fr(c) for c in B[43]["zpoly"]]
Q, R = pdivmod(z43, qm)
assert all(c == 0 for c in R), "z43 not divisible by qm"
log("    z43 = qm * %s   (exact, R = 0)" % ([int(c) for c in Q],))
# cofactor roots in (1, inf)
chq = sturm_chain(Q)
cbq = cauchy_bound(to_int_poly(Q))
nq = count_roots(chq, Fr(1), Fr(int(cbq) + 1))
log("    cofactor roots in (1, Cauchy=%d]: %d" % (int(cbq) + 1, nq))
# b13's zpoly and qp
z13 = [Fr(c) for c in B[13]["zpoly"]]
g13 = pgcd(z13, qp)
log("    gcd(z13, qp) = %s (degree %d)" % ([int(c) for c in g13], len(g13) - 1))
g13b = pgcd(z13, O8)
log("    gcd(z13, O8) = %s (degree %d)" % ([int(c) for c in g13b], len(g13b) - 1))

# ---------------- 4. census certification -----------------------------------
log("[4] census certification (all %d boundaries x 8 structural polys)" % len(B))
census_cert = {}
for j in range(len(B)):
    zp = [Fr(c) for c in B[j]["zpoly"]]
    lo, hi = Fr(B[j]["l"]), Fr(B[j]["r"])
    hits = []
    for nm, sp in STRUCT.items():
        g = pgcd(zp, [Fr(c) for c in sp])
        shared = len(g) > 1 and count_roots(chain_of(g), lo, hi) == 1
        if shared:
            hits.append(nm)
        else:
            # no hit allowed: structural poly must have NO root in the zone
            assert count_roots(chain_of(sp), lo, hi) == 0, \
                ("zone-proximity hit without gcd share", j, nm)
    if hits:
        census_cert[str(j)] = hits
log("    CERTIFIED census: %s" % json.dumps(census_cert))
# expected: 13:[qp,O8], 17:[sqrt3], 24:[sigma4_k4], 27:[1+sqrt2],
#           40:[2+sqrt3], 42:[2+sqrt7], 43:[qm,O8]
EXPECT = {"13": ["qp", "O8"], "17": ["sqrt3"], "24": ["sigma4_k4"],
          "27": ["1+sqrt2"], "40": ["2+sqrt3"], "42": ["2+sqrt7"],
          "43": ["qm", "O8"]}
assert census_cert == EXPECT, ("census mismatch", census_cert)
log("    matches expected census {13:qp+O8, 17:sqrt3, 24:sigma4_k4, 27:1+sqrt2, 40:2+sqrt3, 42:2+sqrt7, 43:qm+O8}  [OK]")
log("    all other (boundary, struct) pairs: no shared root AND no zone-proximity root  [completeness OK]")

# ---------------- 5. cross-map check (k=4) -----------------------------------
log("[5] cross-map check (k=4 31-piece map)")
try:
    st4 = json.load(open(_find_c4()))
except FileNotFoundError:
    log("    c4walk-state.json not present — skipped (fetch from c4 kit to run)")
else:
    B4 = st4["boundaries"]
    hits4 = {}
    for j in range(len(B4)):
        zp = [Fr(c) for c in B4[j]["zpoly"]]
        lo, hi = Fr(B4[j]["l"]), Fr(B4[j]["r"])
        for nm in ("qp", "qm", "O8"):
            sp = STRUCT[nm]
            g = pgcd(zp, [Fr(c) for c in sp])
            if len(g) > 1 and count_roots(chain_of(g), lo, hi) == 1:
                hits4.setdefault(str(j), []).append(nm)
            else:
                assert count_roots(chain_of(sp), lo, hi) == 0, ("k4 zone hit", j, nm)
    log("    k=4 boundaries carrying qp/qm/O8 roots: %s" % json.dumps(hits4))

# ---------------- 6. outputs -------------------------------------------------
out = {
    "O8_factorization": {
        "O8": [int(c) for c in O8],
        "qp": [int(c) for c in qp], "qm": [int(c) for c in qm],
        "w_identities": "qp/t^2 = w^2+4w-4, qm/t^2 = w^2-4w-4 with w = t-1/t",
        "irreducible": True,
        "roots_in_1_inf": {"qp": 1, "qm": 1},
    },
    "closed_forms": {
        "sigma1": {"form": "(sqrt2-1)+sqrt(4-2*sqrt2)", "float": "%.15f" % f_sig1,
                    "minimal_poly": "qp", "boundary": 13},
        "b43": {"form": "(1+sqrt2)+sqrt(4+2*sqrt2)", "float": "%.15f" % f_b43,
                 "minimal_poly": "qm", "boundary": 43},
    },
    "z43_factorization": {"qm_times": [int(c) for c in Q],
                           "cofactor_roots_in_1_inf": nq},
    "gcd_z13_qp": [int(c) for c in g13],
    "census_certified": census_cert,
    "deterministic": True,
}
import os
outdir = "outputs" if os.path.isdir("outputs") else "."
json.dump(out, open(os.path.join(outdir, "k5factor-report.json"), "w"), indent=1)
log("[6] wrote %s" % os.path.join(outdir, "k5factor-report.json"))
log("K5FACTOR OK")

