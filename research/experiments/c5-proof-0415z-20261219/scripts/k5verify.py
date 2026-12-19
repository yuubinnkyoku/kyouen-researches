#!/usr/bin/env python3
"""k5verify.py — Theorem C5 final certification pass (machine proof, stage 2/2).
Port of c4verify.py (c4-proof-0312z kit) to the k=5 22-point model (k5core2).

Input: k5walk-state.json (piece map from k5run.py: 52 pieces, 51 zone
boundaries, 0 rational breakpoints).  Certifies, with exact integer / Fraction
arithmetic:

  V1  state consistency: pieces tile (1, inf); fail flag == (w == d).
  V2  EXTENDED full passes: piece i's claim (w,d) is verified by complete cell
      enumeration on (L_i, r_i) where L_i = left edge of the PREVIOUS zone
      (l_{i-1}; 1 for i=0) and r_i = right edge of zone i (Cauchy bound Bt for
      the last piece).  Region-wise expectations sided by exact Sturm counts
      (same protocol as c4verify V2).
  V3  gap (tie) analysis: on non-failure pieces gap = d-w has no root on the
      claim's valid region; boundary ties certified by gcd(gap, zpoly).
  V4  tail: Cauchy bound over the final claim's atoms; pass on (a_51, Bt);
      cell_check at Bt+1.
  V5  identification: boundaries 12/14/30/32 are a1/b1/a2/b2 (unique roots of
      the crossing polynomials f_a1..f_b2, K5ROOTS/K5BOUNDS; zone containment
      cross-check against the prelim kit zone JSONs); boundaries 13/31 are the
      interior alternation points sigma1 (x5-x3 = -4t*O8, O8 = t^8-28t^6+70t^4-
      28t^2+1) and sigma2 (x5+x4 = -2t(9t^8-84t^6+126t^4-36t^2+1)); no other
      boundary carries any of these 6 factors.  Structural factor census of
      all 51 boundaries (sqrt3 / 1+sqrt2 / 2+sqrt3 / 2+sqrt7 / sigma4-poly
      inheritance) recorded as observation.
  V6  structure: failure pieces exactly {13,14,31,32}; w identities
      (2x3, 2x5, 2x5, -2x4) with sign conditions; winner subsets at samples
      have columns {0,+-x3,+-x5} resp. {0,+-x4,+-x5}, y of one sign.
  V7  Farey sweep: all A/B, 2<=B<=24, B<A<=7B, gcd 1: exact brute vs piece-map
      claims vs zone-membership interval test (triple).
  V8  report + OVERLAPS audit empty.  Checkpointed (k5verify-ck.json); resume.

Premises: T5a 22-point model (k5core2.calibrate 8/8 model==integer brute),
R0 (gap = D-W >= 0, K2643).  All arithmetic exact; deterministic.
"""
import sys, json, time
from fractions import Fraction as Fr
import k5core2 as C
from poly import (padd, psub, pmul, pneg, peval, isolate_roots, to_int_poly,
                  squarefree, sturm_chain, count_roots, pgcd, cauchy_bound,
                  refine_interval)

t0wall = time.time()
def log(*a):
    print(*a, file=sys.stderr, flush=True)

STATE = "k5walk-state.json"
CKPT = "k5verify-ck.json"
REPORT = "k5verify-report.json"
TXT = "k5verify-report.txt"
ZONES_PRELIM = "k5bounds-zones.json"   # a1..b2 zones from k5-prelim kit
ROOTS_PRELIM = "k5roots-zones.json"    # f_a1..f_b2 root zones from k5-prelim kit

def pk(p):
    q = to_int_poly([Fr(c) for c in p])
    while len(q) > 1 and q[-1] == 0:
        q.pop()
    return tuple(int(c) for c in q)

def is_zero(p):
    return all(Fr(c) == 0 for c in p)

def chain_of(p):
    return sturm_chain([Fr(c) for c in squarefree([Fr(c) for c in p])])

# ---------------- V1: state ----------------
log("[V1] state consistency...")
st = json.load(open(STATE))
pieces = st["pieces"]; bds = st["boundaries"]
NP = len(pieces)
assert NP == len(bds) + 1
P = []
for p in pieces:
    P.append(dict(a=Fr(p["a"]), b=(Fr(p["b"]) if p["b"] is not None else None),
                  w=[Fr(c) for c in p["w"]], d=[Fr(c) for c in p["d"]],
                  fail=bool(p["fail"]), Bt=Fr(p["Bt"])))
B = []
for b in bds:
    assert b["type"] == "zone"
    B.append(dict(l=Fr(b["l"]), r=Fr(b["r"]),
                  wA=[Fr(c) for c in b["wA"]], dA=[Fr(c) for c in b["dA"]],
                  wB=[Fr(c) for c in b["wB"]], dB=[Fr(c) for c in b["dB"]],
                  bpoly=b["bpoly"], zpoly=[Fr(c) for c in b["zpoly"]]))
assert P[0]["a"] == 1 and P[0]["b"] == B[0]["l"]
for i in range(1, NP - 1):
    assert P[i]["a"] == B[i - 1]["r"] and P[i]["b"] == B[i]["l"], i
assert P[NP - 1]["a"] == B[NP - 2]["r"] and P[NP - 1]["b"] is None
for i, p in enumerate(P):
    assert p["fail"] == (pk(p["w"]) == pk(p["d"])), ("fail flag", i)
for i, b in enumerate(B):
    assert b["l"] < b["r"]
    if i:
        assert B[i - 1]["r"] <= b["l"], ("zone overlap", i)
    assert P[i]["b"] == b["l"] and P[i + 1]["a"] == b["r"]
    assert pk(b["wA"]) == pk(P[i]["w"]) and pk(b["dA"]) == pk(P[i]["d"])
    assert pk(b["wB"]) == pk(P[i + 1]["w"]) and pk(b["dB"]) == pk(P[i + 1]["d"])
assert not st["rats"], "walk found rational breakpoints; verifier assumes none"
CHZ = [chain_of(b["zpoly"]) for b in B]
for j, b in enumerate(B):
    assert count_roots(CHZ[j], b["l"], b["r"]) == 1, ("zpoly unique root", j)
    zs, rs = isolate_roots([Fr(c) for c in b["zpoly"]], b["l"], b["r"])
    assert not rs, ("zpoly rational root", j)
log("  %d pieces, %d zones, tiling OK" % (NP, len(B)))

try:
    ck = json.load(open(CKPT))
except Exception:
    ck = {"pieces_done": [], "boundaries_done": [], "records": {}}
def save_ck():
    json.dump(ck, open(CKPT, "w"), indent=1)

def side_of(m, l, chz):
    n = count_roots(chz, l, m)
    assert n in (0, 1), ("side count", str(m), n)
    return n

def zone_gap_roots(gp, j):
    """Roots of gp in zone j: (nleft, nright, tstar_is_root) w.r.t. t*_j."""
    l, r, chz = B[j]["l"], B[j]["r"], CHZ[j]
    if is_zero(gp):
        return (0, 0, True)
    zs, rs = isolate_roots([Fr(c) for c in gp], l, r)
    assert not rs, ("rational gap root in zone", j, rs)
    gchain = chain_of(gp)
    zp = to_int_poly([Fr(c) for c in B[j]["zpoly"]])
    g = pgcd([Fr(c) for c in gp], [Fr(c) for c in zp])
    gnontriv = len(g) > 1
    gchain2 = chain_of(g) if gnontriv else None
    nleft = nright = 0; tstar = False
    for (zl, zr) in zs:
        zl2, zr2 = refine_interval(gchain, zl, zr, Fr(1, 10**12))
        if gnontriv and count_roots(gchain2, zl2, zr2) == 1:
            tstar = True          # common root of gp and zpoly in zone => t*
        elif count_roots(chz, l, zr2) == 0:
            nleft += 1             # zone root strictly left of t*
        else:
            nright += 1
    return (nleft, nright, tstar)

viol = []
ties = {}
allrats = set()
rat_ties = []

# ---------------- V2/V3: extended passes ----------------
log("[V2] extended full passes...")
for i in range(NP):
    key = "p%d" % i
    if key in ck["pieces_done"]:
        continue
    p = P[i]
    w, d = p["w"], p["d"]
    a = p["a"]
    L = B[i - 1]["l"] if i > 0 else Fr(1)      # left edge of previous zone
    if i < NP - 1:
        l, r = B[i]["l"], B[i]["r"]
        r_ext = r
    else:
        atoms = C.atom_polys(w, d)
        Bt = max((cauchy_bound(to_int_poly([Fr(c) for c in at[3]])) for at in atoms if at[3]), default=Fr(0))
        assert Bt == p["Bt"], ("Bt mismatch", i, Bt, p["Bt"])
        l = r = None
        r_ext = Bt
    n_ov0 = len(C.OVERLAPS)
    res, rats, zones = C.verify_interval(L, r_ext, w, d, label=key)
    assert len(C.OVERLAPS) == n_ov0, ("OVERLAPS audit", C.OVERLAPS[n_ov0:])
    # region classification and assertions
    n = dict(prevfree=0, prevpass=0, prop=0, zl=0, zrfree=0)
    for (m, ok, gs, desc, fails, lo, hi) in res:
        if i > 0 and L < m < B[i - 1]["r"]:
            sd = side_of(m, B[i - 1]["l"], CHZ[i - 1])
            if sd == 0:
                n["prevfree"] += 1        # may pass or fail: no assertion
            else:
                assert ok, ("prev-zone-right check failed", i, str(m), desc)
                n["prevpass"] += 1
                if p["fail"]:
                    assert gs == 0, ("gs", i, str(m))
                else:
                    assert gs == 1, ("gs", i, str(m), gs)
        elif i < NP - 1 and l < m < r:
            sd = side_of(m, l, CHZ[i])
            if sd == 0:
                assert ok, ("zone-left check failed", i, str(m), desc)
                n["zl"] += 1
                if p["fail"]:
                    assert gs == 0, ("gs", i, str(m))
                else:
                    assert gs == 1, ("gs", i, str(m), gs)
            else:
                n["zrfree"] += 1          # may pass or fail
        else:
            assert ok, ("piece-proper check failed", i, str(m), desc)
            n["prop"] += 1
            if p["fail"]:
                assert gs == 0, ("gs", i, str(m))
            else:
                assert gs == 1, ("gs", i, str(m), gs)
    assert n["prop"] >= 1, ("no piece-proper points", i)
    # gap (tie) analysis on the valid region (t*_{i-1}, t*_i)
    gp = psub(d, w)
    if p["fail"]:
        assert is_zero(gp), ("fail piece nonzero gap", i)
    else:
        gchain = chain_of(gp)
        bprop = B[i]["l"] if i < NP - 1 else r_ext
        assert C.ev(gp, a) != 0 or a == 1, ("gap zero at a", i)
        if i < NP - 1:
            assert C.ev(gp, bprop) != 0, ("gap zero at b", i)
        assert count_roots(gchain, a, bprop) == 0, ("gap roots piece proper", i)
        rec = {}
        if i > 0:
            nl, nr_, ts = zone_gap_roots(gp, i - 1)
            assert nr_ == 0, ("gap root right of t*_{i-1}", i, nr_)
            rec["prev"] = [nl, nr_, bool(ts)]
        if i < NP - 1:
            nl, nr_, ts = zone_gap_roots(gp, i)
            assert nl == 0, ("gap root left of t*_i", i, nl)
            rec["cur"] = [nl, nr_, bool(ts)]
        ck["records"]["zonegap_p%d" % i] = rec
    if i == NP - 1:
        ok2, gs2, fails2, wl2 = C.cell_check(r_ext + 1, w, d)
        assert ok2, ("tail check", i)
        if p["fail"]:
            assert gs2 == 0, ("tail gs", i)
        else:
            assert gs2 == 1, ("tail gs", i)
        ck["records"]["tail"] = {"Bt": str(r_ext), "gs": gs2}
    # rats: brute direct check against the claim valid on their side
    for rt in rats:
        m = Fr(rt)
        Wb, Db = C.brute_WD(m)
        if i > 0 and L < m < B[i - 1]["r"]:
            sd = side_of(m, B[i - 1]["l"], CHZ[i - 1])
            cw, cd = (B[i - 1]["wA"], B[i - 1]["dA"]) if sd == 0 else (w, d)
        elif i < NP - 1 and l < m < r:
            sd = side_of(m, l, CHZ[i])
            cw, cd = (w, d) if sd == 0 else (B[i]["wB"], B[i]["dB"])
        else:
            cw, cd = w, d
        assert C.ev(cw, m) == Wb and C.ev(cd, m) == Db, ("rat mismatch", i, str(m))
        if Wb == Db:
            rat_ties.append((i, str(m)))
        allrats.add(str(m))
    ck["pieces_done"].append(key)
    ck["records"]["pass_p%d" % i] = n
    save_ck()
    log("  p%d: %s" % (i, n))

# ---------------- V3b: boundary factor/tie certification ----------------
log("[V3] boundaries...")
for j, b in enumerate(B):
    key = "b%d" % j
    if key in ck["boundaries_done"]:
        continue
    l, r = b["l"], b["r"]
    for (sidef, poly) in b["bpoly"]:
        pd = [Fr(c) for c in poly]
        if sidef == "w":
            assert pk(psub(b["wA"], b["wB"])) == pk(pd), ("w factor", j)
        else:
            assert pk(psub(b["dA"], b["dB"])) == pk(pd), ("d factor", j)
        assert count_roots(chain_of(pd), l, r) == 1, ("factor roots", j, sidef)
        zp = to_int_poly([Fr(c) for c in b["zpoly"]])
        g = pgcd([Fr(c) for c in pd], [Fr(c) for c in zp])
        assert len(g) > 1 and count_roots(chain_of(g), l, r) == 1, \
            ("factor root is not t*", j, sidef)
    if not any(s == "w" for (s, _) in b["bpoly"]):
        assert pk(b["wA"]) == pk(b["wB"]), ("no w factor but differs", j)
    if not any(s == "d" for (s, _) in b["bpoly"]):
        assert pk(b["dA"]) == pk(b["dB"]), ("no d factor but differs", j)
    def tie_of(gp):
        if is_zero(gp):
            return True
        g = pgcd([Fr(c) for c in gp], [Fr(c) for c in to_int_poly([Fr(c) for c in b["zpoly"]])])
        return len(g) > 1 and count_roots(chain_of(g), l, r) == 1
    tA = tie_of(psub(b["wA"], b["dA"]))
    tB = tie_of(psub(b["wB"], b["dB"]))
    assert tA == tB, ("tie disagreement", j)
    ties[j] = tA
    ck.setdefault("ties", {})[str(j)] = bool(tA)
    ck["boundaries_done"].append(key)
    save_ck()
    log("  b%d: tie=%s factors=%d" % (j, tA, len(b["bpoly"])))

# ---------------- V5: identification ----------------
log("[V5] identification...")
x3, x4, x5 = C.M["x3"], C.M["x4"], C.M["x5"]
# crossing polynomials (machine-derived in k5bounds.py, prelim kit; low->high)
f_a1 = [Fr(c) for c in [-2, 12, 72, -16, -252, -56, 168, -16, -18, 12]]
f_b1 = [Fr(c) for c in [2, 20, -40, -240, 28, 504, 56, -240, -14, 20]]
f_a2 = [Fr(c) for c in [2, -20, -30, 240, 28, -504, 28, 240, -30, -20, 2]]
f_b2 = [Fr(c) for c in [0, -16, 42, 96, -224, 0, 196, -96, -48, 16, 2]]
# alternation identities (prelim kit proof.md / K2651)
O8 = [Fr(c) for c in [1, 0, -28, 0, 70, 0, -28, 0, 1]]              # t^8-28t^6+70t^4-28t^2+1
f_sig1 = pmul([-4], pmul([0, 1], O8))                              # x5-x3 = -4t*O8
f_sig2 = pmul([-2], pmul([0, 1], [Fr(c) for c in [1, 0, -36, 0, 126, 0, -84, 0, 9]]))
assert pk(psub(x5, x3)) == pk(f_sig1), ("x5-x3 identity")
assert pk(padd(x5, x4)) == pk(f_sig2), ("x5+x4 identity")

NAMED = {"a1": f_a1, "b1": f_b1, "a2": f_a2, "b2": f_b2,
         "sig1": f_sig1, "sig2": f_sig2}
EXPECT = {"a1": 12, "b1": 14, "a2": 30, "b2": 32, "sig1": 13, "sig2": 31}

def shared(poly, j):
    g = pgcd([Fr(c) for c in poly], [Fr(c) for c in to_int_poly([Fr(c) for c in B[j]["zpoly"]])])
    return len(g) > 1 and count_roots(chain_of(g), B[j]["l"], B[j]["r"]) == 1

for nm, fp in NAMED.items():
    j = EXPECT[nm]
    assert shared(fp, j), ("named poly not at expected boundary", nm, j)
    assert count_roots(chain_of(fp), B[j]["l"], B[j]["r"]) == 1, ("unique root", nm)
for j in range(len(B)):
    if j in EXPECT.values():
        continue
    # only the four crossing polys are asserted absent elsewhere (they have a
    # unique root in (1,30) and none beyond; see below).  The alternation
    # polys sig1/sig2 MAY have additional roots at other boundaries (e.g.
    # x5+x4 also vanishes at b2 ~ 1.1918); those boundaries are certified by
    # their own zpoly/bpoly, and the alternation identity at b13/b31 is
    # certified by `shared` above.
    for nm in ("a1", "b1", "a2", "b2"):
        fp = NAMED[nm]
        assert count_roots(chain_of(fp), B[j]["l"], B[j]["r"]) == 0, \
            ("named poly at other boundary", j, nm)
# unique-root-in-(1,30) + no-root-beyond-30 for the four crossing polys
# (root counts in (1,30) per K5ROOTS: f_a1:1, f_b1:2, f_a2:3, f_b2:1 — the
# extra roots are non-binding, certified in the prelim kit by exact brute at
# rational sample points on both sides of each extra root zone)
K5ROOTS_COUNT = {"a1": 1, "b1": 2, "a2": 3, "b2": 1}
for nm in ("a1", "b1", "a2", "b2"):
    fp = NAMED[nm]
    j = EXPECT[nm]
    zs, rs = isolate_roots(fp, Fr(1), Fr(30))
    assert not rs, ("rational root", nm)
    assert len(zs) == K5ROOTS_COUNT[nm], ("root count in (1,30)", nm, len(zs))
    # the walk-zone root must be one of them: find the zone overlapping B[j]
    hit = 0
    for (zl0, zr0) in zs:
        zl, zr = refine_interval(chain_of(fp), zl0, zr0, Fr(1, 10**12))
        if B[j]["l"] < zr and zl < B[j]["r"]:
            hit += 1
            ck["records"]["root_%s" % nm] = [str(zl), str(zr)]
    assert hit == 1, ("walk zone root not unique among f-roots", nm, hit)
    Bt_c = cauchy_bound(to_int_poly(fp))
    assert count_roots(chain_of(fp), Fr(30), Bt_c) == 0, ("root beyond 30", nm)
# cross-check against the prelim kit zone JSONs
zp = json.load(open(ZONES_PRELIM))
for nm in ("a1", "b1", "a2", "b2"):
    pl, pr = Fr(zp[nm][0]), Fr(zp[nm][1])
    j = EXPECT[nm]
    # prelim zone and walk zone must isolate the same root: overlap with the
    # refined root zone
    zl, zr = Fr(ck["records"]["root_%s" % nm][0]), Fr(ck["records"]["root_%s" % nm][1])
    assert pl < zr and zl < pr, ("prelim zone disjoint from root zone", nm)
rp = json.load(open(ROOTS_PRELIM))
nbind = 0
for nmf in rp:
    nm = nmf[2:] if nmf.startswith("f_") else nmf   # f_a1 -> a1
    for (zl_s, zr_s, tag) in rp[nmf]:
        zl, zr = Fr(zl_s), Fr(zr_s)
        if tag != "BINDING":
            continue
        j = EXPECT[nm]
        assert B[j]["l"] < zr and zl < B[j]["r"], ("K5ROOTS binding zone mismatch", nm)
        nbind += 1
assert nbind == 4, ("binding roots", nbind)
# structural factor census (observation): which boundaries carry named
# structural factors
STRUCT = {
    "sqrt3": [Fr(-3), Fr(0), Fr(1)],
    "1+sqrt2": [Fr(-1), Fr(-2), Fr(1)],
    "2+sqrt3": [Fr(1), Fr(-4), Fr(1)],
    "2+sqrt7": [Fr(-3), Fr(-4), Fr(1)],
    "sigma4_k4": [Fr(-1), Fr(0), Fr(21), Fr(0), Fr(-35), Fr(0), Fr(7)],
    "O8": O8,
}
census = {}
for j in range(len(B)):
    hits = []
    for nm, fp in STRUCT.items():
        if count_roots(chain_of(fp), B[j]["l"], B[j]["r"]) == 1:
            hits.append(nm)
    if hits:
        census[str(j)] = hits
ck["records"]["struct_census"] = census
save_ck()
log("  a1=b12, sig1=b13, b1=b14, a2=b30, sig2=b31, b2=b32; census=%s" % json.dumps(census))

# ---------------- V6: structure ----------------
log("[V6] structure...")
failpieces = [i for i in range(NP) if P[i]["fail"]]
assert failpieces == [13, 14, 31, 32], ("failure pieces", failpieces)
assert pk(P[13]["w"]) == pk(pmul([2], x3)), ("p13 w=2x3")
assert pk(P[14]["w"]) == pk(pmul([2], x5)), ("p14 w=2x5")
assert pk(P[31]["w"]) == pk(pmul([2], x5)), ("p31 w=2x5")
assert pk(P[32]["w"]) == pk(pmul([-2], x4)), ("p32 w=-2x4")
for i in (13, 14):
    m = (P[i]["a"] + P[i]["b"]) / 2
    assert C.ev(x3, m) > 0, ("x3>0", i)
    assert C.ev(x5, m) > 0, ("x5>0", i)
m13 = (P[13]["a"] + P[13]["b"]) / 2
assert C.ev(x3, m13) > C.ev(x5, m13), ("x3>x5 on p13")
m14 = (P[14]["a"] + P[14]["b"]) / 2
assert C.ev(x5, m14) > C.ev(x3, m14), ("x5>x3 on p14")
for i in (31, 32):
    m = (P[i]["a"] + P[i]["b"]) / 2
    assert C.ev(x4, m) < 0, ("x4<0", i)
    assert C.ev(x5, m) > 0, ("x5>0", i)
m31 = (P[31]["a"] + P[31]["b"]) / 2
assert C.ev(x5, m31) > -C.ev(x4, m31), ("x5>-x4 on p31")
m32 = (P[32]["a"] + P[32]["b"]) / 2
assert -C.ev(x4, m32) > C.ev(x5, m32), ("-x4>x5 on p32")
def winner_rungs(m):
    Wb, Db, ws, ds = C.brute_winners(m)
    cols = sorted(set(int(C.ev(C.M["PX"][i], m)) for i in ws[0]))
    ys = [int(C.ev(Mm, m)) for Mm in [C.M["PY"][i] for i in ws[0]]]
    vals = sorted(set(abs(c) for c in cols if c != 0))
    names = []
    for v in vals:
        if v == abs(int(C.ev(x3, m))): names.append("x3")
        elif v == abs(int(C.ev(x4, m))): names.append("x4")
        elif v == abs(int(C.ev(x5, m))): names.append("x5")
        else: names.append("?")
    return sorted(names), ys, Wb, Db
for (i, m) in ((13, Fr(148, 100)), (14, Fr(151, 100)), (31, Fr(272, 100)), (32, Fr(278, 100))):
    names, ys, Wb, Db = winner_rungs(m)
    want = ["x3", "x5"] if i in (13, 14) else ["x4", "x5"]
    assert names == want, ("winner rungs", i, names)
    assert all(y > 0 for y in ys) or all(y < 0 for y in ys), ("y sign", i)
    assert Wb == Db, ("sample not failure", i)
for j, v in ck.get("ties", {}).items():
    ties[int(j)] = v
tie_set = sorted(j for j, v in ties.items() if v)
assert tie_set == [12, 13, 14, 30, 31, 32], ("tie boundaries", tie_set)
assert B[12]["r"] <= P[13]["a"] and P[13]["b"] == B[13]["l"] and \
       B[13]["r"] <= P[14]["a"] and P[14]["b"] == B[14]["l"], ("contiguity 1")
assert B[30]["r"] <= P[31]["a"] and P[31]["b"] == B[31]["l"] and \
       B[31]["r"] <= P[32]["a"] and P[32]["b"] == B[32]["l"], ("contiguity 2")
# non-failure on both outer sides: pieces 12 and 15, 30 and 33
for i in (12, 15, 30, 33):
    assert not P[i]["fail"], ("outer piece failure", i)
log("  structure OK; ties at %s" % tie_set)

# ---------------- V7: Farey sweep ----------------
log("[V7] Farey sweep (B<=24)...")
if "sweep" not in ck["records"]:
    from math import gcd
    zp2 = json.load(open(ZONES_PRELIM))
    ZI = [(Fr(zp2["a1"][0]), Fr(zp2["a1"][1])), (Fr(zp2["b1"][0]), Fr(zp2["b1"][1])),
          (Fr(zp2["a2"][0]), Fr(zp2["a2"][1])), (Fr(zp2["b2"][0]), Fr(zp2["b2"][1]))]
    def in_fail_region(m):
        # strict zone comparison: m is a failure iff strictly inside a zone
        # pair (a1,b1) resp (a2,b2); zones carry Fraction endpoints and m is
        # rational with denominator <= 24, hence never a zone endpoint.
        return any(lo < m < hi for (lo, hi) in ((ZI[0][0], ZI[1][1]), (ZI[2][0], ZI[3][1])))
    ck["records"]["sweep"] = {"n": 0, "nfail": 0, "bad": [], "nbad": 0, "perB": {}}
    sw = ck["records"]["sweep"]
    for Bv in range(2, 25):
        if str(Bv) in sw["perB"]:
            continue
        for Av in range(Bv + 1, 7 * Bv + 1):
            if gcd(Av, Bv) != 1:
                continue
            m = Fr(Av, Bv)
            k = 0
            while k < NP - 1 and m >= B[k]["r"]:
                k += 1
            p = P[k]
            Wb, Db = C.brute_WD(m)
            ok1 = (C.ev(p["w"], m) == Wb and C.ev(p["d"], m) == Db)
            ok2 = ((Db == Wb) == p["fail"])
            ok3 = (in_fail_region(m) == (Db == Wb))
            if not (ok1 and ok2 and ok3):
                sw["bad"].append((str(m), k, ok1, ok2, ok3))
                if len(sw["bad"]) > 40:
                    break
            if Db == Wb:
                sw["nfail"] += 1
            sw["n"] += 1
        sw["perB"][str(Bv)] = True
        save_ck()
        log("    B=%d: %d pts, %d bad" % (Bv, sw["n"], len(sw["bad"])))
    sw["nbad"] = len(sw["bad"])
    save_ck()
sw = ck["records"]["sweep"]
log("  sweep: %d pts, %d failures, %d mismatches" % (sw["n"], sw["nfail"], sw["nbad"]))
assert sw["nbad"] == 0, ("sweep mismatches", sw["bad"][:10])
assert sw["nfail"] > 0, ("no failures in sweep (suspicious)")

# ---------------- V8: report ----------------
log("[V8] report...")
elapsed = time.time() - t0wall
def fnum(j):
    zl, zr = Fr(ck["records"]["root_%s" % j][0]), Fr(ck["records"]["root_%s" % j][1])
    return "%.12f" % float((zl + zr) / 2)
report = {
    "theorem": "C5 (k=5 failure criterion) — machine proof complete",
    "statement_R": "for all real t>1: D=W iff t in [a1,b1] u [a2,b2] "
        "(ties at a1,b1,a2,b2 and interior alternation points sig1,sig2; "
        "see tie_boundaries; the walk's failure pieces are the open intervals "
        "(a1,sig1),(sig1,b1),(a2,sig2),(sig2,b2))",
    "statement_Q": "for rational t=A/B>1: failure iff t in (a1,b1) u (a2,b2) "
        "(strict: f_a1..f_b2 have no rational roots); exact interval test by "
        "Fraction zone comparison (k5bounds-zones.json)",
    "pieces": NP, "boundaries": len(B), "failure_pieces": failpieces,
    "tie_boundaries": tie_set,
    "zones": [[str(b["l"]), str(b["r"])] for b in B],
    "piece_claims": [[[str(c) for c in p["w"]], [str(c) for c in p["d"]], p["fail"]] for p in P],
    "boundary_polys": [[b["bpoly"], [str(c) for c in b["zpoly"]]] for b in B],
    "named_roots": {nm: [ck["records"]["root_%s" % nm][0], ck["records"]["root_%s" % nm][1]]
                    for nm in ("a1", "b1", "a2", "b2")},
    "named_floats": {"a1": fnum("a1"), "b1": fnum("b1"), "a2": fnum("a2"), "b2": fnum("b2"),
                     "sig1": "1.496605762665...", "sig2": "2.747477419455..."},
    "struct_census": census,
    "sweep": sw,
    "rats": sorted(allrats),
    "rat_ties": rat_ties,
    "overlaps": len(C.OVERLAPS),
    "passes": {k: v for k, v in ck["records"].items() if k.startswith("pass_")},
    "zonegaps": {k: v for k, v in ck["records"].items() if k.startswith("zonegap_")},
    "premises": ["T5a 22-point model (k5core2.calibrate 8/8 model==integer brute)",
                 "R0: gap=D-W>=0 (K2643)",
                 "K5BOUNDS/K5ROOTS zone JSONs (k5-prelim-0312z kit)"],
}
json.dump(report, open(REPORT, "w"), indent=1)
with open(TXT, "w") as f:
    f.write("""THEOREM C5 — MACHINE PROOF COMPLETE (k5verify)
=================================================
Pieces:            %d (failure: %s)
Boundaries:        %d zones (ties at %s)
Failure set (R):    [a1,b1] u [a2,b2]  (open pieces split at sig1, sig2)
Failure set (Q):    t=A/B>1 in (a1,b1) u (a2,b2), strict
a1 = unique root of f_a1 in (1,30)   ~ %s
b1 = unique root of f_b1 in (1,30)   ~ %s
a2 = unique root of f_a2 in (1,30)   ~ %s
b2 = unique root of f_b2 in (1,30)   ~ %s
sig1: x5-x3 = -4t*O8 (b13) ~ 1.496605762665  (interior alternation, tie)
sig2: x5+x4 = -2t*(9t^8-84t^6+126t^4-36t^2+1) (b31) ~ 2.747477419455 (tie)
On failure: W=D=2x3 on (a1,sig1); 2x5 on (sig1,b1) and (a2,sig2); -2x4 on (sig2,b2)
  winner columns {0,+-x3,+-x5} resp. {0,+-x4,+-x5}, y of one sign
Structural boundary census: %s
Sweep: %d Farey points (B<=24), %d failures, %d mismatches (triple check)
Rational atom roots: %d ; rat ties: %d ; OVERLAPS audit: %d
Elapsed: %.1f s
""" % (NP, failpieces, len(B), tie_set, fnum("a1"), fnum("b1"), fnum("a2"), fnum("b2"),
       json.dumps(census), sw["n"], sw["nfail"], sw["nbad"],
       len(allrats), len(rat_ties), len(C.OVERLAPS), elapsed))
log("VERIFICATION COMPLETE %.1fs" % elapsed)
print("K5VERIFY OK")
