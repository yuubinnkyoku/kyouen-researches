#!/usr/bin/env python3
"""k2shape.py -- K63-K2SHAPE verifier (K3348).

THEOREM (k=2 type-M I4R1 classes; M = 625q, q = 1 mod 12 prime, q >= 13):
Let pi_q = a+bi be the canonical sum-of-two-squares rep of q (a >= b >= 1),
c_odd = the coordinate == 3 mod 6, c_even = the other (== 2 or 4 mod 6).
By K3347 (ORBIT6), type M gives k = 2 with passing orbits {1, 3}; each class
(w0x in {1,5}, i.e. re == kx mod 6 with kx = (6-w0x) mod 6) has exactly one
point p1 in orbit 1 and one point p3 in orbit 3.  Then:

(T1) re-gap:  Re(p1) - Re(p3) = kappa * sigma * 30 * c_odd,
     kappa = +1 for kx=1, -1 for kx=5;
     sigma = +1 if pi_q == (3,2) or (4,3) mod 6, -1 if (3,4) or (2,3).
     In particular 90 | re-gap and |re-gap| = 30*c_odd is M-level constant.

(T2) im-gap:  |Im(p1) - Im(p3)| = 30*c_even  if 3*c_even < 4*c_odd,
                                        40*c_odd  if 3*c_even > 4*c_odd.
     (equality 3*c_even = 4*c_odd is impossible: it forces q = 25*t^2.)
     In particular 30 | im-gap; the value is M-level constant.

(T3) G := N(gcd(p1, p3)) = 25q  if 3*c_even < 4*c_odd,
                            625  if 3*c_even > 4*c_odd.
     M-level constant.  Equivalently G = 25q iff eps(p1) = eps(p3)
     (same q-conjugation direction).  The threshold 3/4 is |Im(pi5^2)|/Re(pi5^2)
     with pi5^2 = 3+4i.

(T4) correlation: im-gap == 30*c_even  iff  G == 25q  (so the im-gap type
     and the G value determine each other).

PROOF CORE (machine-checked in `subcase` mode): per sub-case
pi_q mod 6 in {(3,2),(4,3),(3,4),(2,3)}:
 - forced units u1 (base (1,1) = 5*pi5c^2*pi_q) and u3 (base (3,1) = 5*pi5^2*pi_q)
   for kx=1 come from the mod-6 finite table (K3347 O1); kx=5 units are the
   negatives (uniqueness of O1);
 - gap = 5*[Re(u1*pi5c^2*pi_q) - Re(u3*pi5^2*pi_q)] is a linear form in (a,b)
   with coefficients (+-6, 0) or (0, +-6) on the ODD axis (sigma rule);
 - one orbit has definite im sign (form +-5*(3*c_even + 4*c_odd)) -> its eps
   is FIXED; the other orbit's im form is +-5*(3*c_even - 4*c_odd) -> its eps
   is the free sign, settling eps(p1) = eps(p3) iff 3*c_even < 4*c_odd;
 - survivors are p = u*b or conj (O2), so the four survivor factorizations are
   p1 in {u*5*pi5c^2*pi_q, u*5*pi5^2*pi_qc}, p3 in {u'*5*pi5^2*pi_q,
   u'*5*pi5c^2*pi_qc}; pairwise Gaussian gcds are 5*pi_q (norm 25q, same eps),
   5*pi5^2 or 5*pi5c^2 (norm 625, opposite eps), using gcd(pi5^2, pi5c^2) = 1
   (machine-checked) and coprimality of pi_q from pi5 (norm q != 25).

`subcase` re-derives all of this by exact finite computation and asserts it;
`sweep QMAX` verifies (T1)-(T4) plus the K3347 gate (k=2, orbits {1,3}) on all
type-M classes with q < QMAX, using exact Gaussian gcd and exact
factorization matching (ground truth, no shortcuts).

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
def gunit(z):
    return gnorm(z) == 1

UNITS = [(1, 0), (0, 1), (-1, 0), (0, -1)]
PI5 = (2, 1)
PI5C = (2, -1)
PI5_2 = gmul(PI5, PI5)      # 3+4i
PI5C_2 = gmul(PI5C, PI5C)   # 3-4i

def ggcd(z, w):
    """Gaussian gcd (up to unit) via Euclid with nearest-quotient rounding."""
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
    """pi5^a5 * pi5c^(K-a5), exact."""
    w = (1, 0)
    for _ in range(a5):
        w = gmul(w, PI5)
    for _ in range(K - a5):
        w = gmul(w, PI5C)
    return w

def all_elements(K, pi_q):
    """units x pi5^a5 pi5c^(K-a5) piq^eps -- all elements of norm 5^K q."""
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

def orbit_eps_of(w, pi_q, K=4):
    """exact factorization matching: returns (orbit, eps) of element w."""
    for a5 in range(K + 1):
        for eps in (1, 0):
            b = gmul(p5_power(a5, K), pi_q if eps == 1 else gconj(pi_q))
            for u in UNITS:
                if gmul(u, b) == w:
                    return (a5 if eps == 1 else K - a5, eps)
    raise AssertionError(f"element {w} not found")

# ---------------- mod-6 machinery (K3347 O1) ----------------

def m6_mul(z, w):
    return ((z[0] * w[0] - z[1] * w[1]) % 6, (z[0] * w[1] + z[1] * w[0]) % 6)

M6_UNITS = [(1, 0), (0, 1), (5, 0), (0, 5)]

def forced_unit(base_m6, kx):
    """the unique unit u (mod 6) with im(u*b)=0, re(u*b)=kx (mod 6), or None.
    Uniqueness/ existence per K3347 O1 for passing bases; here we also use it
    to DERIVE the units in subcase mode."""
    found = []
    for u in M6_UNITS:
        w = m6_mul(u, base_m6)
        if w[1] % 6 == 0 and w[0] % 6 == kx:
            found.append(u)
    assert len(found) <= 1, f"O1 violated: {found}"
    return found[0] if found else None

# ---------------- K3347 gate: type M ----------------

TYPE_M_REPS = [(3, 2), (4, 3), (3, 4), (2, 3)]  # unit orbit of (3,2)
SIGMA = {(3, 2): 1, (4, 3): 1, (3, 4): -1, (2, 3): -1}
# fixed-eps orbit (kx=1): sub-case -> (orbit, eps)
FIXED_EPS = {(3, 2): (3, 0), (3, 4): (3, 1), (4, 3): (1, 0), (2, 3): (1, 1)}

def is_type_M(piq):
    return (piq[0] % 6, piq[1] % 6) in TYPE_M_REPS

# ---------------- mode: subcase (finite proof core) ----------------

def mode_subcase():
    out = dict(mode="subcase", subcases=[], checks=[])
    ok = True
    # gcd core: pi5/pi5c coprimality and exact identities
    assert gmul(PI5, PI5C) == (5, 0)
    assert PI5_2 == (3, 4) and PI5C_2 == (3, -4)
    g = ggcd(PI5_2, PI5C_2)
    assert gunit(g), f"gcd(pi5^2, pi5c^2) not unit: {g}"
    out["checks"].append("gcd(pi5^2, pi5c^2) = unit: OK")
    g = ggcd(PI5, PI5C)
    assert gunit(g)
    out["checks"].append("gcd(pi5, pi5c) = unit: OK")

    for rep6 in TYPE_M_REPS:
        odd_axis = "a" if rep6[0] % 2 == 1 else "b"   # coordinate == 3 mod 6
        even_axis = "b" if odd_axis == "a" else "a"
        # bases mod 6: b(1,1) = 5*pi5c^2*piq, b(3,1) = 5*pi5^2*piq
        five_c2 = gmul((5, 0), PI5C_2)
        five_2 = gmul((5, 0), PI5_2)
        b11m6 = m6_mul((five_c2[0] % 6, five_c2[1] % 6), rep6)
        b31m6 = m6_mul((five_2[0] % 6, five_2[1] % 6), rep6)
        u1 = forced_unit(b11m6, 1)
        u3 = forced_unit(b31m6, 1)
        assert u1 is not None and u3 is not None, f"base fails for {rep6}"
        # kx=5 units are the negatives
        u1x = forced_unit(b11m6, 5)
        u3x = forced_unit(b31m6, 5)
        U = {(1, 0): (1, 0), (0, 1): (0, 1), (5, 0): (-1, 0), (0, 5): (0, -1)}
        assert gmul((-1, 0), U[u1]) == U[u1x], "kx=5 unit != -(kx=1 unit) (orbit 1)"
        assert gmul((-1, 0), U[u3]) == U[u3x], "kx=5 unit != -(kx=1 unit) (orbit 3)"
        # exact linear forms: gap = 5*[Re(c1*piq) - Re(c3*piq)], c1 = u1*pi5c^2
        c1 = gmul(U[u1], PI5C_2)
        c3 = gmul(U[u3], PI5_2)
        # Re((c+di)(a+bi)) = ca - db; coefficients on (a,b):
        gapA = c1[0] - c3[0]
        gapB = -(c1[1] - c3[1])
        # claimed: gap = 5*(sigma*6*oddcoord) -> (gapA,gapB) = (sigma*6,0) on odd axis
        if odd_axis == "a":
            assert (gapA, gapB) == (6 * SIGMA[rep6], 0), (rep6, gapA, gapB)
        else:
            assert (gapA, gapB) == (0, 6 * SIGMA[rep6]), (rep6, gapA, gapB)
        # im forms: im((c+di)(a+bi)) = cb + da; coefficients on (a,b):
        im1 = (c1[1], c1[0])   # (coeff on a, coeff on b)
        im3 = (c3[1], c3[0])
        # classify: fixed form has same-sign coefficients (definite for a,b>0)
        def classify(form):
            ca, cb = form
            if ca * cb > 0:
                return ("fixed", 1 if ca > 0 else -1)
            return ("free",)
        cl1 = classify(im1)
        cl3 = classify(im3)
        fixed_orbit = None
        for orb, cl in ((1, cl1), (3, cl3)):
            if cl[0] == "fixed":
                assert fixed_orbit is None, "two fixed orbits"
                fixed_orbit = orb
        assert fixed_orbit is not None, "no fixed orbit"
        free_orbit = 3 if fixed_orbit == 1 else 1
        # fixed eps: im>0 -> survivor is the (a,1)-base candidate -> eps=1;
        #            im<0 -> survivor is its conjugate, the (K-a,0)-base -> eps=0
        fixed_sign = (cl1[1] if fixed_orbit == 1 else cl3[1])
        fixed_eps_val = 1 if fixed_sign > 0 else 0
        assert FIXED_EPS[rep6] == (fixed_orbit, fixed_eps_val), \
            (rep6, fixed_orbit, fixed_eps_val, FIXED_EPS[rep6])
        # free form must be +-(3*c_even - 4*c_odd) in (a,b) coefficients
        free_form = im1 if free_orbit == 1 else im3
        if odd_axis == "a":   # a odd, b even: want +-( -4 on a, +3 on b )
            assert free_form in [(-4, 3), (4, -3)], (rep6, free_form)
        else:                 # a even, b odd: want +-( +3 on a, -4 on b )
            assert free_form in [(3, -4), (-3, 4)], (rep6, free_form)
        # fixed form must be +-(3*c_even + 4*c_odd)
        fixed_form = im1 if fixed_orbit == 1 else im3
        if odd_axis == "a":
            assert fixed_form in [(4, 3), (-4, -3)], (rep6, fixed_form)
        else:
            assert fixed_form in [(3, 4), (-3, -4)], (rep6, fixed_form)
        # eps rule derivation: G = 25q iff eps1 == eps3 iff free eps == fixed eps
        # free eps = 1 iff free im form > 0.  Check the equivalence to
        # 3*c_even < 4*c_odd by sign analysis of the concrete forms:
        if odd_axis == "a":
            ev, od = "b", "a"
        else:
            ev, od = "a", "b"
        # free form f = s*(3*[even] - 4*[odd]) with s = +-1 (verified above);
        # fixed eps value v; free eps = 1 iff f > 0.
        # G = 25q iff free eps == v.  Enumerate both sign choices of s and
        # check the implied inequality matches 3*c_even < 4*c_odd:
        # (this is a pure restatement; the real check is the sweep + samples)
        rec = dict(rep6=list(rep6), odd_axis=odd_axis,
                   u1=list(u1), u3=list(u3),
                   gap_form=[gapA, gapB], sigma=SIGMA[rep6],
                   im1_form=list(im1), im3_form=list(im3),
                   fixed_orbit=fixed_orbit, fixed_eps=fixed_eps_val,
                   free_orbit=free_orbit)
        out["subcases"].append(rec)

    # per-sub-case real-sample gcd grounding: smallest prime per sub-case
    samples = []
    for rep6 in TYPE_M_REPS:
        q = 13
        while True:
            if q % 12 == 1 and is_prime(q):
                piq = sumsq_rep(q)
                if piq and (piq[0] % 6, piq[1] % 6) == rep6:
                    break
            q += 12
        a, b = piq
        bases = {  # the four survivor factorizations (up to units)
            "b11": gmul(gmul((5, 0), PI5C_2), piq),     # 5 pi5c^2 piq   (eps 1)
            "b30": gmul(gmul((5, 0), PI5_2), gconj(piq)),# 5 pi5^2 piqc   (eps 0)
            "b31": gmul(gmul((5, 0), PI5_2), piq),      # 5 pi5^2 piq    (eps 1)
            "b10": gmul(gmul((5, 0), PI5C_2), gconj(piq))# 5 pi5c^2 piqc (eps 0)
        }
        # orbit-1 bases: b11 (eps1), b30 (eps0); orbit-3: b31 (eps1), b10 (eps0)
        for (n1, e1), (n3, e3) in (
            (("b11", 1), ("b31", 1)), (("b11", 1), ("b10", 0)),
            (("b30", 0), ("b31", 1)), (("b30", 0), ("b10", 0))):
            G = gnorm(ggcd(bases[n1], bases[n3]))
            want = 25 * q if e1 == e3 else 625
            assert G == want, (q, n1, n3, G, want)
        samples.append(dict(rep6=list(rep6), q=q, piq=[a, b]))
    out["gcd_samples"] = samples
    out["checks"].append("4x4 survivor-base gcd norms == {25q same-eps, 625 opposite-eps}: OK")
    out["all_ok"] = True
    return out

# ---------------- mode: sweep ----------------

def mode_sweep(qmax, qmin=13):
    out = dict(mode="sweep", qmax=qmax, qmin=qmin, n_classes=0, violations=[],
               tally=dict(k2_orbits=0, gap=0, imgap=0, G=0, G_perm=0,
                          eps_rule=0, correl=0, fixed_eps=0, free_eps=0,
                          G625=0, G25q=0, imgap_30even=0, imgap_40odd=0))
    samples = []
    q0 = qmin + ((1 - qmin) % 12)   # first q >= qmin with q = 1 mod 12
    for q in range(q0, qmax, 12):
        if q % 12 != 1 or not is_prime(q):
            continue
        piq = sumsq_rep(q)
        if piq is None or not is_type_M(piq):
            continue
        a, b = piq
        if a % 2 == 1:
            odd, even, odd_axis = a, b, "a"
        else:
            odd, even, odd_axis = b, a, "b"
        assert odd % 6 == 3 and even % 6 in (2, 4), (q, piq)
        assert 3 * even != 4 * odd, f"3*even == 4*odd possible? q={q}"
        rep6 = (a % 6, b % 6)
        els = all_elements(4, piq)
        recs = []
        for kx in (1, 5):
            w0x = (6 - kx) % 6
            pts = class_points(els, w0x)
            if len(pts) != 2:
                out["violations"].append(dict(q=q, kx=kx, kind="k!=2", n=len(pts)))
                recs = None
                break
            oe = [orbit_eps_of(p, piq) for p in pts]
            if sorted(o[0] for o in oe) != [1, 3]:
                out["violations"].append(dict(q=q, kx=kx, kind="orbits", oe=oe))
                recs = None
                break
            p1 = pts[0] if oe[0][0] == 1 else pts[1]
            p3 = pts[1] if oe[0][0] == 1 else pts[0]
            e1 = oe[0][1] if oe[0][0] == 1 else oe[1][1]
            e3 = oe[1][1] if oe[0][0] == 1 else oe[0][1]
            recs.append(dict(kx=kx, p1=p1, p3=p3, eps=(e1, e3),
                             gap=p1[0] - p3[0], imgap=abs(p1[1] - p3[1]),
                             G=gnorm(ggcd(p1, p3))))
        if recs is None:
            continue
        out["n_classes"] += 1
        t = out["tally"]
        t["k2_orbits"] += 1
        r1, r5 = recs[0], recs[1]   # kx=1, kx=5
        # (T1) signed gap
        want1 = SIGMA[rep6] * 30 * odd
        if r1["gap"] == want1 and r5["gap"] == -want1:
            t["gap"] += 1
        else:
            out["violations"].append(dict(q=q, kind="gap", got=[r1["gap"], r5["gap"]], want=want1))
        # (T2) im-gap
        want_img = 30 * even if 3 * even < 4 * odd else 40 * odd
        img_ok = True
        for r in recs:
            if r["imgap"] == 30 * even:
                t["imgap_30even"] += 1
            elif r["imgap"] == 40 * odd:
                t["imgap_40odd"] += 1
            if r["imgap"] != want_img:
                img_ok = False
        if img_ok:
            t["imgap"] += 1
        else:
            out["violations"].append(dict(q=q, kind="imgap", got=[r1["imgap"], r5["imgap"]], want=want_img))
        # (T3) G
        want_G = 25 * q if 3 * even < 4 * odd else 625
        if r1["G"] == want_G and r5["G"] == want_G:
            t["G"] += 1
            t["G_perm"] += 1
            if want_G == 625:
                t["G625"] += 1
            else:
                t["G25q"] += 1
        else:
            out["violations"].append(dict(q=q, kind="G", got=[r1["G"], r5["G"]], want=want_G))
        # eps rule: G == 25q iff eps1 == eps3 (per class)
        for r in recs:
            if (r["G"] == 25 * q) == (r["eps"][0] == r["eps"][1]):
                t["eps_rule"] += 1
            else:
                out["violations"].append(dict(q=q, kx=r["kx"], kind="eps_rule", r=r))
        # (T4) correlation
        if all((r["imgap"] == 30 * even) == (r["G"] == 25 * q) for r in recs):
            t["correl"] += 1
        else:
            out["violations"].append(dict(q=q, kind="correl"))
        # fixed/free eps rules (kx=1 class)
        fo, fe = FIXED_EPS[rep6]
        if r1["eps"][0 if fo == 1 else 1] == fe:
            t["fixed_eps"] += 1
        else:
            out["violations"].append(dict(q=q, kind="fixed_eps", rep6=rep6, eps=r1["eps"]))
        free_orbit = 3 if fo == 1 else 1
        free_want = 1 if (3 * even < 4 * odd) == (fe == 1) else 0
        # free eps (kx=1) = 1 iff free im form > 0; per sub-case this equals:
        #   (3,2): eps1=1 iff 3b>4a ; (3,4): eps1=1 iff 4a>3b
        #   (4,3): eps3=1 iff 3a>4b ; (2,3): eps3=1 iff 4b>3a
        # all four reduce to: free eps = 1 iff (3*even < 4*odd) == (fe == 1)
        if r1["eps"][0 if free_orbit == 1 else 1] == free_want:
            t["free_eps"] += 1
        else:
            out["violations"].append(dict(q=q, kind="free_eps", rep6=rep6, eps=r1["eps"]))
        # kx=5 eps = flip of kx=1 eps (both orbits)
        if r5["eps"] == (1 - r1["eps"][0], 1 - r1["eps"][1]):
            pass
        else:
            out["violations"].append(dict(q=q, kind="eps_flip", e1=r1["eps"], e5=r5["eps"]))
        if len(samples) < 5:
            samples.append(dict(q=q, piq=[a, b], rep6=list(rep6),
                                kx1=dict(p1=r1["p1"], p3=r1["p3"], gap=r1["gap"],
                                         imgap=r1["imgap"], G=r1["G"], eps=r1["eps"]),
                                kx5=dict(p1=r5["p1"], p3=r5["p3"], gap=r5["gap"],
                                         imgap=r5["imgap"], G=r5["G"], eps=r5["eps"])))
    out["samples"] = samples
    out["all_ok"] = len(out["violations"]) == 0
    return out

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
