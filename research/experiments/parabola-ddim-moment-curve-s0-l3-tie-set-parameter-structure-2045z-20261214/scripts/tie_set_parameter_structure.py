#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""K2362 verifier: tie-set structure in (A, s) parameter space.

Machine-verifies (zero import -- no published-kit code, stdlib only; all
arithmetic exact via int / fractions.Fraction; the dominant lattice-search
path runs on scaled integers, no floats anywhere):

  THEOREM V1 (hand-proved): for fixed symmetric PD A and any domain
  D subset Z^k, the set of s with non-singleton argmax of
  phi(t) = 2 s^T t - t^T A t over D is contained in the union over all
  pairs (t1, t2) in D^2, t1 != t2, of the affine hyperplanes
  H(t1,t2) = {s : 2 s^T (t1-t2) = t1^T A t1 - t2^T A t2};  a countable
  union of hyperplanes, hence Lebesgue measure zero.  Jointly in (A, s)
  each H(t1,t2) is an affine hypersurface of R^{k(k+1)/2 + k} (affine in
  the entries of A and of s), so the tie locus in (A, s)-space has
  measure zero as well.  Machine grounding: every observed co-argmax
  pair satisfies the hyperplane equation exactly, and the tie difference
  phi(t1) - phi(t2) is affine in (A, s) (three-point interpolation).

  THEOREM V2 (hand-proved, full lattice D = Z^k): argmax of phi over
  Z^k = the set of A-nearest lattice points to t* = A^{-1} s.  Any
  co-argmax pair t1, t2 with d = t1 - t2 satisfies
    (a) d^T A d <= k * G(A),  G(A) = max_i sum_j |A_ij| >= lambda_max
        (via the covering-radius bound rho_A <= sqrt(k G)/2), so d
        lies in the finite computable set
        D(A) = {v in Z^k \ {0} : v^T A v <= k G(A)};
    (b) s^T d - d^T A d / 2 in Lambda_d = d^T A Z^k;  for integer A this
        is g_d Z with g_d = gcd of the entries of d^T A, i.e. each
        direction carries an ARITHMETIC FAMILY of parallel hyperplanes.
  Hence the full-lattice tie set is contained in finitely many arithmetic
  hyperplane families.  Sharpness: k=1 EQUALITY (ties exactly at
  s in aZ + a/2 for A = [a]); k=2, A=I: STRICT containment (points on a
  family hyperplane with unique argmax exist, e.g. s = (6/5, 4/5) on
  the d=(1,1) family).  The literal conjecture "finite union of
  hyperplanes" is therefore FALSE as stated (1-D already has infinitely
  many tie points); the correct refinement is finitely many directions,
  each an arithmetic family.

  PROPOSITION V3 (computed): subdomains break the full-lattice picture:
  (i) the quadrant N^2 truncates the arithmetic families (ties only
  for s_1 in Z + 1/2 with s_1 >= 1/2, for every s_2);
  (ii) the cone D = {b >= 2a} exhibits the FACE-lattice Voronoi
  direction d = (1, 2): at t* = (25/2, 0) the argmax over D is the
  2-tie {(2,4), (3,6)}, and (1,2) is NOT a full-lattice tie direction
  of Z^2 (D(I_2) = {(+-1,0), (0,+-1), (+-1,+-1)}) -- the direction set
  of a polyhedral subdomain strictly contains the full-lattice one.
  Whether the direction set of a rational polyhedral domain is always
  finite is left open (next task).
  (iii) Lemma P / Theorem T genuinely need midpoint-convexity: on
  D = 2Z (k=1, A=1, s=1) the argmax is the 2-tie {0, 2} with an
  all-even difference d = 2.

  THEOREM R (hand-proved, integer rigidity): for integer A and integer
  s, any co-argmax pair of ANY domain satisfies
      sum_i A_ii d_i = 0  (mod 2)
  (2 s^T d is even; t^T A t = sum_i A_ii t_i (mod 2));  with a
  midpoint-convex domain also d != 0 (mod 2) (Lemma P).  Corollaries:
  k=1 with odd A never ties at integer s (any midpoint-convex domain);
  A = I_k forces an even number of odd coordinates in d (k=2: both odd,
  k=3: exactly two odd).  Published-instance table (integer-s
  instances): FM1 (A=[[2,1],[1,2]], even diagonal, UNLOCKED, cone 3-tie
  realized), FM2 (A=[[3,-1],[-1,3]], odd diagonal, LOCKED to both-odd
  directions, single), FM4 (A=[[2,5],[5,20]], even diagonal, UNLOCKED,
  cone 2-tie realized), K2338 (even diagonal, unlocked, single),
  K2344OL (even diagonal, unlocked, single) -- even diagonal is
  necessary for integer-s ties but NOT sufficient (K2338 / K2344OL).
  Half-integer / non-integer s instances (FM3, FM5, NEG and the
  A=I half-integer tie instances) are outside R's scope; on the full
  lattice A = I with s in (Z+1/2)^k the argmax is the full 2^k-tie of
  box corners (verified on the grid), which is exactly how the
  published half-integer instances tie.

Cross-checks against the pinned published records (transcribed constants;
MANIFEST-sha256 pins the published JSONs byte-exact):
  pgfm-log (K2359): FM1-FM5 wedge argmax / wedge_max / g_at_m pins.
  wsn-log  (K2357): K2338 / K2344OL wedge_max pins.
  K2361 kit: W2c region sizes (FM1 42, FM2 1, FM3 2, FM4 2, FM5 2,
  K2338 1, K2344OL 1, NEG 3) and the FM1 cone 3-tie closed form.

Usage: run from the kit root; writes output/tvsp-log.json.
Deterministic: three runs byte-identical on stdout/stderr/JSON.
"""

import json
import sys
from fractions import Fraction as Fr
from math import isqrt, floor, ceil
from itertools import product

OUT_PATH = "output/tvsp-log.json"
K = [0]          # printed check counter
SUB = [0]        # silent subcheck counter (grid sweeps)
BAD = [0]        # failure counter (printed + sub)


def check(name, ok):
    ok = bool(ok)
    K[0] += 1
    if not ok:
        BAD[0] += 1
    print(("OK   " if ok else "BAD  ") + name)
    return ok


def subcheck(ok):
    ok = bool(ok)
    SUB[0] += 1
    if not ok:
        BAD[0] += 1
    return ok


def agg_check(name, violations, expected_total=None):
    """Aggregate printed check for a grid sweep: zero violations."""
    ok = (violations == 0)
    if expected_total is not None:
        ok = ok or False
    K[0] += 1
    if not ok:
        BAD[0] += 1
    print(("OK   " if ok else "BAD  ") + name + f" (violations={violations})")
    return ok


# ------------------------------------------------------------- exact LA

def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def mv(A, v):
    return [dot(row, v) for row in A]


def qf(A, v):
    return dot(v, mv(A, v))


def det(A):
    k = len(A)
    if k == 1:
        return A[0][0]
    if k == 2:
        return A[0][0] * A[1][1] - A[0][1] * A[1][0]
    return (A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1])
            - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0])
            + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0]))


def inv(A):
    k = len(A)
    d = Fr(det(A))
    if k == 1:
        return [[Fr(1) / d]]
    if k == 2:
        return [[Fr(A[1][1]) / d, Fr(-A[0][1]) / d],
                [Fr(-A[1][0]) / d, Fr(A[0][0]) / d]]
    cof = [[0] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            rows = [A[r] for r in range(3) if r != i]
            cols = [[row[c] for c in range(3) if c != j] for row in rows]
            cof[i][j] = (-1) ** (i + j) * det(cols)
    adj = [[cof[j][i] for j in range(3)] for i in range(3)]
    return [[Fr(adj[i][j]) / d for j in range(3)] for i in range(3)]


def gersh(A):
    """G(A) = max_i sum_j |A_ij| >= lambda_max(A)."""
    return max(sum(abs(x) for x in row) for row in A)


def lam_lower(A):
    """det / trace^(k-1) <= lambda_min (hand-proved:
    det = prod lambda <= lambda_min * lambda_max^(k-1),
    trace >= lambda_max)."""
    k = len(A)
    t = sum(A[i][i] for i in range(k))
    return Fr(det(A)) / (Fr(t) ** (k - 1))


def floor_sqrt_fr(q):
    q = Fr(q)
    assert q >= 0
    n = isqrt(q.numerator // q.denominator)
    while n * n * q.denominator > q.numerator:
        n -= 1
    while (n + 1) * (n + 1) * q.denominator <= q.numerator:
        n += 1
    return n


def fr_str(x):
    x = Fr(x)
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def vec_str(v):
    return "(" + ",".join(fr_str(x) for x in v) + ")"


def gcd2(a, b):
    while b:
        a, b = b, a % b
    return a


def gcd_list(xs):
    g = 0
    for x in xs:
        g = gcd2(g, abs(x))
    return g


def scale_of(tstar):
    s = 1
    for x in tstar:
        d = Fr(x).denominator
        s = s * d // gcd2(s, d)
    return s


def canon(d):
    """Canonical representative of {d, -d}: first nonzero coordinate > 0."""
    for x in d:
        if x > 0:
            return d
        if x < 0:
            return tuple(-y for y in d)
    return d


# --------------------------------------------- exact domain argmax (int path)
#
# phi(t) = 2 s^T t - t^T A t = phi(t*) - deficit(t),
# deficit(t) = (t - t*)^T A (t - t*), t* = A^{-1} s.
# argmax over a domain = argmin of deficit.
#
# Rigorous box: with a domain anchor p (a domain point with deficit D_c),
# every domain point t outside the box
#     [floor(t*_i) - R, ceil(t*_i) + R],  R = floor(sqrt(D_c / lam_lower)) + 1
# has deficit >= lam_lower * ||t - t*||^2 > lam_lower * R^2 > D_c, hence
# cannot be an argmax point (argmax deficit <= D_c).  With integer A and
# rational t* of scale sigma = lcm(denominators), deficit * sigma^2 =
# (sigma t - sigma t*)^T A (sigma t - sigma t*) is an INTEGER quadratic
# form -- the search runs on integers.

def domain_argmin_deficit(A, tstar, in_dom, anchor):
    """Exact argmin of deficit over {t in Z^k : in_dom(t)}.

    Returns (min_deficit, sorted argmin list).  anchor must be a domain
    point (its deficit bounds the argmin deficit)."""
    k = len(A)
    L = lam_lower(A)
    Dc = qf(A, [Fr(anchor[i]) - Fr(tstar[i]) for i in range(k)])
    R = floor_sqrt_fr(Dc / L) + 1
    lo = [floor(Fr(tstar[i])) - R for i in range(k)]
    hi = [ceil(Fr(tstar[i])) + R for i in range(k)]
    sigma = scale_of(tstar)
    n = [int(Fr(tstar[i]) * sigma) for i in range(k)]
    best = None
    arg = []
    for t in product(*[range(lo[i], hi[i] + 1) for i in range(k)]):
        if not in_dom(t):
            continue
        w = [sigma * t[i] - n[i] for i in range(k)]
        d = qf(A, w)                      # deficit * sigma^2 (integer)
        if best is None or d < best:
            best = d
            arg = [t]
        elif d == best:
            arg.append(t)
    assert best is not None, "empty domain search"
    return Fr(best, sigma * sigma), sorted(arg)


def domain_region_count(A, tstar, in_dom, D):
    """|{t in domain : deficit(t) <= D}| (rigorous box from D itself)."""
    k = len(A)
    L = lam_lower(A)
    R = floor_sqrt_fr(Fr(D) / L) + 1
    lo = [floor(Fr(tstar[i])) - R for i in range(k)]
    hi = [ceil(Fr(tstar[i])) + R for i in range(k)]
    sigma = scale_of(tstar)
    n = [int(Fr(tstar[i]) * sigma) for i in range(k)]
    Dsc = int(Fr(D) * sigma * sigma)
    cnt = 0
    for t in product(*[range(lo[i], hi[i] + 1) for i in range(k)]):
        if not in_dom(t):
            continue
        w = [sigma * t[i] - n[i] for i in range(k)]
        if qf(A, w) <= Dsc:
            cnt += 1
    return cnt


# --------------------------------------------------------- domain helpers

def in_C2(t):
    return t[0] >= t[1] and t[1] >= 0


def in_C2nz(t):
    return in_C2(t) and t != (0, 0)


def in_C3(t):
    return t[0] >= t[1] and t[1] >= t[2] and t[2] >= 0


def in_C3nz(t):
    return in_C3(t) and t != (0, 0, 0)


def in_W2(v):
    return v[0] >= v[1] + 1 and v[1] >= 1


def in_W3(v):
    return v[0] >= v[1] + 1 and v[1] >= 2 and 1 <= v[2] <= v[1] - 1


def in_N2(t):
    return t[0] >= 0 and t[1] >= 0


def in_face_cone(t):          # D = {b >= 2a}
    return t[1] >= 2 * t[0]


def in_2Z(t):                  # k = 1, even integers
    return t[0] % 2 == 0


def par(t):
    return tuple(x % 2 for x in t)


def parity_distinct(pts):
    return len({par(t) for t in pts}) == len(pts)


# ========================================================================
# Theorem V2 machinery: direction set D(A) and arithmetic families
# ========================================================================

DIRECTION_SETS = {}


def id_key(A):
    return tuple(tuple(int(x) for x in row) for row in A)


def direction_set(A):
    """D(A) = {v in Z^k \\ {0} : v^T A v <= k G(A)} (finite, computable)."""
    k = len(A)
    bound = gersh(A) * k
    L = lam_lower(A)
    R = floor_sqrt_fr(Fr(bound) / L) + 1
    out = []
    for v in product(*[range(-R, R + 1) for _ in range(k)]):
        if all(x == 0 for x in v):
            continue
        if qf(A, v) <= bound:
            out.append(v)
    return sorted(set(out))


def family_shift_gcd(A, d):
    """g_d = gcd of the entries of d^T A (integer A)."""
    k = len(A)
    row = [sum(d[i] * A[i][j] for i in range(k)) for j in range(k)]
    return gcd_list(row)


def on_family(A, s, d, g_d):
    """s^T d - d^T A d / 2 in g_d Z ?"""
    q = Fr(dot([Fr(x) for x in s], [Fr(x) for x in d])) - Fr(qf(A, d), 2)
    return Fr(q, g_d).denominator == 1


# ========================================================================
# pair-level invariants (silent subchecks for grid sweeps)
# ========================================================================

def pair_invariants(A, s, t1, t2, midpoint_convex, s_integer):
    """Returns dict of violation booleans for one observed co-argmax pair."""
    k = len(A)
    d = tuple(t1[i] - t2[i] for i in range(k))
    lhs = 2 * dot([Fr(x) for x in s], [Fr(x) for x in d])
    rhs = qf(A, [Fr(x) for x in t1]) - qf(A, [Fr(x) for x in t2])
    v = {}
    v["hyperplane"] = not (lhs == rhs)
    if midpoint_convex:
        v["lemmaP"] = not any(x % 2 for x in d)
    else:
        v["lemmaP"] = False
    if s_integer:
        v["Rcong"] = (sum(A[i][i] * d[i] for i in range(k)) % 2) != 0
    else:
        v["Rcong"] = False
    return v


def argmax_invariants(A, s, arg, midpoint_convex, s_integer, full_lattice):
    """Aggregate violation counts over all pairs of an observed argmax set."""
    k = len(A)
    viol = {"hyperplane": 0, "lemmaP": 0, "Rcong": 0, "direction": 0,
            "family": 0, "cap": 0, "parity": 0}
    npairs = 0
    if len(arg) > 1:
        if len(arg) > 2 ** k:
            viol["cap"] += 1
        if midpoint_convex and not parity_distinct(arg):
            viol["parity"] += 1
        DA = DIRECTION_SETS.get(id_key(A)) if full_lattice else None
        for i in range(len(arg)):
            for j in range(i + 1, len(arg)):
                npairs += 1
                pv = pair_invariants(A, s, arg[i], arg[j],
                                     midpoint_convex, s_integer)
                for key in ("hyperplane", "lemmaP", "Rcong"):
                    if pv[key]:
                        viol[key] += 1
                if full_lattice:
                    d = tuple(arg[i][t] - arg[j][t] for t in range(k))
                    if canon(d) not in DA:
                        viol["direction"] += 1
                    g_d = family_shift_gcd(A, d)
                    if not on_family(A, s, d, g_d):
                        viol["family"] += 1
    return viol, npairs


# ========================================================================
# Section V1: hyperplane equation + affinity in (A, s)
# ========================================================================

def phi(A, s, t):
    return 2 * dot([Fr(x) for x in s], [Fr(x) for x in t]) \
        - qf(A, [Fr(x) for x in t])


def section_v1():
    rec = {}
    t1, t2 = (0, 0), (1, 1)
    P = ([[2, 1], [1, 2]], [10, 11])
    Q = ([[3, -1], [-1, 3]], [-5, -1])
    for th_num in (1, 2, 3):
        th = Fr(th_num, 4)
        Amix = [[Fr(th) * P[0][i][j] + (1 - th) * Q[0][i][j]
                 for j in range(2)] for i in range(2)]
        smix = [Fr(th) * P[1][i] + (1 - th) * Q[1][i] for i in range(2)]
        lhs = phi(Amix, smix, t1) - phi(Amix, smix, t2)
        rhs = th * (phi(P[0], P[1], t1) - phi(P[0], P[1], t2)) \
            + (1 - th) * (phi(Q[0], Q[1], t1) - phi(Q[0], Q[1], t2))
        check(f"V1:affine_in_(A,s)_theta={th_num}/4", lhs == rhs)
    rec["affinity_points"] = 3
    return rec


# ========================================================================
# Section V2: full-lattice grids
# ========================================================================

def half_grid(k, lim):
    vals = [Fr(n, 2) for n in range(-2 * lim, 2 * lim + 1)]
    return [tuple(c) for c in product(vals, repeat=k)]


def section_v2():
    rec = {}
    grids = [
        ("I2", [[1, 0], [0, 1]], half_grid(2, 4)),
        ("FM1A", [[2, 1], [1, 2]], half_grid(2, 3)),
        ("FM2A", [[3, -1], [-1, 3]], half_grid(2, 3)),
        ("I3", [[1, 0, 0], [0, 1, 0], [0, 0, 1]], half_grid(3, 1)),
        ("K2338A", [[2, 1, 1], [1, 2, 1], [1, 1, 2]], half_grid(3, 1)),
    ]
    for name, A, tstars in grids:
        k = len(A)
        DA = direction_set(A)
        DIRECTION_SETS[id_key(A)] = DA
        tot = {"hyperplane": 0, "lemmaP": 0, "Rcong": 0, "direction": 0,
               "family": 0, "cap": 0, "parity": 0}
        n_tie = 0
        n_pairs = 0
        n_round_bad = 0
        dirs = set()
        n_pts = 0
        for tstar in tstars:
            s = mv(A, [Fr(x) for x in tstar])   # s = A t*
            s_int = all(Fr(x).denominator == 1 for x in s)
            # rounding anchor and its covering-radius bound
            p = tuple(int(floor(Fr(tstar[i]) + Fr(1, 2))) for i in range(k))
            Dc = qf(A, [Fr(p[i]) - Fr(tstar[i]) for i in range(k)])
            subcheck(Dc <= Fr(gersh(A) * k, 4))
            if not (Dc <= Fr(gersh(A) * k, 4)):
                n_round_bad += 1
            dmin, arg = domain_argmin_deficit(A, tstar, lambda t: True, p)
            n_pts += 1
            if len(arg) > 1:
                n_tie += 1
                for i in range(len(arg)):
                    for j in range(i + 1, len(arg)):
                        d = tuple(arg[i][t] - arg[j][t] for t in range(k))
                        dirs.add(canon(d))
                v, np_ = argmax_invariants(A, s, arg, True, s_int, True)
                for key in tot:
                    tot[key] += v[key]
                n_pairs += np_
        for key in tot:
            agg_check(f"V2:{name}:{key}_violations", tot[key])
        check(f"V2:{name}:ties_observed={n_tie}", n_tie > 0)
        rec[name] = {
            "grid_points": n_pts,
            "ties": n_tie,
            "tie_pairs": n_pairs,
            "directions_observed": sorted(str(d) for d in dirs),
            "D_A_size": len(DA),
            "rounding_bound_bad": n_round_bad,
        }
        obs = [eval(d) for d in rec[name]["directions_observed"]]
        check(f"V2:{name}:dirs_subset_D(A)",
              all(d in DA for d in obs))

    # k=1 EQUALITY: A=[1], ties exactly at s in Z + 1/2
    A1 = [[1]]
    DIRECTION_SETS[id_key(A1)] = direction_set(A1)
    n_tie = 0
    n_ontie = 0
    bad_eq = 0
    for n in range(-40, 41):
        s = [Fr(n, 4)]
        tstar = [Fr(n, 4)]
        s_int = Fr(n, 4).denominator == 1
        p = (int(floor(tstar[0] + Fr(1, 2))),)
        dmin, arg = domain_argmin_deficit(A1, tstar, lambda t: True, p)
        is_tie = len(arg) > 1
        on_half = (Fr(n, 4).denominator == 2)
        subcheck(is_tie == on_half)
        if is_tie != on_half:
            bad_eq += 1
        if is_tie:
            n_tie += 1
            v, np_ = argmax_invariants(A1, s, arg, True, s_int, True)
            for key in ("hyperplane", "lemmaP", "Rcong", "direction",
                        "family", "cap", "parity"):
                if v[key]:
                    bad_eq += 1
        if on_half:
            n_ontie += 1
    agg_check("V2:1D:equality_violations", bad_eq)
    check("V2:1D:ties==half_points", n_tie == n_ontie == 20)
    rec["1D"] = {"grid_points": 81, "ties": n_tie}

    # k=2 STRICTNESS: s = (6/5, 4/5) is on the d=(1,1) family, unique argmax
    A = [[1, 0], [0, 1]]
    s = [Fr(6, 5), Fr(4, 5)]
    d = (1, 1)
    check("V2:strictness_on_family",
          on_family(A, s, d, family_shift_gcd(A, d)))
    tstar = [Fr(6, 5), Fr(4, 5)]
    p = (1, 1)
    dmin, arg = domain_argmin_deficit(A, tstar, lambda t: True, p)
    check("V2:strictness_unique_argmax{(1,1)}", arg == [(1, 1)])

    # A = I, s in (Z+1/2)^k  =>  full 2^k-tie of box corners (k = 2, 3)
    for k, half in ((2, (Fr(1, 2), Fr(3, 2))),
                    (3, (Fr(1, 2), Fr(3, 2), Fr(5, 2)))):
        A = [[int(i == j) for j in range(k)] for i in range(k)]
        DIRECTION_SETS[id_key(A)] = direction_set(A)
        tstar = list(half)
        p = tuple(int(floor(x + Fr(1, 2))) for x in half)
        dmin, arg = domain_argmin_deficit(A, tstar, lambda t: True, p)
        corners = sorted(product(*[[int(x - Fr(1, 2)), int(x + Fr(1, 2))]
                                   for x in half]))
        check(f"V2:half-integer_{k}d_full_tie", arg == corners)
        check(f"V2:half-integer_{k}d_cap_tight", len(arg) == 2 ** k)
        v, np_ = argmax_invariants(A, list(half), arg, True, False, True)
        agg_check(f"V2:half-integer_{k}d:invariants", sum(v.values()))
    return rec


# ========================================================================
# Section V3: subdomain phenomena
# ========================================================================

def section_v3():
    rec = {}
    A = [[1, 0], [0, 1]]
    DIRECTION_SETS[id_key(A)] = direction_set(A)

    # (i) quadrant N^2 truncates the arithmetic families:
    #     the x-direction family {s_1 in Z + 1/2} carries ties only for
    #     s_1 >= 1/2 (for s_1 < -1/2 the x-coordinates of the argmax
    #     collapse to 0);  the y-direction is NOT truncated (y = 1/2
    #     ties (0,0)-(0,1) for every s_1).
    ties_m = []
    bad = {"hyperplane": 0, "lemmaP": 0, "Rcong": 0, "direction": 0,
           "family": 0, "cap": 0, "parity": 0}
    for m in range(-4, 9):
        for y in (Fr(-3), Fr(1, 2), Fr(3)):
            tstar = [Fr(2 * m + 1, 2), y]
            s = list(tstar)
            dmin, arg = domain_argmin_deficit(A, tstar, in_N2, (0, 0))
            xs = sorted({t[0] for t in arg})
            if m >= 0:
                check(f"V3:quadrant_xfamily_tie_m={m},y={fr_str(y)}",
                      xs == [m, m + 1])
                if len(arg) > 1:
                    ties_m.append(m)
                    v, np_ = argmax_invariants(A, s, arg, True, False, False)
                    for key in bad:
                        bad[key] += v[key]
            else:
                check(f"V3:quadrant_xfamily_truncated_m={m},y={fr_str(y)}",
                      xs == [0])
    check("V3:quadrant_ties_exactly_m>=0",
          sorted(set(ties_m)) == list(range(0, 9)))
    agg_check("V3:quadrant:pair_invariants", sum(bad.values()))
    tstar = [Fr(1, 2), Fr(1, 2)]
    dmin, arg = domain_argmin_deficit(A, tstar, in_N2, (0, 0))
    check("V3:quadrant_4tie_at_(1/2,1/2)",
          arg == [(0, 0), (0, 1), (1, 0), (1, 1)])
    rec["quadrant"] = {"tie_m_range": "0..8", "truncated_m_range": "-4..-1"}

    # (ii) face cone D = {b >= 2a}: face-lattice direction (1, 2)
    tstar = [Fr(25, 2), Fr(0)]
    dmin, arg = domain_argmin_deficit(A, tstar, in_face_cone, (0, 0))
    check("V3:facecone_argmax=={(2,4),(3,6)}", arg == [(2, 4), (3, 6)])
    check("V3:facecone_deficit_equal",
          qf(A, [Fr(2) - tstar[0], Fr(4) - tstar[1]])
          == qf(A, [Fr(3) - tstar[0], Fr(6) - tstar[1]]))
    d = (1, 2)
    DA_I2 = DIRECTION_SETS[id_key(A)]
    check("V3:facecone_direction_(1,2)_not_full_lattice",
          canon(d) not in DA_I2)
    s = list(tstar)
    v, np_ = argmax_invariants(A, s, arg, True, False, False)
    agg_check("V3:facecone:pair_invariants", sum(v.values()))
    check("V3:facecone_on_pair_bisector",
          dot([Fr(25, 2), Fr(0)], [1, 2]) == dot([2, 4], [1, 2]) + Fr(5, 2))
    rec["facecone"] = {"tstar": "(25/2,0)", "argmax": ["(2,4)", "(3,6)"],
                       "direction": "(1,2)"}

    # (iii) Lemma P needs midpoint-convexity: D = 2Z, A=1, s=1
    A1 = [[1]]
    tstar = [Fr(1)]
    dmin, arg = domain_argmin_deficit(A1, tstar, in_2Z, (0,))
    check("V3:2Z_argmax=={0,2}_even_diff", arg == [(0,), (2,)])
    check("V3:2Z_midpoint_1_not_in_D", not in_2Z((1,)))
    rec["even_lattice"] = {"argmax": ["(0,)", "(2,)"], "diff": "(2,)"}

    # midpoint-convexity spot checks for the census domains
    def spot_midpoint(in_dom, box, tag):
        n = 0
        bad = 0
        for t1 in product(*[range(-b, b + 1) for b in box]):
            if not in_dom(t1):
                continue
            for t2 in product(*[range(-b, b + 1) for b in box]):
                if not in_dom(t2):
                    continue
                if any((t1[i] - t2[i]) % 2 for i in range(len(t1))):
                    continue
                u = tuple((t1[i] + t2[i]) // 2 for i in range(len(t1)))
                subcheck(in_dom(u))
                if not in_dom(u):
                    bad += 1
                n += 1
                if n >= 200:
                    return bad
        return bad
    for in_dom, box, tag in ((in_C2, (4, 4), "C2"), (in_W2, (5, 4), "W2"),
                             (in_C3, (3, 3, 3), "C3"),
                             (in_N2, (4, 4), "N2"),
                             (in_face_cone, (4, 4), "facecone")):
        agg_check(f"V3:midpoint_closed:{tag}", spot_midpoint(in_dom, box, tag))
    return rec


# ========================================================================
# Section R: integer rigidity
# ========================================================================

def section_r():
    rec = {}
    # k=1: odd A never ties at integer s (full lattice and N)
    A1 = [[3]]
    DIRECTION_SETS[id_key(A1)] = direction_set(A1)
    bad = 0
    for n in range(-30, 31):
        tstar = [Fr(n, 3)]
        p = (int(floor(tstar[0] + Fr(1, 2))),)
        dmin, arg = domain_argmin_deficit(A1, tstar, lambda t: True, p)
        subcheck(len(arg) == 1)
        if len(arg) != 1:
            bad += 1
        dmin, arg = domain_argmin_deficit(A1, tstar,
                                          lambda t: t[0] >= 0, (0,))
        subcheck(len(arg) == 1)
        if len(arg) != 1:
            bad += 1
    agg_check("R:1D_oddA_never_ties", bad)

    # k=1: even A ties exactly at s odd (A=[2])
    A2 = [[2]]
    DIRECTION_SETS[id_key(A2)] = direction_set(A2)
    n_tie = 0
    bad = 0
    for n in range(-20, 21):
        tstar = [Fr(n, 2)]
        p = (int(floor(tstar[0] + Fr(1, 2))),)
        dmin, arg = domain_argmin_deficit(A2, tstar, lambda t: True, p)
        subcheck((len(arg) > 1) == (n % 2 == 1))
        if (len(arg) > 1) != (n % 2 == 1):
            bad += 1
        if len(arg) > 1:
            n_tie += 1
            v, np_ = argmax_invariants(A2, [Fr(n)], arg, True, True, True)
            bad += sum(v.values())
    agg_check("R:1D_evenA_tie_iff_odd", bad)
    rec["1D"] = {"oddA_sweep": 61, "evenA_ties": n_tie}

    # A = I_k: allowed directions for integer s = even number of odd
    # coordinates (R congruence) and not all-even (Lemma P)
    for k in (2, 3):
        A = [[int(i == j) for j in range(k)] for i in range(k)]
        DA = DIRECTION_SETS[id_key(A)]
        allowed = []
        for d in DA:
            n_odd = sum(1 for x in d if x % 2)
            if n_odd % 2 == 0 and n_odd >= 1:
                allowed.append(d)
        rec[f"I{k}_allowed_dirs"] = sorted(allowed)
        check(f"R:I{k}_allowed_dir_count",
              len(allowed) == (4 if k == 2 else 12))
    # FM2's A: locked to both-odd directions
    A = [[3, -1], [-1, 3]]
    DA = DIRECTION_SETS[id_key(A)]
    allowed = []
    for d in DA:
        if (3 * d[0] + 3 * d[1]) % 2 == 0 and any(x % 2 for x in d):
            allowed.append(d)
    rec["FM2A_allowed_dirs"] = sorted(allowed)
    check("R:FM2A_locked_to_both_odd",
          sorted(allowed) == [(-1, -1), (-1, 1), (1, -1), (1, 1)])
    # FM1's A: even diagonal -> all non-even directions unlocked
    A = [[2, 1], [1, 2]]
    DA = DIRECTION_SETS[id_key(A)]
    unlocked = [d for d in DA if any(x % 2 for x in d)]
    rec["FM1A_unlocked_dirs"] = sorted(unlocked)
    check("R:FM1A_all_dirs_unlocked", len(unlocked) == len(DA))
    return rec


# ========================================================================
# Published instances (FM1-FM5, K2338, K2344OL, NEG)
# ========================================================================

M2 = (2, 1)
M3 = (3, 2, 1)

INSTANCES = [
    # name, A, c, m, wedge_argmax_pin, wedge_max_pin, g_at_m_pin,
    # w2c_region_pin
    ("FM1", [[2, 1], [1, 2]], [5, 5], M2,
     [(5, 4), (6, 4), (6, 5)], 148, 76, 42),
    ("FM2", [[3, -1], [-1, 3]], [0, 0], M2,
     [(2, 1)], 89, 89, 1),
    ("FM3", [[3, -1], [-1, 3]], [Fr(27, 10), Fr(17, 10)], M2,
     [(3, 2)], Fr(2491, 25), Fr(2451, 25), 2),
    ("FM4", [[2, 5], [5, 20]], [-3, 3], M2,
     [(2, 1)], 278, 278, 2),
    ("FM5", [[2, 1], [1, 2]], [Fr(3, 2), Fr(13, 5)], M2,
     [(3, 2)], Fr(162, 5), Fr(159, 5), 2),
    ("K2338", [[2, 1, 1], [1, 2, 1], [1, 1, 2]], [0, 1, 2], M3,
     [(3, 2, 1)], 90, 90, 1),
    ("K2344OL", [[6, 2, 2], [2, 2, 1], [2, 1, 2]],
     [Fr(-1, 2), 1, 2], M3, [(3, 2, 1)], 54, 54, 1),
]


def section_instances():
    rec = {}
    for (name, A, c, m, wedge_pin, wmax_pin, gm_pin,
         w2c_pin) in INSTANCES:
        k = len(A)
        cF = [Fr(x) for x in c]
        mF = [Fr(x) for x in m]
        # ---- cone problem: phi(t) = 2 s^T t - t^T A t over C \ {0},
        #      s = -A(m - c), t* = c - m
        s_cone = [-x for x in mv(A, [mF[i] - cF[i] for i in range(k)])]
        tstar_cone = [cF[i] - mF[i] for i in range(k)]
        s_int = all(Fr(x).denominator == 1 for x in s_cone)
        adiag = [A[i][i] for i in range(k)]
        adiag_even = all(x % 2 == 0 for x in adiag)
        in_cone = in_C2nz if k == 2 else in_C3nz
        anchor = (1, 0) if k == 2 else (1, 0, 0)
        dmin, arg = domain_argmin_deficit(A, tstar_cone, in_cone, anchor)
        phi_star = qf(A, [cF[i] - mF[i] for i in range(k)])
        cone_gain_max = phi_star - dmin
        # W2c region size (candidate = anchor, D_c = its deficit)
        Dc = qf(A, [Fr(anchor[i]) - tstar_cone[i] for i in range(k)])
        w2c_count = domain_region_count(A, tstar_cone, in_cone, Dc)
        check(f"INST:{name}:w2c_region==pin({w2c_pin})", w2c_count == w2c_pin)
        v, np_ = argmax_invariants(A, s_cone, arg, True, s_int, False)
        agg_check(f"INST:{name}:cone_pair_invariants", sum(v.values()))
        # ---- wedge problem: g(v) = e+ - (v-c)^T A (v-c) over W2/W3,
        #      argmax = nearest domain points to c; s_wedge = A c
        in_wedge = in_W2 if k == 2 else in_W3
        s_wedge = mv(A, cF)
        s_wedge_int = all(Fr(x).denominator == 1 for x in s_wedge)
        dmin_w, argw = domain_argmin_deficit(A, cF, in_wedge, tuple(m))
        check(f"INST:{name}:wedge_argmax==pin", sorted(wedge_pin) == argw)
        v, np_ = argmax_invariants(A, s_wedge, argw, True, s_wedge_int,
                                   False)
        agg_check(f"INST:{name}:wedge_pair_invariants", sum(v.values()))
        # ---- wedge max / g(m) pins and the W2a relation
        # g(v) = const - deficit(v): wedge_max - g(m) = deficit(m) - dmin_w
        gm = qf(A, [mF[i] - cF[i] for i in range(k)])
        check(f"INST:{name}:g_at_m==pin", Fr(wmax_pin) - Fr(gm_pin)
              == gm - dmin_w)
        # W2a relation: max(0, cone max gain) == wedge_max - g_at_m
        check(f"INST:{name}:W2a_relation",
              max(Fr(0), cone_gain_max) == Fr(wmax_pin) - Fr(gm_pin))
        rec[name] = {
            "s_cone": [fr_str(x) for x in s_cone],
            "s_cone_integer": s_int,
            "s_wedge": [fr_str(x) for x in s_wedge],
            "s_wedge_integer": s_wedge_int,
            "A_diag": adiag,
            "A_diag_even": adiag_even,
            "tstar_cone": [fr_str(x) for x in tstar_cone],
            "cone_argmax": [list(t) for t in arg],
            "cone_tie_count": len(arg),
            "cone_max_gain": fr_str(cone_gain_max),
            "w2c_region": w2c_count,
            "wedge_argmax": [list(t) for t in argw],
            "wedge_tie_count": len(argw),
            "locked": (None if not s_int else not adiag_even),
        }

    # pinned expectations (K2361 kit records / pgfm-log / wsn-log):
    exp = {
        "FM1": (True, True, 3, [(3, 3), (4, 3), (4, 4)], 3),
        "FM2": (True, False, 1, [(1, 0)], 1),
        "FM3": (False, False, 1, [(1, 1)], 1),
        "FM4": (True, True, 2, [(1, 0), (1, 1)], 1),
        "FM5": (False, True, 1, [(1, 1)], 1),
        "K2338": (True, True, 1, [(1, 0, 0)], 1),
        "K2344OL": (True, True, 1, [(1, 0, 0)], 1),
    }
    for name, (s_int, adiag_even, ctie, cargs, wtie) in exp.items():
        r = rec[name]
        check(f"INST:{name}:s_integer=={s_int}", r["s_cone_integer"] == s_int)
        check(f"INST:{name}:A_diag_even=={adiag_even}",
              r["A_diag_even"] == adiag_even)
        check(f"INST:{name}:cone_tie_count=={ctie}",
              r["cone_tie_count"] == ctie)
        check(f"INST:{name}:cone_argmax==expected",
              sorted(cargs) == [tuple(t) for t in r["cone_argmax"]])
        check(f"INST:{name}:wedge_tie_count=={wtie}",
              r["wedge_tie_count"] == wtie)

    # FM1 closed-form tie-in (K2361): the cone 3-tie IS the argmax, gain 72
    A = [[2, 1], [1, 2]]
    s = [10, 11]
    for t in [(3, 3), (4, 3), (4, 4)]:
        check(f"INST:FM1_gain({t})==72", phi(A, s, t) == 72)
    check("INST:FM1_s_cone==(10,11)", rec["FM1"]["s_cone"] == ["10", "11"])
    check("INST:FM1_s_wedge==(15,15)", rec["FM1"]["s_wedge"] == ["15", "15"])
    # FM4 cone 2-tie gains (new record established by this kit)
    A = [[2, 5], [5, 20]]
    s = [0, 15]
    check("INST:FM4_s_cone==(0,15)", rec["FM4"]["s_cone"] == ["0", "15"])
    for t in [(1, 0), (1, 1)]:
        check(f"INST:FM4_gain({t})==-2", phi(A, s, t) == -2)

    # NEG instance: s' = (15, -54/5) non-integer, R inapplicable, single max
    Q = [[50, -70], [-70, 99]]
    sN = [15, Fr(-54, 5)]
    tstarN = mv(inv(Q), sN)
    check("INST:NEG_tstar==(729/50,51/5)",
          tstarN == [Fr(729, 50), Fr(51, 5)])
    p = (15, 10)
    dmin, arg = domain_argmin_deficit(Q, tstarN, lambda t: True, p)
    check("INST:NEG_argmax=={(13,9)}", arg == [(13, 9)])
    check("INST:NEG_gain(13,9)==533/5", phi(Q, sN, (13, 9)) == Fr(533, 5))
    check("INST:NEG_s_noninteger",
          not all(Fr(x).denominator == 1 for x in sN))
    check("INST:NEG_A_diag_odd", (50 % 2 == 0) and (99 % 2 == 1))
    # W2c region (candidate (14,10), D_c = 227/50) == 3 points (K2361 pin)
    Dc = qf(Q, [Fr(14) - tstarN[0], Fr(10) - tstarN[1]])
    check("INST:NEG_Dc==227/50", Dc == Fr(227, 50))
    cnt = domain_region_count(Q, tstarN, lambda t: True, Dc)
    check("INST:NEG_w2c_region==3", cnt == 3)
    rec["NEG"] = {"s": ["15", "-54/5"], "s_integer": False,
                  "argmax": [[13, 9]], "tie_count": 1,
                  "gain": "533/5", "A_diag": [50, 99],
                  "A_diag_even": False, "w2c_region": 3}
    return rec


# ========================================================================
# main
# ========================================================================

def main():
    out = {}
    out["v1"] = section_v1()
    out["v2"] = section_v2()
    out["v3"] = section_v3()
    out["r"] = section_r()
    out["instances"] = section_instances()
    out["totals"] = {"checks": K[0] + SUB[0], "printed_checks": K[0],
                      "subchecks": SUB[0], "failures": BAD[0]}
    with open(OUT_PATH, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
        f.write("\n")
    print()
    print(f"TIESETPARAM_OK checks={K[0] + SUB[0]} failures={BAD[0]}")
    return 0 if BAD[0] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
