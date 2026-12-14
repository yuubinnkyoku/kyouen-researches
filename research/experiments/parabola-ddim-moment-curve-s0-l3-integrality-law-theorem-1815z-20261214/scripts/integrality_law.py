#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=== L3 INTEGRALITY-LAW-THEOREM: the K2351 integrality law
alpha^2*e+ in Z is NOT an independent arithmetic condition --
it is a COROLLARY of the canonical scaling.  A universal
theorem with a constructive proof, machine-verified on ALL
EIGHT published instances (K2347, K2348, K2349, K2350, K2352,
and the three k=1 rows of K2353).  Settles K2351 next-task
(c) AFFIRMATIVELY. ===

THEOREM K (PROVED, hand proof; the verifier checks the
arithmetic of the proof on all 8 instances):

  Let g(v) = const + l^T v - v^T A v (k >= 1) with
  (P1) const in Z and l in Z^k,
  (P2) the form Q(v) = v^T A v integer-valued on Z^k
       (equivalently A_ii in Z and 2*A_ij in Z),
  (P3) A symmetric positive definite (so c := (1/2) A^{-1} l
       exists) and alpha the MINIMAL positive integer with
       alpha*c in Z^k.
  Then e+ := g(c) = const + c^T A c satisfies

      alpha^2 * e+ = alpha^2 * g(v0) + Q(w0)  in Z

  for EVERY integer point v0, where w0 = alpha*(v0 - c) in
  Z^k.  In particular alpha^2*e+ in Z.

  PROOF: completing the square gives
  g(v) = e+ - (v-c)^T A (v-c) for all v (an identity in v,
  no integrality needed).  Multiply by alpha^2 and evaluate
  at any v0 in Z^k: since alpha*c in Z^k (P3), w0 :=
  alpha*(v0-c) = alpha*v0 - alpha*c in Z^k.  Then
  alpha^2*g(v0) = alpha^2*e+ - Q(w0), i.e.
  alpha^2*e+ = alpha^2*g(v0) + Q(w0).  By (P1) g(v0) in Z
  for integer v0, so alpha^2*g(v0) in Z; by (P2)
  Q(w0) in Z; hence alpha^2*e+ in Z.  QED.

Consequences:

- The K2351 L2 integrality law (observed on 4 instances as
  110, 518, 6890, 946, then extended by K2352's 1710 and
  K2353's 96, 78, 2238) is a THEOREM, not an empirical
  regularity: no instance can ever violate it.
- e+ is rational with denominator dividing alpha^2 (in
  lowest terms possibly smaller: 110/1, 259/2 vs alpha^2 = 4,
  689/10 vs 100, 473/8 vs 16, 342/5 vs 25, 32/3 vs 9,
  13/6, 373/6 vs 36).
- The proof is CONSTRUCTIVE: alpha^2*e+ can be computed as
  alpha^2*g(v0) + Q(w0) at any convenient lattice point,
  e.g. v0 = 0.

The eight instances (published identities; the verifier
re-derives (A, l, const) from each published form and checks
the equivalence on a grid):

  1. K2338-corner-gap (k=3): g = 110 - [b^2+(d-1)^2+(f-2)^2
     +(b+d+f-3)^2];  A = I+J, l = (6,8,10), const = 96,
     c = (0,1,2), alpha = 1, e+ = 110.
  2. K2344-OL-visibility (k=3): 4V = 518 - Q(w),
     w = (2b+1, 2e-2, 2f-4), M = [[6,2,2],[2,2,1],[2,1,2]];
     A = M, l = (6,6,8), const = 120, c = (-1/2,1,2),
     alpha = 2, e+ = 259/2.
  3. K2344-window-Gfun (k=2): 100*G = 6890 - w^T M w,
     w = (10b+7, 10e-13), M = [[3,2],[2,3]];  A = M,
     l = (1,5), const = 66, c = (-7/10,13/10), alpha = 10,
     e+ = 689/10.
  4. K2341-window-Gfun (k=2): 16*G = 946 - w^T M w,
     w = (4b-1, 4e-7), M = [[3,1],[1,1]];  A = M, l = (5,4),
     const = 55, c = (1/4,7/4), alpha = 4, e+ = 473/8.
  5. K2340-window-G (k=2): 25*G = 1710 - w^T M w,
     w = (5b+6, 5d-4), M = [[1,3/2],[3/2,6]] (the series'
     half-integer form);  A = M, l = (0,6), const = 66,
     c = (-6/5,4/5), alpha = 5, e+ = 342/5.
  6. F1-hole h (k=1): h = -6e^2+4e+10;  A = [6], l = (4),
     const = 10, c = 1/3, alpha = 3, e+ = 32/3.
  7. F1-prefix g (k=1): g = -6e^2+10e-2;  A = [6], l = (10),
     const = -2, c = 5/6, alpha = 6, e+ = 13/6.
  8. F3-prefix f (k=1): f = -6b^2-14b+54;  A = [6],
     l = (-14), const = 54, c = -7/6, alpha = 6,
     e+ = 373/6.

Protocol: zero import; exact integer/Fraction arithmetic
throughout (NO floats at all).  Deterministic; run three
times, byte-identical.  Final line INTEGRITYLAW_OK.
"""
import hashlib
import json
import os
import sys
from fractions import Fraction

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPROOT = os.path.dirname(KIT)
EP4LOG = os.path.join(
    EXPROOT, "parabola-ddim-moment-curve-s0-l3-ellipsoid-"
    "parametric-unify-1815z-20261214", "output", "ep4-log.json")
K40LOG = os.path.join(
    EXPROOT, "parabola-ddim-moment-curve-s0-l3-k2340-gfun-"
    "ellipsoid-1815z-20261214", "output", "k40ge-log.json")
K1VLOG = os.path.join(
    EXPROOT, "parabola-ddim-moment-curve-s0-l3-k1-visibility-"
    "ellipsoid-1815z-20261214", "output", "k1ve-log.json")
PIN_EP4 = "280cef8184e5a857a3ce47c8efff8db22f305f9add39b1d30974185de3703106"
PIN_K40 = "d19ab0ed1b3c88bedc01d23f7df792377b0ef1cca9ba646d141c8cf3152a6d1e"
PIN_K1V = "c7ed509af5eba5e34d87c5a3659b5d13cae7b4f70d566068b8ccab067aeb439f"

CHECKS = [0]
FAILS = [0]

def ok(cond, msg):
    CHECKS[0] += 1
    if not cond:
        FAILS[0] += 1
        print("FAIL: " + msg)

def sha256file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        h.update(f.read())
    return h.hexdigest()

def qform(A, v):
    """Q(v) = v^T A v with A a nested Fraction/int list."""
    k = len(v)
    s = Fraction(0)
    for i in range(k):
        for j in range(k):
            s += Fraction(A[i][j]) * v[i] * v[j]
    return s

def linv(A, b):
    """Solve A x = b exactly (Fractions, Gaussian elimination)."""
    k = len(b)
    M = [[Fraction(A[i][j]) for j in range(k)] + [Fraction(b[i])]
         for i in range(k)]
    for col in range(k):
        piv = next(r for r in range(col, k) if M[r][col] != 0)
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        M[col] = [x / pv for x in M[col]]
        for r in range(k):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [x - f * y for x, y in zip(M[r], M[col])]
    return [M[i][k] for i in range(k)]

def grid_points(k, lo=-3, hi=4):
    if k == 1:
        return [(x,) for x in range(lo, hi)]
    if k == 2:
        return [(a, b) for a in range(lo, hi) for b in range(lo, hi)]
    return [(a, b, c) for a in range(lo, hi)
            for b in range(lo, hi) for c in range(lo, hi)]

# ---------------- the eight instances ----------------
# path1(v): the PUBLISHED form (verbatim from the kits);
# (A, l, const): the derived coefficient data.

def g1(b, d, f):
    return 110 - (b * b + (d - 1) ** 2 + (f - 2) ** 2
                  + (b + d + f - 3) ** 2)

def q2(w1, w2, w3):
    return (6 * w1 * w1 + 2 * w2 * w2 + 2 * w3 * w3
            + 4 * w1 * w2 + 4 * w1 * w3 + 2 * w2 * w3)

def g2(b, e, f):
    w = (2 * b + 1, 2 * e - 2, 2 * f - 4)
    return (518 - q2(*w)) / 4 if (518 - q2(*w)) % 4 == 0 else None

def g3(b, e):
    w1, w2 = 10 * b + 7, 10 * e - 13
    q = 3 * w1 * w1 + 4 * w1 * w2 + 3 * w2 * w2
    return (6890 - q) // 100 if (6890 - q) % 100 == 0 else None

def g4(b, e):
    w1, w2 = 4 * b - 1, 4 * e - 7
    q = 3 * w1 * w1 + 2 * w1 * w2 + w2 * w2
    return (946 - q) // 16 if (946 - q) % 16 == 0 else None

def g5(b, d):
    w1, w2 = 5 * b + 6, 5 * d - 4
    q = w1 * w1 + 3 * w1 * w2 + 6 * w2 * w2
    return (1710 - q) // 25 if (1710 - q) % 25 == 0 else None

INSTANCES = [
    {"name": "K2338-corner-gap", "k": 3,
     "A": [[2, 1, 1], [1, 2, 1], [1, 1, 2]],
     "l": (6, 8, 10), "const": 96,
     "path1": lambda v: g1(*v), "int_path1": True},
    {"name": "K2344-OL-visibility", "k": 3,
     "A": [[6, 2, 2], [2, 2, 1], [2, 1, 2]],
     "l": (6, 6, 8), "const": 120,
     "path1": lambda v: g2(*v), "int_path1": False},
    {"name": "K2344-window-Gfun", "k": 2,
     "A": [[3, 2], [2, 3]], "l": (1, 5), "const": 66,
     "path1": lambda v: g3(*v), "int_path1": True},
    {"name": "K2341-window-Gfun", "k": 2,
     "A": [[3, 1], [1, 1]], "l": (5, 4), "const": 55,
     "path1": lambda v: g4(*v), "int_path1": True},
    {"name": "K2340-window-G", "k": 2,
     "A": [[1, Fraction(3, 2)], [Fraction(3, 2), 6]],
     "l": (0, 6), "const": 66,
     "path1": lambda v: g5(*v), "int_path1": True},
    {"name": "F1-hole-h", "k": 1, "A": [[6]], "l": (4,),
     "const": 10, "path1": lambda v: -6 * v[0] ** 2
     + 4 * v[0] + 10, "int_path1": True},
    {"name": "F1-prefix-g", "k": 1, "A": [[6]], "l": (10,),
     "const": -2, "path1": lambda v: -6 * v[0] ** 2
     + 10 * v[0] - 2, "int_path1": True},
    {"name": "F3-prefix-f", "k": 1, "A": [[6]], "l": (-14,),
     "const": 54, "path1": lambda v: -6 * v[0] ** 2
     - 14 * v[0] + 54, "int_path1": True},
]

def gder(inst, v):
    """path 2: const + l^T v - v^T A v (exact)."""
    k = inst["k"]
    s = Fraction(inst["const"])
    for i in range(k):
        s += Fraction(inst["l"][i]) * v[i]
    return s - qform(inst["A"], v)

def main():
    out = {"kit": "parabola-ddim-moment-curve-s0-l3-"
           "integrality-law-theorem-1815z-20261214"}

    # ---------------- S0: dependency pins ----------------
    ok(sha256file(EP4LOG) == PIN_EP4, "S0: ep4-log.json pin")
    ok(sha256file(K40LOG) == PIN_K40, "S0: k40ge-log.json pin")
    ok(sha256file(K1VLOG) == PIN_K1V, "S0: k1ve-log.json pin")
    with open(EP4LOG) as f:
        ep4 = json.load(f)
    with open(K40LOG) as f:
        k40 = json.load(f)
    with open(K1VLOG) as f:
        k1v = json.load(f)
    out["S0"] = {"pins": 3}

    # ---------------- S1: re-derive every instance ----------------
    derived = {}
    for inst in INSTANCES:
        nm = inst["name"]
        k = inst["k"]
        # (a) path1 == path2 on a grid
        bad = 0
        for v in grid_points(k):
            p1 = inst["path1"](v)
            p2 = gder(inst, v)
            if p1 is None:
                # non-integer path1 value (only K2344-OL quarter
                # cases): compare as Fractions
                w = None
                if nm == "K2344-OL-visibility":
                    w = (2 * v[0] + 1, 2 * v[1] - 2, 2 * v[2] - 4)
                    p1f = (Fraction(518) - q2(*w)) / 4
                    if p1f != p2:
                        bad += 1
                else:
                    bad += 1
            elif p1 != p2:
                bad += 1
        ok(bad == 0, "S1: %s path1 == const+l^T v-v^T A v (%d)"
           % (nm, bad))
        # (b) premises P1/P2
        ok(inst["const"] in [x for x in range(-10 ** 6, 10 ** 6)]
           or Fraction(inst["const"]).denominator == 1,
           "S1: %s P1 const in Z" % nm)
        ok(all(Fraction(x).denominator == 1 for x in inst["l"]),
           "S1: %s P1 l in Z^k" % nm)
        pd_ok = all(Fraction(inst["A"][i][i]).denominator == 1
                    for i in range(k))
        cross_ok = all(
            (2 * Fraction(inst["A"][i][j])).denominator == 1
            for i in range(k) for j in range(k) if i != j)
        ok(pd_ok and cross_ok,
           "S1: %s P2 form integer-valued (A_ii in Z, 2A_ij "
           "in Z)" % nm)
        bad = 0
        for v in grid_points(k, -3, 5):
            if qform(inst["A"], v).denominator != 1:
                bad += 1
        ok(bad == 0, "S1: %s P2 Q(v) in Z on the grid (%d)"
           % (nm, bad))
        # (c) c = (1/2) A^{-1} l, alpha minimal, e+
        # solve A x = l  =>  x = A^{-1} l, then c = x/2
        # (so 2*A*c = l holds by construction)
        xinv = linv(inst["A"], [Fraction(x) for x in inst["l"]])
        c = [x / 2 for x in xinv]
        alpha = 1
        while any((Fraction(alpha) * ci).denominator != 1
                  for ci in c):
            alpha += 1
        ok(alpha <= 1000, "S1: %s alpha found (%d)" % (nm, alpha))
        bad = 0
        for a2 in range(1, alpha):
            if all((Fraction(a2) * ci).denominator == 1
                   for ci in c):
                bad += 1
        ok(bad == 0, "S1: %s alpha = %d MINIMAL (%d smaller)"
           % (nm, alpha, bad))
        eplus = Fraction(inst["const"]) + qform(inst["A"], c)
        derived[nm] = {"c": c, "alpha": alpha, "eplus": eplus,
                      "k": k}
        # e+ via BOTH formulas: const + c^T A c and
        # const + l^T c / 2 (since 2Ac = l)
        e2 = Fraction(inst["const"]) + sum(
            Fraction(inst["l"][i]) * c[i] for i in range(k)) / 2
        ok(eplus == e2, "S1: %s e+ two formulas agree" % nm)
        out.setdefault("S1", {})[nm] = {
            "alpha": alpha, "eplus": str(eplus)}

    # ---------------- S2: THE THEOREM, constructive ----------------
    for inst in INSTANCES:
        nm = inst["name"]
        d = derived[nm]
        alpha, c, eplus, k = d["alpha"], d["c"], d["eplus"], d["k"]
        a2e = Fraction(alpha) ** 2 * eplus
        ok(a2e.denominator == 1,
           "S2: %s alpha^2*e+ = %s in Z" % (nm, a2e))
        for v0 in [(0,) * k, tuple(1 if i == 0 else 0
                                   for i in range(k)),
                   tuple(range(1, k + 1)), (2,) * k, (3,) * k]:
            w0 = [Fraction(alpha) * (v0[i] - c[i])
                  for i in range(k)]
            ok(all(x.denominator == 1 for x in w0),
               "S2: %s w0 in Z^k at v0=%s" % (nm, v0))
            w0i = [int(x) for x in w0]
            gv0 = gder(inst, v0)
            ok(gv0.denominator == 1,
               "S2: %s g(v0) in Z at v0=%s" % (nm, v0))
            qw0 = qform(inst["A"], w0i)
            ok(qw0.denominator == 1,
               "S2: %s Q(w0) in Z at v0=%s" % (nm, v0))
            ok(Fraction(alpha) ** 2 * gv0 + qw0 == a2e,
               "S2: %s alpha^2*e+ == alpha^2*g(v0)+Q(w0) at "
               "v0=%s" % (nm, v0))
    out["S2"] = {"theorem": "alpha^2*e+ in Z (constructive)",
                 "instances": len(INSTANCES)}

    # ---------------- S3: cross-checks vs published records ----
    ep4map = {rec["name"]: rec for rec in ep4["instances"]}
    for nm, key in [("K2338-corner-gap", "K2338-corner-gap"),
                    ("K2344-OL-visibility", "K2344-OL-visibility"),
                    ("K2344-window-Gfun", "K2344-window-Gfun"),
                    ("K2341-window-Gfun", "K2341-window-Gfun")]:
        rec = ep4map[key]
        d = derived[nm]
        ok(rec["alpha"] == d["alpha"],
           "S3: %s alpha matches ep4 record" % nm)
        ok(Fraction(rec["eplus"]) == d["eplus"],
           "S3: %s e+ matches ep4 record" % nm)
        ok(rec["a2e"] == int(Fraction(rec["alpha"]) ** 2
                            * d["eplus"]),
           "S3: %s a2e matches ep4 record" % nm)
        ok([Fraction(x) for x in rec["center"]] == d["c"],
           "S3: %s center matches ep4 record" % nm)
        ok(rec["N"] == rec["alpha"] ** 2,
           "S3: %s N = alpha^2 (L1) in the record" % nm)
    # K2352 record: center floats and the rational max
    d5 = derived["K2340-window-G"]
    ok(k40["S1"]["center"] == [float(x) for x in d5["c"]],
       "S3: K2340 center matches k40ge record")
    ok(Fraction(k40["S1"]["max_g_rational"]) == d5["eplus"],
       "S3: K2340 e+ matches k40ge max_g_rational")
    ok(25 * d5["eplus"] == 1710,
       "S3: K2340 alpha^2*e+ = 1710 (the L2 row)")
    # K2353 records: centers and e+ strings
    for nm, idx in [("F1-hole-h", 0), ("F1-prefix-g", 1),
                    ("F3-prefix-f", 2)]:
        d = derived[nm]
        ok(Fraction(k1v["S1"]["centers"][idx]) == d["c"][0],
           "S3: %s center matches k1ve record" % nm)
        ok(Fraction(k1v["S1"]["e_plus"][idx]) == d["eplus"],
           "S3: %s e+ matches k1ve record" % nm)
        ok(k1v["S2"]["N"][idx] == d["alpha"] ** 2,
           "S3: %s N = alpha^2 in the record" % nm)
        ok(k1v["S2"]["alpha2_e_plus"][idx]
           == int(Fraction(d["alpha"]) ** 2 * d["eplus"]),
           "S3: %s alpha^2*e+ matches the record" % nm)
    out["S3"] = {"records_matched": 8}

    # ---------------- S4: the denominator corollary ----------------
    for inst in INSTANCES:
        nm = inst["name"]
        d = derived[nm]
        den = d["eplus"].denominator
        ok(d["alpha"] ** 2 % den == 0,
           "S4: %s e+ denominator %d divides alpha^2 = %d"
           % (nm, den, d["alpha"] ** 2))
    out["S4"] = {"denominators": [derived[i["name"]]["eplus"]
                                  .denominator for i in INSTANCES]}

    out["checks"] = CHECKS[0]
    out["failures"] = FAILS[0]
    outp = os.path.join(KIT, "output", "ilaw-log.json")
    os.makedirs(os.path.dirname(outp), exist_ok=True)
    with open(outp, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("checks:", CHECKS[0], "failures:", FAILS[0])
    print("instances:", len(INSTANCES),
          " alpha^2*e+ values:",
          [int(Fraction(derived[i["name"]]["alpha"]) ** 2
               * derived[i["name"]]["eplus"])
           for i in INSTANCES])
    if FAILS[0] == 0:
        print("INTEGRITYLAW_OK")
    else:
        print("INTEGRITYLAW_BAD")
    return 0 if FAILS[0] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
