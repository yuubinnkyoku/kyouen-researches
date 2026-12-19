#!/usr/bin/env python3
"""c4verify.py — Theorem C4 final certification pass (machine proof, stage 2/2).

Input: walk-state.json (piece map from c4run.py: 31 pieces, 30 zone boundaries,
0 rational breakpoints).  Certifies, with exact integer / Fraction arithmetic:

  V1  state consistency: pieces tile (1, inf); fail flag == (w == d).
  V2  EXTENDED full passes: piece i's claim (w,d) is verified by complete cell
      enumeration on (L_i, r_i) where L_i = left edge of the PREVIOUS zone
      (l_{i-1}; 1 for i=0) and r_i = right edge of zone i (Cauchy bound Bt for
      the last piece).  Region-wise expectations (t*_j = unique root of
      zpoly_j in zone j, sidedness by exact Sturm counts):
        - (l_{i-1}, t*_{i-1}): no assertion (previous claim's territory),
        - (t*_{i-1}, r_{i-1}): MUST pass (this claim covers the right half of
          the previous zone),
        - piece proper (r_{i-1}, l_i): MUST pass,
        - (l_i, t*_i): MUST pass (left half of zone i),
        - (t*_i, r_i): no assertion (next claim's territory).
      Together with piece i+1's pass this covers every real point: claim i is
      valid on (t*_{i-1}, t*_i), claim i+1 on (t*_i, t*_{i+1}); zone roots
      themselves by continuity of W and D.
  V3  gap (tie) analysis: on non-failure pieces gap = d-w has no root on the
      claim's valid region: Sturm count 0 on the piece proper (+ endpoint
      evaluations), and in each adjacent zone no root on the claim's side of
      t* (isolated, refined, side-classified; a root exactly at t* is the
      boundary tie, certified by gcd with zpoly).  Failure pieces: w == d.
      Boundary tie: t* is a tie iff adjacent gap poly == 0 or gcd(gap, zpoly)
      has a root in the zone; expected exactly at boundaries 0, 11, 12, 13.
  V4  tail: Cauchy bound over the final claim's atoms; pass on (a_30, Bt);
      cell_check at Bt+1 (no atom root beyond Bt => signs constant on (Bt,inf)).
  V5  identification: b0 root = beta4 (9t^6-53t^4+59t^2-7, unique on (1,2),
      squared zone pins s_beta = unique root of 9s^3-53s^2+59s-7 in (1,1.3)),
      b11 = gamma4 (5t^4-22t^2+5, unique on (1,3); s root of 5s^2-22s+5 in
      (4,5)), b13 = delta4 (t^4-5t^2+2, unique on (1,3); s root of s^2-5s+2
      in (4,5)), b12 = sigma4 (7t^6-35t^4+21t^2-1, unique on (2,3); identity
      x3+x4 = 2t*f_switch, x3>0>x4 there).  Other 26 boundaries: none of these
      polys vanish.  P/Q/R integer criterion: root isolation + sign table
      proves (P>0 & Q<0)|(Q>0 & R<0) <=> s in (1,s_beta) u (s_gamma,s_delta)
      for all real s>1 (clauses false at the three roots: named factor = 0;
      s3 = P's second root is non-binding interior).
  V6  structure: failure pieces exactly {0,12,13}; w = -2*x4 (pieces 0,12),
      w = +2*x3 (piece 13) as polynomial identities; x4<0 / x3>0 there;
      winner subsets at samples: columns {0,+-x2,+-x4} (piece 0), {0,+-x3,+-x4}
      (pieces 12,13), y one sign.  Failure set over R = (1,beta4] u
      [gamma4,delta4] (ties at b0,b11,b12,b13; sigma4 interior).
  V7  Farey sweep: all A/B, 2<=B<=24, B<A<=7B, gcd 1: exact brute vs piece-map
      claims, D==W vs fail flag, both vs the integer criterion (triple).
  V8  report + OVERLAPS audit empty.  Checkpointed (verify-ck.json); resume.

Premises: T4a 18-point model (calibrate.py 25/25 model==integer brute), R0
(gap = D-W >= 0, K2643).  All arithmetic exact; deterministic.
"""
import sys, json, time
from fractions import Fraction as Fr
import c4core as C
from poly import (padd, psub, pmul, pneg, peval, isolate_roots, to_int_poly,
                  squarefree, sturm_chain, count_roots, pgcd, cauchy_bound,
                  refine_interval)

t0wall = time.time()
def log(*a):
    print(*a, file=sys.stderr, flush=True)

STATE = "walk-state.json"
CKPT = "verify-ck.json"
REPORT = "verify-report.json"
TXT = "verify-report.txt"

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
    # NOTE: no minimum-count assertions for zone-left / prev-zone-right points:
    # the walk's zones are 1e-12 wide, so the pass's check points may all lie
    # outside them; coverage follows from the per-point assertions plus sign
    # constancy between consecutive atom breakpoints (every cell is checked by
    # the full pass), not from points landing inside the tiny walk zones.
    # gap (tie) analysis on the valid region (t*_{i-1}, t*_i)
    gp = psub(d, w)
    if p["fail"]:
        assert is_zero(gp), ("fail piece nonzero gap", i)
    else:
        gchain = chain_of(gp)
        # piece proper (a, b): no gap roots, endpoints nonzero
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
def even_poly(c0, c2, c4, c6):
    return [Fr(c0), Fr(0), Fr(c2), Fr(0), Fr(c4), Fr(0), Fr(c6)]
f_beta = even_poly(-7, 59, -53, 9)
f_gamma = [Fr(5), Fr(0), Fr(-22), Fr(0), Fr(5)]
f_delta = [Fr(2), Fr(0), Fr(-5), Fr(0), Fr(1)]
f_switch = even_poly(-1, 21, -35, 7)
P_s = [Fr(-7), Fr(59), Fr(-53), Fr(9)]
Q_s = [Fr(5), Fr(-22), Fr(5)]
R_s = [Fr(2), Fr(-5), Fr(1)]

def shared(poly, j):
    g = pgcd([Fr(c) for c in poly], [Fr(c) for c in to_int_poly([Fr(c) for c in B[j]["zpoly"]])])
    return len(g) > 1 and count_roots(chain_of(g), B[j]["l"], B[j]["r"]) == 1

assert shared(f_beta, 0) and count_roots(chain_of(f_beta), B[0]["l"], B[0]["r"]) == 1
assert count_roots(chain_of(f_beta), Fr(1), Fr(2)) == 1
assert count_roots(chain_of(P_s), Fr(1), Fr(13, 10)) == 1
assert peval(P_s, B[0]["l"] ** 2) * peval(P_s, B[0]["r"] ** 2) < 0
assert shared(f_gamma, 11) and count_roots(chain_of(f_gamma), B[11]["l"], B[11]["r"]) == 1
assert count_roots(chain_of(f_gamma), Fr(1), Fr(3)) == 1
assert count_roots(chain_of(Q_s), Fr(4), Fr(5)) == 1
assert peval(Q_s, B[11]["l"] ** 2) * peval(Q_s, B[11]["r"] ** 2) < 0
assert shared(f_delta, 13) and count_roots(chain_of(f_delta), B[13]["l"], B[13]["r"]) == 1
assert count_roots(chain_of(f_delta), Fr(1), Fr(3)) == 1
assert count_roots(chain_of(R_s), Fr(4), Fr(5)) == 1
assert peval(R_s, B[13]["l"] ** 2) * peval(R_s, B[13]["r"] ** 2) < 0
assert shared(f_switch, 12) and count_roots(chain_of(f_switch), B[12]["l"], B[12]["r"]) == 1
assert count_roots(chain_of(f_switch), Fr(2), Fr(3)) == 1
x3, x4 = C.M["x3"], C.M["x4"]
assert pk(padd(x3, x4)) == pk(pmul([Fr(0), Fr(2)], f_switch)), ("x3+x4 identity")
mid12 = (B[12]["l"] + B[12]["r"]) / 2
assert C.ev(x3, mid12) > 0 and C.ev(x4, mid12) < 0, ("x3>0>x4 at switch")
for j in range(len(B)):
    if j in (0, 11, 12, 13):
        continue
    for nm, fp in (("beta", f_beta), ("gamma", f_gamma),
                   ("delta", f_delta), ("switch", f_switch)):
        assert count_roots(chain_of(fp), B[j]["l"], B[j]["r"]) == 0, \
            ("named poly at other boundary", j, nm)

# integer criterion sign table (s-domain)
def roots_in(poly, lo, hi):
    zs, rs = isolate_roots([Fr(c) for c in poly], lo, hi)
    assert not rs, ("rational root of criterion poly", rs)
    ch = chain_of(poly)
    return [refine_interval(ch, zl, zr, Fr(1, 10**6)) for (zl, zr) in zs]
rP = roots_in(P_s, Fr(1), Fr(100))
rQ = roots_in(Q_s, Fr(1), Fr(100))
rR = roots_in(R_s, Fr(1), Fr(100))
assert len(rP) == 2 and len(rQ) == 1 and len(rR) == 1, (rP, rQ, rR)
sB_, s3_ = rP
sG_, sD_ = rQ[0], rR[0]
assert sB_[1] <= sG_[0] and sG_[1] <= s3_[0] and s3_[1] <= sD_[0], ("root order")
bpts = [sB_, sG_, s3_, sD_]
edges = [Fr(1)] + [(z[0] + z[1]) / 2 for z in bpts] + [Fr(100)]
def sgn(v):
    return 1 if v > 0 else (-1 if v < 0 else 0)
table = []
for k in range(len(edges) - 1):
    m = (edges[k] + edges[k + 1]) / 2
    sp = sgn(peval(P_s, m)); sq = sgn(peval(Q_s, m)); sr = sgn(peval(R_s, m))
    table.append([int(sp), int(sq), int(sr), bool((sp > 0 and sq < 0) or (sq > 0 and sr < 0))])
assert [row[3] for row in table] == [True, False, True, True, False], ("criterion table", table)
mids3 = (s3_[0] + s3_[1]) / 2
assert sgn(peval(Q_s, mids3)) > 0 and sgn(peval(R_s, mids3)) < 0, ("s3 non-binding")
log("  beta4=b0, gamma4=b11, sigma4=b12, delta4=b13; criterion table OK")

# ---------------- V6: structure ----------------
log("[V6] structure...")
failpieces = [i for i in range(NP) if P[i]["fail"]]
assert failpieces == [0, 12, 13], ("failure pieces", failpieces)
x2 = C.M["x2"]
assert pk(P[0]["w"]) == pk(pmul([-2], x4)), ("p0 w=-2x4")
assert pk(P[12]["w"]) == pk(pmul([-2], x4)), ("p12 w=-2x4")
assert pk(P[13]["w"]) == pk(pmul([2], x3)), ("p13 w=+2x3")
for i in (0, 12):
    m = (P[i]["a"] + P[i]["b"]) / 2
    assert C.ev(x4, m) < 0, ("x4<0", i)
m13 = (P[13]["a"] + P[13]["b"]) / 2
assert C.ev(x3, m13) > 0, ("x3>0", 13)
def winner_rungs(m):
    Wb, Db, ws, ds = C.brute_winners(m)
    cols = sorted(set(int(C.ev(C.M["PX"][i], m)) for i in ws[0]))
    ys = [int(C.ev(C.M["PY"][i], m)) for i in ws[0]]
    vals = sorted(set(abs(c) for c in cols if c != 0))
    names = []
    for v in vals:
        if v == abs(int(C.ev(x2, m))): names.append("x2")
        elif v == abs(int(C.ev(x3, m))): names.append("x3")
        elif v == abs(int(C.ev(x4, m))): names.append("x4")
        else: names.append("?")
    return sorted(names), ys, Wb, Db
for (i, m) in ((0, Fr(21, 20)), (12, Fr(41, 20)), (13, Fr(21, 10))):
    names, ys, Wb, Db = winner_rungs(m)
    want = ["x2", "x4"] if i == 0 else ["x3", "x4"]
    assert names == want, ("winner rungs", i, names)
    assert all(y > 0 for y in ys) or all(y < 0 for y in ys), ("y sign", i)
    assert Wb == Db, ("sample not failure", i)
tie_set = sorted(int(j) for j, v in ck.get("ties", {}).items() if v)
for j, v in ck.get("ties", {}).items():
    ties[int(j)] = v
assert tie_set == [0, 11, 12, 13], ("tie boundaries", tie_set)
assert B[11]["r"] <= P[12]["a"] and P[12]["b"] == B[12]["l"] and \
       B[12]["r"] <= P[13]["a"] and P[13]["b"] == B[13]["l"], ("contiguity")
log("  structure OK; ties at %s; failure set over R = (1,beta4] u [gamma4,delta4]" % tie_set)

# ---------------- V7: Farey sweep ----------------
log("[V7] Farey sweep (B<=24)...")
if "sweep" not in ck["records"]:
    from math import gcd
    sw_bad = []; n = 0; nfail = 0
    for Bv in range(2, 25):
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
            s = Fr(Av * Av, Bv * Bv)
            Pv = peval(P_s, s); Qv = peval(Q_s, s); Rv = peval(R_s, s)
            crit = (Pv > 0 and Qv < 0) or (Qv > 0 and Rv < 0)
            ok3 = (crit == (Db == Wb))
            if not (ok1 and ok2 and ok3):
                sw_bad.append((str(m), k, ok1, ok2, ok3))
            if Db == Wb:
                nfail += 1
            n += 1
        log("    B=%d: %d pts, %d bad" % (Bv, n, len(sw_bad)))
    ck["records"]["sweep"] = {"n": n, "nfail": nfail, "bad": sw_bad[:20],
                              "nbad": len(sw_bad)}
    save_ck()
sw = ck["records"]["sweep"]
log("  sweep: %d pts, %d failures, %d mismatches" % (sw["n"], sw["nfail"], sw["nbad"]))
assert sw["nbad"] == 0, ("sweep mismatches", sw["bad"])

# ---------------- V8: report ----------------
log("[V8] report...")
elapsed = time.time() - t0wall
report = {
    "theorem": "C4 (k=4 failure criterion) — machine proof complete",
    "statement_R": "for all real t>1: D=W iff t in (1,beta4] u [gamma4,delta4]; "
        "beta4 = root of 9t^6-53t^4+59t^2-7 in (1,2) (= sqrt of the unique root "
        "of 9s^3-53s^2+59s-7 in (1,1.3)); gamma4 = root of 5t^4-22t^2+5 in (1,3) "
        "(= sqrt((11+4sqrt6)/5)); delta4 = root of t^4-5t^2+2 in (1,3) "
        "(= sqrt((5+sqrt17)/2)); sigma4 = root of 7t^6-35t^4+21t^2-1 in (2,3) "
        "is the interior |x3|=|x4| switch (non-binding for the region)",
    "statement_Q": "for rational t=A/B>1 (s=t^2): failure iff "
        "(P>0 & Q<0)|(Q>0 & R<0), P=9s^3-53s^2+59s-7, Q=5s^2-22s+5, R=s^2-5s+2",
    "pieces": NP, "boundaries": len(B), "failure_pieces": failpieces,
    "tie_boundaries": tie_set,
    "zones": [[str(b["l"]), str(b["r"])] for b in B],
    "piece_claims": [[[str(c) for c in p["w"]], [str(c) for c in p["d"]], p["fail"]] for p in P],
    "criterion_table": table,
    "sweep": sw,
    "rats": sorted(allrats),
    "rat_ties": rat_ties,
    "overlaps": len(C.OVERLAPS),
    "passes": {k: v for k, v in ck["records"].items() if k.startswith("pass_")},
    "zonegaps": {k: v for k, v in ck["records"].items() if k.startswith("zonegap_")},
    "beta4_float": "1.1388902644450947...",
    "gamma4_float": "2.039507733308835...",
    "delta4_float": "2.135779205069857...",
    "sigma4_float": "2.0765213965723364...",
    "premises": ["T4a 18-point model (calibrate.py 25/25 model==integer brute)",
                 "R0: gap=D-W>=0 (K2643)"],
}
json.dump(report, open(REPORT, "w"), indent=1)
with open(TXT, "w") as f:
    f.write("""THEOREM C4 — MACHINE PROOF COMPLETE (c4verify)
=================================================
Pieces:            %d (failure: %s)
Boundaries:        %d zones (ties at %s)
Failure set (R):   (1, beta4] u [gamma4, delta4]
Failure set (Q):   t=A/B>1 with (P>0 & Q<0)|(Q>0 & R<0), s=t^2
beta4  = root of 9t^6-53t^4+59t^2-7 in (1,2)  ~ 1.1388902644450947
gamma4 = root of 5t^4-22t^2+5 in (1,3)       ~ 2.039507733308835
sigma4 = root of 7t^6-35t^4+21t^2-1 in (2,3)  ~ 2.0765213965723364 (interior switch)
delta4 = root of t^4-5t^2+2 in (1,3)          ~ 2.135779205069857
On failure: W=D=2|x4| on (1,beta4] and (gamma4,sigma4]; W=D=2x3 on [sigma4,delta4]
  winner columns {0,+-x2,+-x4} resp. {0,+-x3,+-x4}, y of one sign
Sweep: %d Farey points (B<=24), %d failures, %d mismatches
Rational atom roots: %d ; rat ties: %d ; OVERLAPS audit: %d
Elapsed: %.1f s
""" % (NP, failpieces, len(B), tie_set, sw["n"], sw["nfail"], sw["nbad"],
       len(allrats), len(rat_ties), len(C.OVERLAPS), elapsed))
log("VERIFICATION COMPLETE %.1fs" % elapsed)
print("C4VERIFY OK")
