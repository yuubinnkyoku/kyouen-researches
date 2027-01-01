#!/usr/bin/env python3
"""T2-EXACT kit verifier (K8409, fast lane).

Verifies, with exact integer/Fraction arithmetic (stdlib only,
fail-closed, deterministic, byte-identical rerun), every
machine-checkable component of:

  Theorem T2-EXACT (universal, hand proof).
  For all integers a >= 6, v >= 0:
      d_2(0)|(a,v) = 0  <=>  0 <= v <= (a-3)//2,
  and d_2(0)|(a,v) > 0 outside that band.

Here d_2(0)|(a,v) = NumL_a(a,2,v) - 2 NumL_a(a,1,v) + NumL_a(a,0,v)
with NumL_a(a,0,v) = 0 identically (t=0 board identity).

Proof (hand; three regimes):

(i) band, v <= (a-3)//2: then v <= a-2, so NumL(1) = 0 by
    T1-CLOSED-FORM (K8404) and NumL(0) = 0, hence d_2 = NumL(2);
    each of the six summands of NumL(2) vanishes: at v = 0 via the
    tv factors (t3,t4 carry factor tv = 0; t1,t2 carry
    prod_{i<4}(tv-i) which contains tv-0; t5,t6 contain tv-0); at
    v >= 1 via j = 2v+2 in [4,a-1] (t1,t2 contain
    prod_{j=4}^{a-1}(N-j), t3,t4 contain prod_{j=1}^{a-1}(N-j),
    N = 2(v+1), N-(2v+2) = 0) and i = 2v in [0,a-1] (t5 contains
    prod_{i=0}^{a-1}(tv-i); t6 contains prod_{i=0}^{a-2}(tv-i),
    and 2v <= a-3 <= a-2). So d_2 = 0. (This is the k=2 case of
    DK-ZEROS, K8406.)

(ii) (a-3)//2 < v <= a-2: NumL(1) = 0 (T1) and NumL(0) = 0, so
    d_2 = NumL(2) > 0 by T2-THRESHOLD (K8406): NumL_a(a,2,v) =
    prod_{m=0}^{a-3}(2v-m) * Q_2(v) with
    Q_2(v) = 12(a-5)v - 2a^2 + 10a + 4, whose only root is
    v_0 = a/6 - 1/(3(a-5)) < (a-1)/2; outside the band every
    factor 2v-m (m <= a-3 < 2v) and Q_2(v) are strictly positive.

(iii) v >= a-1: T-FACTOR (K8406) and T1 (K8404) give the exact forms
        NumL(2) = prod_{m=0}^{a-3}(2v-m) * Q_2(v),
        NumL(1) = 3(a-5) * prod_{m=0}^{a-2}(v-m).
    Pairing 2v-m >= 2(v-m) over m in [0,a-3] (m >= 0):
        prod_{m=0}^{a-3}(2v-m) >= 2^{a-2} prod_{m=0}^{a-3}(v-m),
    and multiplying by Q_2(v) > 0 (Q_2 increasing in v, slope
    12(a-5) > 0; Q_2(a-1) = 2(5a^2-31a+32) > 0 for a >= 6):
        d_2 >= prod_{m=0}^{a-3}(v-m) * B(v),
        B(v) := 2^{a-2} Q_2(v) - 6(a-5)(v-a+2).
    B is linear in v with slope (a-5)(12*2^{a-2}-6) > 0 (a >= 6),
    so B(v) >= B(a-1) = 2^{a-2}*2(5a^2-31a+32) - 6(a-5).
    For a >= 6: 5a^2-31a+32 >= 26 (increasing for a >= 4, value 26
    at a=6) and 2^{a-2} >= a (16 >= 6 at a=6, doubling outpaces
    a), so B(a-1) >= 52a - 6(a-5) = 46a+30 > 0. Hence d_2 > 0.

Gates:

  G1-REG      engine regression: NumL(0) = 0 identically; T1
              closed form on a in [6,24] x v in [0,40]; the T2
              product form NumL(2) = W_2 * Q_2 as a per-a polynomial
              identity in v (a+1 points vs degree <= a, a in
              [6,40]: complete per-a proof); Q_2 root position
              v_0 < (a-1)/2 (Fractions, a in [6,200]).
  G2-BAND     regime (i) mechanism on a in [6,40], v in band:
              d_2 = 0, NumL(0) = NumL(1) = 0, d_2 = NumL(2), and
              all six NumL(2) summands vanish individually.
  G3-MID      regime (ii) on a in [6,40], band < v <= a-2:
              NumL(1) = 0, d_2 = NumL(2) > 0.
  G4-TAIL     regime (iii) on a in [6,40], v in [a-1,120]: exact
              forms, Q_2 > 0, pairing inequality, d_2 >= prod*B(v),
              B linear with the pinned positive slope, B(a-1) > 0
              (form + positivity, a in [6,300]), 5a^2-31a+32 >= 26
              and increasing, d_2 > 0.
  G5-CENSUS   zero-set exactness: a in [6,30] x v in [0,50] plus
              sparse a in {50,100} x v in [0,50]: d_2 = 0 exactly
              on the band, strictly positive outside.
  G6-DKX      DK-ZEROS cross-tie (K8406): k in {1,2,3},
              a in [6,30], v <= (a-1-k)//k: d_k(0) = 0 (the band
              zeros are the DK-ZEROS corollary; T2-EXACT supplies
              the converse for k=2).

Exit 0 with status "ALL PASS" only if every gate passes.
"""
import json
import os
from fractions import Fraction
from math import comb


# ---------------------------------------------------------------- engine ----
# Identical to the K8400..K8406 kit engine.


def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r


def NumL_a(a, t, v):
    N = t * (v + 1)
    tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6


def NumL_terms(a, t, v):
    """The six signed summands of NumL_a (same decomposition)."""
    N = t * (v + 1)
    tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return (4 * t1, 2 * t2, -2 * t3, -t4, -2 * t5, -t6)


def diff(k, t0_, a, v):
    return sum((-1) ** (k - j) * comb(k, j) * NumL_a(a, t0_ + j, v)
               for j in range(k + 1))


def Q2(a, v):
    """K8406 T2-CLOSED: Q_{a,2}(v) = 12(a-5)v - 2a^2 + 10a + 4."""
    return 12 * (a - 5) * v - 2 * a * a + 10 * a + 4


def W2(a, v):
    """K8406 T-FACTOR t=2: W_{a,2}(v) = prod_{m=0}^{a-3}(2v-m)."""
    return prodr(2 * v - m for m in range(0, a - 2))


def T1val(a, v):
    """K8404 T1-CLOSED-FORM: NumL_a(a,1,v) = 3(a-5)prod_{i=0}^{a-2}(v-i)."""
    r = 3 * (a - 5)
    for i in range(0, a - 1):
        r *= (v - i)
    return r


# ------------------------------------------------------------- utilities ----

class KitError(Exception):
    pass


def require(cond, msg):
    if not cond:
        raise KitError(msg)


# ------------------------------------------------------------------ gates ----

def g1_reg(stats):
    n = 0
    for a in range(6, 21):
        for v in range(0, 21):
            require(NumL_a(a, 0, v) == 0, "G1: NumL(0) nonzero at a=%d v=%d" % (a, v))
            n += 1
    for a in range(6, 25):
        for v in range(0, 41):
            require(NumL_a(a, 1, v) == T1val(a, v),
                    "G1: T1 closed form fails at a=%d v=%d" % (a, v))
            n += 1
    # T2 product form as a per-a polynomial identity in v:
    # both sides have degree <= a in v; a+1 points prove it per a.
    nform = 0
    for a in range(6, 41):
        for v in range(0, a + 1):
            require(NumL_a(a, 2, v) == W2(a, v) * Q2(a, v),
                    "G1: T2 product form fails at a=%d v=%d" % (a, v))
            nform += 1
    # Q_2 root position (K8406 T2-ROOT): unique root v_0 < (a-1)/2.
    nroot = 0
    for a in range(6, 201):
        v0 = Fraction(a * a - 5 * a - 2, 6 * (a - 5))
        require(v0 < Fraction(a - 1, 2), "G1: Q2 root position at a=%d" % a)
        nroot += 1
    stats["g1_reg"] = {"checks": n, "t2_form_checks": nform,
                       "q2_root_checks": nroot, "status": "PASS"}


def g2_band(stats):
    n = 0
    nterm = 0
    for a in range(6, 41):
        for v in range(0, (a - 3) // 2 + 1):
            d = diff(2, 0, a, v)
            require(d == 0, "G2: band d_2 nonzero at a=%d v=%d" % (a, v))
            require(NumL_a(a, 0, v) == 0 and NumL_a(a, 1, v) == 0,
                    "G2: band NumL(0)/NumL(1) nonzero at a=%d v=%d" % (a, v))
            require(d == NumL_a(a, 2, v),
                    "G2: band d_2 != NumL(2) at a=%d v=%d" % (a, v))
            for term in NumL_terms(a, 2, v):
                require(term == 0,
                        "G2: band summand nonzero at a=%d v=%d" % (a, v))
                nterm += 1
            n += 1
    stats["g2_band"] = {"checks": n, "summand_checks": nterm, "status": "PASS"}


def g3_mid(stats):
    n = 0
    for a in range(6, 41):
        for v in range((a - 3) // 2 + 1, a - 1):
            require(NumL_a(a, 1, v) == 0,
                    "G3: NumL(1) nonzero at a=%d v=%d" % (a, v))
            d = diff(2, 0, a, v)
            require(d == NumL_a(a, 2, v),
                    "G3: d_2 != NumL(2) at a=%d v=%d" % (a, v))
            require(d > 0, "G3: mid d_2 non-positive at a=%d v=%d" % (a, v))
            n += 1
    stats["g3_mid"] = {"checks": n, "status": "PASS"}


def g4_tail(stats):
    n = 0
    for a in range(6, 41):
        slope = (a - 5) * (12 * 2 ** (a - 2) - 6)
        for v in range(a - 1, 121):
            N2 = W2(a, v) * Q2(a, v)
            N1 = 3 * (a - 5) * prodr(v - m for m in range(0, a - 1))
            require(NumL_a(a, 2, v) == N2,
                    "G4: NumL(2) form fails at a=%d v=%d" % (a, v))
            require(NumL_a(a, 1, v) == N1,
                    "G4: NumL(1) form fails at a=%d v=%d" % (a, v))
            require(Q2(a, v) > 0, "G4: Q2 nonpos at a=%d v=%d" % (a, v))
            prod = prodr(v - m for m in range(0, a - 2))
            # pairing mechanism, per factor: (2v-m) - 2(v-m) == m >= 0
            # and v-m > 0, so prod(2v-m) >= 2^{a-2} prod(v-m).
            for m in range(0, a - 2):
                require((2 * v - m) - 2 * (v - m) == m,
                        "G4: pairing factor identity fails at a=%d v=%d m=%d"
                        % (a, v, m))
                require(v - m > 0,
                        "G4: pairing factor non-positive at a=%d v=%d m=%d"
                        % (a, v, m))
            require(W2(a, v) >= 2 ** (a - 2) * prod,
                    "G4: pairing fails at a=%d v=%d" % (a, v))
            B = 2 ** (a - 2) * Q2(a, v) - 6 * (a - 5) * (v - a + 2)
            d = diff(2, 0, a, v)
            require(d >= prod * B,
                    "G4: bound fails at a=%d v=%d" % (a, v))
            require(B > 0, "G4: B nonpos at a=%d v=%d" % (a, v))
            require(d > 0, "G4: tail d_2 non-positive at a=%d v=%d" % (a, v))
            n += 1
        # B linear in v with the pinned slope (two-point check per a).
        b1 = 2 ** (a - 2) * Q2(a, a) - 6 * (a - 5) * (a - a + 2)
        b2 = 2 ** (a - 2) * Q2(a, a + 7) - 6 * (a - 5) * (a + 7 - a + 2)
        require(b2 - b1 == 7 * slope, "G4: B slope fails at a=%d" % a)
        # B(a-1) form and positivity.
        Ba1 = 2 ** (a - 2) * 2 * (5 * a * a - 31 * a + 32) - 6 * (a - 5)
        require(2 ** (a - 2) * Q2(a, a - 1) - 6 * (a - 5) * ((a - 1) - a + 2) == Ba1,
                "G4: B(a-1) form fails at a=%d" % a)
        require(Ba1 > 0, "G4: B(a-1) nonpos at a=%d" % a)
    # hand-argument pins: 5a^2-31a+32 >= 26 and increasing on a >= 6;
    # B(a-1) > 0 for a in [6,300].
    nq = 0
    for a in range(6, 301):
        q = 5 * a * a - 31 * a + 32
        require(q >= 26, "G4: quadratic pin fails at a=%d" % a)
        if a > 6:
            require(q > 5 * (a - 1) ** 2 - 31 * (a - 1) + 32,
                    "G4: quadratic monotonicity fails at a=%d" % a)
        Ba1 = 2 ** (a - 2) * 2 * q - 6 * (a - 5)
        require(Ba1 > 0, "G4: B(a-1) nonpos (pin) at a=%d" % a)
        nq += 1
    stats["g4_tail"] = {"checks": n, "pin_checks": nq, "status": "PASS"}


def g5_census(stats):
    n = 0
    zeros = 0
    for a in range(6, 31):
        for v in range(0, 51):
            d = diff(2, 0, a, v)
            inband = v <= (a - 3) // 2
            if inband:
                require(d == 0, "G5: band nonzero at a=%d v=%d" % (a, v))
                zeros += 1
            else:
                require(d > 0, "G5: outside nonpos at a=%d v=%d" % (a, v))
            n += 1
    for a in (50, 100):
        for v in range(0, 51):
            d = diff(2, 0, a, v)
            inband = v <= (a - 3) // 2
            if inband:
                require(d == 0, "G5: sparse band nonzero at a=%d v=%d" % (a, v))
                zeros += 1
            else:
                require(d > 0, "G5: sparse outside nonpos at a=%d v=%d" % (a, v))
            n += 1
    stats["g5_census"] = {"checks": n, "band_zeros": zeros,
                          "grid": "a in [6,30] and {50,100} x v in [0,50]",
                          "status": "PASS"}


def g6_dkx(stats):
    # DK-ZEROS cross-tie (K8406): d_k(0) = 0 for v <= (a-1-k)//k.
    n = 0
    for k in (1, 2, 3):
        for a in range(6, 31):
            for v in range(0, (a - 1 - k) // k + 1):
                require(diff(k, 0, a, v) == 0,
                        "G6: DK-ZEROS fails at k=%d a=%d v=%d" % (k, a, v))
                n += 1
    stats["g6_dkx"] = {"checks": n, "status": "PASS"}


def main():
    stats = {"theorem": "T2-EXACT",
             "statement": ("for all integers a >= 6, v >= 0: d_2(0)|(a,v) = 0 "
                           "iff 0 <= v <= (a-3)//2; strictly positive outside"),
             "regimes": {"band": "v <= (a-3)//2: six-summand vanishing (DK-ZEROS k=2)",
                         "mid": "band < v <= a-2: d_2 = NumL(2) > 0 (K8406 T2-THRESHOLD)",
                         "tail": "v >= a-1: pairing bound with B(v) > 0 (new)"},
             "engine": "identical to K8400..K8406 kit engine",
             }
    gates = [g1_reg, g2_band, g3_mid, g4_tail, g5_census, g6_dkx]
    for g in gates:
        g(stats)
    stats["status"] = "ALL PASS"
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       "output", "t2exact_verification.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        json.dump(stats, f, indent=2, sort_keys=True)
        f.write("\n")
    print("ALL PASS: %d gates, output %s" % (len(gates), out))


if __name__ == "__main__":
    main()
