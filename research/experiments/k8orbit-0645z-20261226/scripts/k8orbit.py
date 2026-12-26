#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""k8orbit.py -- K63-K8ORBIT verifier (2026-12-26 0645z fastlane).

THEOREM PACKAGE (K63-K8ORBIT; K = 8 family, M = 5^8 q = 390625q,
q = 1 mod 12 prime, q >= 13, pi_q = a+bi canonical a >= b >= 1;
type R iff (a mod 6, b mod 6) in {(1,0),(0,1),(5,0),(0,5)},
type M iff in {(3,2),(2,3),(3,4),(4,3)}; K3347 orbit structure,
K3406 L0 lifting):

(LEMMA G, general for the whole M = 5^K q family) For class points
w = u * pi5^s pi5c^(K-s) pi_q^e and w' = u' * pi5^s' pi5c^(K-s')
pi_q^e' (pi5 = 2+i, pi5c = 2-i, pi_q = a+bi; pi5, pi5c, pi_q
pairwise non-associate Gaussian primes): gcd(w, w') =
pi5^min(s,s') * pi5c^min(K-s,K-s') * pi_q^[e=e'] up to a unit, so
G(w,w') = 5^(min(s,s')+min(K-s,K-s')) * q^[e=e']. This is the
engine behind the G tables of K3348 (K=4), K3406 (K=6 type R),
K3407 (K=6 type M) and below.

(R1) TYPE R K=8: every class C_kx (kx in {1,5}) has exactly k = 5
     points, one per passing orbit O_0, O_2, O_4, O_6, O_8 (both
     kx always nonempty; constructive proof of GAMMATYPE B4's
     I8R1 type R k=5 prediction). Lifted {2,4,6} = 5x K=6 {1,3,5}
     pointwise (K3406 L0, kx swapped); endpoint orbits O_0 (pi5c^8
     = -527+336i), O_8 (pi5^8 = -527-336i) pass with forced units
     per rep (finite mod-6 check; odd orbits {1,3,5,7} fail).

(R2) eps 5-tuples (eps(O_0),..,eps(O_8)) for kx = 1 (kx = 5 flips
     all; f1 = im of the aq=1 candidate, linear in (a,b); the aq=0
     candidate's im form is identically -f1 [conjugation lemma]):
       (1,0): (e0,1,1,0,0)  e0 = 1 iff 336a > 527b  [free O_0]
       (5,0): (e0,0,0,1,1)  e0 = 1 iff 527b > 336a  [free O_0]
       (0,1): (1,e2,0,0,1)  e2 = 1 iff 24b > 7a     [free O_2]
       (0,5): (0,e2,1,1,0)  e2 = 1 iff 7a > 24b     [free O_2]
     Exactly ONE free orbit per rep. NEW threshold 336/527
     (m = 8, pi5^8 = -527-336i coefficient ratio) at the new
     endpoint O_0 for b = 0 (mod 6) reps; a = 0 (mod 6) reps keep
     the lifted 7/24 (m = 4) at O_2. CANONICAL-ORDERING LEMMA:
     a >= b forces 527a - 336b >= 191a > 0, so O_8 is FIXED
     (eps = 1 for (0,1), 0 for (0,5)) - the m = 8 threshold in the
     a-direction is decided by the canonical ordering, not free.
     Border 336a = 527b -> q = (336^2+527^2) t^2 = 5^8 t^2 (never
     prime); 7a = 24b -> q = 625 t^2 (K3406).

(R3) G tables by LEMMA G. NEW VALUES at K = 8: 5^8 = 390625
     (G(O_0,O_8) for (1,0) e0=1 and (5,0) e0=0); G(O_0,O_8) = q
     (all other branches); 25q (G(O_2,O_8) for (0,1)/(0,5) e2=1);
     and Gt = 1 for (0,1)/(0,5) (ALWAYS) and for (1,0) e0=0 /
     (5,0) e0=1 - the FIVE points are JOINTLY COPRIME, the first
     Gt = 1 for type R in the M = 5^K q family (K = 6 type R
     minimum was 625). Gt = 625 in the complementary branches.

(R4) re-gap divisibility (universal, per pair, all reps/branches;
     mirror symmetry (0,j) <-> (8-j,8)):
       18 | gap(O_0,O_2), gap(O_6,O_8)
       288 | gap(O_0,O_4), gap(O_4,O_8)
       702 | gap(O_0,O_6), gap(O_2,O_8)
       450 | gap(O_2,O_4), gap(O_4,O_6)   (= 5 x 90, lifted)
       4032 | gap(O_0,O_8)
       7200 | gap(O_2,O_6)               (= 5 x 1440, lifted)

(M1) TYPE M K=8: every class has exactly k = 4 points, one per
     passing orbit O_1, O_3, O_5, O_7 = 5x K=6 {0,2,4,6} pointwise
     (PURE LIFT: endpoint orbits {0,8} FAIL for all type M reps,
     finite mod-6 check; constructive proof of GAMMATYPE B4's
     I8R1 type M k=4 prediction). eps quadruples (kx=1, orbits
     (O_1,O_3,O_5,O_7)) = K3407's kx=5 tables flipped:
       (3,2): (1,0,0,e)  e = 1 iff 44a > 117b   [free O_7]
       (2,3): (1,1,e,0)  e = 1 iff 4b > 3a      [free O_5]
       (3,4): (0,1,1,e)  e = 1 iff 117b > 44a   [free O_7]
       (4,3): (0,0,e,1)  e = 1 iff 3a > 4b      [free O_5]
     One free orbit per rep; thresholds unchanged (44/117 m=6,
     3/4 m=2). G tables = 25x K3407 (LEMMA G); Gt in {25, 625}
     (K=6's Gt=1 becomes 25); new value 5^8 = 390625 (G(O_1,O_7)
     for (3,2)/(3,4) e=0). re-gaps = 5x K3407:
       90 | gap(1,3), gap(5,7); 1440 | gap(1,5), gap(3,7);
       2250 | gap(3,5); 3510 | gap(1,7).
     ASYMMETRY: the K=6 -> K=8 step adds 2 new endpoint orbits to
     type R (k: 3 -> 5, even orbits) and none to type M (k: 4 -> 4,
     odd orbits) - the two gamma types alternate parity.

modes:
  subcase   finite proof core (forced units, symbolic eps forms +
            conjugation lemma, borders, L0 lift, LEMMA G vs exact
            gcd on grounding instances, symbolic gap divisibility
            via the 6-lattice, grounding per (type,rep,branch)).
  sweep QMAX [QMIN]
            exhaustive verification on every class (both types):
            k, orbit set, eps tables, lifted pointwise, all G + Gt
            vs exact gcd, gap divisibility.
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
K = 8
TYPE_R = [(1, 0), (0, 1), (5, 0), (0, 5)]
TYPE_M = [(3, 2), (2, 3), (3, 4), (4, 3)]
R_ORBITS = (0, 2, 4, 6, 8)
M_ORBITS = (1, 3, 5, 7)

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
    """Unique unit (of 4) passing the mod-6 filter for orbit ox, aq."""
    j = ox if aq == 1 else KK - ox
    base = p5_power(j, KK)
    bm6 = (base[0] % 6, base[1] % 6)
    rep_eff = rep6 if aq == 1 else (rep6[0], (-rep6[1]) % 6)
    w = m6_mul(bm6, rep_eff)
    us = [u for u in UNITS
          if m6_mul(u, w)[1] % 6 == 0 and m6_mul(u, w)[0] % 6 == kx % 6]
    return (us[0] if len(us) == 1 else None, len(us))

def lin_form(ox, rep6, kx, aq, part, KK=K):
    """(ca, cb): coefficient of a resp. b in re/im of u*B*pi_q^{aq}."""
    u, n = forced_unit(ox, rep6, kx, aq, KK)
    if u is None:
        return None
    j = ox if aq == 1 else KK - ox
    B = p5_power(j, KK)
    ub = gmul(u, B)  # (X, Y)
    # (X+Yi)(a + s*b*i) with s = +1 for aq=1, -1 for aq=0
    s = 1 if aq == 1 else -1
    if part == "im":
        return (ub[1], s * ub[0])      # im = Y*a + s*X*b
    return (ub[0], -s * ub[1])         # re = X*a - s*Y*b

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
            e0 = 1 if 336 * a > 527 * b else 0
            return (e0, 1, 1, 0, 0)
        if rep6 == (5, 0):
            e0 = 1 if 527 * b > 336 * a else 0
            return (e0, 0, 0, 1, 1)
        if rep6 == (0, 1):
            e2 = 1 if 24 * b > 7 * a else 0
            return (1, e2, 0, 0, 1)
        if rep6 == (0, 5):
            e2 = 1 if 7 * a > 24 * b else 0
            return (0, e2, 1, 1, 0)
    else:
        if rep6 == (3, 2):
            e = 1 if 44 * a > 117 * b else 0
            return (1, 0, 0, e)
        if rep6 == (2, 3):
            e = 1 if 4 * b > 3 * a else 0
            return (1, 1, e, 0)
        if rep6 == (3, 4):
            e = 1 if 117 * b > 44 * a else 0
            return (0, 1, 1, e)
        if rep6 == (4, 3):
            e = 1 if 3 * a > 4 * b else 0
            return (0, 0, e, 1)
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

GAP_DIV_R = {(0, 2): 18, (0, 4): 288, (0, 6): 702, (0, 8): 4032,
             (2, 4): 450, (2, 6): 7200, (2, 8): 702,
             (4, 6): 450, (4, 8): 288, (6, 8): 18}
GAP_DIV_M = {(1, 3): 90, (1, 5): 1440, (1, 7): 3510,
             (3, 5): 2250, (3, 7): 1440, (5, 7): 90}

# ---------------- per-q full check ----------------

def check_q(q):
    a, b = sumsq_rep(q)
    piq = (a, b)
    rep6 = (a % 6, b % 6)
    typ = "R" if rep6 in TYPE_R else "M"
    orbs = R_ORBITS if typ == "R" else M_ORBITS
    kexp = 5 if typ == "R" else 4
    els8 = all_elements(8, piq)
    els6 = all_elements(6, piq)
    for kx in (1, 5):
        c8 = class_points(els8, kx)
        if len(c8) != kexp:
            return (False, f"k={len(c8)}")
        lab = {}
        for w in c8:
            ox, e = orbit_eps_of(w, piq, 8)
            if ox in lab:
                return (False, f"orbit {ox} twice")
            lab[ox] = (w, e)
        if sorted(lab) != list(orbs):
            return (False, f"orbits {sorted(lab)}")
        eq = eps_expected(typ, rep6, a, b)
        if kx == 5:
            eq = tuple(1 - x for x in eq)
        eq8 = tuple(lab[o][1] for o in orbs)
        if eq8 != eq:
            return (False, f"eps {eq8} != {eq}")
        # lifted pointwise: R {2,4,6} = 5x K6 {1,3,5}; M {1,3,5,7} = 5x K6 {0,2,4,6}
        kx6 = (5 * kx) % 6
        c6 = class_points(els6, kx6)
        k6exp = 3 if typ == "R" else 4
        if len(c6) != k6exp:
            return (False, f"k6={len(c6)}")
        lab6 = {}
        for w in c6:
            ox, e = orbit_eps_of(w, piq, 6)
            lab6[ox] = (w, e)
        if typ == "R":
            pairs = [(2, 1), (4, 3), (6, 5)]
            if sorted(lab6) != [1, 3, 5]:
                return (False, f"k6 orbits {sorted(lab6)}")
        else:
            pairs = [(1, 0), (3, 2), (5, 4), (7, 6)]
            if sorted(lab6) != [0, 2, 4, 6]:
                return (False, f"k6 orbits {sorted(lab6)}")
        for o8, o6 in pairs:
            if gmul((5, 0), lab6[o6][0]) != lab[o8][0]:
                return (False, f"lift O_{o8} != 5x O_{o6}")
            if lab[o8][1] != lab6[o6][1]:
                return (False, f"lift eps O_{o8}")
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
            for ox in range(9):
                for kx in (1, 5):
                    for aq in (1, 0):
                        u, n = forced_unit(ox, rep6, kx, aq)
                        want = 1 if ox in passing else 0
                        if n != want:
                            oku = False
    chk("O1: type R passes {0,2,4,6,8} / fails {1,3,5,7}; type M "
        "passes {1,3,5,7} / fails {0,2,4,6,8}; exactly one forced "
        "unit per (rep, passing orbit, kx, aq)", oku)

    # (2) conjugation lemma: f0 = -f1 identically
    okc = True
    for typ, reps in (("R", TYPE_R), ("M", TYPE_M)):
        passing = R_ORBITS if typ == "R" else M_ORBITS
        for rep6 in reps:
            for ox in passing:
                for kx in (1, 5):
                    f1 = lin_form(ox, rep6, kx, 1, "im")
                    f0 = lin_form(ox, rep6, kx, 0, "im")
                    if f1 is None or f0 is None or f1[0] != -f0[0] or f1[1] != -f0[1]:
                        okc = False
    chk("conjugation lemma: aq=0 candidate im form = -(aq=1 form) "
        "for all (type, rep, orbit, kx)", okc)

    # (3) eps forms: free-orbit identification + thresholds + kx mirror
    oke = True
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
            if len(frees) != 1:
                oke = False
                continue
            exp_free = {("R", (1, 0)): 0, ("R", (5, 0)): 0,
                       ("R", (0, 1)): 2, ("R", (0, 5)): 2,
                       ("M", (3, 2)): 7, ("M", (2, 3)): 5,
                       ("M", (3, 4)): 7, ("M", (4, 3)): 5}[(typ, rep6)]
            if frees[0] != exp_free:
                oke = False
    # exact new-endpoint forms (type R): (1,0) O_0 = (336,-527),
    # (1,0) O_8 = (-336,-527); (0,1) O_0 = (527,336),
    # (0,1) O_8 = (527,-336); (0,1) O_2 = (-175,600) = 25(-7,24)
    for ox, rep6, fexp in [(0, (1, 0), (336, -527)), (8, (1, 0), (-336, -527)),
                           (0, (0, 1), (527, 336)), (8, (0, 1), (527, -336)),
                           (2, (0, 1), (-175, 600))]:
        if lin_form(ox, rep6, 1, 1, "im") != fexp:
            oke = False
    chk("eps forms: one free orbit per rep at the predicted orbit; "
        "kx mirror negation; new endpoint forms (336,-527)/"
        "(527,-336)/(-175,600) exact", oke)

    # (4) canonical-ordering lemma: a>=b => 527a-336b >= 191a > 0
    okn = True
    for a in range(1, 60):
        for b in range(1, a + 1):
            if 527 * a - 336 * b <= 0:
                okn = False
            if 336 * a - 527 * b > 0 and 527 * b - 336 * a > 0:
                okn = False  # both free branches can't be forced
    # (0,1) O_8 form (527,-336): positive for all a>=b
    # (1,0) O_8 form (-336,-527): negative always
    chk("canonical-ordering lemma: a>=b => 527a-336b > 0 (O_8 fixed "
        "for (0,1)/(0,5)); 336a+527b > 0 always", okn)

    # (5) borders
    for t in range(1, 40):
        assert (527 * t) ** 2 + (336 * t) ** 2 == 390625 * t * t  # 5^8
        assert (24 * t) ** 2 + (7 * t) ** 2 == 625 * t * t
        assert (117 * t) ** 2 + (44 * t) ** 2 == 15625 * t * t
        assert (4 * t) ** 2 + (3 * t) ** 2 == 25 * t * t
    chk("borders: 336a=527b -> q=5^8 t^2; 7a=24b -> 625t^2; "
        "44a=117b -> 5^6 t^2; 3a=4b -> 25t^2 (never prime)", True)

    # (6) L0 lift for all j in 1..7
    for j in range(1, 8):
        lhs = p5_power(j, 8)
        rhs = gmul((5, 0), p5_power(j - 1, 6))
        assert lhs == rhs, (j, lhs, rhs)
    chk("L0 lift: pi5^j pi5c^(8-j) = 5*pi5^(j-1) pi5c^(7-j) for all "
        "j in 1..7 (K3406)", True)

    # (7) symbolic gap divisibility via the 6-lattice
    def gap_form(typ, rep6, kx, eps_t, oi, oj):
        """re-form difference between orbit points for a fixed branch."""
        orbs = R_ORBITS if typ == "R" else M_ORBITS
        def pt_re(ox, e):
            aq = 1 if e == 1 else 0
            return lin_form(ox, rep6, kx, aq, "re")
        ei = eps_t[orbs.index(oi)]
        ej = eps_t[orbs.index(oj)]
        fi, fj = pt_re(oi, ei), pt_re(oj, ej)
        return (fi[0] - fj[0], fi[1] - fj[1])
    okg = True
    lat_gcds = {}
    for typ, reps in (("R", TYPE_R), ("M", TYPE_M)):
        gdiv = GAP_DIV_R if typ == "R" else GAP_DIV_M
        orbs = R_ORBITS if typ == "R" else M_ORBITS
        for rep6 in reps:
            for branch in range(2 ** (len(orbs))):
                # enumerate eps branches consistent with eps_expected?
                # simpler: both eps values per free orbit -> use
                # eps_expected with synthetic (a,b) per branch.
                pass
            # instead: for each pair, check BOTH eps assignments of
            # the free orbit (all branches) via synthetic (a,b)
            frees = [o for o in orbs
                     if sign_classify(lin_form(o, rep6, 1, 1, "im")) == "free"]
            for oi, oj in gdiv:
                d = gdiv[(oi, oj)]
                for fv in (0, 1):
                    # build a synthetic branch: fix free orbit eps = fv
                    a, b = 100, 1  # placeholder, replaced below
                    # construct eps tuple by evaluating expected with
                    # a,b chosen per branch is complex; instead test
                    # all 2^len eps tuples that agree with fixed orbits
                    for et in all_eps_tuples(typ, rep6, frees, fv):
                        gf = gap_form(typ, rep6, 1, et, oi, oj)
                        ca, cb = gf
                        base = ca * rep6[0] + cb * rep6[1]
                        g6 = 6 * math.gcd(abs(ca), abs(cb))
                        lat = math.gcd(abs(base) if base else 0, g6)
                        key = (typ, rep6, oi, oj, et)
                        lat_gcds[str(key)] = lat
                        if lat % d != 0:
                            okg = False
    chk("gap divisibility (symbolic, 6-lattice): all re-gap linear "
        "forms divisible by the claimed constants for every "
        "(type, rep, branch, pair)", okg)

    # (8) grounding: smallest instance per (type, rep, branch) key
    ground = []
    seen = set()
    need = 16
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
        "satisfies the full theorem (%d/16 keys)" % len(seen),
        len(seen) == need and all(g["ok"] for g in ground))
    out["ground"] = ground
    out["ground_keys"] = sorted(str(s) for s in seen)
    out["lattice_gcds_min"] = {k: v for k, v in list(lat_gcds.items())[:0]}
    return out

def k6_sw(kx):
    return (5 * kx) % 6

def all_eps_tuples(typ, rep6, frees, fv):
    """Yield eps tuples consistent with fixed orbits and free=fv."""
    orbs = R_ORBITS if typ == "R" else M_ORBITS
    # fixed orbits: evaluate expected with a large a/b that forces
    # the free orbit to fv is unreliable; instead enumerate both
    # branches of each free orbit independently (frees has len 1).
    base = []
    for o in orbs:
        f1 = lin_form(o, rep6, 1, 1, "im")
        c = sign_classify(f1)
        if c == "pos":
            base.append(1)
        elif c == "neg":
            base.append(0)
        else:
            base.append(None)
    if len(frees) == 1:
        i = orbs.index(frees[0])
        base[i] = fv
    if None in base:
        # shouldn't happen
        yield tuple(0 for _ in base)
        return
    yield tuple(base)

# ---------------- mode: sweep ----------------

def mode_sweep(qmax, qmin=13):
    out = dict(mode="sweep", qmin=qmin, qmax=qmax, classes=0, qs=0,
               r_gt1=0, m_gt25=0, violations=[], all_ok=True)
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
                if typ == "R" and gtp == (0, 0):
                    out["r_gt1"] += 1
                if typ == "M" and gtp == (2, 0):
                    out["m_gt25"] += 1
                if not ok:
                    out["all_ok"] = False
                    out["violations"].append(dict(q=q, detail=str(det)[:150]))
                    if len(out["violations"]) > 20:
                        break
        q += 1
    return out

def main(argv):
    if len(argv) < 2:
        print("usage: k8orbit.py subcase | sweep QMAX [QMIN]")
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
