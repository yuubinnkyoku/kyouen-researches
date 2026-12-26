#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r6lift.py -- K63-R6LIFT verifier (2026-12-26 0645z fastlane).

THEOREM PACKAGE (K63-R6LIFT; type-R I6R1 classes; M = 15625q,
q = 1 mod 12 prime, q >= 13, pi_q = a+bi canonical a >= b >= 1;
type R iff (a mod 6, b mod 6) in {(1,0),(5,0),(0,1),(0,5)} = K3347):

(L0) GENERAL LIFTING LEMMA (K -> K+2): for 1 <= j <= K+1,
     pi5^j pi5c^(K+2-j) = 5 * pi5^(j-1) pi5c^(K-(j-1))   (exact Gaussian
     identity; both exponents >= 0). So the (K+2)-family's orbits
     O_1..O_{K+1} are exactly 5x the K-family's orbits O_0..O_K
     (same units, same eps, same pi_q^{+-1} factor); the (K+2)-family
     adds only the two new endpoint orbits O_0, O_{K+2} (conjugate pair).
     Filter transfer: 5 is invertible mod 6 (5*5 = 25 = 1 mod 6), so
     im(5w) = 0 mod 6 iff im(w) = 0 mod 6, and re(5w) = kx6 mod 6 iff
     re(w) = (5*kx6) mod 6. Hence unit u passes the class filter for
     (K+2, orbit O_j, class kx6) iff u passes for (K, orbit O_{j-1},
     class kx4 = 5*kx6 mod 6), with identical forced unit (O1) and
     identical im sign, hence identical eps (O2).

(L1) TYPE R APPLICATION (K=4 -> K=6): by K3347 the K=4 type R passing
     orbits are exactly {0,2,4} (k=3, one point per class per orbit,
     O1/O2); the lifted orbits {1,3,5} therefore pass for K=6 with the
     same forced units and eps, and the non-lifted endpoints O_0, O_6
     (bases pi5c^6, pi5^6) fail the O1 filter for every type R rep and
     both kx (finite mod-6 check), as do the lifted K=4 odd orbits
     {2,4} = 5x{1,3}. Hence: every type R I6R1 class has exactly
     k = 3 points from orbits {1,3,5}, and
     C_{kx6}(15625q) = {5w : w in C_{kx4}(625q)}, kx4 = 5*kx6 mod 6
     (i.e. kx6=1 <- kx4=5, kx6=5 <- kx4=1), pointwise as Gaussian
     integers. (Constructive proof of GAMMATYPE B4's I6R1 type R k=3.)

(L2) EPS STRUCTURE: eps triples of (O_1,O_3,O_5) for the kx6 class =
     eps triples of (O_0,O_2,O_4) for the kx4 class = mirror of the
     kx=1 published table (mirror p -> -conj(p) flips every eps):
       (1,0): (0,0,1) fixed   (5,0): (1,1,0) fixed
       (0,1): (e,1,1) with e = 1 iff 7a > 24b   [free orbit O_1]
       (0,5): (e,0,0) with e = 1 iff 24b > 7a   [free orbit O_1]
     The free-orbit threshold is the pi5^4 coefficient ratio 7/24
     (m = |K-2j| = 4), confirming ETHRESH E2/E7's K=6 type R
     prediction; equality 7a = 24b forces q = 625 t^2, impossible.

(L3) G TABLES: Gaussian gcd(5w1, 5w2) = 5*gcd(w1,w2), so every G
     value scales by N(5) = 25 (pairwise and triple). New value
     5^6 = 15625 appears: b=0 reps (G(O1,O3), G(O1,O5), G(O3,O5); Gt)
       = (625q, 15625, 625; 625);
     a=0 reps: e=1 -> (625q, 25q, 625q; 25q), e=0 -> (625, 15625,
     625q; 625) for (0,1) (mirror for (0,5)). All kx-independent.

(L4) RE/IM GAPS: all signed re-gaps and im-gaps are exactly 5x the
     K=4 values (kx swapped): 90 | gap(1,3), 90 | gap(3,5),
     1440 | gap(1,5) on type R residues (5x the K=4 18/18/288).

(L5) SHAPE: x = (Re+w0x)/6, y = Im/6 coordinates satisfy (x,y) = 5x
     the K=4 coordinates pointwise (w0x6 = 5*w0x4 mod 6, exact
     divisibility), so X, T, Dx, Dy, z are all exactly 5x the K3396
     T5 closed forms with identical region branching:
       b = 0 mod 6: Dx = 5|3a-4b| (never 0, = 15 mod 30), Dy = 0,
                    z = 40(b-a) if 3a > 4b else -5(3a+4b)/3
       a = 0 mod 6: a > 7b -> (Dx,Dy,z) = (0, 5(3a+4b), 85a/3)
                    a < 7b -> (5(4a-3b), 0, -5(4a+3b)/3)
     Corollaries (5x K3396): dichotomy (Dx,Dy) in {(ne,0),(0,ne)};
     Dx != 0 -> Dx = 15 mod 30; z = 0 mod 30 -> Dx = 0; Dx = 0 ->
     z even; Dx = 15 iff fam1 (s even, 3 !| s, s > 4, s^2+9 = 25q);
     a close pair (|raw re-gap| = 90) exists iff fam1, it is always
     the (O_3, O_5) pair, and G(O_3,O_5) = 625 there (b=0 reps).

modes:
  subcase   finite proof core: L0 identities for (K,K+2) in
            {(2,4),(4,6),(6,8)}, filter-transfer residue lemma, O1/O2
            forced-unit correspondence per rep/orbit, endpoint-orbit
            failure, eps threshold correspondence, gcd scaling, border
            impossibilities, per-(rep,region,eps) grounding on the
            smallest real instance.
  sweep QMAX [QMIN]
            exhaustive verification on every type R class with
            QMIN <= q < QMAX: pointwise class bijection (K=6 class =
            5x K=4 class), k=3, orbit set {1,3,5}, eps triples, G
            scaling via exact Gaussian gcd, shape x5 with closed
            forms, close-pair/fam1/Dx=15 characterizations.
Deterministic, stdlib only.
"""

import json
import math
import sys
from fractions import Fraction

# ---------------- basic number theory ----------------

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

# ---------------- Gaussian integers ----------------

def gmul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])
def gconj(z):
    return (z[0], -z[1])
def gnorm(z):
    return z[0] * z[0] + z[1] * z[1]
def gunit(z):
    return gnorm(z) == 1
def geq(z, w):
    return z == w

UNITS = [(1, 0), (0, 1), (-1, 0), (0, -1)]
PI5 = (2, 1)
PI5C = (2, -1)

def p5_power(a5, K):
    """pi5^a5 * pi5c^(K-a5), exact."""
    w = (1, 0)
    for _ in range(a5):
        w = gmul(w, PI5)
    for _ in range(K - a5):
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

def all_elements(K, piq):
    els = set()
    for j in range(K + 1):
        base = p5_power(j, K)
        for aq in (1, 0):
            v = gmul(base, piq if aq == 1 else gconj(piq))
            for u in UNITS:
                els.add(gmul(u, v))
    return els

def class_points(els, kx):
    return sorted(w for w in els
                  if w[1] > 0 and w[1] % 6 == 0 and w[0] % 6 == kx)

def orbit_eps_of(w, piq, K):
    for j in range(K + 1):
        for aq in (1, 0):
            base = gmul(p5_power(j, K), piq if aq == 1 else gconj(piq))
            for u in UNITS:
                if gmul(u, base) == w:
                    return (j if aq == 1 else K - j, aq, u)
    raise AssertionError(f"element {w} not found")

# ---------------- mod-6 machinery ----------------

def m6_mul(z, w):
    return ((z[0] * w[0] - z[1] * w[1]) % 6, (z[0] * w[1] + z[1] * w[0]) % 6)

M6_UNITS = [(1, 0), (0, 1), (5, 0), (0, 5)]
TYPE_R_REPS = [(1, 0), (5, 0), (0, 1), (0, 5)]

def passing_units(base_m6, rep6, kx):
    """units u (mod 6) with im(u*base*rep) = 0 and re = kx mod 6."""
    w = m6_mul(base_m6, rep6)
    out = []
    for u in M6_UNITS:
        v = m6_mul(u, w)
        if v[1] % 6 == 0 and v[0] % 6 == kx:
            out.append(u)
    return out

def base_m6_of(j, K):
    bg = p5_power(j, K)
    return (bg[0] % 6, bg[1] % 6)

# ---------------- shape ----------------

def shape_of(pts, kx):
    w0x = (6 - kx) % 6
    xy = [((x + w0x) // 6, y // 6) for (x, y) in pts]
    xs = [p[0] for p in xy]
    ys = [p[1] for p in xy]
    us = [x - y for (x, y) in xy]
    vs = [x + y for (x, y) in xy]
    X = max(xs) - min(xs)
    T = sum(sorted(ys)[-2:])
    ip = max(range(3), key=lambda i: vs[i])
    iq = min(range(3), key=lambda i: us[i])
    z = us[ip] - vs[iq]
    Dx = X - (xs[ip] - xs[iq])
    Dy = T - (ys[ip] + ys[iq])
    return dict(X=X, T=T, z=z, Dx=Dx, Dy=Dy, p=ip, q=iq)

def fam1_of(q):
    n = 25 * q - 9
    s = math.isqrt(n)
    return s * s == n and s > 4 and s % 2 == 0 and s % 3 != 0

# ---------------- expected structures (from the theorem) ----------------

def eps_triple(rep6, a, b):
    """(eps(O_1), eps(O_3), eps(O_5)) for the kx6=1 class; kx=5 flips all."""
    r = (a % 6, b % 6)
    if r == (1, 0):
        return (0, 0, 1)
    if r == (5, 0):
        return (1, 1, 0)
    if r == (0, 1):
        e = 1 if 7 * a > 24 * b else 0
        return (e, 1, 1)
    if r == (0, 5):
        e = 1 if 24 * b > 7 * a else 0
        return (e, 0, 0)
    raise ValueError(r)

def shape_expected(rep6, a, b):
    """(Dx, Dy, z) closed forms (L5)."""
    r = (a % 6, b % 6)
    if r in ((1, 0), (5, 0)):
        if 3 * a > 4 * b:
            return (5 * abs(3 * a - 4 * b), 0, 40 * (b - a))
        return (5 * abs(3 * a - 4 * b), 0, -5 * (3 * a + 4 * b) // 3)
    # a = 0 mod 6
    if a > 7 * b:
        return (0, 5 * (3 * a + 4 * b), 85 * a // 3)
    return (5 * (4 * a - 3 * b), 0, -5 * (4 * a + 3 * b) // 3)

def gval(ge, q):
    return (5 ** ge[0]) * (q ** ge[1])

def gexp_from_norm(n, q):
    """(e5, eq) with 5^e5 * q^eq = n."""
    e5 = 0
    while n % 5 == 0:
        n //= 5
        e5 += 1
    assert n == 1 or n == q, (n, q)
    return (e5, 1 if n == q else 0)

# ---------------- mode: subcase ----------------

def mode_subcase():
    out = dict(mode="subcase", checks=[], all_ok=True)

    def chk(name, cond, detail=""):
        out["checks"].append(dict(name=name, ok=bool(cond),
                                  detail=str(detail)[:300]))
        if not cond:
            out["all_ok"] = False

    # --- (1) L0 general lifting identities ---
    for (K, K2) in ((2, 4), (4, 6), (6, 8)):
        for j in range(1, K + 2):
            lhs = p5_power(j, K2)
            rhs = gmul((5, 0), p5_power(j - 1, K))
            assert geq(lhs, rhs), (K, K2, j, lhs, rhs)
    chk("L0: pi5^j pi5c^(K+2-j) = 5*pi5^(j-1) pi5c^(K-j+1) for "
        "(K,K+2) in {(2,4),(4,6),(6,8)}, all 1<=j<=K+1", True)

    # --- (2) filter transfer residue lemma ---
    okft = True
    for re in range(6):
        for im in range(6):
            w = (re, im)
            w5 = ((5 * re) % 6, (5 * im) % 6)
            if (w5[1] % 6 == 0) != (w[1] % 6 == 0):
                okft = False
            for kx6 in (1, 5):
                kx4 = (5 * kx6) % 6
                if (w5[0] % 6 == kx6) != (w[0] % 6 == kx4):
                    okft = False
    assert (5 * 5) % 6 == 1
    chk("filter transfer: im(5w)=0 mod 6 iff im(w)=0 mod 6; "
        "re(5w)=kx6 iff re(w)=5*kx6 mod 6 (36 residues x 2 kx)", okft)

    # --- (3) forced-unit correspondence + endpoint failure ---
    # K=6 passing orbits {1,3,5} correspond to K=4 {0,2,4} (kx swapped);
    # K=6 {2,4} correspond to K=4 {1,3} (fail for type R by K3347);
    # K=6 {0,6} are new endpoints: must fail directly.
    oku = True
    for rep6 in TYPE_R_REPS:
        for kx6 in (1, 5):
            kx4 = (5 * kx6) % 6
            for j6 in (1, 3, 5):
                j4 = j6 - 1
                u6 = passing_units(base_m6_of(j6, 6), rep6, kx6)
                u4 = passing_units(base_m6_of(j4, 4), rep6, kx4)
                if len(u6) != 1 or len(u4) != 1 or u6[0] != u4[0]:
                    oku = False
            for j6 in (2, 4):
                j4 = j6 - 1
                u6 = passing_units(base_m6_of(j6, 6), rep6, kx6)
                u4 = passing_units(base_m6_of(j4, 4), rep6, kx4)
                if u6 or u4:
                    oku = False
            for j6 in (0, 6):
                if passing_units(base_m6_of(j6, 6), rep6, kx6):
                    oku = False
    chk("O1 correspondence: K=6 orbits {1,3,5} have the same unique "
        "forced unit as K=4 {0,2,4} (kx swapped); lifted {2,4}<->{1,3} "
        "fail for all type R reps; new endpoints {0,6} fail", oku)

    # --- (4) gcd scaling ---
    okg = True
    import itertools
    vals = [(7, 24), (3, 4), (117, 44), (5, 0), (25, 0), (1, 0),
            (2, 1), (35, 120), (125, 0), (13, 12), (17, 6)]
    for z, w in itertools.product(vals, vals):
        g1 = ggcd(gmul((5, 0), z), gmul((5, 0), w))
        g2 = gmul((5, 0), ggcd(z, w))
        if not any(gmul(u, g2) == g1 for u in UNITS):
            okg = False
        if gnorm(g1) != 25 * gnorm(ggcd(z, w)):
            okg = False
    chk("Gaussian gcd(5z,5w) = 5*gcd(z,w) up to unit; N scales by 25", okg)

    # --- (5) border impossibilities ---
    for t in range(1, 40):
        assert (24 * t) ** 2 + (7 * t) ** 2 == 625 * t * t   # 7a=24b
        assert (7 * t) ** 2 + (24 * t) ** 2 == 625 * t * t   # 24a=7b
        assert (4 * t) ** 2 + (3 * t) ** 2 == 25 * t * t     # 3a=4b
        assert (7 * b_) ** 2 + b_ ** 2 == 50 * b_ ** 2 if (b_ := t) else True
    chk("borders 7a=24b / 24a=7b -> q=625t^2, 3a=4b -> q=25t^2, "
        "a=7b -> q=50b^2: never prime q", True)

    # --- (6) grounding: smallest real instance per (rep, region, eps) ---
    # regions: b=0: 3a>4b / 3a<4b; a=0: a>7b / a<7b, and eps branch for a=0.
    ground = []
    seen = set()
    q = 13
    while len(seen) < 10 and q < 100000:
        if q % 12 == 1 and is_prime(q):
            rep = sumsq_rep(q)
            if rep and (rep[0] % 6, rep[1] % 6) in TYPE_R_REPS:
                a, b = rep
                r = (a % 6, b % 6)
                if r in ((1, 0), (5, 0)):
                    key = (r, "3a>4b" if 3 * a > 4 * b else "3a<4b")
                else:
                    key = (r, "a>7b" if a > 7 * b else "a<7b",
                           "e1" if eps_triple(r, a, b)[0] else "e0")
                if key not in seen:
                    ok, det = ground_instance(q)
                    ground.append(dict(q=q, key=str(key), ok=ok, detail=det))
                    if ok:
                        seen.add(key)
        q += 1
    # region implication: a > 7b => 7a > 49b > 24b, so (a>7b, e=0)
    # is EMPTY for (0,1) (and (a>7b, e=1) for (0,5)): exactly 10 keys.
    for bb in range(1, 60):
        for aa in range(7 * bb + 1, 7 * bb + 30):
            assert 7 * aa > 24 * bb
    chk("region implication a>7b => 7a>24b (so (a>7b,e=0) empty for "
        "(0,1), (a>7b,e=1) empty for (0,5): exactly 10 ground keys)", True)
    chk("grounding: smallest real instance per (rep,region,eps) "
        "satisfies the full theorem (%d keys grounded)" % len(seen),
        len(seen) == 10 and all(g["ok"] for g in ground))

    out["ground"] = ground
    out["ground_keys"] = sorted(str(s) for s in seen)
    return out

def ground_instance(q):
    """Full theorem check on one q: returns (ok, detail)."""
    a, b = sumsq_rep(q)
    piq = (a, b)
    els4 = all_elements(4, piq)
    els6 = all_elements(6, piq)
    for kx6 in (1, 5):
        kx4 = (5 * kx6) % 6
        c6 = class_points(els6, kx6)
        c4 = class_points(els4, kx4)
        if len(c6) != 3 or len(c4) != 3:
            return (False, f"k={len(c6)}/{len(c4)}")
        if sorted(gmul((5, 0), w) for w in c4) != c6:
            return (False, "bijection")
        # orbits and eps
        lab6 = {}
        for w in c6:
            ox, e, u = orbit_eps_of(w, piq, 6)
            lab6[ox] = (w, e)
        if sorted(lab6) != [1, 3, 5]:
            return (False, f"orbits {sorted(lab6)}")
        et = eps_triple((a % 6, b % 6), a, b)
        et6 = tuple(lab6[o][1] for o in (1, 3, 5))
        if kx6 == 5:
            et = tuple(1 - x for x in et)
        if et6 != et:
            return (False, f"eps {et6} != {et}")
        # G scaling
        for (i, j) in ((1, 3), (1, 5), (3, 5)):
            g6 = gnorm(ggcd(lab6[i][0], lab6[j][0]))
            exp6 = gexp_from_norm(g6, q)
            # expected: 25 * K=4 G(O_{i-1}, O_{j-1})
            lab4 = {}
            for w in c4:
                ox, e, u = orbit_eps_of(w, piq, 4)
                lab4[ox] = w
            g4 = gnorm(ggcd(lab4[i - 1], lab4[j - 1]))
            if g6 != 25 * g4:
                return (False, f"G({i},{j}) {g6} != 25*{g4}")
        # shape x5
        s6 = shape_of([lab6[o][0] for o in (1, 3, 5)], kx6)
        s4 = shape_of([lab4[o] for o in (0, 2, 4)], kx4)
        for k in ("X", "T", "z", "Dx", "Dy"):
            if s6[k] != 5 * s4[k]:
                return (False, f"shape {k} {s6[k]} != 5*{s4[k]}")
        # closed forms (kx=1 conventions; both kx share them)
        dxe, dye, ze = shape_expected((a % 6, b % 6), a, b)
        if (s6["Dx"], s6["Dy"], s6["z"]) != (dxe, dye, ze):
            return (False, f"closed form {(s6['Dx'],s6['Dy'],s6['z'])} != {(dxe,dye,ze)}")
        # dichotomy + mod
        if not ((s6["Dx"] != 0 and s6["Dy"] == 0) or
                (s6["Dx"] == 0 and s6["Dy"] != 0)):
            return (False, "dichotomy")
        if s6["Dx"] != 0 and s6["Dx"] % 30 != 15:
            return (False, "Dx mod 30")
        # close pair / fam1
        gaps = {}
        for (i, j) in ((1, 3), (1, 5), (3, 5)):
            gaps[(i, j)] = abs(lab6[i][0][0] - lab6[j][0][0])
        is_fam1 = fam1_of(q)
        cp = [k for k, v in gaps.items() if v == 90]
        if is_fam1:
            if cp != [(3, 5)]:
                return (False, f"fam1 close pair {cp}")
            if s6["Dx"] != 15:
                return (False, "fam1 Dx != 15")
        else:
            if cp:
                return (False, f"non-fam1 close pair {cp}")
            if s6["Dx"] == 15:
                return (False, "non-fam1 Dx = 15")
        # divisibility of gaps
        for (i, j), v in gaps.items():
            if (i, j) == (1, 3) and v % 90 != 0:
                return (False, "gap13 div")
            if (i, j) == (3, 5) and v % 90 != 0:
                return (False, "gap35 div")
            if (i, j) == (1, 5) and v % 1440 != 0:
                return (False, "gap15 div")
    return (True, "ok")

# ---------------- mode: sweep ----------------

def mode_sweep(qmax, qmin=13):
    out = dict(mode="sweep", qmin=qmin, qmax=qmax, classes=0, qs=0,
               fam1=0, violations=[], all_ok=True)
    q = qmin
    while q < qmax:
        if q % 12 == 1 and is_prime(q):
            rep = sumsq_rep(q)
            if rep and (rep[0] % 6, rep[1] % 6) in TYPE_R_REPS:
                ok, det = ground_instance(q)
                out["classes"] += 2
                out["qs"] += 1
                if fam1_of(q):
                    out["fam1"] += 1
                if not ok:
                    out["all_ok"] = False
                    out["violations"].append(dict(q=q, detail=det))
                    if len(out["violations"]) > 20:
                        break
        q += 1
    return out

# ---------------- main ----------------

def main(argv):
    if len(argv) < 2:
        print("usage: r6lift.py subcase | sweep QMAX [QMIN]")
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
