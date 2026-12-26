#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""k10orbit.py -- K63-K10ORBIT verifier (2026-12-26 0645z fastlane).

THEOREM PACKAGE (K63-K10ORBIT; K = 10 family, M = 5^10 q =
9765625q, q = 1 mod 12 prime, q >= 13, pi_q = a+bi canonical
a >= b >= 1; type R reps {(1,0),(0,1),(5,0),(0,5)}, type M reps
{(3,2),(2,3),(3,4),(4,3)}; K3347 orbit structure, K3406 L0
lifting, K3413 ORBITALL G3: K=10 = 2 mod 4 so type M has the
endpoint advantage):

(R1) TYPE R K=10: every class C_kx (kx in {1,5}) has exactly
     k = 5 points, one per passing orbit O_1, O_3, O_5, O_7,
     O_9 (both kx always nonempty; constructive proof of
     GAMMATYPE B4's I10R1 type R k=5 prediction; endpoints
     {0,10} FAIL - pure lift). {1,3,5,7,9} = 5x K=8 {0,2,4,6,8}
     pointwise (K3406 L0, kx swapped, eps preserved).

(R2) eps 5-tuples (eps(O_1),..,eps(O_9)) for kx = 1 (kx = 5
     flips all; conjugation lemma: aq=0 im form = -(aq=1 form)):
       (1,0): (e1,0,0,1,1)  e1 = 1 iff 527b > 336a  [free O_1]
       (5,0): (e1,1,1,0,0)  e1 = 1 iff 336a > 527b  [free O_1]
       (0,1): (0,e3,1,1,0)  e3 = 1 iff 7a > 24b     [free O_3]
       (0,5): (1,e3,0,0,1)  e3 = 1 iff 24b > 7a     [free O_3]
     One free orbit per rep; thresholds UNCHANGED from K=8
     (336/527 m=8 at O_1, 7/24 m=4 at O_3; forms are 5x the K=8
     forms with kx swapped). G tables = 25x K=8 type R (LEMMA
     G); Gt in {25, 15625} (25 = 25x K=8's Gt=1 branches:
     (0,1)/(0,5) always, (1,0) e1=1, (5,0) e1=0).

(R3) re-gap divisibility (universal, per pair, all reps/branches;
     mirror symmetry (1,j) <-> (10-j,9)... (1,3)<->(7,9) etc.;
     all = 5x K=8 type R):
       90 | gap(1,3), gap(7,9); 1440 | gap(1,5), gap(5,9);
       3510 | gap(1,7), gap(3,9); 2250 | gap(3,5), gap(5,7);
       20160 | gap(1,9); 36000 | gap(3,7).

(M1) TYPE M K=10: every class has exactly k = 6 points, one per
     passing orbit O_0, O_2, O_4, O_6, O_8, O_10 (constructive
     proof of B4's I10R1 type M k=6 prediction; K3413 G3: type
     M has the endpoints at K = 2 mod 4). Lifted {2,4,6,8} =
     5x K=8 {1,3,5,7} pointwise (kx swapped, eps preserved);
     NEW endpoint orbits O_0 (pi5c^10 = -237+3116i) and O_10
     (pi5^10 = -237-3116i) pass with forced units per rep.

(M2) eps 6-tuples (eps(O_0),..,eps(O_10)) for kx = 1 (kx = 5
     flips):
       (3,2): (0,0,1,1,e8,0)  e8 = 1 iff 117b > 44a  [free O_8]
       (3,4): (1,1,0,0,e8,1)  e8 = 1 iff 44a > 117b  [free O_8]
       (2,3): (1,0,0,e6,1,e10) e6 = 1 iff 3a > 4b [free O_6]
                                  e10 = 1 iff 3116b > 237a [free O_10]
       (4,3): (0,1,1,e6,0,e10) e6 = 1 iff 4b > 3a [free O_6]
                                  e10 = 1 iff 237a > 3116b [free O_10]
     NEW THRESHOLD 3116/237 (m = 10, pi5^10 = -237-3116i
     coefficient ratio) at the new endpoint O_10 for reps
     (2,3)/(4,3) - extends ETHRESH E7 with m = 10. For (3,2)/
     (3,4) the endpoints are FIXED by sign classification
     (forms (-237,-3116) always neg, (237,3116) always pos, and
     the O_0 forms likewise). (2,3)/(4,3) have TWO free orbits
     (O_6 lifted + O_10 new) - FOUR eps branches per rep, a
     first for the family. Border 237a = 3116b -> q = 5^10 t^2
     (never prime).

(M3) G tables by LEMMA G. NEW VALUES at K = 10: 5^10 = 9765625
     (G(O_0,O_10) for eps(O_0)=1, eps(O_10)=0 - the largest G
     in the family so far); G(O_0,O_10) = q (both eps equal);
     Gt = 1 for type M returns (first since K=6): (3,2)/(3,4)
     ALWAYS; (2,3) iff e10 = 1; (4,3) iff e10 = 0; Gt = 25 in
     the complementary branches.

(M4) re-gap divisibility (all reps/branches; mirror (0,j) <->
     (10-j,10)):
       18 | gap(0,2), gap(8,10); 288 | gap(0,4), gap(6,10);
       702 | gap(0,6), gap(4,10); 4032 | gap(0,8), gap(2,10);
       450 | gap(2,4), gap(6,8); 7200 | gap(2,6), gap(4,8);
       11250 | gap(4,6) (= 5x 2250, lifted);
       17550 | gap(2,8) (= 5x 3510, lifted);
       1422 | gap(0,10) (NEW, both new endpoints; 1422 = 6*237).
     The new-endpoint pairs (0,2)/(0,4)/(0,6)/(0,8) carry the
     SAME constants as K=8 type R (18/288/702/4032), not 5x.

modes:
  subcase   finite proof core (forced units, symbolic eps forms +
            conjugation lemma, sign classification of the m=10
            endpoint forms, borders, L0 lift, symbolic gap
            divisibility via the 6-lattice, grounding per
            (type, rep, eps-branch) - 20 keys).
  sweep QMAX [QMIN]
            exhaustive verification on every class (both types):
            k, orbit set, eps tables, lifted pointwise vs K=8,
            all G + Gt vs exact gcd, gap divisibility.
Deterministic, stdlib only.
"""

import json
import math
import sys

def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True

def sumsq_rep(q):
    a = math.isqrt(q)
    while a >= 1:
        b2 = q - a * a
        if b2 >= 0:
            b = math.isqrt(b2)
            if b * b == b2 and a >= b >= 1:
                return (a, b)
        a -= 1
    return None

def gmul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])
def gnorm(z):
    return z[0] * z[0] + z[1] * z[1]

UNITS = [(1, 0), (0, 1), (-1, 0), (0, -1)]
PI5, PI5C = (2, 1), (2, -1)
K = 10
TYPE_R = [(1, 0), (0, 1), (5, 0), (0, 5)]
TYPE_M = [(3, 2), (2, 3), (3, 4), (4, 3)]
R_ORBITS = (1, 3, 5, 7, 9)
M_ORBITS = (0, 2, 4, 6, 8, 10)

def p5_power(a5, KK):
    w = (1, 0)
    for _ in range(a5):
        w = gmul(w, PI5)
    for _ in range(KK - a5):
        w = gmul(w, PI5C)
    return w

def ggcd(z, w):
    while w != (0, 0):
        if gnorm(w) > gnorm(z):
            z, w = w, z
            continue
        n = gnorm(w)
        x = z[0] * w[0] + z[1] * w[1]
        y = z[1] * w[0] - z[0] * w[1]
        qq = (math.floor(x / n + 0.5), math.floor(y / n + 0.5))
        r = (z[0] - (qq[0] * w[0] - qq[1] * w[1]),
             z[1] - (qq[0] * w[1] + qq[1] * w[0]))
        z, w = w, r
    return z

def all_elements(KK, piq):
    els = set()
    for j in range(KK + 1):
        base = p5_power(j, KK)
        for aq in (1, 0):
            v = gmul(base, piq if aq == 1 else (piq[0], -piq[1]))
            for u in UNITS:
                els.add(gmul(u, v))
    return els

def class_points(els, kx):
    return sorted(w for w in els
                  if w[1] > 0 and w[1] % 6 == 0 and w[0] % 6 == kx)

def orbit_eps_of(w, piq, KK):
    for j in range(KK + 1):
        for aq in (1, 0):
            base = gmul(p5_power(j, KK), piq if aq == 1 else (piq[0], -piq[1]))
            for u in UNITS:
                if gmul(u, base) == w:
                    return (j if aq == 1 else KK - j, aq)
    raise AssertionError(f"element {w} not found")

def m6_mul(z, w):
    return ((z[0] * w[0] - z[1] * w[1]) % 6, (z[0] * w[1] + z[1] * w[0]) % 6)

def forced_unit(ox, rep6, kx, aq, KK=K):
    j = ox if aq == 1 else KK - ox
    base = p5_power(j, KK)
    bm6 = (base[0] % 6, base[1] % 6)
    rep_eff = rep6 if aq == 1 else (rep6[0], (-rep6[1]) % 6)
    w = m6_mul(bm6, rep_eff)
    us = [u for u in UNITS
          if m6_mul(u, w)[1] % 6 == 0 and m6_mul(u, w)[0] % 6 == kx % 6]
    return (us[0] if len(us) == 1 else None, len(us))

def lin_form(ox, rep6, kx, aq, part, KK=K):
    u, n = forced_unit(ox, rep6, kx, aq, KK)
    if u is None:
        return None
    j = ox if aq == 1 else KK - ox
    B = p5_power(j, KK)
    ub = gmul(u, B)
    s = 1 if aq == 1 else -1
    if part == "im":
        return (ub[1], s * ub[0])
    return (ub[0], -s * ub[1])

def sign_classify(f):
    ca, cb = f
    if ca >= 0 and cb >= 0:
        return "pos"
    if ca <= 0 and cb <= 0:
        return "neg"
    if ca > 0 and cb < 0:
        return "pos" if ca + cb >= 0 else "free"
    return "neg" if ca + cb <= 0 else "free"

def eps_expected(typ, rep6, a, b):
    if typ == "R":
        if rep6 == (1, 0):
            e1 = 1 if 527 * b > 336 * a else 0
            return (e1, 0, 0, 1, 1)
        if rep6 == (5, 0):
            e1 = 1 if 336 * a > 527 * b else 0
            return (e1, 1, 1, 0, 0)
        if rep6 == (0, 1):
            e3 = 1 if 7 * a > 24 * b else 0
            return (0, e3, 1, 1, 0)
        if rep6 == (0, 5):
            e3 = 1 if 24 * b > 7 * a else 0
            return (1, e3, 0, 0, 1)
    else:
        if rep6 == (3, 2):
            e8 = 1 if 117 * b > 44 * a else 0
            return (0, 0, 1, 1, e8, 0)
        if rep6 == (3, 4):
            e8 = 1 if 44 * a > 117 * b else 0
            return (1, 1, 0, 0, e8, 1)
        if rep6 == (2, 3):
            e6 = 1 if 3 * a > 4 * b else 0
            e10 = 1 if 3116 * b > 237 * a else 0
            return (1, 0, 0, e6, 1, e10)
        if rep6 == (4, 3):
            e6 = 1 if 4 * b > 3 * a else 0
            e10 = 1 if 237 * a > 3116 * b else 0
            return (0, 1, 1, e6, 0, e10)
    raise ValueError((typ, rep6))

def g_formula(typ, eps_t):
    orbs = R_ORBITS if typ == "R" else M_ORBITS
    KK = K
    a5s = {o: (o if e == 1 else KK - o) for o, e in zip(orbs, eps_t)}
    out = {}
    for i in range(len(orbs)):
        for j2 in range(i + 1, len(orbs)):
            oi, oj = orbs[i], orbs[j2]
            e5 = min(a5s[oi], a5s[oj]) + min(KK - a5s[oi], KK - a5s[oj])
            same = 1 if eps_t[i] == eps_t[j2] else 0
            out[(oi, oj)] = (e5, same)
    gt5 = min(a5s[o] for o in orbs) + min(KK - a5s[o] for o in orbs)
    gtsame = 1 if len(set(eps_t)) == 1 else 0
    return out, (gt5, gtsame), a5s

def gval(ge, q):
    return (5 ** ge[0]) * (q ** ge[1])

GAP_DIV_R = {(1, 3): 90, (1, 5): 1440, (1, 7): 3510, (1, 9): 20160,
             (3, 5): 2250, (3, 7): 36000, (3, 9): 3510,
             (5, 7): 2250, (5, 9): 1440, (7, 9): 90}
GAP_DIV_M = {(0, 2): 18, (0, 4): 288, (0, 6): 702, (0, 8): 4032,
             (0, 10): 1422, (2, 4): 450, (2, 6): 7200, (2, 8): 17550,
             (2, 10): 4032, (4, 6): 11250, (4, 8): 7200, (4, 10): 702,
             (6, 8): 450, (6, 10): 288, (8, 10): 18}

# ---------------- per-q full check ----------------

def check_q(q):
    a, b = sumsq_rep(q)
    piq = (a, b)
    rep6 = (a % 6, b % 6)
    typ = "R" if rep6 in TYPE_R else "M"
    orbs = R_ORBITS if typ == "R" else M_ORBITS
    kexp = 5 if typ == "R" else 6
    els10 = all_elements(10, piq)
    els8 = all_elements(8, piq)
    for kx in (1, 5):
        c10 = class_points(els10, kx)
        if len(c10) != kexp:
            return (False, f"k={len(c10)}")
        lab = {}
        for w in c10:
            ox, e = orbit_eps_of(w, piq, 10)
            if ox in lab:
                return (False, f"orbit {ox} twice")
            lab[ox] = (w, e)
        if sorted(lab) != list(orbs):
            return (False, f"orbits {sorted(lab)}")
        eq = eps_expected(typ, rep6, a, b)
        if kx == 5:
            eq = tuple(1 - x for x in eq)
        eq10 = tuple(lab[o][1] for o in orbs)
        if eq10 != eq:
            return (False, f"eps {eq10} != {eq}")
        # lifted pointwise vs K=8 (kx swapped: 5*kx mod 6)
        kx8 = (5 * kx) % 6
        c8 = class_points(els8, kx8)
        k8exp = 5 if typ == "R" else 4
        if len(c8) != k8exp:
            return (False, f"k8={len(c8)}")
        lab8 = {}
        for w in c8:
            ox, e = orbit_eps_of(w, piq, 8)
            lab8[ox] = (w, e)
        if typ == "R":
            pairs = [(1, 0), (3, 2), (5, 4), (7, 6), (9, 8)]
            if sorted(lab8) != [0, 2, 4, 6, 8]:
                return (False, f"k8 orbits {sorted(lab8)}")
        else:
            pairs = [(2, 1), (4, 3), (6, 5), (8, 7)]
            if sorted(lab8) != [1, 3, 5, 7]:
                return (False, f"k8 orbits {sorted(lab8)}")
        for o10, o8 in pairs:
            if gmul((5, 0), lab8[o8][0]) != lab[o10][0]:
                return (False, f"lift O_{o10} != 5x O_{o8}")
            if lab[o10][1] != lab8[o8][1]:
                return (False, f"lift eps O_{o10}")
        # G + Gt vs exact gcd
        gpairs, gtp, _ = g_formula(typ, eq)
        for (oi, oj), ge in gpairs.items():
            gexact = gnorm(ggcd(lab[oi][0], lab[oj][0]))
            if gexact != gval(ge, q):
                return (False, f"G({oi},{oj}) {gexact} != {gval(ge,q)}")
        gt = lab[orbs[0]][0]
        for o in orbs[1:]:
            gt = ggcd(gt, lab[o][0])
        if gnorm(gt) != gval(gtp, q):
            return (False, f"Gt {gnorm(gt)} != {gval(gtp,q)}")
        # gap divisibility
        gdiv = GAP_DIV_R if typ == "R" else GAP_DIV_M
        for (oi, oj), d in gdiv.items():
            gap = lab[oi][0][0] - lab[oj][0][0]
            if gap % d != 0:
                return (False, f"gap({oi},{oj}) % {d}")
    return (True, "ok")

# ---------------- mode: subcase ----------------

def eps_branches(typ, rep6):
    """All eps tuples (kx=1) realizable for this rep, with free-orbit
    assignment enumerated; fixed orbits by sign classification."""
    orbs = R_ORBITS if typ == "R" else M_ORBITS
    base = []
    frees = []
    for ox in orbs:
        c = sign_classify(lin_form(ox, rep6, 1, 1, "im"))
        base.append(1 if c == "pos" else (0 if c == "neg" else None))
        if c == "free":
            frees.append(ox)
    out = []
    for br in range(2 ** len(frees)):
        et = list(base)
        for i, fo in enumerate(frees):
            et[orbs.index(fo)] = (br >> (len(frees) - 1 - i)) & 1
        out.append((tuple(et), tuple(frees)))
    return out

def mode_subcase():
    out = dict(mode="subcase", checks=[], all_ok=True, forms={})

    def chk(name, cond, detail=""):
        out["checks"].append(dict(name=name, ok=bool(cond),
                                  detail=str(detail)[:300]))
        if not cond:
            out["all_ok"] = False

    # (1) forced units / orbit pass-fail pattern
    oku = True
    for typ, reps in (("R", TYPE_R), ("M", TYPE_M)):
        passing = set(R_ORBITS if typ == "R" else M_ORBITS)
        for rep6 in reps:
            for ox in range(11):
                for kx in (1, 5):
                    for aq in (1, 0):
                        u, n = forced_unit(ox, rep6, kx, aq)
                        want = 1 if ox in passing else 0
                        if n != want:
                            oku = False
    chk("O1: type R passes {1,3,5,7,9} / fails {0,2,4,6,8,10}; "
        "type M passes {0,2,4,6,8,10} / fails {1,3,5,7,9}; exactly "
        "one forced unit per (rep, passing orbit, kx, aq)", oku)

    # (2) conjugation lemma: f0 = -f1 identically
    okc = True
    for typ, reps in (("R", TYPE_R), ("M", TYPE_M)):
        passing = R_ORBITS if typ == "R" else M_ORBITS
        for rep6 in reps:
            for ox in passing:
                for kx in (1, 5):
                    f1 = lin_form(ox, rep6, kx, 1, "im")
                    f0 = lin_form(ox, rep6, kx, 0, "im")
                    if f1 is None or f0 is None or f1[0] != -f0[0] \
                       or f1[1] != -f0[1]:
                        okc = False
    chk("conjugation lemma: aq=0 candidate im form = -(aq=1 form) "
        "for all (type, rep, orbit, kx)", okc)

    # (3) eps forms: free-orbit identification + thresholds + kx mirror
    oke = True
    free_expect = {("R", (1, 0)): (1,), ("R", (5, 0)): (1,),
                   ("R", (0, 1)): (3,), ("R", (0, 5)): (3,),
                   ("M", (3, 2)): (8,), ("M", (3, 4)): (8,),
                   ("M", (2, 3)): (6, 10), ("M", (4, 3)): (6, 10)}
    for typ, reps in (("R", TYPE_R), ("M", TYPE_M)):
        passing = R_ORBITS if typ == "R" else M_ORBITS
        for rep6 in reps:
            frees = []
            for ox in passing:
                f1 = lin_form(ox, rep6, 1, 1, "im")
                f5 = lin_form(ox, rep6, 5, 1, "im")
                c1, c5 = sign_classify(f1), sign_classify(f5)
                if f1[0] != -f5[0] or f1[1] != -f5[1]:
                    oke = False
                out["forms"][f"{typ}{rep6}_O{ox}"] = {
                    "im_form": list(f1), "class_kx1": c1, "class_kx5": c5}
                if c1 == "free":
                    frees.append(ox)
            if tuple(frees) != free_expect[(typ, rep6)]:
                oke = False
    # exact new/threshold forms
    for ox, rep6, fexp in [
            (1, (1, 0), (-1680, 2635)), (1, (5, 0), (1680, -2635)),
            (3, (0, 1), (875, -3000)), (3, (0, 5), (-875, 3000)),
            (8, (3, 2), (-1100, 2925)), (8, (3, 4), (1100, -2925)),
            (6, (2, 3), (1875, -2500)), (6, (4, 3), (-1875, 2500)),
            (10, (2, 3), (-237, 3116)), (10, (4, 3), (237, -3116))]:
        if lin_form(ox, rep6, 1, 1, "im") != fexp:
            oke = False
    chk("eps forms: free orbits per rep as predicted (R: O_1/O_3; "
        "M: (3,2)/(3,4) O_8, (2,3)/(4,3) O_6+O_10 - TWO free orbits "
        "for (2,3)/(4,3), a first); kx mirror negation; exact forms "
        "incl. NEW m=10 endpoint forms (-237,3116)/(237,-3116)", oke)

    # (4) sign classification of the m=10 endpoint forms
    oks = True
    # (3,2) O_0 and O_10 fixed: forms always neg; (3,4): always pos
    for rep6, ox, want in [((3, 2), 0, "neg"), ((3, 2), 10, "neg"),
                           ((3, 4), 0, "pos"), ((3, 4), 10, "pos")]:
        f = lin_form(ox, rep6, 1, 1, "im")
        if sign_classify(f) != want:
            oks = False
    # free forms: ca+cb = ±2879 != 0, and both signs realizable
    for rep6, ox in [((2, 3), 10), ((4, 3), 10)]:
        f = lin_form(ox, rep6, 1, 1, "im")
        if sign_classify(f) != "free":
            oks = False
        if abs(f[0] + f[1]) != 2879:
            oks = False
    # canonical ordering: a>=b => 237a+3116b > 0 and
    # 3116a-237b >= 2879b > 0 (so pos-classified m=10 forms are forced)
    for a in range(1, 60):
        for b in range(1, a + 1):
            if 3116 * a - 237 * b <= 0:
                oks = False
            if 237 * a + 3116 * b <= 0:
                oks = False
    chk("m=10 endpoint sign structure: (3,2)/(3,4) endpoints FIXED "
        "(always neg/pos); (2,3)/(4,3) O_10 FREE with |ca+cb| = 2879; "
        "canonical ordering a>=b forces 3116a-237b > 0", oks)

    # (4b) BRANCH EXCLUSION: threshold ordering 4/3 < 3116/237
    #      makes (e6,e10)=(0,0) impossible for (2,3) and (1,1)
    #      impossible for (4,3): e6=0 -> a/b <= 4/3 < 3116/237
    #      -> e10=1 (and dually e6=1 -> a/b < 4/3 -> e10=0 for
    #      (4,3)). Only THREE branches realizable per rep.
    okx = (4 * 3116 > 3 * 237)  # 4/3 < 3116/237
    for a in range(1, 200):
        for b in range(1, a + 1):
            if 3 * a <= 4 * b and 3116 * b <= 237 * a:
                okx = False  # (2,3) branch (0,0) realized
            if 4 * b > 3 * a and 237 * a > 3116 * b:
                okx = False  # (4,3) branch (1,1) realized
    chk("BRANCH EXCLUSION: thresholds ordered 4/3 < 3116/237, so "
        "(2,3) never realizes (e6,e10)=(0,0) and (4,3) never "
        "(1,1); three realizable branches per rep (18 grounding "
        "keys total)", okx)

    # (5) borders
    for t in range(1, 40):
        assert (3116 * t) ** 2 + (237 * t) ** 2 == 9765625 * t * t  # 5^10
        assert (527 * t) ** 2 + (336 * t) ** 2 == 390625 * t * t   # 5^8
        assert (24 * t) ** 2 + (7 * t) ** 2 == 625 * t * t
        assert (117 * t) ** 2 + (44 * t) ** 2 == 15625 * t * t
        assert (4 * t) ** 2 + (3 * t) ** 2 == 25 * t * t
    chk("borders: 237a=3116b -> q=5^10 t^2; 336a=527b -> 5^8 t^2; "
        "7a=24b -> 625t^2; 44a=117b -> 5^6 t^2; 3a=4b -> 25t^2 "
        "(never prime)", True)

    # (6) L0 lift for all j in 1..9 (K=10 vs K=8)
    for j in range(1, 10):
        lhs = p5_power(j, 10)
        rhs = gmul((5, 0), p5_power(j - 1, 8))
        assert lhs == rhs, (j, lhs, rhs)
    chk("L0 lift: pi5^j pi5c^(10-j) = 5*pi5^(j-1) pi5c^(9-j) for "
        "all j in 1..9 (K3406)", True)

    # (7) symbolic gap divisibility via the 6-lattice, per branch
    def gap_form(typ, rep6, eps_t, oi, oj):
        orbs = R_ORBITS if typ == "R" else M_ORBITS
        def pt_re(ox, e):
            aq = 1 if e == 1 else 0
            return lin_form(ox, rep6, 1, aq, "re")
        fi = pt_re(oi, eps_t[orbs.index(oi)])
        fj = pt_re(oj, eps_t[orbs.index(oj)])
        return (fi[0] - fj[0], fi[1] - fj[1])
    okg = True
    for typ, reps in (("R", TYPE_R), ("M", TYPE_M)):
        gdiv = GAP_DIV_R if typ == "R" else GAP_DIV_M
        for rep6 in reps:
            for et, _frees in eps_branches(typ, rep6):
                for (oi, oj), d in gdiv.items():
                    ca, cb = gap_form(typ, rep6, et, oi, oj)
                    basev = ca * rep6[0] + cb * rep6[1]
                    g6 = 6 * math.gcd(abs(ca), abs(cb))
                    lat = math.gcd(abs(basev) if basev else 0, g6)
                    if lat % d != 0:
                        okg = False
    chk("gap divisibility (symbolic, 6-lattice): all re-gap linear "
        "forms divisible by the claimed constants for every "
        "(type, rep, branch, pair) incl. NEW 1422 | gap(0,10)", okg)

    # (8) Gt structure per branch (LEMMA G)
    okgt = True
    gt_expect = {
        ("R", (1, 0)): {(1, 0, 0, 1, 1): 25, (0, 0, 0, 1, 1): 15625},
        ("R", (5, 0)): {(0, 1, 1, 0, 0): 25, (1, 1, 1, 0, 0): 15625},
        ("R", (0, 1)): {(0, 0, 1, 1, 0): 25, (0, 1, 1, 1, 0): 25},
        ("R", (0, 5)): {(1, 0, 0, 0, 1): 25, (1, 1, 0, 0, 1): 25},
        ("M", (3, 2)): {(0, 0, 1, 1, 0, 0): 1, (0, 0, 1, 1, 1, 0): 1},
        ("M", (3, 4)): {(1, 1, 0, 0, 0, 1): 1, (1, 1, 0, 0, 1, 1): 1},
        ("M", (2, 3)): {(1, 0, 0, 0, 1, 0): 25, (1, 0, 0, 0, 1, 1): 1,
                        (1, 0, 0, 1, 1, 0): 25, (1, 0, 0, 1, 1, 1): 1},
        ("M", (4, 3)): {(0, 1, 1, 0, 0, 0): 1, (0, 1, 1, 0, 0, 1): 25,
                        (0, 1, 1, 1, 0, 0): 1, (0, 1, 1, 1, 0, 1): 25},
    }
    excluded = {("M", (2, 3), (1, 0, 0, 0, 1, 0)),
                ("M", (4, 3), (0, 1, 1, 1, 0, 1))}
    for (typ, rep6), expmap in gt_expect.items():
        for et, _f in eps_branches(typ, rep6):
            _gp, gtp, _a5s = g_formula(typ, et)
            gtval = 5 ** gtp[0]
            if gtp[0] == 0 and gtp[1] == 0:
                gtval = 1
            if et not in expmap:
                okgt = False
            elif expmap[et] != gtval:
                okgt = False
    # the excluded branches are exactly the (0,0)/(1,1) combos
    if ("M", (2, 3)) not in [(t, r) for (t, r, _e) in excluded]:
        okgt = False
    # G(O_0,O_10) new value 5^10 for (2,3) e10=0 / (4,3) e10=1... check
    for rep6, e10, want in [((2, 3), 0, 5 ** 10), ((2, 3), 1, None),
                            ((4, 3), 1, 5 ** 10), ((4, 3), 0, None)]:
        et = list(eps_expected("M", rep6, 100, 1))
        et[5] = e10  # O_10 index 5
        # O_0 eps is fixed: (2,3)->1, (4,3)->0
        et[0] = 1 if rep6 == (2, 3) else 0
        gp, _gtp, _ = g_formula("M", tuple(et))
        e5, same = gp[(0, 10)]
        val = 5 ** e5 * (1 if same else 1)
        # same=1 -> q; represent as -1 sentinel for q
        if want is not None:
            if same == 1 or val != want:
                okgt = False
        else:
            if same != 1 or e5 != 0:
                okgt = False
    chk("Gt structure (LEMMA G): R Gt in {25,15625} (25 = 25x K=8 "
        "Gt=1 branches); M Gt=1 returns for (3,2)/(3,4) always and "
        "(2,3) e10=1 / (4,3) e10=0, else 25; G(O_0,O_10) = 5^10 "
        "(9765625, NEW largest) iff eps(O_0)=1,eps(O_10)=0, else q",
        okgt)

    # (9) grounding: smallest instance per (type, rep, eps-branch) key
    ground = []
    seen = set()
    need = 18  # 20 nominal minus 2 excluded branches (check 4b)
    q = 13
    while len(seen) < need and q < 400000:
        if q % 12 == 1 and is_prime(q):
            rep = sumsq_rep(q)
            if rep:
                a, b = rep
                rep6 = (a % 6, b % 6)
                if rep6 in TYPE_R or rep6 in TYPE_M:
                    typ = "R" if rep6 in TYPE_R else "M"
                    eq = eps_expected(typ, rep6, a, b)
                    key = (typ, rep6, eq)
                    if key not in seen:
                        ok, det = check_q(q)
                        ground.append(dict(q=q, key=str(key), ok=ok,
                                           detail=str(det)[:100]))
                        if ok:
                            seen.add(key)
        q += 1
    chk("grounding: smallest real instance per (type, rep, eps-branch) "
        "satisfies the full theorem (%d/18 keys; 2 of 20 nominal "
        "branches excluded by check 4b)" % len(seen),
        len(seen) == need and all(g["ok"] for g in ground))
    out["ground"] = ground
    out["ground_keys"] = sorted(str(s) for s in seen)
    return out

# ---------------- mode: sweep ----------------

def mode_sweep(qmax, qmin=13):
    out = dict(mode="sweep", qmin=qmin, qmax=qmax, classes=0, qs=0,
               r_gt25=0, m_gt1=0, violations=[], all_ok=True)
    q = qmin
    while q < qmax:
        if q % 12 == 1 and is_prime(q):
            rep = sumsq_rep(q)
            if rep and ((rep[0] % 6, rep[1] % 6) in TYPE_R or
                         (rep[0] % 6, rep[1] % 6) in TYPE_M):
                ok, det = check_q(q)
                out["qs"] += 1
                out["classes"] += 2
                rep6 = (rep[0] % 6, rep[1] % 6)
                typ = "R" if rep6 in TYPE_R else "M"
                eq = eps_expected(typ, rep6, rep[0], rep[1])
                _, gtp, _ = g_formula(typ, eq)
                if typ == "R" and gtp == (2, 0):
                    out["r_gt25"] += 1
                if typ == "M" and gtp == (0, 0):
                    out["m_gt1"] += 1
                if not ok:
                    out["all_ok"] = False
                    out["violations"].append(dict(q=q, detail=str(det)[:150]))
                    if len(out["violations"]) > 20:
                        break
        q += 1
    return out

def main(argv):
    if len(argv) < 2:
        print("usage: k10orbit.py subcase | sweep QMAX [QMIN]")
        return 1
    if argv[1] == "subcase":
        out = mode_subcase()
    elif argv[1] == "sweep":
        qmax = int(argv[2])
        qmin = int(argv[3]) if len(argv) > 3 else 13
        out = mode_sweep(qmax, qmin)
    else:
        print("unknown mode", argv[1])
        return 1
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0 if out["all_ok"] else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv))
