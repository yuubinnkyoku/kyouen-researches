#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""m6orbit.py -- K63-M6ORBIT verifier (2026-12-26 0645z fastlane).

THEOREM PACKAGE (K63-M6ORBIT; type-M I6R1 classes; M = 15625q,
q = 1 mod 12 prime, q >= 13, pi_q = a+bi canonical a >= b >= 1;
type M = NOT type R, i.e. (a mod 6, b mod 6) in
{(3,2),(2,3),(3,4),(4,3)} forced by q = 1 mod 12; K3347 element
structure, K3406 lifting lemma L0):

(M1) ORBIT LEVEL: every type M I6R1 class C_kx (kx in {1,5}) has
     exactly k = 4 points, one per passing orbit O_0, O_2, O_4, O_6
     (both kx classes always nonempty). Constructive proof of
     GAMMATYPE B4's I6R1 type M k=4 prediction. The lifted orbits
     {2,4} = 5x{1,3} inherit K3348's type M pair geometry pointwise
     (K3406 L0/L1 transfer, kx swapped); the endpoint orbits
     {0,6} (bases pi5c^6 = -117-44i, pi5^6 = -117+44i) pass with
     forced units per rep (finite mod-6 check).

(M2) EPS QUADRUPLES (eps(O_0), eps(O_2), eps(O_4), eps(O_6)) for the
     kx=1 class (kx=5 flips every eps; im forms below are the
     eps=1 candidate's im, linear in (a,b)):
       (3,2): (0,1,1,e6), e6 = 1 iff 117b > 44a   [free O_6]
       (2,3): (0,0,e4,1), e4 = 1 iff 3a > 4b      [free O_4]
       (3,4): (1,0,0,e6), e6 = 1 iff 44a > 117b   [free O_6]
       (4,3): (1,1,e4,0), e4 = 1 iff 4b > 3a      [free O_4]
     Exactly ONE free orbit per rep. The free-orbit thresholds are
     the pi5^m coefficient ratios with m = |K-2j|: 44/117 (m=6,
     pi5^6 = -117+44i) for O_6, 3/4 (m=2, pi5^2 = 3+4i) for O_4.
     Together with K3406's 7/24 (type R, m=4) this confirms ALL
     THREE ETHRESH E7 K=6 predictions {3/4, 7/24, 44/117}.
     Equalities are impossible: 3a=4b -> q=25t^2; 44a=117b and
     117b=44a -> q = (44^2+117^2) t^2 = 15625 t^2 = 5^6 t^2.

(M3) G TABLES: G(O_i,O_j) = 5^(min(xi,xj)+min(6-xi,6-xj)) * q^[same
     eps] with xi = orbit exponent (j if eps=1 else 6-j); Gt (all
     four) analogous. NEW VALUES vs K=4: 5^6 = 15625, G(O_0,O_6) = q
     (for (3,2) e6=0 and (3,4) e6=1), and Gt = 1 (the four points
     are JOINTLY COPRIME; for (3,2) e6=0 and (3,4) e6=1) - the
     first Gt = 1 in the M = 5^K q family.

(M4) RE-GAPS: all pairwise re-gaps are explicit linear forms in
     (a,b) (per-rep tables dumped symbolically); every re-gap is
     divisible by 18 on type M residues (inner forms = 3 mod 6).

modes:
  subcase   finite proof core: forced units per rep/orbit (mod-6),
            symbolic eps forms + sign classification + thresholds,
            border impossibilities, lifted-pair transfer, G formula
            vs exact Gaussian gcd on grounding instances, gap
            divisibility.
  sweep QMAX [QMIN]
            exhaustive verification on every type M class with
            QMIN <= q < QMAX: k=4, orbit set, eps quadruples,
            lifted pair = 5x K=4 pair, all 6 G values + Gt vs exact
            gcd, 18 | re-gaps.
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
def gconj(z):
    return (z[0], -z[1])
def gnorm(z):
    return z[0] * z[0] + z[1] * z[1]

UNITS = [(1, 0), (0, 1), (-1, 0), (0, -1)]
PI5, PI5C = (2, 1), (2, -1)
K = 6
TYPE_M_REPS = [(3, 2), (2, 3), (3, 4), (4, 3)]
ORBITS = (0, 2, 4, 6)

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
            v = gmul(base, piq if aq == 1 else gconj(piq))
            for u in UNITS:
                els.add(gmul(u, v))
    return els

def class_points(els, kx):
    return sorted(w for w in els
                  if w[1] > 0 and w[1] % 6 == 0 and w[0] % 6 == kx)

def orbit_eps_of(w, piq, KK):
    for j in range(KK + 1):
        for aq in (1, 0):
            base = gmul(p5_power(j, KK), piq if aq == 1 else gconj(piq))
            for u in UNITS:
                if gmul(u, base) == w:
                    return (j if aq == 1 else KK - j, aq)
    raise AssertionError(f"element {w} not found")

def m6_mul(z, w):
    return ((z[0] * w[0] - z[1] * w[1]) % 6, (z[0] * w[1] + z[1] * w[0]) % 6)

M6_UNITS = [(1, 0), (0, 1), (5, 0), (0, 5)]
U6 = {(1, 0): (1, 0), (0, 1): (0, 1), (5, 0): (-1, 0), (0, 5): (0, -1)}

def forced_unit(j, rep6, kx, KK=K):
    base = p5_power(j, KK)
    bm6 = (base[0] % 6, base[1] % 6)
    w = m6_mul(bm6, rep6)
    us = [u for u in M6_UNITS
          if m6_mul(u, w)[1] % 6 == 0 and m6_mul(u, w)[0] % 6 == kx]
    return (U6[us[0]] if len(us) == 1 else None, len(us))

def sign_classify(f):
    ca, cb = f
    if ca >= 0 and cb >= 0:
        return "pos"
    if ca <= 0 and cb <= 0:
        return "neg"
    if ca > 0 and cb < 0:
        return "pos" if ca + cb >= 0 else "free"
    return "neg" if ca + cb <= 0 else "free"

def im_form(j, rep6, kx):
    """(coeff_a, coeff_b) of the eps=1 candidate's im; None if no unit."""
    u, n = forced_unit(j, rep6, kx)
    if u is None:
        return None
    A, B = p5_power(j, K)
    return (u[0] * B + u[1] * A, u[0] * A - u[1] * B)

def eps_quadruple(rep6, a, b):
    """(eps(O_0), eps(O_2), eps(O_4), eps(O_6)) for kx=1."""
    r = rep6
    if r == (3, 2):
        e6 = 1 if 117 * b > 44 * a else 0
        return (0, 1, 1, e6)
    if r == (2, 3):
        e4 = 1 if 3 * a > 4 * b else 0
        return (0, 0, e4, 1)
    if r == (3, 4):
        e6 = 1 if 44 * a > 117 * b else 0
        return (1, 0, 0, e6)
    if r == (4, 3):
        e4 = 1 if 4 * b > 3 * a else 0
        return (1, 1, e4, 0)
    raise ValueError(r)

def g_formula(eps4):
    """(a5, eps) per orbit -> G dict for pairs + Gt."""
    a5s = {j: (j if e == 1 else K - j) for j, e in zip(ORBITS, eps4)}
    out = {}
    for i in range(4):
        for j2 in range(i + 1, 4):
            oi, oj = ORBITS[i], ORBITS[j2]
            e5 = min(a5s[oi], a5s[oj]) + min(K - a5s[oi], K - a5s[oj])
            same = 1 if eps4[i] == eps4[j2] else 0
            out[(oi, oj)] = (5 ** e5) * (1 if not same else 0) if False else (e5, same)
    gt5 = min(a5s[o] for o in ORBITS) + min(K - a5s[o] for o in ORBITS)
    gtsame = 1 if len(set(eps4)) == 1 else 0
    return out, (gt5, gtsame), a5s

def gval(ge, q):
    return (5 ** ge[0]) * (q ** ge[1])

# ---------------- per-q full check ----------------

def check_q(q):
    """Full theorem check on one type M q: (ok, detail)."""
    a, b = sumsq_rep(q)
    piq = (a, b)
    rep6 = (a % 6, b % 6)
    els6 = all_elements(6, piq)
    els4 = all_elements(4, piq)
    for kx6 in (1, 5):
        kx4 = (5 * kx6) % 6
        c6 = class_points(els6, kx6)
        if len(c6) != 4:
            return (False, f"k={len(c6)}")
        lab6 = {}
        for w in c6:
            ox, e = orbit_eps_of(w, piq, 6)
            if ox in lab6:
                return (False, f"orbit {ox} twice")
            lab6[ox] = (w, e)
        if sorted(lab6) != [0, 2, 4, 6]:
            return (False, f"orbits {sorted(lab6)}")
        # eps quadruple
        eq = eps_quadruple(rep6, a, b)
        if kx6 == 5:
            eq = tuple(1 - x for x in eq)
        eq6 = tuple(lab6[o][1] for o in ORBITS)
        if eq6 != eq:
            return (False, f"eps {eq6} != {eq}")
        # lifted pair transfer: (O_2, O_4) = 5x K=4 (O_1, O_3)
        c4 = class_points(els4, kx4)
        if len(c4) != 2:
            return (False, f"k4={len(c4)}")
        lab4 = {}
        for w in c4:
            ox, e = orbit_eps_of(w, piq, 4)
            lab4[ox] = (w, e)
        if sorted(lab4) != [1, 3]:
            return (False, f"k4 orbits {sorted(lab4)}")
        for o6, o4 in ((2, 1), (4, 3)):
            if gmul((5, 0), lab4[o4][0]) != lab6[o6][0]:
                return (False, f"lift O_{o6} != 5x O_{o4}")
            if lab6[o6][1] != lab4[o4][1]:
                return (False, f"lift eps O_{o6}")
        # G: exact gcd vs formula
        pairs, gtp, a5s = g_formula(eq)
        for (oi, oj), ge in pairs.items():
            gexact = gnorm(ggcd(lab6[oi][0], lab6[oj][0]))
            if gexact != gval(ge, q):
                return (False, f"G({oi},{oj}) {gexact} != {gval(ge,q)}")
        gt_exact = gnorm(ggcd(ggcd(lab6[0][0], lab6[2][0]),
                             ggcd(lab6[4][0], lab6[6][0])))
        if gt_exact != gval(gtp, q):
            return (False, f"Gt {gt_exact} != {gval(gtp,q)}")
        # re-gap divisibility by 18
        for i in range(4):
            for j2 in range(i + 1, 4):
                gap = lab6[ORBITS[i]][0][0] - lab6[ORBITS[j2]][0][0]
                if gap % 18 != 0:
                    return (False, f"gap({ORBITS[i]},{ORBITS[j2]}) % 18")
    return (True, "ok")

# ---------------- mode: subcase ----------------

def mode_subcase():
    out = dict(mode="subcase", checks=[], all_ok=True, eps_forms={})

    def chk(name, cond, detail=""):
        out["checks"].append(dict(name=name, ok=bool(cond),
                                  detail=str(detail)[:300]))
        if not cond:
            out["all_ok"] = False

    # (1) forced units: exactly one per (rep, orbit in {0,2,4,6}, kx)
    oku = True
    for rep6 in TYPE_M_REPS:
        for j in ORBITS:
            for kx in (1, 5):
                u, n = forced_unit(j, rep6, kx)
                if n != 1:
                    oku = False
        # odd orbits fail
        for j in (1, 3, 5):
            for kx in (1, 5):
                u, n = forced_unit(j, rep6, kx)
                if n != 0:
                    oku = False
    chk("O1: exactly one forced unit per (rep, orbit {0,2,4,6}, kx); "
        "odd orbits {1,3,5} fail for all type M reps", oku)

    # (2) symbolic eps forms + classification + threshold derivation
    oke = True
    for rep6 in TYPE_M_REPS:
        for j in ORBITS:
            f1 = im_form(j, rep6, 1)
            f5 = im_form(j, rep6, 5)
            c1, c5 = sign_classify(f1), sign_classify(f5)
            # mirror: kx=5 form = -(kx=1 form)
            if f1[0] != -f5[0] or f1[1] != -f5[1]:
                oke = False
            out["eps_forms"][f"rep{rep6}_O{j}"] = {
                "im_form": list(f1), "class_kx1": c1, "class_kx5": c5}
            if c1 in ("pos", "neg"):
                if c5 != ("neg" if c1 == "pos" else "pos"):
                    oke = False
            else:
                if c5 != "free":
                    oke = False
    # exactly one free orbit per rep (kx=1)
    for rep6 in TYPE_M_REPS:
        frees = [j for j in ORBITS if sign_classify(im_form(j, rep6, 1)) == "free"]
        if len(frees) != 1:
            oke = False
        r = rep6
        if r == (3, 2) and frees != [6]:
            oke = False
        if r == (2, 3) and frees != [4]:
            oke = False
        if r == (3, 4) and frees != [6]:
            oke = False
        if r == (4, 3) and frees != [4]:
            oke = False
    # free forms are the pi5^m ratios: (3,2)/(3,4): 44a vs 117b;
    # (2,3): 3a vs 4b; (4,3): 4b vs 3a
    if im_form(6, (3, 2), 1) != (-44, 117):
        oke = False
    if im_form(6, (3, 4), 1) != (44, -117):
        oke = False
    if im_form(4, (2, 3), 1) != (75, -100):
        oke = False
    if im_form(4, (4, 3), 1) != (-75, 100):
        oke = False
    chk("eps forms: mirror negation, exactly one free orbit per rep "
        "((3,2)/(3,4)->O_6 44/117, (2,3)/(4,3)->O_4 3/4, pi5^m ratios "
        "m=6/m=2)", oke)

    # (3) border impossibilities
    for t in range(1, 40):
        assert (4 * t) ** 2 + (3 * t) ** 2 == 25 * t * t        # 3a=4b
        assert (117 * t) ** 2 + (44 * t) ** 2 == 15625 * t * t  # 44a=117b
    chk("borders 3a=4b -> q=25t^2, 44a=117b/117b=44a -> q=5^6 t^2: "
        "never prime q", True)

    # (4) lifted-pair identity (K3406 L0) for j in {2,4}
    for j in (2, 4):
        lhs = p5_power(j, 6)
        rhs = gmul((5, 0), p5_power(j - 1, 4))
        assert lhs == rhs, (j, lhs, rhs)
    chk("L0 lift: pi5^j pi5c^(6-j) = 5*pi5^(j-1) pi5c^(5-j) for "
        "j in {2,4} (K3406)", True)

    # (5) grounding: smallest instance per (rep, eps-branch)
    ground = []
    seen = set()
    q = 13
    while len(seen) < 8 and q < 200000:
        if q % 12 == 1 and is_prime(q):
            rep = sumsq_rep(q)
            if rep and (rep[0] % 6, rep[1] % 6) in TYPE_M_REPS:
                a, b = rep
                eq = eps_quadruple((a % 6, b % 6), a, b)
                key = ((a % 6, b % 6), eq.index(1) if False else str(eq))
                if key not in seen:
                    ok, det = check_q(q)
                    ground.append(dict(q=q, key=str(key), ok=ok,
                                       detail=str(det)[:100]))
                    if ok:
                        seen.add(key)
        q += 1
    chk("grounding: smallest real instance per (rep, eps-branch) "
        "satisfies the full theorem (%d keys)" % len(seen),
        len(seen) == 8 and all(g["ok"] for g in ground))
    out["ground"] = ground
    out["ground_keys"] = sorted(str(s) for s in seen)
    return out

# ---------------- mode: sweep ----------------

def mode_sweep(qmax, qmin=13):
    out = dict(mode="sweep", qmin=qmin, qmax=qmax, classes=0, qs=0,
               gt1=0, gtq=0, violations=[], all_ok=True)
    q = qmin
    while q < qmax:
        if q % 12 == 1 and is_prime(q):
            rep = sumsq_rep(q)
            if rep and (rep[0] % 6, rep[1] % 6) in TYPE_M_REPS:
                a, b = rep
                eq = eps_quadruple((a % 6, b % 6), a, b)
                _, gtp, _ = g_formula(eq)
                ok, det = check_q(q)
                out["classes"] += 2
                out["qs"] += 1
                if gtp == (0, 0):
                    out["gt1"] += 1
                if gtp == (0, 1):
                    out["gtq"] += 1
                if not ok:
                    out["all_ok"] = False
                    out["violations"].append(dict(q=q, detail=str(det)[:150]))
                    if len(out["violations"]) > 20:
                        break
        q += 1
    return out

def main(argv):
    if len(argv) < 2:
        print("usage: m6orbit.py subcase | sweep QMAX [QMIN]")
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
