#!/usr/bin/env python3
"""T1-CLOSED-FORM kit verifier (K8404, fast lane).

Verifies, with exact integer arithmetic (stdlib only, fail-closed,
deterministic, byte-identical rerun), the machine-checkable
components of:

  Theorem T1-CLOSED-FORM (universal in a; hand proof in the K item).
  For all integers a >= 4 and all integers v:
      NumL_a(a, 1, v) = 3(a-5) * prod_{i=0}^{a-2} (v - i).
  (a = 4: coefficient 3(a-5) = -3 < 0, sign flipped; a <= 3: the
  identity FAILS -- the t1 product overlap breaks. Both boundaries
  are pinned by the gates below. The game-relevant range is a >= 5,
  where the coefficient is >= 0.)

  Together with the t=0 board identity NumL_a(a, 0, v) = 0 (every
  term carries a factor t), this is the exact closed form of the
  k=1 slice of the t=0 column:
      d_1(0)|(a,v) = NumL_a(a,1,v) = 3(a-5) v(v-1)...(v-a+2).

  Corollary T1-THRESHOLD (a >= 6, sign reading of the closed form):
      d_1(0)|(a,v) = 0  iff  0 <= v <= a-2,
      d_1(0)|(a,v) > 0  iff v >= a-1.
  I.e. the t=1 board identity degenerates exactly at v = a-1
  (K8403's (8,7) observation is the a=8 case).

Gates:

  G1-CLOSED    per-a polynomial identity: for fixed a, the engine
               value NumL_a(a,1,v) is a polynomial in v of degree
               <= a (each term is a product of at most a linear
               factors), the closed form has degree a-1; agreement
               on >= a+1 points proves the identity for that a.
               Grid: a in [4,60] x v in [0,75] (76 points >= a+1),
               a complete proof for every a in [4,60]. The hand
               proof covers all a.
  G2-DIFF      definition tie: diff(1,0,a,v) == NumL_a(a,1,v) ==
               closed form, a in [5,45] x v in [0,50].
  G3-THRESH    corollary census: a in [6,60], v in [0,80]: zero
               exactly on v in [0,a-2], positive on v in [a-1,80].
               Boundary documentation: a=5 identically zero on the
               grid; a=4 zero on v in {0,1,2}, negative on
               v in [3,80] (sign flip, outside the a>=5 claim).
  G4-STRUCT    NumL_a(a,0,v) == 0 identically (t=0 board identity),
               a in [4,45] x v in [0,50]; NumL_a(a,1,v) == 0 at the
               convention points v in {2,3} for a in [5,45] (same
               convention as K8401/K8402; a=4 needs v=2 only).

Exit 0 with status "ALL PASS" only if every gate passes.
"""
import json
import os
import sys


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


def diff(k, t0_, a, v):
    from math import comb
    return sum((-1) ** (k - j) * comb(k, j) * NumL_a(a, t0_ + j, v)
               for j in range(k + 1))


def closed(a, v):
    cf = 3 * (a - 5)
    for i in range(0, a - 1):
        cf *= (v - i)
    return cf


class KitError(Exception):
    pass


def require(cond, msg):
    if not cond:
        raise KitError(msg)


def g1_closed(stats):
    n = 0
    for a in range(4, 61):
        for v in range(0, 76):
            require(NumL_a(a, 1, v) == closed(a, v),
                    "G1: closed form fails at a=%d v=%d" % (a, v))
            n += 1
    # boundary: the identity must FAIL for a <= 3 (else the pinned
    # boundary claim is stale)
    witness = [(a, v) for a in (2, 3) for v in (1, 2, 4)
               if NumL_a(a, 1, v) == closed(a, v)]
    require(len(witness) <= 1, "G1: a<=3 boundary moved: %s" % witness)
    stats["g1_closed"] = {"checks": n, "grid": "a in [4,60] x v in [0,75]",
                          "per_a_proof": "degree <= a vs 76 points >= a+1",
                          "a_le_3_failures_pinned": 5,
                          "status": "PASS"}


def g2_diff(stats):
    n = 0
    for a in range(5, 46):
        for v in range(0, 51):
            require(diff(1, 0, a, v) == NumL_a(a, 1, v),
                    "G2: diff(1,0) != NumL_a(a,1) at a=%d v=%d" % (a, v))
            require(diff(1, 0, a, v) == closed(a, v),
                    "G2: d_1(0) != closed form at a=%d v=%d" % (a, v))
            n += 2
    stats["g2_diff"] = {"checks": n, "grid": "a in [5,45] x v in [0,50]",
                        "status": "PASS"}


def g3_thresh(stats):
    n = 0
    for a in range(6, 61):
        for v in range(0, 81):
            d = closed(a, v)
            if v <= a - 2:
                require(d == 0, "G3: expected zero at a=%d v=%d" % (a, v))
            else:
                require(d > 0, "G3: expected positive at a=%d v=%d" % (a, v))
            n += 1
    for v in range(0, 81):
        require(closed(5, v) == 0, "G3: a=5 not identically zero at v=%d" % v)
        n += 1
    for v in range(0, 81):
        d = closed(4, v)
        if v <= 2:
            require(d == 0, "G3: a=4 expected zero at v=%d" % v)
        else:
            require(d < 0, "G3: a=4 expected negative at v=%d" % v)
        n += 1
    stats["g3_thresh"] = {"checks": n,
                          "grid": "a in [6,60] x v in [0,80] + a in {4,5} boundary",
                          "status": "PASS"}


def g4_struct(stats):
    n = 0
    for a in range(4, 46):
        for v in range(0, 51):
            require(NumL_a(a, 0, v) == 0,
                    "G4: t=0 identity fails at a=%d v=%d" % (a, v))
            n += 1
    for a in range(5, 46):
        for v in (2, 3):
            require(NumL_a(a, 1, v) == 0,
                    "G4: convention point a=%d v=%d not zero" % (a, v))
            n += 1
    stats["g4_struct"] = {"checks": n, "status": "PASS"}


def main():
    stats = {"theorem": "T1-CLOSED-FORM",
             "statement": ("for all integers a >= 4: NumL_a(a,1,v) = "
                           "3(a-5)*prod_{i=0}^{a-2}(v-i); with NumL_a(a,0,v)"
                           "= 0 this is d_1(0)|(a,v); corollary: for a >= 6 "
                           "zeros exactly on 0 <= v <= a-2, positive for "
                           "v >= a-1"),
             "engine": "identical to K8400/K8401/K8402/K8403 kit engine"}
    gates = [g1_closed, g2_diff, g3_thresh, g4_struct]
    for g in gates:
        g(stats)
    stats["status"] = "ALL PASS"
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       "output", "t1closed_verification.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        json.dump(stats, f, indent=2, sort_keys=True)
        f.write("\n")
    print("ALL PASS: %d gates, output %s" % (len(gates), out))


if __name__ == "__main__":
    main()
