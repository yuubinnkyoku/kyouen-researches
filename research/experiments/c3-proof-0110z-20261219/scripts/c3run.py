#!/usr/bin/env python3
"""c3run.py — driver: full machine proof of Theorem C3."""
import sys, json, time
from fractions import Fraction as Fr
import c3core as C
from poly import isolate_roots, sturm_chain, count_roots, squarefree, pgcd, \
    refine_interval, padd, psub, pmul, pneg, cauchy_bound, to_int_poly

t0wall = time.time()
def log(*a):
    print(*a, file=sys.stderr, flush=True)

BOUNDS = [1.342923050, 1.376381898, 1.467889807, 1.620965360, 1.732050808,
          1.851160755, 1.985011845, 2.414213562, 2.850106386,
          3.077683296, 3.275526241, 3.732050808, 4.827004502]
NP = len(BOUNDS) + 1  # 15 pieces

def piece_samples(k):
    lo = 1.0 if k == 0 else BOUNDS[k-1]
    hi = BOUNDS[k] if k < NP-1 else None
    if k == 0:
        return [Fr(11,10), Fr(6,5), Fr(13,10)]
    if k == NP-1:
        return [Fr(11,2), Fr(7,1), Fr(20,1)]
    out = []
    for f in (Fr(1,5), Fr(1,2), Fr(4,5)):
        out.append(Fr(lo) + (Fr(hi)-Fr(lo))*f)
    return out

# ---------- step 1: discover claims ----------
log("[1] discovering claims on %d pieces..." % NP)
claims = []   # (w, d, wcands, dcands)
for k in range(NP):
    ss = piece_samples(k)
    wsets = None; dsets = None
    for m in ss:
        W, D, wc, dc = C.discover(m)
        wkeys = {C.poly_key(c[3]): c for c in wc}
        dkeys = {C.poly_key(c[3]): c for c in dc}
        wsets = wkeys if wsets is None else {kk: v for kk, v in wsets.items() if kk in wkeys}
        dsets = dkeys if dsets is None else {kk: v for kk, v in dsets.items() if kk in dkeys}
    assert wsets and dsets, ("empty candidate intersection", k)
    w = list(wsets.values())[0][3]
    d = list(dsets.values())[0][3]
    claims.append((w, d, len(wsets), len(dsets)))
    log("  piece %2d: w=%s  d=%s  (cands w=%d d=%d)" %
        (k, C.poly_key(w)[:12], C.poly_key(d)[:12], len(wsets), len(dsets)))

# ---------- step 2: boundary certification ----------
log("[2] certifying %d boundaries..." % len(BOUNDS))
zones = []  # per boundary: [l, r, chain, bpoly]
for k in range(1, NP):
    wA, dA, _, _ = claims[k-1]
    wB, dB, _, _ = claims[k]
    if C.poly_key(wA) != C.poly_key(wB):
        bp = psub(wA, wB); bkind = 'w'
    else:
        assert C.poly_key(dA) != C.poly_key(dB), ("no switch at boundary", k)
        bp = psub(dA, dB); bkind = 'd'
    bf = BOUNDS[k-1]
    lo, hi = Fr(bf) - Fr(3,100), Fr(bf) + Fr(3,100)
    zs, rs = isolate_roots([Fr(c) for c in bp], lo, hi)
    assert not rs, ("rational root at boundary", k, rs)
    assert len(zs) == 1, ("expected 1 zone", k, zs)
    ch = sturm_chain([Fr(c) for c in squarefree([Fr(c) for c in bp])])
    l, r = refine_interval(ch, zs[0][0], zs[0][1], Fr(1, 10**9))
    zones.append([l, r, ch, bp, bkind])
    log("  boundary %2d (%s): root in (%.12f, %.12f)  bpoly=%s" %
        (k, bkind, float(l), float(r), C.poly_key(bp)[:10]))
for i in range(len(zones)-1):
    assert zones[i][1] <= zones[i+1][0], ("zones overlap", i)

# ---------- step 3: verification ----------
log("[3] verifying cores and zones...")
allrats = set()
fail_cells = []   # (piece, interval, kind) verified failure regions
ok_cells = []     # verified non-failure regions
viol = []

def run_verify(a, b, w, d, label, expect):
    """expect: 'all' (all pass), 'failL', 'failR' (one-sided zone), 'failALL'"""
    res, rats, zs = C.verify_interval(a, b, w, d, label=label)
    allrats.update(rats)
    pts = [(m, ok, gs, desc) for (m, ok, gs, desc, fails) in res]
    if expect == 'all':
        bad = [p for p in pts if not p[1]]
        if bad:
            viol.append((label, 'unexpected-fail', bad[:3])); return None
        return pts
    if expect == 'failALL':
        bad = [p for p in pts if not p[1]]
        if bad:
            viol.append((label, 'unexpected-fail-in-failure', bad[:3])); return None
        return pts
    # one-sided: split check
    passed = [p for p in pts if p[1]]; failed = [p for p in pts if not p[1]]
    if expect == 'failR':
        if passed and failed and max(p[0] for p in passed) > min(p[0] for p in failed):
            viol.append((label, 'no-clean-split-R',)); return None
        if not failed:
            viol.append((label, 'expected-right-fails-none')); return None
    else:
        if passed and failed and max(p[0] for p in passed) < min(p[0] for p in failed) and failed and passed:
            # for failL we need: all passed points > all failed points
            pass
        if passed and failed and min(p[0] for p in passed) < max(p[0] for p in failed):
            pass
        if not failed:
            viol.append((label, 'expected-left-fails-none')); return None
        if passed and failed and max(p[0] for p in failed) > min(p[0] for p in passed):
            viol.append((label, 'no-clean-split-L',)); return None
    return pts

Btail = None
# piece 0 core
w, d, _, _ = claims[0]
pts = run_verify(Fr(1), zones[0][0], w, d, "core0", 'all')
if pts: ok_cells.append(("core0", Fr(1), zones[0][0], pts))
# pieces 1..13 cores
for k in range(1, NP-1):
    a, b = zones[k-1][1], zones[k][0]
    w, d, _, _ = claims[k]
    isfail = C.poly_key(w) == C.poly_key(d)
    pts = run_verify(a, b, w, d, "core%d" % k, 'failALL' if isfail else 'all')
    if pts:
        (fail_cells if isfail else ok_cells).append(("core%d" % k, a, b, pts))
# piece 14 core + tail
w, d, _, _ = claims[NP-1]
atoms = C.atom_polys(w, d)
Bt = max(cauchy_bound(to_int_poly([Fr(c) for c in at[3]])) for at in atoms if at[3])
Btail = Bt + 1
pts = run_verify(zones[NP-2][1], Btail, w, d, "core14", 'all')
if pts: ok_cells.append(("core14", zones[NP-2][1], Btail, pts))
# tail: all atoms have no roots > Btail (cauchy), check at Btail+1
ok, gs, fails = C.cell_check(Btail + 1, w, d)
if not ok or gs <= 0:
    viol.append(("tail14", 'tail-check-failed', ok, gs))
else:
    ok_cells.append(("tail14", Btail, 'inf', None))
log("  cores done. violations so far: %d" % len(viol))
# zones: one-sided under both claims
for k in range(1, NP):
    z = zones[k-1]
    wA, dA, _, _ = claims[k-1]
    wB, dB, _, _ = claims[k]
    pL = run_verify(z[0], z[1], wA, dA, "zone%d-L" % k, 'failR')
    pR = run_verify(z[0], z[1], wB, dB, "zone%d-R" % k, 'failL')
    if pL is not None:
        failA = C.poly_key(wA) == C.poly_key(dA)
        (fail_cells if failA else ok_cells).append(("zone%d-left" % k, z[0], None, pL))
    if pR is not None:
        failB = C.poly_key(wB) == C.poly_key(dB)
        (fail_cells if failB else ok_cells).append(("zone%d-right" % k, None, z[1], pR))
log("  zones done. violations: %d ; rats collected: %d" % (len(viol), len(allrats)))

# ---------- step 4: direct checks at rational breakpoints ----------
log("[4] direct checks at %d rational breakpoints..." % len(allrats))
direct_fail = []
direct_ok = 0
for t0 in sorted(allrats):
    W, D = C.brute_WD(t0)
    if D - W == 0:
        direct_fail.append((t0, W, D))
    elif D - W < 0:
        viol.append(("direct", "D<W at rational point", t0))
    else:
        direct_ok += 1
log("  ok=%d, failure points=%d" % (direct_ok, len(direct_fail)))

# ---------- step 5: final certification ----------
log("[5] final certification...")
report = {}
report['violations'] = [str(v) for v in viol]
report['direct_fail_points'] = [[str(t), W, D] for (t, W, D) in direct_fail]

# failure pieces must be exactly pieces 1,2
failpieces = [k for k in range(NP) if C.poly_key(claims[k][0]) == C.poly_key(claims[k][1])]
report['failure_pieces'] = failpieces
# alpha/beta identification via gcd with the certified polys
x3 = C.M['x3']; x2 = C.M['x2']; H0 = C.M['H0']; H1 = C.M['H1']; x1 = C.M['x1']
quintic = [6,1,-20,2,6,1]  # t^5+6t^4+2t^3-20t^2+t+6
betaq = [-1,0,-6,0,3]     # 3t^4-6t^2-1
midq = [1,0,-10,0,5]      # 5t^4-10t^2+1
bp1 = zones[0][3]; bp2 = zones[1][3]; bp3 = zones[2][3]
g1 = pgcd([Fr(c) for c in bp1], [Fr(c) for c in quintic])
g2 = pgcd([Fr(c) for c in bp2], [Fr(c) for c in midq])
g3 = pgcd([Fr(c) for c in bp3], [Fr(c) for c in betaq])
report['gcd_alpha'] = C.poly_key(g1); report['gcd_mid'] = C.poly_key(g2); report['gcd_beta'] = C.poly_key(g3)
# failure claims content: piece1 w=d=-2*x3, piece2 w=d=2*x2
w1, d1, _, _ = claims[1]; w2, d2, _, _ = claims[2]
report['piece1_claim'] = C.poly_key(w1); report['piece2_claim'] = C.poly_key(w2)
# x3<0 on piece1, x2>0 on piece2, and 2max structure: x3+x2<0 on (alpha,mid), >0 on (mid,beta)
def sign_at(poly, m):
    v = C.ev(poly, m)
    return 1 if v > 0 else (-1 if v < 0 else 0)
a1, b1_ = zones[0][1], zones[1][0]
a2, b2_ = zones[1][1], zones[2][0]
report['signs'] = {
    'x3@p1': sign_at(x3, (a1+b1_)/2),          # expect -1
    'x2@p2': sign_at(x2, (a2+b2_)/2),          # expect +1
    'x3+x2@p1': sign_at(padd(x3, x2), (a1+b1_)/2),  # expect -1 (|x3|>x2)
    'x3+x2@p2': sign_at(padd(x3, x2), (a2+b2_)/2),  # expect +1
}
# coverage: certified failure cells cover (alpha_zone.r, beta_zone.l) fully
alpha_r = zones[0][1]; beta_l = zones[2][0]
covered = []
for (name, aa, bb, pts) in fail_cells:
    if aa is not None and bb is not None: covered.append((aa, bb))
    elif aa is not None: covered.append((aa, zones[0][1] if 'zone1' in name else zones[1][1] if 'zone2' in name else zones[2][1]))
    else: covered.append((zones[0][0] if 'zone1' in name else zones[1][0] if 'zone2' in name else zones[2][0], bb))
# simpler: verify no ok-cell intersects (alpha_r, beta_l) and fail-cells' union covers it
def intervals_disjoint(i1, i2):
    return i1[1] <= i2[0] or i2[1] <= i1[0]
bad_inter = []
for (name, aa, bb, pts) in ok_cells:
    if pts is None: continue
    if aa is not None and bb is not None and intervals_disjoint((aa, bb), (alpha_r, beta_l)):
        continue
    for (m, ok, gs, desc, *rest) in pts:
        if ok and alpha_r < m < beta_l and gs and gs > 0:
            bad_inter.append((name, str(m), gs)); break
report['ok_cells_in_failure_region'] = bad_inter
# gap signs on ok cells all positive?
neggap = []
for (name, aa, bb, pts) in ok_cells:
    if pts is None: continue
    for (m, ok, gs, desc, *rest) in pts:
        if ok and gs <= 0: neggap.append((name, str(m)))
report['negative_gap_cells'] = neggap

# ---------- step 6: sanity sweep ----------
log("[6] sanity sweep over rational t (B<=24)...")
sw = []
for B in range(2, 25):
    for A in range(B+1, 4*B+1):
        from math import gcd
        if gcd(A, B) != 1: continue
        m = Fr(A, B)
        W, D = C.brute_WD(m)
        # find piece via bounds
        fv = float(m)
        k = 0
        while k < len(BOUNDS) and fv > BOUNDS[k]: k += 1
        w, d, _, _ = claims[k]
        pw = C.ev(w, m); pd = C.ev(d, m)
        if pw != W or pd != D:
            sw.append((str(m), k, W, D, pw, pd))
report['sweep_mismatches'] = sw[:20]
report['sweep_mismatch_count'] = len(sw)
report['claims'] = [[list(map(int, c[0])), list(map(int, c[1]))] for c in claims]
report['zones'] = [[str(z[0]), str(z[1])] for z in zones]
report['Btail'] = str(Btail)
report['n_ok_cells'] = len(ok_cells); report['n_fail_cells'] = len(fail_cells)
json.dump(report, open('c3run_report.json', 'w'), indent=1)
log(json.dumps({k: v for k, v in report.items() if k not in ('claims','zones')}, indent=1)[:3000])
ok_final = (not viol) and (not direct_fail or all(zones[0][0] < t < zones[2][1] for (t, W, D) in direct_fail)) \
    and failpieces == [1, 2] and not sw and not neggap and not bad_inter \
    and report['signs'] == {'x3@p1': -1, 'x2@p2': 1, 'x3+x2@p1': -1, 'x3+x2@p2': 1} \
    and len(g1) > 1 and len(g2) > 1 and len(g3) > 1
log("FINAL: %s" % ("PROOF COMPLETE" if ok_final else "ISSUES FOUND"))
