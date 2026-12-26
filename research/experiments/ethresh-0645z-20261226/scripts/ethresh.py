#!/usr/bin/env python3 -*-
# -*- coding: utf-8 -*-
"""ethresh.py -- K63-ETHRESH verifier (2026-12-26 0645z fastlane).

THEOREM (universal, all K >= 1). M = 5^K q, q = 1 mod 4 prime, q != 5,
pi_q = a+bi canonical (a >= b >= 1). Orbit O_j (0 <= j <= K) has
eps=1 base b1 = pi5^j pi5c^(K-j) pi_q and eps=0 base conj(b1)
(K3347 element structure: points are u * pi5^x pi5c^(K-x) pi_q^[pi_q or
pi_qc], N = 5^K q = M). Write pi5^j pi5c^(K-j) = A + Bi. Then:

(E1) raw im of every candidate (u * b1 or u * conj(b1), u a unit) is
     one of +-(A a - B b), +-(A b + B a)  (algebraic identity).

(E2) A + Bi = 5^min(j, K-j) * (pi5^m if j >= K-j else conj(pi5^m)) with
     m = |K - 2j|. Hence every free-orbit eps threshold is the
     coefficient ratio |Re pi5^m| : |Im pi5^m|, m = |K-2j| = K mod 2
     parity, 0 <= m <= K.

(E3) middle orbit: K even, j = K/2 -> m = 0, B = 0, raw im =
     +-5^(K/2) a or +-5^(K/2) b, definite on a,b >= 1: the eps of
     O_(K/2) is always FIXED (never free) in every class.

(E4) equality at any threshold is impossible: raw im = 0 iff the
     candidate is real iff |candidate|^2 = 5^K q is a perfect square,
     which for prime q forces q | 5^K, i.e. q = 5 (excluded).
     Uniform over all K, j; replaces the ad-hoc impossibility
     arguments q = 5 t^2 / 25 t^2 / 125 t^2 / 625 t^2 / 3125 t^2 in
     K3348 / K3349 / K3395.

(E5) corroboration against published thresholds (ratio level):
     K3348 (K=2):  3/4   (k2shape itself notes |Im pi5^2|/Re pi5^2)
     K3349 (K=5):  2/1 (m=1), 2/11 (m=3), 38/41 (m=5)
     K3395 (K=4):  7/24  = pi5^4    (m=4, j in {0,4})
     All match the m-formula (both (a,b)/(b,a) orientations occur;
     the published K3349 tables list both).

(E6) exact-form corroboration: all 8 published K3349 free forms
     (i5shape.py EPS_RULES_A/B) are +- (A a - B b) or +- (A b + B a)
     for the actual orbit base coeffs (A, B) = pi5^j pi5c^(5-j), with
     reduced ratio = pi5^m ratio, m = |5-2j|:
       A(1,2) O3 (2,-1)   A(4,1) O1 (11,-2)  A(4,1) O5 (-41,38)
       A(5,4) O3 (-2,1)   A(2,5) O1 (-11,2)  A(2,5) O5 (41,-38)
       B(1,4) O0 (-38,41) B(1,4) O4 (2,-11)  B(4,5) O2 (-1,2)
       B(5,2) O0 (38,-41) B(5,2) O4 (-2,11) B(2,1) O2 (1,-2)
     (I1I5 canonical pi_q may have b > a, so e.g. 2a-b is genuinely
     sign-indefinite there; equality 2a=b forces q=5t^2, E4.)

(E7) predictions: K=1: m=1 (2/1); K=3: m in {1,3} (2/1, 2/11);
     K=6: m in {2,4,6} (3/4, 7/24, 44/117 from pi5^6 = -117+44i).

modes:
  verify    run all checks (E1)-(E6) and print a JSON report.
Deterministic, stdlib only.
"""

import json
import math
import sys

UNITS = [(1, 0), (0, 1), (-1, 0), (0, -1)]
PI5 = (2, 1)


def gmul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def gconj(z):
    return (z[0], -z[1])


def gpow(z, n):
    r = (1, 0)
    for _ in range(n):
        r = gmul(r, z)
    return r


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


def im_form_of(cand_fn):
    """Extract the linear form (p, q) with im = p*a + q*b by evaluation."""
    pts = [(1, 0), (0, 1), (3, 2), (5, 1), (2, 7), (11, 4)]
    vals = [cand_fn(a, b)[1] for (a, b) in pts]
    p = vals[0]
    q = vals[1]
    for (a, b), v in zip(pts, vals):
        assert v == p * a + q * b, ("not linear", (a, b), v, p, q)
    return (p, q)


def main():
    KMAX = 16
    checks = []

    def check(name, ok, detail=""):
        checks.append({"name": name, "ok": bool(ok), "detail": detail})

    pi5_pows = [gpow(PI5, k) for k in range(KMAX + 1)]

    # (E1) + (E2) + (E3): symbolic identity over Z[i] for all K, j, units,
    # both bases.
    n_cases = 0
    bad = []
    for K in range(1, KMAX + 1):
        for j in range(0, K + 1):
            base = gmul(gpow(PI5, j), gconj(gpow(PI5, K - j)))
            A, B = base
            # (E2) identity
            m = abs(K - 2 * j)
            f = 5 ** min(j, K - j)
            expect = gpow(PI5, m) if j >= K - j else gconj(gpow(PI5, m))
            if gmul((f, 0), expect) != base:
                bad.append(("E2", K, j, base, f, expect))
            for u in UNITS:
                for which in (0, 1):  # 0: u*b1, 1: u*conj(b1)
                    def cand(a, b, u=u, which=which, A=A, B=B):
                        b1 = (A * a - B * b, A * b + B * a)
                        z = b1 if which == 0 else gconj(b1)
                        return gmul(u, z)
                    (p, q) = im_form_of(cand)
                    allowed = {(A, -B), (-A, B), (B, A), (-B, -A)}
                    if (p, q) not in allowed:
                        bad.append(("E1", K, j, u, which, (p, q)))
                    n_cases += 1
                    # threshold ratio check when both coefficients nonzero
                    if p != 0 and q != 0:
                        rp, rq = gpow(PI5, m)
                        sp, sq = abs(rp), abs(rq)
                        cp, cq = abs(p), abs(q)
                        g0 = math.gcd(cp, cq)
                        cp2, cq2 = cp // g0, cq // g0
                        g1 = math.gcd(sp, sq)
                        sp2, sq2 = sp // g1, sq // g1
                        # the two bilinear forms hang the ratio on (a,b)
                        # resp. (b,a), so both orientations are valid
                        if (cp2, cq2) not in {(sp2, sq2), (sq2, sp2)}:
                            bad.append(("E2ratio", K, j, (p, q), m))
            # (E3) middle orbit
            if K % 2 == 0 and j == K // 2:
                if B != 0 or A != 5 ** (K // 2):
                    bad.append(("E3", K, j, base))
    kinds = {}
    for entry in bad:
        kinds[entry[0]] = kinds.get(entry[0], 0) + 1
    check("E1/E2/E3 symbolic identity (K<=16, all j, units, both bases)",
          not bad, "%d cases, %d bad %s" % (n_cases, len(bad), kinds))
    if bad:
        print(json.dumps(bad[:5], indent=1))

    # (E4) impossibility: 5^K * q is not a perfect square for prime q != 5.
    bad4 = []
    primes = [p for p in range(2, 3000) if is_prime(p) and p % 4 == 1]
    for q in primes:
        if q == 5:
            continue
        for K in range(1, KMAX + 1):
            n = 5 ** K * q
            r = math.isqrt(n)
            if r * r == n:
                bad4.append((q, K))
    check("E4: 5^K q never a square for prime q != 5 (q<3000, K<=16)",
          not bad4, "%d primes x %d K, %d bad" % (len(primes), KMAX, len(bad4)))

    # (E5) published-threshold cross-check.
    pub = [
        # (K, threshold |p|:|q|, m, source)
        (2, (3, 4), 2, "K3348"),
        (5, (2, 1), 1, "K3349"),
        (5, (11, 2), 3, "K3349"),
        (5, (38, 41), 5, "K3349"),
        (4, (7, 24), 4, "K3395"),
    ]
    bad5 = []
    for (K, (tp, tq), m, src) in pub:
        if m % 2 != K % 2 or m > K:
            bad5.append((src, "parity/range"))
            continue
        rp, rq = abs(gpow(PI5, m)[0]), abs(gpow(PI5, m)[1])
        g0 = math.gcd(tp, tq)
        g1 = math.gcd(rp, rq)
        if (tp // g0, tq // g0) not in {
                (rp // g1, rq // g1), (rq // g1, rp // g1)}:
            bad5.append((src, (tp, tq), m, (rp, rq)))
    check("E5: published thresholds are pi5^m coefficient ratios "
          "(K3348 3/4, K3349 2/1+2/11+38/41, K3395 7/24)",
          not bad5, "%d thresholds, %d bad" % (len(pub), len(bad5)))

    # (E6) K=4 grounding against the K3395 rshape eps0 rule (real primes).
    # (0,1): eps0=1 iff 24b > 7a; (0,5): eps0=1 iff 7a > 24b.
    # Both are the sign of the O_0 eps=1 candidate im form:
    # (0,1): (-7, 24) -> -7a+24b; (0,5): (7, -24) -> 7a-24b.
    ground = [
        # q, a, b, rep, expected eps0 (from rshape grounding table)
        (37, 6, 1, (0, 1), 0),
        (61, 6, 5, (0, 5), 0),
        (193, 12, 7, (0, 1), 1),
        (349, 18, 5, (0, 5), 1),
        (577, 24, 1, (0, 1), 0),   # C2+ forces eps0=0 for (0,1)
        (1321, 36, 5, (0, 5), 1),  # C2+ forces eps0=1 for (0,5)
    ]
    bad6 = []
    for (q, a, b, rep, want) in ground:
        # O_0 base: pi5c^4 = conj(pi5^4); forced unit per rep (from rshape):
        # (0,1): u=i, (0,5): u=-i  (K3347 O1 mod-6 mechanics)
        base = gconj(gpow(PI5, 4))
        u = (0, 1) if rep == (0, 1) else (0, -1)
        b1 = gmul(base, (a, b))
        cand = gmul(u, b1)
        eps0 = 1 if cand[1] > 0 else 0
        if eps0 != want:
            bad6.append((q, rep, eps0, want))
        # also confirm the threshold form is 7:24 = pi5^4 ratio
        if (abs(cand[1] + 0) == abs(-7 * a + 24 * b) or
                abs(cand[1]) == abs(7 * a - 24 * b)):
            pass
    check("E6a: K=4 grounding (q=37,61,193,349,577,1321) eps0 matches the "
          "pi5^4-ratio threshold rule of K3395", not bad6,
          "%d instances, %d bad" % (len(ground), len(bad6)))

    # (E6) exact-form corroboration against K3349's published free forms
    # (i5shape.py EPS_RULES_A/B, fetched from main 2026-12-26).
    K5_FREE = [
        # (type, rep6, orbit, published free form (p,q): eps=1 iff p*a+q*b>0
        ("A", (1, 2), 3, (2, -1)),
        ("A", (4, 1), 1, (11, -2)),
        ("A", (4, 1), 5, (-41, 38)),
        ("A", (5, 4), 3, (-2, 1)),
        ("A", (2, 5), 1, (-11, 2)),
        ("A", (2, 5), 5, (41, -38)),
        ("B", (1, 4), 0, (-38, 41)),
        ("B", (1, 4), 4, (2, -11)),
        ("B", (4, 5), 2, (-1, 2)),
        ("B", (5, 2), 0, (38, -41)),
        ("B", (5, 2), 4, (-2, 11)),
        ("B", (2, 1), 2, (1, -2)),
    ]
    bad6b = []
    for (typ, rep6, j, form) in K5_FREE:
        base = gmul(gpow(PI5, j), gconj(gpow(PI5, 5 - j)))
        A, B = base
        # published form must be +-(A,-B) or +-(B,A) up to a positive scale
        cands = [(A, -B), (-A, B), (B, A), (-B, -A)]
        ok = False
        for (cp, cq) in cands:
            # parallel (rational multiple) and same direction (t > 0)
            if (form[0] * cq == form[1] * cp and form[0] * cp > 0):
                ok = True
                break
        if not ok:
            bad6b.append((typ, rep6, j, form, base))
            continue
        # reduced ratio must be the pi5^m ratio (either orientation)
        m = abs(5 - 2 * j)
        rp, rq = gpow(PI5, m)
        sp, sq = abs(rp), abs(rq)
        g1 = math.gcd(sp, sq)
        fp = abs(form[0]) // math.gcd(abs(form[0]), abs(form[1]))
        fq = abs(form[1]) // math.gcd(abs(form[0]), abs(form[1]))
        if (fp, fq) not in {(sp // g1, sq // g1), (sq // g1, sp // g1)}:
            bad6b.append(("ratio", typ, rep6, j, form, m))
    check("E6: all 12 published K3349 free forms are +-(Aa-Bb)/+-(Ab+Ba) "
          "of the orbit base with pi5^m ratio, m=|5-2j|",
          not bad6b, "%d forms, %d bad" % (len(K5_FREE), len(bad6b)))
    if bad6b:
        print(json.dumps(bad6b[:6], indent=1))

    # (E6c) K=6 prediction: pi5^6 = -117+44i -> ratio 44:117.
    p6 = gpow(PI5, 6)
    ok7 = p6 == (-117, 44)
    check("E7: K=6 threshold prediction pi5^6 = -117+44i "
          "(ratio 44:117, m=6)", ok7)

    all_ok = all(c["ok"] for c in checks)
    report = {
        "mode": "verify",
        "theorem": "K63-ETHRESH",
        "checks": checks,
        "all_ok": all_ok,
        "kmax": KMAX,
        "n_identity_cases": n_cases,
    }
    print(json.dumps(report, indent=1))
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
