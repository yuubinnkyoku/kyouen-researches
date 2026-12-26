#!/usr/bin/env python3
"""i5shape.py -- K63-I5SHAPE verifier (K3349).

THEOREM (I1I5 k=3 classes; M = 3125q, q = 5 mod 12 prime, q != 5):
Let pi_q = a+bi be the canonical rep (a >= b >= 1). Type A (pi_q mod 6 in
{(1,2),(4,1),(5,4),(2,5)}) gives orbits {1,3,5}; type B (in
{(1,4),(4,5),(5,2),(2,1)}) gives orbits {0,2,4} (K3347). Each class C_kx
(kx in {1,5}) has exactly one point per orbit. Then (kx=1 forms; kx=5
negates re's, so all signed gaps negate and all eps flip):

(T1) re-gaps are explicit linear forms (tables below), with divisibility:
     type A: 90 | gap(1,3), 288 | gap(1,5), 18 | gap(3,5);
     type B: 90 | gap(2,4), 288 | gap(0,4), 18 | gap(0,2).
     (inner forms are 3 mod 6 resp. 0 mod 6 on the sub-case residue).

(T2) eps-triple per sub-case: each sub-case has 1-2 FIXED orbit eps
     (definite im sign) and FREE positions settled by explicit
     inequalities (11a vs 2b, 2a vs b, 41a vs 38b, ...; equality forces
     q = 5*t^2 or 125*t^2, impossible for prime q != 5).

(T3) G structure (UFD): writing each survivor as pi5^x pi5c^y piq^eps
     (exponent table below), pairwise G = 5^(min x + min y) * q^[same eps]
     and the triple gcd Gt = 5^(min x + min y over all) * q^[all same eps].
     Hence G13 in {125q, 625, 25q}, G35 in {125q, 125, 25q, 25},
     G15 in {5q, 625}, Gt in {5q, 125, 25} (type A; type B analogous),
     all determined by the eps-triple, hence by (sub-case, inequalities).

(T4) 6 | every im-gap (class condition im = 0 mod 6; points need NOT
     be divisible by 5 - e.g. eps=0 bases carry only pi5c powers).

subcase mode re-derives the tables by exact computation and asserts them
(including gcd-structure grounding on the smallest real instance per
sub-case); sweep mode verifies (T1)-(T4) + the K3347 gate on all classes
with q < QMAX using exact Gaussian gcd and factorization matching.

Deterministic, stdlib only.
"""

import json
import math
import sys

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

UNITS = [(1, 0), (0, 1), (-1, 0), (0, -1)]
PI5 = (2, 1)
PI5C = (2, -1)

def gpow(z, n):
    w = (1, 0)
    for _ in range(n):
        w = gmul(w, z)
    return w

def ggcd(z, w):
    while w != (0, 0):
        if gnorm(w) > gnorm(z):
            z, w = w, z
            continue
        n = gnorm(w)
        x = z[0] * w[0] + z[1] * w[1]
        y = z[1] * w[0] - z[0] * w[1]
        q = (math.floor(x / n + 0.5), math.floor(y / n + 0.5))
        r = (z[0] - (q[0] * w[0] - q[1] * w[1]),
             z[1] - (q[0] * w[1] + q[1] * w[0]))
        z, w = w, r
    return z

def p5_power(a5, K):
    w = (1, 0)
    for _ in range(a5):
        w = gmul(w, PI5)
    for _ in range(K - a5):
        w = gmul(w, PI5C)
    return w

def all_elements(K, pi_q):
    els = set()
    for a5 in range(K + 1):
        base = p5_power(a5, K)
        for aq in (1, 0):
            v = gmul(base, pi_q if aq == 1 else gconj(pi_q))
            for u in UNITS:
                els.add(gmul(u, v))
    return els

def class_points(els, w0x):
    kx = (6 - w0x) % 6
    return sorted(w for w in els if w[1] > 0 and w[1] % 6 == 0 and w[0] % 6 == kx)

def orbit_eps_of(w, pi_q, K=5):
    for a5 in range(K + 1):
        for eps in (1, 0):
            b = gmul(p5_power(a5, K), pi_q if eps == 1 else gconj(pi_q))
            for u in UNITS:
                if gmul(u, b) == w:
                    return (a5 if eps == 1 else K - a5, eps)
    raise AssertionError(f"element {w} not found")

# ---------------- mod-6 machinery ----------------

def m6_mul(z, w):
    return ((z[0] * w[0] - z[1] * w[1]) % 6, (z[0] * w[1] + z[1] * w[0]) % 6)

M6_UNITS = [(1, 0), (0, 1), (5, 0), (0, 5)]
U_EXACT = {(1, 0): (1, 0), (0, 1): (0, 1), (5, 0): (-1, 0), (0, 5): (0, -1)}

# ---------------- derived constant tables (hand derivation; asserted in subcase) ----------------

TYPE_A_REPS = [(1, 2), (4, 1), (5, 4), (2, 5)]
TYPE_B_REPS = [(1, 4), (4, 5), (5, 2), (2, 1)]

# K=5 eps=1 bases per orbit (exact): pi5^a5 pi5c^(5-a5)
BASES_A = {1: gmul((5, 0), gpow(PI5C, 3)),      # 5*pi5c^3 = pi5 pi5c^4
           3: gmul((25, 0), PI5),              # 25*pi5   = pi5^3 pi5c^2
           5: gpow(PI5, 5)}
BASES_B = {0: gpow(PI5C, 5),                   # pi5c^5
           2: gmul((5, 0), gmul(PI5, gpow(PI5C, 2))),  # 5 pi5 pi5c^2 = pi5^2 pi5c^3
           4: gmul((5, 0), gpow(PI5, 3))}      # 5 pi5^3 = pi5^4 pi5c

# gap forms (kx=1): rep -> {orbit pair: (A,B)} with gap = A*a + B*b
GAP_FORMS_A = {
    (1, 2): {(1, 3): (-30, 60), (1, 5): (-96, 48), (3, 5): (-66, -12)},
    (4, 1): {(1, 3): (-60, -30), (1, 5): (-48, -96), (3, 5): (12, -66)},
    (5, 4): {(1, 3): (30, -60), (1, 5): (96, -48), (3, 5): (66, 12)},
    (2, 5): {(1, 3): (60, 30), (1, 5): (48, 96), (3, 5): (-12, 66)},
}
GAP_FORMS_B = {
    (1, 4): {(0, 2): (66, -12), (0, 4): (96, 48), (2, 4): (30, 60)},
    (4, 5): {(0, 2): (-12, -66), (0, 4): (48, -96), (2, 4): (60, -30)},
    (5, 2): {(0, 2): (-66, 12), (0, 4): (-96, -48), (2, 4): (-30, -60)},
    (2, 1): {(0, 2): (12, 66), (0, 4): (-48, 96), (2, 4): (-60, 30)},
}
# divisibility scales: pair -> (scale, inner residue mod 6)
DIV_A = {(1, 3): (30, 3), (1, 5): (48, 0), (3, 5): (6, 3)}
DIV_B = {(2, 4): (30, 3), (0, 4): (48, 0), (0, 2): (6, 3)}

# eps rules (kx=1): rep -> per-orbit entry: int (fixed eps) or
# ("free", (A,B)) meaning eps = 1 iff A*a + B*b > 0.
EPS_RULES_A = {
    (1, 2): {1: 0, 3: ("free", (2, -1)), 5: 1},
    (4, 1): {1: ("free", (11, -2)), 3: 1, 5: ("free", (-41, 38))},
    (5, 4): {1: 1, 3: ("free", (-2, 1)), 5: 0},
    (2, 5): {1: ("free", (-11, 2)), 3: 0, 5: ("free", (41, -38))},
}
EPS_RULES_B = {
    (1, 4): {0: ("free", (-38, 41)), 2: 0, 4: ("free", (2, -11))},
    (4, 5): {0: 1, 2: ("free", (-1, 2)), 4: 0},
    (5, 2): {0: ("free", (38, -41)), 2: 1, 4: ("free", (-2, 11))},
    (2, 1): {0: 0, 2: ("free", (1, -2)), 4: 1},
}

# exponent structures: (type, orbit, eps) -> (x, y) with survivor
# = unit * pi5^x pi5c^y piq^eps (piq replaced by piqc if eps=0)
STRUCT_A = {1: {1: (1, 4), 0: (4, 1)},
            3: {1: (3, 2), 0: (2, 3)},
            5: {1: (5, 0), 0: (0, 5)}}
STRUCT_B = {0: {1: (0, 5), 0: (5, 0)},
            2: {1: (2, 3), 0: (3, 2)},
            4: {1: (4, 1), 0: (1, 4)}}

def struct_of(typ, orbit, eps):
    return (STRUCT_A if typ == "A" else STRUCT_B)[orbit][eps]

def G_pair(typ, o1, e1, o2, e2, q):
    x1, y1 = struct_of(typ, o1, e1)
    x2, y2 = struct_of(typ, o2, e2)
    return 5 ** (min(x1, x2) + min(y1, y2)) * (q if e1 == e2 else 1)

def G_triple(typ, orbs_eps, q):
    xs = [struct_of(typ, o, e) for o, e in orbs_eps]
    mx = min(x[0] for x in xs)
    my = min(x[1] for x in xs)
    same = len(set(e for _, e in orbs_eps)) == 1
    return 5 ** (mx + my) * (q if same else 1)

def type_of_rep(rep6):
    if rep6 in TYPE_A_REPS:
        return "A"
    if rep6 in TYPE_B_REPS:
        return "B"
    return None

# ---------------- mode: subcase ----------------

def derive_row(bases, rep6):
    """forced units (kx=1) + exact re/im linear forms per orbit."""
    row = {}
    for orb in sorted(bases):
        b = bases[orb]
        u = None
        for uu in M6_UNITS:
            w = m6_mul(uu, m6_mul((b[0] % 6, b[1] % 6), rep6))
            if w[1] % 6 == 0 and w[0] % 6 == 1:
                u = uu
                break
        assert u is not None, f"no forced unit for orbit {orb} rep {rep6}"
        # kx=5 unit is the negative
        ux = None
        for uu in M6_UNITS:
            w = m6_mul(uu, m6_mul((b[0] % 6, b[1] % 6), rep6))
            if w[1] % 6 == 0 and w[0] % 6 == 5:
                ux = uu
                break
        assert ux is not None
        assert gmul((-1, 0), U_EXACT[u]) == U_EXACT[ux], "kx=5 unit != -(kx=1)"
        c = gmul(U_EXACT[u], b)
        row[orb] = dict(u=u, re=(c[0], -c[1]), im=(c[1], c[0]))
    return row

def mode_subcase():
    out = dict(mode="subcase", subcases=[], checks=[])
    # base identities
    for a5, b in list(BASES_A.items()):
        assert b == p5_power(a5, 5), f"A base orbit {a5}"
    for a5, b in list(BASES_B.items()):
        assert b == p5_power(a5, 5), f"B base orbit {a5}"
    out["checks"].append("eps=1 bases == pi5^a5 pi5c^(5-a5): OK")
    assert gunit_gcd()
    out["checks"].append("gcd(pi5^i, pi5c^j) = unit for i,j <= 5: OK")

    gcd_samples = []
    for typ, reps, bases, gaps, divs, epsr in (
            ("A", TYPE_A_REPS, BASES_A, GAP_FORMS_A, DIV_A, EPS_RULES_A),
            ("B", TYPE_B_REPS, BASES_B, GAP_FORMS_B, DIV_B, EPS_RULES_B)):
        for rep6 in reps:
            row = derive_row(bases, rep6)
            orbs = sorted(row)
            # gap forms
            for i in range(len(orbs)):
                for j in range(i + 1, len(orbs)):
                    oi, oj = orbs[i], orbs[j]
                    g = (row[oi]["re"][0] - row[oj]["re"][0],
                         row[oi]["re"][1] - row[oj]["re"][1])
                    assert g == gaps[rep6][(oi, oj)], \
                        f"{typ} {rep6} gap({oi},{oj}): {g} != {gaps[rep6][(oi, oj)]}"
                    # divisibility: scale + inner residue
                    sc, resid = divs[(oi, oj)]
                    assert g[0] % sc == 0 and g[1] % sc == 0, (typ, rep6, oi, oj)
                    inner = (g[0] // sc, g[1] // sc)
                    val = (inner[0] * rep6[0] + inner[1] * rep6[1]) % 6
                    assert val == resid % 6, \
                        f"{typ} {rep6} inner({oi},{oj}) residue {val} != {resid}"
            # eps rules: fixed (definite-sign im form) vs free
            for orb in orbs:
                imf = row[orb]["im"]
                rule = epsr[rep6][orb]
                if isinstance(rule, int):
                    # fixed: definite sign; eps = 1 iff im form > 0 for all a,b>0
                    definite = imf[0] * imf[1] > 0
                    assert definite, f"{typ} {rep6} orbit {orb}: fixed but not definite"
                    want = 1 if imf[0] > 0 else 0
                    assert want == rule, f"{typ} {rep6} orbit {orb}: fixed eps {want} != {rule}"
                else:
                    # free: opposite-sign coefficients, matches claimed form
                    assert imf[0] * imf[1] < 0, f"{typ} {rep6} orbit {orb}: free but definite"
                    # claimed (A,B): eps=1 iff A*a+B*b>0; the raw im form equals
                    # either (A,B) or -(A,B) times a positive scale
                    A, B = rule[1]
                    # normalize: raw form must be +-k*(A,B) with k>0 rational
                    if imf[0] * A < 0:
                        assert imf[0] == -A * k_of(imf, (A, B)), (typ, rep6, orb, imf, rule)
                    else:
                        assert imf[0] == A * k_of(imf, (A, B)), (typ, rep6, orb, imf, rule)
            # gcd structure grounding on smallest real instance
            q = 17
            while True:
                if q % 12 == 5 and is_prime(q):
                    piq = sumsq_rep(q)
                    if piq and (piq[0] % 6, piq[1] % 6) == rep6:
                        break
                q += 12
            for e1 in (0, 1):
                for e2 in (0, 1):
                    for e3 in (0, 1):
                        es = [e1, e2, e3]
                        bs = []
                        for orb, e in zip(orbs, es):
                            b = bases[orb]
                            # eps=1 base: b*piq ; eps=0 base: conj(b)*piqc
                            # (orbit pair (a,1),(K-a,0): conjugate bases)
                            bs.append(gmul(b, piq) if e == 1
                                      else gmul(gconj(b), gconj(piq)))
                        # pairwise + triple gcd norms vs structure rule
                        for (i, j) in ((0, 1), (0, 2), (1, 2)):
                            G = gnorm(ggcd(bs[i], bs[j]))
                            want = G_pair(typ, orbs[i], es[i], orbs[j], es[j], q)
                            assert G == want, (typ, rep6, es, i, j, G, want)
                        Gt = gnorm(ggcd(ggcd(bs[0], bs[1]), bs[2]))
                        want = G_triple(typ, list(zip(orbs, es)), q)
                        assert Gt == want, (typ, rep6, es, Gt, want)
            gcd_samples.append(dict(typ=typ, rep6=list(rep6), q=q))
    out["checks"].append("8x8 eps-triple gcd norms == 5^(min x + min y) q^[same eps] "
                         "on smallest real instance per sub-case: OK")
    out["gcd_samples"] = gcd_samples
    out["all_ok"] = True
    return out

def k_of(form, claimed):
    """positive rational k with form == k*claimed (gcd-based)."""
    from fractions import Fraction
    A, B = claimed
    if A == 0:
        return Fraction(form[0], 1) if B == 0 else None
    if B == 0:
        return Fraction(form[1], 1)
    kA = Fraction(form[0], A)
    kB = Fraction(form[1], B)
    assert kA == kB and kA > 0, (form, claimed)
    return kA

def gunit_gcd():
    for i in range(6):
        for j in range(6):
            g = ggcd(gpow(PI5, i), gpow(PI5C, j))
            if gnorm(g) != 1:
                return False
    return True

# ---------------- mode: sweep ----------------

def mode_sweep(qmax, qmin=13):
    tally = dict(n=0, k3_orbits=0, gap=0, eps_rule=0, eps_flip=0, G=0,
                 Gt=0, imgap6=0, equal_impossible=0)
    violations = []
    samples = []
    q0 = qmin + ((5 - qmin) % 12)
    for q in range(q0, qmax, 12):
        if q % 12 != 5 or not is_prime(q) or q == 5:
            continue
        piq = sumsq_rep(q)
        if piq is None:
            continue
        rep6 = (piq[0] % 6, piq[1] % 6)
        typ = type_of_rep(rep6)
        if typ is None:
            continue
        a, b = piq
        bases = BASES_A if typ == "A" else BASES_B
        gaps = GAP_FORMS_A if typ == "A" else GAP_FORMS_B
        epsr = EPS_RULES_A if typ == "A" else EPS_RULES_B
        orbs = sorted(bases)
        els = all_elements(5, piq)
        recs = []
        for kx in (1, 5):
            w0x = (6 - kx) % 6
            pts = class_points(els, w0x)
            if len(pts) != 3:
                violations.append(dict(q=q, kx=kx, kind="k!=3", n=len(pts)))
                recs = None
                break
            oe = [orbit_eps_of(p, piq) for p in pts]
            if sorted(o[0] for o in oe) != orbs:
                violations.append(dict(q=q, kx=kx, kind="orbits",
                                       got=sorted(o[0] for o in oe), want=orbs))
                recs = None
                break
            byorb = {}
            for p, o in zip(pts, oe):
                byorb[o[0]] = (p, o[1])
            recs.append(dict(kx=kx,
                             pts=[byorb[o][0] for o in orbs],
                             eps=[byorb[o][1] for o in orbs]))
        if recs is None:
            continue
        tally["n"] += 1
        tally["k3_orbits"] += 1
        r1, r5 = recs[0], recs[1]
        # (T1) signed gaps: kx=1 = table, kx=5 = negated
        gap_ok = True
        for idx, (r, sgn) in enumerate(((r1, 1), (r5, -1))):
            for i in range(3):
                for j in range(i + 1, 3):
                    g = r["pts"][i][0] - r["pts"][j][0]
                    A, B = gaps[rep6][(orbs[i], orbs[j])]
                    want = sgn * (A * a + B * b)
                    if g != want:
                        gap_ok = False
                        violations.append(dict(q=q, kx=r["kx"], kind="gap",
                                               pair=(orbs[i], orbs[j]), got=g, want=want))
        if gap_ok:
            tally["gap"] += 1
        # (T2) eps rules on kx=1; kx=5 = flip
        eps_ok = True
        for orb_i, orb in enumerate(orbs):
            rule = epsr[rep6][orb]
            if isinstance(rule, int):
                want = rule
            else:
                A, B = rule[1]
                want = 1 if A * a + B * b > 0 else 0
                if A * a + B * b == 0:
                    violations.append(dict(q=q, kind="equality", orb=orb))
                    tally["equal_impossible"] += 1
            if r1["eps"][orb_i] != want:
                eps_ok = False
                violations.append(dict(q=q, kind="eps_rule", orb=orb,
                                      got=r1["eps"][orb_i], want=want))
        if eps_ok:
            tally["eps_rule"] += 1
        if r5["eps"] == [1 - e for e in r1["eps"]]:
            tally["eps_flip"] += 1
        else:
            violations.append(dict(q=q, kind="eps_flip", e1=r1["eps"], e5=r5["eps"]))
        # (T3) G structure from eps-triple
        G_ok = True
        for r in recs:
            es = r["eps"]
            for i in range(3):
                for j in range(i + 1, 3):
                    G = gnorm(ggcd(r["pts"][i], r["pts"][j]))
                    want = G_pair(typ, orbs[i], es[i], orbs[j], es[j], q)
                    if G != want:
                        G_ok = False
                        violations.append(dict(q=q, kx=r["kx"], kind="G",
                                               pair=(orbs[i], orbs[j]), got=G, want=want))
            Gt = gnorm(ggcd(ggcd(r["pts"][0], r["pts"][1]), r["pts"][2]))
            want = G_triple(typ, list(zip(orbs, es)), q)
            if Gt != want:
                G_ok = False
                violations.append(dict(q=q, kx=r["kx"], kind="Gt", got=Gt, want=want))
        if G_ok:
            tally["G"] += 1
            tally["Gt"] += 1
        # (T4) im-gaps divisible by 30
        ig_ok = True
        for r in recs:
            for i in range(3):
                for j in range(i + 1, 3):
                    ig = abs(r["pts"][i][1] - r["pts"][j][1])
                    if ig % 6 != 0:
                        ig_ok = False
                        violations.append(dict(q=q, kx=r["kx"], kind="imgap", ig=ig))
        if ig_ok:
            tally["imgap6"] += 1
        if len(samples) < 6:
            samples.append(dict(q=q, typ=typ, piq=[a, b], rep6=list(rep6),
                                kx1=dict(pts=r1["pts"], eps=r1["eps"]),
                                kx5=dict(pts=r5["pts"], eps=r5["eps"])))
    return dict(mode="sweep", qmax=qmax, qmin=qmin, tally=tally,
                violations=violations, samples=samples,
                all_ok=len(violations) == 0)

# ---------------- main ----------------

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "subcase"
    if mode == "subcase":
        out = mode_subcase()
    elif mode == "sweep":
        qmax = int(sys.argv[2]) if len(sys.argv) > 2 else 1000000
        qmin = int(sys.argv[3]) if len(sys.argv) > 3 else 13
        out = mode_sweep(qmax, qmin)
    else:
        raise SystemExit(f"unknown mode {mode}")
    print(json.dumps(out, ensure_ascii=False))
    if not out.get("all_ok"):
        sys.exit(1)

if __name__ == "__main__":
    main()
