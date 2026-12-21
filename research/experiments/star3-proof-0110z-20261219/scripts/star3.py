#!/usr/bin/env python3
"""star3.py — (★) and (P3) universalized to k=3, on top of Theorem C3.

(★)3: W(t) != 2*|H_i(t)| for every rational t > 1 and i in {0,1,2,3}
      (W/2 is never a rung height).
(P3)3: pos(t) = #{i : 2*|H_i(t)| < W(t)} <= 2 for every rational t > 1.

Design (all exact, deterministic; cell machinery mirrors c3core, the
verified engine of the C3 proof, with a tighter zone refinement):
- Re-derive the 14 claims and 13 certified boundary zones (identical to the
  C3 proof run).
- For piece k with claim w_k and valid region V_k = (rho_k, rho_{k+1})
  (rho_0 = 1, rho_14 = inf), take 10 breakpoint polys: the 8 comparison
  polys (w_k - 2*H_i^s, w_k + 2*H_i^s, i = 0..3, H signed) plus the two
  bordering boundary polys bp_k, bp_{k+1}. Since each rho_j is a root of
  bp_j, no cell of the decomposition can cross a piece boundary.
- Roots in (1, Bk): rational roots direct-checked for (★)3; irrational
  roots isolated into zones refined to width < 1e-6, split at interior
  rational roots, and machine-audited for pairwise disjointness (any
  overlap is fatal: it could leave the gap between two distinct roots
  unchecked).
- Sweep: cells between consecutive breakpoints are root-free, checked at
  their midpoint; each zone contributes two dyadic representatives (one on
  each side of its unique root). Midpoints inside V_k certify their whole
  cell for the piece-k claim.
- Membership m in V_k by exact Sturm side tests against the certified zones.
- (P3)3: count at every representative inside V_k must be <= 2. At rational
  points the count cannot exceed the counts at the adjacent representatives
  (any height contributing there contributes on a whole neighborhood).
- (★)3: every rational root t0 of any comparison poly of any piece is
  direct-checked with the claim of the piece containing t0 (exact integer
  evaluation). Rational points that are not roots of their own piece's
  comparison polys satisfy W != 2*|H_i| there trivially.
- Tail (piece 13): beyond Bk no poly has roots (Cauchy), one representative
  at Bk + 1 certifies (Bk, inf).
"""
import sys, json
from fractions import Fraction as Fr
import c3core as C
from poly import (isolate_roots, sturm_chain, count_roots, squarefree, pgcd,
                  padd, psub, pmul, cauchy_bound, to_int_poly, refine_interval)

def log(*a): print(*a, file=sys.stderr, flush=True)

BOUNDS = [1.342923050, 1.376381898, 1.467889807, 1.620965360, 1.732050808,
          1.851160755, 1.985011845, 2.414213562, 2.850106386,
          3.077683296, 3.275526241, 3.732050808, 4.827004502]
NP = len(BOUNDS) + 1
H = [C.M['H0'], C.M['H1'], C.M['H2'], C.M['H3']]
TARGET = Fr(1, 10**6)

def piece_samples(k):
    lo = 1.0 if k == 0 else BOUNDS[k-1]
    hi = BOUNDS[k] if k < NP-1 else None
    if k == 0: return [Fr(11,10), Fr(6,5), Fr(13,10)]
    if k == NP-1: return [Fr(11,2), Fr(7,1), Fr(20,1)]
    return [Fr(lo) + (Fr(hi)-Fr(lo))*f for f in (Fr(1,5), Fr(1,2), Fr(4,5))]

claims = []
for k in range(NP):
    wsets = None; dsets = None
    for m in piece_samples(k):
        W, D, wc, dc = C.discover(m)
        wkeys = {C.poly_key(c[3]): c for c in wc}
        dkeys = {C.poly_key(c[3]): c for c in dc}
        wsets = wkeys if wsets is None else {kk: v for kk, v in wsets.items() if kk in wkeys}
        dsets = dkeys if dsets is None else {kk: v for kk, v in dsets.items() if kk in dkeys}
    assert wsets and dsets and len(wsets) == 1 and len(dsets) == 1, (k, len(wsets or {}), len(dsets or {}))
    claims.append((list(wsets.values())[0][3], list(dsets.values())[0][3]))

zones = []  # [l, r, chain, bpoly] certified boundary zones (width < 1e-9)
for k in range(1, NP):
    wA, dA = claims[k-1]; wB, dB = claims[k]
    bp = psub(wA, wB) if C.poly_key(wA) != C.poly_key(wB) else psub(dA, dB)
    bf = BOUNDS[k-1]
    zs, rs = isolate_roots([Fr(c) for c in bp], Fr(bf)-Fr(3,100), Fr(bf)+Fr(3,100))
    assert not rs and len(zs) == 1, (k, zs, rs)
    ch = sturm_chain([Fr(c) for c in squarefree([Fr(c) for c in bp])])
    l, r = refine_interval(ch, zs[0][0], zs[0][1], Fr(1, 10**9))
    zones.append([l, r, ch, bp])
log("claims + 13 certified boundary zones re-derived")

def right_of(m, j):
    """Exact test m > rho_j (j in 1..13) via the certified zone."""
    z = zones[j-1]
    if m <= z[0]: return False
    if m >= z[1]: return True
    return count_roots(z[2], z[0], m) == 1

def piece_of(m):
    k = 0
    for j in range(1, NP):
        if right_of(m, j): k += 1
    return k

def count_pos(w, m):
    cnt = 0
    for i in range(4):
        if C.ev(psub(w, pmul([2], H[i])), m) > 0 and \
           C.ev(padd(w, pmul([2], H[i])), m) > 0:
            cnt += 1
    return cnt

OVERLAPS = []   # fatal (distinct-root) overlaps
COINCID = []    # same-root overlaps: (approx, piece, labelA, labelB)

def collect_bp(atoms, a, b, pk):
    """Roots of labeled atoms (label, poly) in (a,b):
    (rats set, zones [l,r,chain,poly,label]).
    Zones refined to width < 1e-6, split at interior rational roots,
    audited for pairwise disjointness. An overlap of two zones is harmless
    iff both zones contain the SAME root, i.e. iff g = gcd(P1, P2) is
    nonconstant and has a root inside the intersection (then the union
    region contains no root other than the shared one, and the sweep's
    dyadics cover both of its sides); otherwise it is fatal."""
    rats = set(); izones = []
    for (lab, P) in atoms:
        if not P: continue
        zs, rs = isolate_roots([Fr(c) for c in P], a, b)
        rats.update(rs)
        if zs:
            ch = sturm_chain([Fr(c) for c in squarefree([Fr(c) for c in P])])
            for (l, r) in zs:
                l, r = refine_interval(ch, l, r, TARGET)
                izones.append([l, r, ch, P, lab])
    changed = True
    while changed:
        changed = False
        for z in izones:
            for r0 in rats:
                if z[0] < r0 < z[1]:
                    if count_roots(z[2], z[0], r0) == 1: z[1] = r0
                    else: z[0] = r0
                    changed = True
    for i in range(len(izones)):
        for j in range(i+1, len(izones)):
            if izones[i][0] < izones[j][1] and izones[j][0] < izones[i][1]:
                P1 = izones[i][3]; P2 = izones[j][3]
                g = pgcd([Fr(c) for c in P1], [Fr(c) for c in P2])
                same = False
                if len(g) > 1:
                    chg = sturm_chain([Fr(c) for c in squarefree([Fr(c) for c in g])])
                    il = max(izones[i][0], izones[j][0]); ir = min(izones[i][1], izones[j][1])
                    same = count_roots(chg, il, ir) >= 1
                rec = (float(izones[i][0]), float(izones[i][1]),
                       float(izones[j][0]), float(izones[j][1]),
                       izones[i][4], izones[j][4])
                if same:
                    d1, d2 = C.zone_dyadics(izones[i][:4])
                    COINCID.append({"approx": (float(izones[i][0])+float(izones[i][1]))/2,
                                    "piece": pk, "atomA": izones[i][4], "atomB": izones[j][4],
                                    "piece_left": piece_of(d1), "piece_right": piece_of(d2),
                                    "in_valid_region": piece_of(d1) == pk or piece_of(d2) == pk})
                else:
                    OVERLAPS.append(rec)
    return rats, izones

viol_star = []; viol_p3 = []; ncheck = 0; maxpos = 0
POSSETS = []
allrats = set()

def check_rep(w, m, k, label):
    global ncheck, maxpos
    if piece_of(m) != k:
        return  # representative outside the valid region of this claim
    ncheck += 1
    cnt = count_pos(w, m)
    if cnt > 2: viol_p3.append((label, str(m), cnt))
    maxpos = max(maxpos, cnt)

log("verifying (P3)3 per piece (cell sweep, c3core pattern)...")
for k in range(NP):
    w = claims[k][0]
    atoms = []
    for i in range(4):
        atoms.append(("w-2H%d" % i, psub(w, pmul([2], H[i]))))
        atoms.append(("w+2H%d" % i, padd(w, pmul([2], H[i]))))
    if k >= 1: atoms.append(("bp%d" % k, zones[k-1][3]))
    if k <= NP-2: atoms.append(("bp%d" % (k+1), zones[k][3]))
    Bk = 1
    for (lab, P) in atoms:
        if P: Bk = max(Bk, cauchy_bound(to_int_poly([Fr(c) for c in P])) + 1)
    rats, izones = collect_bp(atoms, Fr(1), Fr(Bk), k)
    allrats.update(rats)
    events = [(r0, 'rat', None) for r0 in sorted(rats)] + \
             [(z[0], 'zone', z) for z in izones]
    events.sort(key=lambda e: (e[0], 0 if e[1] == 'zone' else 1))
    cur = Fr(1); ncell = 0
    for (pos, kind, z) in events:
        if kind == 'rat':
            if cur < pos:
                check_rep(w, (cur+pos)/2, k, "p%d-cell" % k); ncell += 1
            cur = pos
        else:
            if cur < z[0]:
                check_rep(w, (cur+z[0])/2, k, "p%d-cell" % k); ncell += 1
            c1, c2 = C.zone_dyadics(z[:4])
            check_rep(w, c1, k, "p%d-zl" % k)
            check_rep(w, c2, k, "p%d-zr" % k)
            cur = max(cur, z[1])
    if cur < Bk:
        check_rep(w, (cur+Bk)/2, k, "p%d-cell" % k); ncell += 1
    if k == NP-1:
        check_rep(w, Fr(Bk) + 1, k, "p13-tail")  # no roots beyond Bk (Cauchy)
    mid = piece_samples(k)[1]
    posset = [i for i in range(4)
              if C.ev(psub(w, pmul([2], H[i])), mid) > 0
              and C.ev(padd(w, pmul([2], H[i])), mid) > 0]
    POSSETS.append({"piece": k, "mid_sample": str(mid), "pos_set": posset})
    log("  piece %d: Bk=%d rats=%d zones=%d cells=%d checks=%d fatal=%d coinc=%d pos=%s"
        % (k, Bk, len(rats), len(izones), ncell, ncheck, len(OVERLAPS), len(COINCID), posset))


log("(star)3 direct checks at %d rational roots..." % len(allrats))
for t0 in sorted(allrats):
    k0 = piece_of(t0)
    w = claims[k0][0]
    for i in range(4):
        a = C.ev(psub(w, pmul([2], H[i])), t0)
        b = C.ev(padd(w, pmul([2], H[i])), t0)
        if a == 0 or b == 0:
            viol_star.append(("rat-root t=%s piece %d height H%d" % (str(t0), k0, i)))

log("checks=%d maxpos=%d fatal_overlaps=%d coincidences=%d star_viol=%d p3_viol=%d"
    % (ncheck, maxpos, len(OVERLAPS), len(COINCID), len(viol_star), len(viol_p3)))
json.dump({"checks": ncheck, "maxpos": maxpos,
           "rational_roots": [str(r) for r in sorted(allrats)],
           "star_violations": viol_star, "p3_violations": viol_p3,
           "fatal_overlaps": OVERLAPS, "coincidences": COINCID,
           "pos_sets": POSSETS},
          open("star3_report.json", "w"), indent=1)
ok = (not viol_star) and (not viol_p3) and (not OVERLAPS)
log("STAR3: %s" % ("PROOF COMPLETE" if ok else "ISSUES FOUND"))
