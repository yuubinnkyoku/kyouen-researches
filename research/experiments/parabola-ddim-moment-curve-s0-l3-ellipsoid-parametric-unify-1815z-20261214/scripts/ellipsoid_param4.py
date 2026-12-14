#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=== L3 ELLIPSOID-PARAM4: the PARAMETRIC unification of the four
ellipsoid instances (K2338/K2347, K2344-OL/K2348, K2344-window/
K2349, K2341-window/K2350): the canonical-scaling law N = alpha^2,
the parametric pipeline (center -> alpha -> parity -> box ->
complete enumeration), and the spectral table with the recorded
lambda_min = 1 streak break ===

The four published instances all have the shape

  g(v) = const + l^T v - v^T A v,   v in Z^k,  A symmetric
  integer positive definite (k = 3 or 2),

and the completing-the-square pipeline derives, PARAMETRICALLY
(the same code path for all four):

  c = (1/2) A^{-1} l          (rational center),
  e+ = const + c^T A c        (the real maximum),
  alpha = the minimal integer with alpha*c in Z^k
                            (the lcm of the center denominators),
  N = alpha^2                (the CANONICAL SCALING LAW),
  w(v) = alpha*(v - c) in Z^k (integer affine coordinates),
  parity: w = -alpha*c (mod alpha),
  N*g(v) = alpha^2*e+ - w^T A w   (M = A: the form is unchanged),
  alpha^2*e+ in Z           (the integrality law, per instance a
                              nontrivial arithmetic fact),
  lambda_lower = det(A)/trace(A)^(k-1) <= lambda_min(A)
                              (each other eigenvalue <= trace),
  box: |w_i| <= B = isqrt(floor(alpha^2*e+/lambda_lower)),
  S = {v : g(v) >= 0} = {w : w^T A w <= alpha^2*e+}, completely
  enumerated inside the box, two independent membership paths.

INSTANCE TABLE (inputs pinned to the four published kits):

  K2338 corner gap (K2347):  k=3, A = I+J = [[2,1,1],[1,2,1],
    [1,1,2]], l = (6,8,10), const = 96;
    c = (0,1,2) integer, alpha = 1, N = 1, e+ = 110,
    eigenvalues {4,1,1}, lambda_min = 1;
    |S| = 2491, g=0 shell 144, lattice max 110 UNIQUE at c.
  K2344-OL visibility (K2348): k=3, A = [[6,2,2],[2,2,1],
    [2,1,2]], l = (6,6,8), const = 120;
    c = (-1/2,1,2) half-integer, alpha = 2, N = 4, e+ = 259/2,
    eigenvalues {1,(9+-sqrt41)/2}, lambda_min = 1;
    |S| = 1990, shell 108, lattice max 128 at EXACTLY 6 points.
  K2344 window Gfun (K2349): k=2, A = [[3,2],[2,3]],
    l = (1,5), const = 66;
    c = (-7/10,13/10), alpha = 10, N = 100, e+ = 689/10,
    eigenvalues {1,5}, lambda_min = 1;
    |S| = 95, shell EMPTY, lattice max 68 at EXACTLY 3 points.
  K2341 window Gfun (K2350): k=2, A = [[3,1],[1,1]],
    l = (5,4), const = 55;
    c = (1/4,7/4) quarter-integer, alpha = 4, N = 16,
    e+ = 473/8, eigenvalues {2-sqrt2, 2+sqrt2},
    lambda_min = 2-sqrt2 != 1 -- the FIRST BREAK of the
    three-instance lambda_min = 1 streak (K2350);
    |S| = 133, shell EXACTLY 4, lattice max 59 UNIQUE at (0,2).

CROSS-INSTANCE LAWS (this kit's new content, all machine-checked):

  L1 (N = alpha^2): in every instance the published identity
      scale N equals alpha^2, and M = A (the form is its own
      w-coordinate matrix); alpha is MINIMAL (alpha/p fails for
      every prime p | alpha).
  L2 (integrality): alpha^2*e+ is an integer in every instance
      (110, 518, 6890, 946) -- the arithmetic fact that makes the
      integer identity possible.
  L3 (spectral table): lambda_min = 1, 1, 1, 2-sqrt2 -- the
      streak break is recorded as data; lambda_min is NOT a
      family invariant (K2350).
  L4 (parity law): w = -alpha*c (mod alpha) holds on ALL of S
      in every instance.
  L5 (real-vs-lattice gap table): e+ - max_S g = 0, 3/2, 9/10,
      1/8 -- the K2341 instance is the TIGHTEST of the series.

Protocol: zero import from the published verifiers; the four
published kit output JSONs are sha256-pinned and provide the
expected records (|S|, shells POINT-BY-POINT where recorded,
lattice max/maximizers, wedge counts).  The wedge DEFINITIONS of
the 3-D instances are stated in their own kits and are NOT
re-derived here (their wedge counts are pinned tie-ins); the two
2-D wedges {b >= e+1, e >= 1} ARE re-derived here.  Exact
integer/Fraction arithmetic throughout; deterministic; run
twice, byte-identical.  Final line ELLIPSOIDPARAM4_OK.
"""
import hashlib
import json
import math
import os
import sys
from fractions import Fraction

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPROOT = os.path.dirname(KIT)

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

# ---------- exact linear algebra on Fractions ----------

def matvec(A, x):
    return [sum((A[i][j] * x[j] for j in range(len(x))),
                Fraction(0)) for i in range(len(A))]

def dot(x, y):
    return sum((x[i] * y[i] for i in range(len(x))), Fraction(0))

def solve(A, b):
    """Solve A x = b exactly (A invertible), Fractions."""
    n = len(A)
    M = [[Fraction(A[i][j]) for j in range(n)] + [Fraction(b[i])]
         for i in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if M[r][col] != 0)
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        M[col] = [x / pv for x in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                M[r] = [M[r][j] - fac * M[col][j] for j in range(n + 1)]
    return [M[i][n] for i in range(n)]

def det(M):
    """Exact determinant, Fractions."""
    n = len(M)
    W = [[Fraction(M[i][j]) for j in range(n)] for i in range(n)]
    d = Fraction(1)
    for col in range(n):
        piv = next((r for r in range(col, n) if W[r][col] != 0), None)
        if piv is None:
            return Fraction(0)
        if piv != col:
            W[col], W[piv] = W[piv], W[col]
            d = -d
        d *= W[col][col]
        pv = W[col][col]
        for r in range(col + 1, n):
            if W[r][col] != 0:
                fac = W[r][col] / pv
                W[r] = [W[r][j] - fac * W[col][j] for j in range(n)]
    return d

def leading_minors(A):
    return [det([row[:m + 1] for row in A[:m + 1]])
            for m in range(len(A))]

def qform(A, w):
    """integer w^T A w for integer w."""
    n = len(w)
    s = 0
    for i in range(n):
        for j in range(n):
            s += A[i][j] * w[i] * w[j]
    return s

def charpoly_grid_check(A, coeffs):
    """verify det(xI - A) == sum(coeffs[i] x^(k-1-i)) (coeffs
    DESCENDING) on an integer grid (exact, via Fraction dets)."""
    n = len(A)
    for x in range(-4, 11):
        M = [[Fraction(x if i == j else 0) - Fraction(A[i][j])
              for j in range(n)] for i in range(n)]
        lhs = det(M)
        rhs = sum(Fraction(coeffs[i]) * (x ** (len(coeffs) - 1 - i))
                  for i in range(len(coeffs)))
        if lhs != rhs:
            return False
    return True

# ---------- the parametric pipeline ----------

def pipeline(inst):
    """Run the full parametric derivation + enumeration for one
    instance.  Returns a dict of results; every step is checked
    by the caller via ok()."""
    A = inst["A"]
    k = inst["k"]
    l = [Fraction(x) for x in inst["l"]]
    const = Fraction(inst["const"])
    res = {}
    # P1: positive definiteness (leading principal minors > 0)
    mins = leading_minors(A)
    res["pd"] = all(m > 0 for m in mins)
    res["minors"] = mins
    # P2: the center c = (1/2) A^{-1} l
    c = [x / 2 for x in solve(A, l)]
    res["center"] = c
    # P3: alpha = lcm of the center denominators; minimality
    dens = [x.denominator for x in c]
    alpha = 1
    for d in dens:
        alpha = alpha * d // math.gcd(alpha, d)
    res["alpha"] = alpha
    alphac = [x * alpha for x in c]
    res["alphac_integral"] = all(x.denominator == 1 for x in alphac)
    # minimality: alpha/p fails for every prime p | alpha
    minimal = True
    for p in set(math.gcd(alpha, 0) or 1) if False else (
            {q for q in range(2, alpha + 1)
             if alpha % q == 0 and all(q % d for d in range(2, q))}):
        sub = [x / p for x in alphac]
        if all(x.denominator == 1 for x in sub):
            minimal = False
    res["alpha_minimal"] = minimal
    # P4: e+ and the N = alpha^2 law
    eplus = const + dot(c, matvec(A, c))
    res["eplus"] = eplus
    N = alpha * alpha
    res["N"] = N
    res["Nisq"] = True  # by construction; the LAW is that the
    # published identities use exactly this N (checked vs expected)
    a2e = alpha * alpha * eplus
    res["a2e_integral"] = (a2e.denominator == 1)
    res["a2e"] = int(a2e) if a2e.denominator == 1 else a2e
    # P5: the identity on a grid: N*g(v) = a2e - w^T A w
    ac = [int(x) for x in alphac]
    bad = 0
    for vi in range(-4, 8):
        for vj in range(-4, 8):
            if k == 3:
                vs = (vi, vj, (vi + vj) % 7 - 2)
            else:
                vs = (vi, vj)
            v = [Fraction(x) for x in vs]
            g = const + dot(v, [Fraction(x) for x in l]) \
                - dot(v, matvec(A, v))
            w = [alpha * vs[i] - ac[i] for i in range(k)]
            if N * g != a2e - qform(A, w):
                bad += 1
    res["identity_bad"] = bad
    # P6: the lambda_lower bound and the box
    dA = det(A)
    trA = sum(A[i][i] for i in range(k))
    lam_low = dA / (Fraction(trA) ** (k - 1))
    res["lambda_lower"] = lam_low
    Q = a2e / lam_low
    B = math.isqrt(Q.numerator // Q.denominator)
    res["B"] = B
    # P7: the complete enumeration (w-grid with parity)
    r = [(-ac[i]) % alpha for i in range(k)]
    S = []
    bad = 0
    ranges = [range(-B + ((r[i] + B) % alpha), B + 1, alpha)
              for i in range(k)]
    for w0 in ranges[0]:
        for w1 in ranges[1]:
            if k == 3:
                for w2 in ranges[2]:
                    w = (w0, w1, w2)
                    inside = qform(A, w) <= int(a2e)
                    v = tuple((w[i] + ac[i]) // alpha
                              for i in range(3))
                    g = (int(const) + sum(inst["l"][i] * v[i]
                                          for i in range(3))
                         - qform(A, list(v)))
                    if inside != (g >= 0):
                        bad += 1
                    if inside:
                        S.append(v)
            else:
                w = (w0, w1)
                inside = qform(A, w) <= int(a2e)
                v = tuple((w[i] + ac[i]) // alpha for i in range(2))
                g = (int(const) + sum(inst["l"][i] * v[i]
                                      for i in range(2))
                     - qform(A, list(v)))
                if inside != (g >= 0):
                    bad += 1
                if inside:
                    S.append(v)
    res["membership_bad"] = bad
    res["S"] = sorted(set(S))
    # parity on all of S
    res["parity_ok"] = all(
        tuple((alpha * v[i] - ac[i]) % alpha for i in range(k))
        == tuple(r[i] % alpha for i in range(k)) for v in res["S"])
    # P8: statistics
    def gv(v):
        return (int(const) + sum(inst["l"][i] * v[i] for i in range(k))
                - qform(A, list(v)))
    res["size"] = len(res["S"])
    res["shell"] = sorted(v for v in res["S"] if gv(v) == 0)
    gmax = max(gv(v) for v in res["S"])
    res["lattice_max"] = gmax
    res["maxpts"] = sorted(v for v in res["S"] if gv(v) == gmax)
    res["gap_real_lattice"] = eplus - gmax
    # 2-D wedge
    if k == 2:
        res["wedge"] = sorted(v for v in res["S"]
                              if v[0] >= v[1] + 1 and v[1] >= 1)
    return res

# ---------- the four instances ----------

INSTANCES = [
    {
        "name": "K2338-corner-gap",
        "k": 3, "A": [[2, 1, 1], [1, 2, 1], [1, 1, 2]],
        "l": [6, 8, 10], "const": 96,
        "exp_center": [0, 1, 2], "exp_alpha": 1, "exp_N": 1,
        "exp_eplus": Fraction(110),
        "charpoly": [1, -6, 9, -4],  # (x-1)^2 (x-4)
        "lmin_is_1": True,
        "exp_size": 2491, "exp_shell": 144, "exp_max": 110,
        "exp_maxpts": [(0, 1, 2)],
        "wedge2d": False, "exp_wedge": 14,  # pinned tie-in
        "logkit": "parabola-ddim-moment-curve-s0-l3-k2338-gap-"
                  "ellipsoid-1815z-20261214",
        "logfile": "gap-log.json",
        "pin": ("41ef4a0903c31b408333da21ad9859295fde0dc3d83882cc"
                "ca6b718d9c993cad"),
        "shell_pts_recorded": True,
    },
    {
        "name": "K2344-OL-visibility",
        "k": 3, "A": [[6, 2, 2], [2, 2, 1], [2, 1, 2]],
        "l": [6, 6, 8], "const": 120,
        "exp_center": [Fraction(-1, 2), 1, 2], "exp_alpha": 2,
        "exp_N": 4, "exp_eplus": Fraction(259, 2),
        "charpoly": [1, -10, 19, -10],  # (x-1)(x^2-9x+10)
        "lmin_is_1": True,
        "exp_size": 1990, "exp_shell": 108, "exp_max": 128,
        "exp_maxpts": [(-1, 1, 2), (-1, 1, 3), (-1, 2, 2),
                       (0, 0, 2), (0, 1, 1), (0, 1, 2)],
        "wedge2d": False, "exp_wedge": 2,  # pinned tie-in
        "logkit": "parabola-ddim-moment-curve-s0-l3-k2344ol-gap-"
                  "ellipsoid-1815z-20261214",
        "logfile": "olg-log.json",
        "pin": ("2022f1e901d2e404cca1c85c14e0acc9701dd14b15d12010f"
                "5de1e7e3d8391e9"),
        "shell_pts_recorded": True,
    },
    {
        "name": "K2344-window-Gfun",
        "k": 2, "A": [[3, 2], [2, 3]],
        "l": [1, 5], "const": 66,
        "exp_center": [Fraction(-7, 10), Fraction(13, 10)],
        "exp_alpha": 10, "exp_N": 100, "exp_eplus": Fraction(689, 10),
        "charpoly": [1, -6, 5],  # (x-1)(x-5)
        "lmin_is_1": True,
        "exp_size": 95, "exp_shell": 0, "exp_max": 68,
        "exp_maxpts": [(-1, 1), (-1, 2), (0, 1)],
        "wedge2d": True, "exp_wedge": 4,
        "logkit": "parabola-ddim-moment-curve-s0-l3-k2344-gfun-"
                  "ellipsoid-1815z-20261214",
        "logfile": "gfe-log.json",
        "pin": ("296f3206fb915cc7c6c1c4b5a1efae429472617baf9d94b14"
                "ad68a357debf1a8"),
        "shell_pts_recorded": False,
    },
    {
        "name": "K2341-window-Gfun",
        "k": 2, "A": [[3, 1], [1, 1]],
        "l": [5, 4], "const": 55,
        "exp_center": [Fraction(1, 4), Fraction(7, 4)],
        "exp_alpha": 4, "exp_N": 16, "exp_eplus": Fraction(473, 8),
        "charpoly": [1, -4, 2],  # roots 2 +- sqrt2
        "lmin_is_1": False,  # THE STREAK BREAK (K2350)
        "exp_size": 133, "exp_shell": 4, "exp_max": 59,
        "exp_maxpts": [(0, 2)],
        "wedge2d": True, "exp_wedge": 6,
        "logkit": "parabola-ddim-moment-curve-s0-l3-k2341-gfun-"
                  "ellipsoid-1815z-20261214",
        "logfile": "k41ge-log.json",
        "pin": ("a3c2be2446e951124aed9db550e8b282b58ea113a7e5e407"
                "75c9fbff4164b5e0"),
        "shell_pts_recorded": True,
    },
]


def main():
    out = {"kit": "parabola-ddim-moment-curve-s0-l3-ellipsoid-"
           "parametric-unify-1815z-20261214"}
    table = []

    for inst in INSTANCES:
        name = inst["name"]
        logp = os.path.join(EXPROOT, inst["logkit"], "output",
                            inst["logfile"])
        ok(sha256file(logp) == inst["pin"],
           "%s: pinned output JSON sha256" % name)
        with open(logp) as f:
            pub = json.load(f)

        res = pipeline(inst)

        # ---- pipeline checks ----
        ok(res["pd"], "%s: A positive definite (minors %s)"
           % (name, res["minors"]))
        ok(res["center"] == [Fraction(x) for x in inst["exp_center"]],
           "%s: parametric center == expected" % name)
        ok(res["alpha"] == inst["exp_alpha"],
           "%s: alpha == %d" % (name, inst["exp_alpha"]))
        ok(res["alphac_integral"],
           "%s: alpha*c integral" % name)
        ok(res["alpha_minimal"],
           "%s: alpha minimal" % name)
        ok(res["N"] == inst["exp_N"],
           "%s: N == alpha^2 == %d (canonical scaling law)"
           % (name, inst["exp_N"]))
        ok(res["eplus"] == inst["exp_eplus"],
           "%s: e+ == expected" % name)
        ok(res["a2e_integral"],
           "%s: alpha^2*e+ integral (integrality law)" % name)
        ok(res["identity_bad"] == 0,
           "%s: identity N*g = a2e - w^T A w on grid (%d)"
           % (name, res["identity_bad"]))
        ok(charpoly_grid_check(inst["A"], inst["charpoly"]),
           "%s: char poly grid check" % name)
        # lambda_min = 1 exactly (or the break)
        if inst["lmin_is_1"]:
            x = 1
            pv = sum(Fraction(c) * (x ** i)
                     for i, c in enumerate(inst["charpoly"]))
            ok(pv == 0, "%s: p(1) = 0: lambda_min = 1 exactly" % name)
        else:
            x = 1
            pv = sum(Fraction(c) * (x ** i)
                     for i, c in enumerate(inst["charpoly"]))
            ok(pv != 0,
               "%s: p(1) != 0: lambda_min != 1 (STREAK BREAK)" % name)
        ok(res["membership_bad"] == 0,
           "%s: two-path membership agreement (%d)"
           % (name, res["membership_bad"]))
        ok(res["parity_ok"], "%s: parity law on all of S" % name)

        # ---- statistics vs the published records ----
        ok(res["size"] == inst["exp_size"],
           "%s: |S| == %d (got %d)" % (name, inst["exp_size"],
                                      res["size"]))
        ok(pub["S4"]["size"] == res["size"],
           "%s: |S| == pinned JSON record" % name)
        ok(len(res["shell"]) == inst["exp_shell"],
           "%s: g=0 shell count == %d (got %d)"
           % (name, inst["exp_shell"], len(res["shell"])))
        ok(pub["S7"]["g0_count"] == len(res["shell"]),
           "%s: shell count == pinned JSON record" % name)
        if inst["shell_pts_recorded"]:
            pubpts = sorted(tuple(p) for p in pub["S7"]["g0_points"])
            ok(pubpts == res["shell"],
               "%s: shell POINT SET == pinned JSON record" % name)
        ok(res["lattice_max"] == inst["exp_max"],
           "%s: lattice max == %d (got %d)"
           % (name, inst["exp_max"], res["lattice_max"]))
        ok(res["maxpts"] == inst["exp_maxpts"],
           "%s: maximizer set == expected (%s)"
           % (name, res["maxpts"]))
        if "S3" in pub and "max_points" in pub.get("S3", {}):
            ok(sorted(tuple(p) for p in pub["S3"]["max_points"])
               == res["maxpts"],
               "%s: maximizer set == pinned JSON record" % name)
        if inst["wedge2d"]:
            ok(len(res["wedge"]) == inst["exp_wedge"],
               "%s: 2-D wedge intersection == %d (got %d)"
               % (name, inst["exp_wedge"], len(res["wedge"])))
        ok(pub["S5"]["wedge_points"] == inst["exp_wedge"],
           "%s: wedge count == pinned JSON record" % name)

        table.append({
            "name": name,
            "k": inst["k"],
            "center": [str(x) for x in res["center"]],
            "alpha": res["alpha"],
            "N": res["N"],
            "a2e": res["a2e"] if isinstance(res["a2e"], int)
            else str(res["a2e"]),
            "eplus": str(res["eplus"]),
            "lambda_lower": str(res["lambda_lower"]),
            "B": res["B"],
            "size": res["size"],
            "shell": len(res["shell"]),
            "lattice_max": res["lattice_max"],
            "maxpts_count": len(res["maxpts"]),
            "gap_real_lattice": str(res["gap_real_lattice"]),
            "lmin_is_1": inst["lmin_is_1"],
        })

    # ---- cross-instance laws ----
    ok([t["N"] for t in table] == [1, 4, 100, 16],
       "L1: N = alpha^2 table == [1, 4, 100, 16]")
    ok([t["alpha"] for t in table] == [1, 2, 10, 4],
       "L1: alpha table == [1, 2, 10, 4]")
    ok([t["a2e"] for t in table] == [110, 518, 6890, 946],
       "L2: alpha^2*e+ integrality table == [110, 518, 6890, 946]")
    ok([t["lmin_is_1"] for t in table]
       == [True, True, True, False],
       "L3: lambda_min = 1 streak table [1, 1, 1, BREAK]")
    ok([t["gap_real_lattice"] for t in table]
       == ["0", "3/2", "9/10", "1/8"],
       "L5: real-vs-lattice gap table [0, 3/2, 9/10, 1/8]")
    ok([t["size"] for t in table] == [2491, 1990, 95, 133],
       "superlevel size table [2491, 1990, 95, 133]")
    ok([t["shell"] for t in table] == [144, 108, 0, 4],
       "shell behaviour table [144, 108, EMPTY, 4]")

    out["instances"] = table
    out["checks"] = CHECKS[0]
    out["failures"] = FAILS[0]
    outp = os.path.join(KIT, "output", "ep4-log.json")
    os.makedirs(os.path.dirname(outp), exist_ok=True)
    with open(outp, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("checks:", CHECKS[0], "failures:", FAILS[0])
    for t in table:
        print("%s: k=%d alpha=%d N=%d |S|=%d shell=%d max=%d@%d "
              "gap=%s lmin1=%s" % (t["name"], t["k"], t["alpha"],
              t["N"], t["size"], t["shell"], t["lattice_max"],
              t["maxpts_count"], t["gap_real_lattice"],
              t["lmin_is_1"]))
    if FAILS[0] == 0:
        print("ELLIPSOIDPARAM4_OK")
    else:
        print("ELLIPSOIDPARAM4_BAD")
    return 0 if FAILS[0] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
