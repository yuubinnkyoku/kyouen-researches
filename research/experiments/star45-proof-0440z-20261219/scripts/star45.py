#!/usr/bin/env python3
"""star45.py — (★) and (P3) universalized to k=4 and k=5, on top of the
certified C4 / C5 W/D maps, plus the coincidence censuses CC4 / CC5.

(★)_k:  W(t) != 2*|H_i(t)| for every rational t > 1 and every rung height
         index i in {0..k}  (W/2 is never a rung height).
(P3)_k: pos(t) = #{i : 2*|H_i(t)| < W(t)} <= POSMAX_k for every rational t > 1.
CC_k:   the complete set of REAL points of the valid line where
         W(t) = 2*|H_i(t)| for some i (the coincidence census; for k=3 this
         is K2648's Corollary CC3 = exactly {2+sqrt(3)}).

Design (all exact, deterministic; mirrors star3.py of the k=3 kit):
- The published walk states (c4-proof-0312z: 31 pieces / 30 boundaries;
  c5-proof-0415z: 52 pieces / 51 boundaries) certify, for every piece i and
  its claim pair (w_i, d_i), that W(t) = w_i(t) on the valid region
  (Lambda_{i-1}, Lambda_i), where Lambda_j is the unique irrational root of
  the W-crossing boundary poly zpoly_j in its certified zone (boundaries
  with wA == wB are D-only crossings: the W claim is unchanged there, so the
  W map is coarser than the (W,D) map; we work on W-pieces = maximal runs of
  pieces sharing one w polynomial).
- For each W-piece with claim w and valid region (vl, vr):
    atoms A(+,-)_i = w - (+-2)*H_i, i = 0..k  (2(k+1) polynomials).
    Roots are isolated with the kit machinery (collect_breakpoints: dedupe,
    Sturm isolation, shared-root merge, distinct-root shrink, coverage
    audit OVERLAPS must stay empty).
  - (★): a rational root of any atom inside the valid region would be a
    genuine coincidence (W = w there by the certified map) -> violation.
    All rational roots are found exactly by isolate_roots.
  - CC: every irrational atom root inside the valid region is a coincidence
    point; roots in the neighbouring boundary zones are classified by the
    exact shared-root test (gcd + Sturm count in the zone intersection):
    shared -> the coincidence IS the boundary point Lambda (a boundary
    coincidence, also found from the adjacent W-piece; deduped by boundary
    index); distinct -> separated by exact bisection (both roots pinned by
    their own Sturm chains) and kept iff inside the valid region.
  - (P3): pos is constant on cells free of atom roots; representatives are
    the zone dyadics of every coincidence zone (clipped to the valid
    region), the boundary-zone dyadics of every boundary coincidence, and
    midpoints between consecutive cuts; pos is computed exactly (integer
    evaluations scaled by den^DEG) at every representative.
- Tail: beyond the Cauchy bound of all atoms of the last W-piece no atom
  has a root, so pos is constant on (Bt, inf); one representative at Bt+1.
- Recognition of census points: exact divisibility of the squarefree atom
  by a fixed table of irreducible candidate polynomials (quadratic
  irrationals, O8, sigma4/sigma2 polynomials, k=4/k=5 crossing polynomials)
  plus the boundary names inherited from K2650/K2652.

Usage: python3 star45.py 4|5
"""
import sys, json
from fractions import Fraction as Fr
from math import gcd

K = int(sys.argv[1])
assert K in (4, 5)
if K == 4:
    sys.path.insert(0, "k4")
    import c4core as C
    WS = json.load(open("k4/walk-state.json"))
    OUT = "star4-report.json"
else:
    sys.path.insert(0, "k5")
    import k5core2 as C
    WS = json.load(open("k5/k5walk-state.json"))
    OUT = "star5-report.json"

from poly import (isolate_roots, sturm_chain, count_roots, squarefree, pgcd,
                  cauchy_bound, to_int_poly, refine_interval, psub, padd,
                  pmul, pdivmod, trim)

DEG = C.DEG
P, B = WS["pieces"], WS["boundaries"]
NP = len(P)
H = [C.M["H%d" % j] for j in range(K + 1)]      # H_0..H_k (signed polys)
TWO_H = [[2 * c for c in H[j]] for j in range(K + 1)]

def log(*a):
    print(*a, file=sys.stderr, flush=True)

def fint(p):
    """walk-state poly (list of coefficient strings) -> int poly list."""
    out = []
    for c in p:
        f = Fr(c)
        assert f.denominator == 1, ("non-integer claim coefficient", c)
        out.append(int(f))
    return out

# ---------------- W-pieces -----------------------------------------------
# boundary j sits between piece j and piece j+1.  W-crossing iff wA != wB.
wb = [j for j in range(len(B)) if B[j]["wA"] != B[j]["wB"]]
for j in wb:
    kinds = [e[0] for e in B[j]["bpoly"]]
    assert "w" in kinds, ("wA!=wB but no w crossing poly", j)
for j in range(len(B)):
    if j not in wb:
        assert B[j]["wA"] == B[j]["wB"]

# chains + zones of the W-crossing boundaries
WCH = {}   # j -> (sturm chain of squarefree zpoly, l, r)
for j in wb:
    zp = [Fr(c) for c in B[j]["zpoly"]]
    sf = squarefree(zp)
    ch = sturm_chain(sf)
    WCH[j] = (ch, Fr(B[j]["l"]), Fr(B[j]["r"]))
    # certify: exactly one root in the zone, none rational
    zs, rs = isolate_roots(zp, Fr(B[j]["l"]), Fr(B[j]["r"]))
    assert len(zs) == 1 and not rs, ("boundary zone not unique-irrational", j)
    # and exactly one root of zpoly in the zone by Sturm on the chain
    assert count_roots(ch, Fr(B[j]["l"]), Fr(B[j]["r"])) == 1, (j,)

# W-piece list: (q, first_piece, last_piece, w int poly)
runs = []
start = 0
for j in list(wb) + [NP - 1]:
    # piece j is the last of the current run when boundary j is a W-crossing,
    # or when j == NP-1 (last piece ends the last run)
    if j == NP - 1:
        runs.append((start, NP - 1))
        break
    runs.append((start, j))
    start = j + 1
# runs: list of (s, e); W-piece q has w = P[s]['w'], pieces s..e
assert len(runs) == len(wb) + 1
log("K=%d: %d pieces, %d boundaries, %d W-crossings -> %d W-pieces"
    % (K, NP, len(B), len(wb), len(runs)))

# ---------------- recognition table ------------------------------------
REC = [
    ("sqrt(2)", [Fr(-2), Fr(0), Fr(1)]),
    ("sqrt(3)", [Fr(-3), Fr(0), Fr(1)]),
    ("sqrt(5)", [Fr(-5), Fr(0), Fr(1)]),
    ("sqrt(7)", [Fr(-7), Fr(0), Fr(1)]),
    ("1+sqrt(2)", [Fr(-1), Fr(-2), Fr(1)]),
    ("1+sqrt(3)", [Fr(-2), Fr(-2), Fr(1)]),
    ("1+sqrt(5)", [Fr(-4), Fr(-2), Fr(1)]),
    ("2+sqrt(2)", [Fr(2), Fr(-4), Fr(1)]),
    ("2+sqrt(3)", [Fr(1), Fr(-4), Fr(1)]),
    ("2+sqrt(5)", [Fr(-1), Fr(-4), Fr(1)]),
    ("2+sqrt(7)", [Fr(-3), Fr(-4), Fr(1)]),
    ("3+sqrt(2)", [Fr(7), Fr(-6), Fr(1)]),
    ("3+2*sqrt(2)", [Fr(1), Fr(-6), Fr(1)]),
    ("(1+sqrt(5))/2", [Fr(-1), Fr(-1), Fr(1)]),
    ("O8 root (t^8-28t^6+70t^4-28t^2+1)",
     [Fr(x) for x in [1, 0, -28, 0, 70, 0, -28, 0, 1]]),
    ("sigma2 poly (9t^8-84t^6+126t^4-36t^2+1)",
     [Fr(x) for x in [1, 0, -36, 0, 126, 0, -84, 0, 9]]),
    ("sigma4 poly (7t^6-35t^4+21t^2-1)",
     [Fr(x) for x in [-1, 0, 21, 0, -35, 0, 7]]),
    ("k4 beta poly (9t^6-53t^4+59t^2-7)",
     [Fr(x) for x in [-7, 0, 59, 0, -53, 0, 9]]),
    ("k4 gamma poly (5t^4-22t^2+5)",
     [Fr(x) for x in [5, 0, -22, 0, 5]]),
    ("k4 delta poly (t^4-5t^2+2)",
     [Fr(x) for x in [2, 0, -5, 0, 1]]),
    ("k5 f_a1", [Fr(x) for x in [-2, 12, 72, -16, -252, -56, 168, -16, -18, 12]]),
    ("k5 f_b1", [Fr(x) for x in [2, 20, -40, -240, 28, 504, 56, -240, -14, 20]]),
    ("k5 f_a2", [Fr(x) for x in [2, -20, -30, 240, 28, -504, 28, 240, -30, -20, 2]]),
    ("k5 f_b2", [Fr(x) for x in [0, -16, 42, 96, -224, 0, 196, -96, -48, 16, 2]]),
]
BNAMES = {
    4: {0: "beta4", 9: "sqrt(3)", 11: "gamma4", 12: "sigma4", 13: "delta4",
        16: "1+sqrt(2)", 22: "2+sqrt(3)"},
    5: {12: "a1", 13: "sig1", 14: "b1", 17: "sqrt(3)", 24: "sigma4",
        27: "1+sqrt(2)", 30: "a2", 31: "sig2", 32: "b2", 40: "2+sqrt(3)",
        42: "2+sqrt(7)", 43: "O8 root ~5.0273"},
}

def recognize(sf_poly, zl, zr):
    """exact recognition: candidate is recognized iff it SHARES the root
    isolated by (sf_poly, zone) -- gcd nonconstant with a root in the zone."""
    hits = []
    for (nm, cand) in REC:
        if shared_root(cand, [Fr(c) for c in sf_poly], zl, zr):
            hits.append(nm)
    return hits

def f2s(x):
    return str(x)

def approx_dec(ch, l, r, digits=24):
    """decimal approximation of the single root in (l, r) via bisection"""
    for _ in range(200):
        if r - l < Fr(1, 10**(digits + 2)):
            break
        m = (l + r) / 2
        if count_roots(ch, l, m) == 1:
            r = m
        else:
            l = m
    v = (l + r) / 2
    # format with digits
    scale = 10**digits
    n = (v.numerator * scale) // v.denominator
    s = str(n)
    return s[:-digits] + "." + s[-digits:]

# ---------------- helpers ----------------------------------------------
def separate(cha, zl, zr, chb, bl, br):
    """alpha (isolated by cha in (zl,zr)) vs Lambda (isolated by chb in
    (bl,br)), assumed DISTINCT.  Returns -1 (alpha < Lambda) or +1."""
    lo = max(zl, bl); hi = min(zr, br)
    assert lo < hi, ("no overlap to separate in", zl, zr, bl, br)
    for _ in range(400):
        m = (lo + hi) / 2
        ca = count_roots(cha, zl, m)
        cb = count_roots(chb, bl, m)
        if ca and not cb:
            return -1
        if cb and not ca:
            return +1
        if ca and cb:
            hi = m
        else:
            lo = m
    raise RuntimeError("separate did not converge")

def shared_root(pa, pb, lo, hi):
    """exact same-root test for polys pa, pb on (lo, hi)."""
    g = pgcd([Fr(c) for c in pa], [Fr(c) for c in pb])
    if not g or len(g) <= 1:
        return None
    g2 = squarefree([Fr(c) for c in g])
    if len(g2) <= 1:
        return None
    zs, rs = isolate_roots(g2, lo, hi)
    if len(zs) + len(rs) == 1:
        return (zs, rs)
    return None

def ev_int(poly, m):
    return C.ev(poly, m)

def pos_at(w, m):
    wv = ev_int(w, m)
    assert wv > 0, ("nonpositive W claim", str(m))
    s = []
    for j in range(K + 1):
        hv = ev_int(H[j], m)
        if 2 * abs(hv) < wv:
            s.append(j)
    return s

# ---------------- main sweep --------------------------------------------
report = {
    "K": K,
    "npieces": NP,
    "nboundaries": len(B),
    "wboundaries": wb,
    "nwpieces": len(runs),
    "star_violations": [],      # rational coincidences (must stay empty)
    "coincidences": [],         # census records
    "pos_map": [],              # per W-piece pos sequences
    "maxpos": 0,
    "coverage_cuts": 0,
    "representatives": 0,
}

# global census dedupe: boundary coincidences by wb index
boundary_coinc = {}   # wboundary j -> record

for q, (s, e) in enumerate(runs):
    w = fint(P[s]["w"])
    # valid region (vl, vr): vl = Lambda of W-crossing boundary s-1 (or 1),
    # vr = Lambda of W-crossing boundary e (or inf)
    if s == 0:
        vl, vl_zone, vl_ch = Fr(1), None, None
        jleft = None
    else:
        jleft = s - 1
        assert jleft in WCH
        vl_ch, vl_l, vl_r = WCH[jleft]
        vl_zone = (vl_l, vl_r)
        vl = None  # irrational; represented by its zone
    if e == NP - 1:
        vr, vr_zone, vr_ch = None, None, None
        jright = None
    else:
        jright = e
        assert jright in WCH
        vr_ch, vr_l, vr_r = WCH[jright]
        vr_zone = (vr_l, vr_r)
        vr = None

    # search window
    lo_w = Fr(1) if s == 0 else WCH[jleft][1]
    # atoms
    atoms = []
    for j in range(K + 1):
        atoms.append(("Wp", j, 1, psub(w, TWO_H[j])))    # w - 2H_j
        atoms.append(("Wm", j, 1, psub(w, [-c for c in TWO_H[j]])))  # w + 2H_j
    Bt = Fr(0)
    for (kind, j, sg, poly) in atoms:
        if poly:
            Bt = max(Bt, cauchy_bound(to_int_poly([Fr(c) for c in poly])))
    Bt = Bt + 2
    hi_w = Bt if e == NP - 1 else WCH[jright][2]
    assert lo_w < hi_w, (q, s, e)

    import time as _t; _t0 = _t.time()
    n_ov = len(C.OVERLAPS)
    rats, zones = C.collect_breakpoints(atoms, lo_w, hi_w)
    log("   collect: %.1fs" % (_t.time() - _t0))
    assert len(C.OVERLAPS) == n_ov, ("OVERLAPS audit", C.OVERLAPS[n_ov:])
    log("W-piece %d (pieces %d..%d): window (%s, %s), %d rats, %d zones"
        % (q, s, e, f2s(lo_w), f2s(hi_w), len(rats), len(zones)))

    # ---- classify rational roots (star) ----
    for r0 in rats:
        inside = True
        if jleft is not None:
            # r0 vs Lambda_left: Lambda_left is the unique zpoly root in zone
            ch, zl, zr = WCH[jleft]
            if r0 <= zl:
                inside = False
            elif r0 >= zr:
                pass  # right of the zone -> inside (for now)
            else:
                # strictly inside the boundary zone but rational: cannot be
                # the irrational Lambda; side by Sturm
                inside = (count_roots(ch, zl, r0) == 1)
        if inside and jright is not None:
            ch, zl, zr = WCH[jright]
            if r0 >= zr:
                inside = False
            elif r0 <= zl:
                pass
            else:
                inside = (count_roots(ch, zl, r0) == 0)
        if inside:
            # genuine coincidence at a rational point: check with brute
            Wb, Db = C.brute_WD(r0)
            wv = ev_int(w, r0)
            assert wv == Wb, ("map mismatch at rational root", str(r0))
            report["star_violations"].append(
                {"t": f2s(r0), "wpiece": q, "w": [str(c) for c in w]})
            log("  !! STAR VIOLATION at t=%s" % r0)

    # ---- classify zones (census) ----
    valid_zones = []   # (zone, clipped_l, clipped_r, at_boundary or None)
    for z in zones:
        zl, zr, chz, zpoly = z[0], z[1], z[2], z[3]
        # refine for cleanliness
        zl2, zr2 = refine_interval(chz, zl, zr, Fr(1, 10**12))
        z = [zl2, zr2, chz, zpoly]
        zl, zr = zl2, zr2
        at_b = None
        valid = True
        # left edge
        if jleft is not None:
            chb, bl, br = WCH[jleft]
            if zr <= bl:
                pass  # strictly left of the boundary zone -> outside valid
                valid = False
            elif zl >= br:
                pass  # strictly right -> inside (so far)
            else:
                shr = shared_root(squarefree([Fr(c) for c in zpoly]),
                                  squarefree([Fr(c) for c in B[jleft]["zpoly"]]),
                                  max(zl, bl), min(zr, br))
                if shr:
                    at_b = jleft
                else:
                    side = separate(chz, zl, zr, chb, bl, br)
                    if side < 0:
                        valid = False
        if valid and jright is not None:
            chb, bl, br = WCH[jright]
            if zl >= br:
                valid = False   # strictly right of right boundary zone
            elif zr <= bl:
                pass
            else:
                shr = shared_root(squarefree([Fr(c) for c in zpoly]),
                                  squarefree([Fr(c) for c in B[jright]["zpoly"]]),
                                  max(zl, bl), min(zr, br))
                if shr:
                    at_b = jright
                else:
                    side = separate(chz, zl, zr, chb, bl, br)
                    if side > 0:
                        valid = False
        if not valid:
            continue
        valid_zones.append((z, zl, zr, at_b))

    # ---- census records ----
    for (z, cl, cr, at_b) in valid_zones:
        zl, zr, chz, zpoly = z
        attribs = []
        for j in range(K + 1):
            for sg, apoly in ((1, psub(w, TWO_H[j])),
                              (-1, psub(w, [-c for c in TWO_H[j]]))):
                if not apoly:
                    continue
                shr = shared_root(squarefree([Fr(c) for c in apoly]),
                                  squarefree([Fr(c) for c in zpoly]),
                                  zl, zr)
                if shr:
                    attribs.append({"i": j, "sign": sg})
        assert attribs, ("no attribution for census zone", q, str(zl))
        sf = squarefree([Fr(c) for c in zpoly])
        sf_int = to_int_poly(sf)
        rec_names = recognize(sf, zl, zr)
        appr = approx_dec(chz, zl, zr)
        bname = None
        if at_b is not None:
            bname = BNAMES.get(K, {}).get(at_b)
            if at_b not in boundary_coinc:
                boundary_coinc[at_b] = {
                    "wboundary": at_b, "name": bname,
                    "zone": [f2s(zl), f2s(zr)],
                    "minpoly": [str(c) for c in sf_int],
                    "attribs": [], "pieces": set(),
                    "recognitions": rec_names, "approx": appr}
            boundary_coinc[at_b]["attribs"] = sorted(
                set(json.dumps(a) for a in boundary_coinc[at_b]["attribs"]) |
                set(json.dumps(a) for a in attribs))
            boundary_coinc[at_b]["attribs"] = [
                json.loads(x) for x in boundary_coinc[at_b]["attribs"]]
            boundary_coinc[at_b]["pieces"].add(q)
            boundary_coinc[at_b]["recognitions"] = sorted(
                set(boundary_coinc[at_b]["recognitions"]) | set(rec_names))
        else:
            # numeric value for display (bisection on the zone)
            report["coincidences"].append({
                "wpiece": q, "pieces": [s, e],
                "zone": [f2s(zl), f2s(zr)],
                "minpoly": [str(c) for c in sf_int],
                "attribs": attribs,
                "recognitions": rec_names,
                "at_wboundary": None, "approx": appr,
            })
        log("  coincidence: wpiece %d zone (%s, %s) attribs %s %s"
            % (q, f2s(zl), f2s(zr), attribs, rec_names))

    # ---- pos map ----
    # Breakpoints of the valid region in order: left edge, interior
    # coincidence zones (collect order = sorted), right edge.  Boundary
    # coincidences (at_b) coincide with the piece's own left/right edge
    # and are NOT duplicated.  Every cell between consecutive breakpoints
    # is root-free for the atoms, so pos is constant there; one exact
    # representative per cell is computed.
    BPs = []   # entries: ("alg", chain, l, r) or ("rat", value)
    if s == 0:
        BPs.append(("rat", Fr(1)))
    else:
        chb, bl, br = WCH[jleft]
        BPs.append(("alg", chb, bl, br))
    n_int = 0
    for (z, cl, cr, at_b) in valid_zones:
        if at_b is None:
            BPs.append(("alg", z[2], z[0], z[1]))
            n_int += 1
    if e == NP - 1:
        BPs.append(("rat", Bt))
    else:
        chb, bl, br = WCH[jright]
        BPs.append(("alg", chb, bl, br))

    def rep_between(P, Q):
        """a rational strictly between breakpoint P (left) and Q (right)."""
        if P[0] == "rat" and Q[0] == "rat":
            return (P[1] + Q[1]) / 2
        if P[0] == "rat":
            assert P[1] < Q[2], ("rat left edge not below zone", P[1], str(Q[2]))
            return (P[1] + Q[2]) / 2
        if Q[0] == "rat":
            assert P[3] < Q[1], ("zone not below rat right edge", str(P[3]), str(Q[1]))
            return (P[3] + Q[1]) / 2
        chA, al, ar = P[1], P[2], P[3]
        chB, bl2, br2 = Q[1], Q[2], Q[3]
        if ar <= bl2:
            return (ar + bl2) / 2
        lo = max(al, bl2); hi = min(ar, br2)
        assert lo < hi, ("overlap bisection with empty overlap")
        for _ in range(400):
            m = (lo + hi) / 2
            a_left = count_roots(chA, al, m) == 1
            b_left = count_roots(chB, bl2, m) == 1
            if a_left and not b_left:
                return m
            if a_left and b_left:
                hi = m
            else:
                lo = m
        raise RuntimeError("rep_between did not converge")

    reps = []
    for i in range(len(BPs) - 1):
        reps.append(rep_between(BPs[i], BPs[i + 1]))
    if e == NP - 1:
        reps.append(Bt + 1)     # tail cell (last breakpoint, inf)
    # dedupe, keep order
    seen = set(); rep2 = []
    for m in reps:
        if m not in seen:
            seen.add(m); rep2.append(m)
    reps = rep2
    report["representatives"] += len(reps)
    seq = []
    for m in reps:
        pj = pos_at(w, m)
        seq.append({"m": f2s(m), "pos": len(pj), "set": pj})
        if len(pj) > report["maxpos"]:
            report["maxpos"] = len(pj)
    report["pos_map"].append({"wpiece": q, "pieces": [s, e],
                              "n_interior": n_int,
                              "seq": seq})
    log("  pos seq: %s" % [x["pos"] for x in seq])

# boundary coincidences -> census
for j in sorted(boundary_coinc):
    bc = boundary_coinc[j]
    bc["pieces"] = sorted(bc["pieces"])
    report["coincidences"].append({
        "wpiece": None, "pieces": bc["pieces"],
        "zone": bc["zone"], "minpoly": bc["minpoly"],
        "attribs": bc["attribs"], "recognitions": bc["recognitions"],
        "at_wboundary": j, "name": bc["name"], "approx": bc["approx"],
    })

# ---------------- brute spot-checks of the pos machinery ---------------
# (independent integer verification at rational points: W by full subset
# enumeration; compare pos and (star) directly)
import random
rnd = random.Random(20261219 + K)
spot = []
# Farey-style points
for bb in range(2, 25):
    for aa in range(bb + 1, min(7 * bb, 4 * bb) + 1):
        if gcd(aa, bb) == 1:
            spot.append(Fr(aa, bb))
spot = sorted(set(spot))
# random irreducible fractions
cnt = 0
while cnt < 120:
    bb = rnd.randrange(2, 4000)
    aa = rnd.randrange(bb + 1, 30 * bb)
    if gcd(aa, bb) == 1:
        spot.append(Fr(aa, bb)); cnt += 1
# targeted points near every W-boundary zone and every coincidence zone
tgt = []
for j in wb:
    zl, zr = Fr(B[j]["l"]), Fr(B[j]["r"])
    for e in (Fr(1, 10**6), Fr(1, 10**7), Fr(1, 10**8)):
        tgt.append(zl - e); tgt.append(zr + e)
for rec0 in report["coincidences"]:
    zl, zr = Fr(rec0["zone"][0]), Fr(rec0["zone"][1])
    for e in (Fr(1, 10**6), Fr(1, 10**7), Fr(1, 10**8)):
        tgt.append(zl - e); tgt.append(zr + e)
tgt = [x for x in tgt if x > Fr(1)]
spot.extend(tgt)
spot = sorted(set(spot))
log("spot points: %d" % len(spot))

def wpiece_of(m):
    """index of the W-piece whose valid region contains m (rational)."""
    for qq, (ss, ee) in enumerate(runs):
        if ss == 0:
            lo_ok = m > Fr(1)
        else:
            ch, zl, zr = WCH[ss - 1]
            lo_ok = (m >= zr) or (count_roots(ch, zl, m) == 1)
        if ee == NP - 1:
            hi_ok = True
        else:
            ch, zl, zr = WCH[ee]
            hi_ok = (m <= zl) or (count_roots(ch, zl, m) == 0)
        if lo_ok and hi_ok:
            return qq
    raise AssertionError("no W-piece contains %s" % m)

spot_report = {"n": len(spot), "star_ok": 0, "pos_ok": 0, "map_ok": 0,
               "maxpos_seen": 0, "violations": []}
for m in spot:
    Wb, Db = C.brute_WD(m)
    assert Db >= Wb, ("R0 violation", str(m))
    qq = wpiece_of(m)
    w = fint(P[runs[qq][0]]["w"])
    wv = ev_int(w, m)
    if wv != Wb:
        spot_report["violations"].append({"t": f2s(m), "kind": "map",
                                         "got": wv, "want": Wb})
    else:
        spot_report["map_ok"] += 1
    # star: W != 2|H_i|
    ok = True
    for j in range(K + 1):
        hv = ev_int(H[j], m)
        if Wb == 2 * abs(hv):
            ok = False
            spot_report["violations"].append({"t": f2s(m), "kind": "star",
                                               "i": j})
    if ok:
        spot_report["star_ok"] += 1
    # pos
    pj = []
    for j in range(K + 1):
        hv = ev_int(H[j], m)
        if 2 * abs(hv) < Wb:
            pj.append(j)
    if len(pj) > report["maxpos"]:
        spot_report["violations"].append({"t": f2s(m), "kind": "pos",
                                           "pos": len(pj)})
    else:
        spot_report["pos_ok"] += 1
    spot_report["maxpos_seen"] = max(spot_report["maxpos_seen"], len(pj))
report["spot"] = spot_report
report["star_violations_count"] = len(report["star_violations"])
report["coincidence_count"] = len(report["coincidences"])

json.dump(report, open(OUT, "w"), indent=1)
log("=== DONE K=%d: maxpos=%d coincidences=%d star_violations=%d spot(map/star/pos)=%d/%d/%d"
    % (K, report["maxpos"], report["coincidence_count"],
       report["star_violations_count"], spot_report["map_ok"],
       spot_report["star_ok"], spot_report["pos_ok"]))
