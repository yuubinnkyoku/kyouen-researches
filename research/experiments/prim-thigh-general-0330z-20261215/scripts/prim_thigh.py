#!/usr/bin/env python3
"""K2372 kit: PRIM-THIGH -- lattice-wide band edges for ALL primitive pairs.

Theorem (hand proof; every identity and finite instance here is machine-checked):

  For ANY pair {q1, q2} in Z^2 whose difference d := q2 - q1 is PRIMITIVE
  (g = gcd(d) = 1; NO basis/det condition), let v = perp(d) = (-d_y, d_x),
  d2 = |d|^2, and let u1 be the canonical solution of

      v.u1 = 1,   0 <= u1.d < d2          (unique mod d).

  Then det(u1, d) = -1, so (u1, d) is an oriented basis of Z^2, and in
  u-coordinates u = p - q1 = a*u1 + b*d the lattice problem is exactly
  K2371's UNIMOD-THIGH setup with "q1" -> u1 and c = 0:

    * **T_plus_lat = (|u1|^2 - u1.d)/2 = (1/d2 - d2*rho*(1-rho))/2**,
      rho := (u1.d)/d2 in [0,1), attained at the binder
      p* = q1 + u1 (unique if rho > 0; two-way tie {q1+u1, q1+u1+d}
      if rho = 0);
    * for EVERY domain D: T_plus(D) = T_plus_lat iff the binder lies
      in D, else strictly greater (domain-independent O(1) certificate);
    * T_minus_lat = -T_plus_lat at the reflected binder q1 + d - u1;
    * the value depends ONLY on d (translation invariance): the pair's
      det k = det(q1, q2) does not enter the lattice value at all.

Proof: the map p -> u = p - q1 is a bijection of Z^2; A_p = u.(u - d)
and B_p = v.u depend only on u; det(u1, d) = -(v.u1) = -1 makes
(u1, d) a basis, so K2371 applies verbatim with T2 = |u1|^2,
tau = u1.d = sigma_1 in [0, d2) (hence c = 0, w = u1, S = |u1|^2,
P = sigma_1). K2371's Diff identity gives the row-t >= 2 domination
for every rho in [0,1) with no case split.

Corollaries (machine-checked):

  * TIE-ONLY-UNIT: the two-way tie happens EXACTLY for unit pairs.
    rho = 0 iff u1.d = 0 iff u1 is parallel to v iff d2 = 1
    (u1 = t*v needs t*d2 = 1). So for d2 >= 2 the binder is always
    unique. All rho = 0 instances of K2371/K2369 (unit-t family,
    slope k = 0, mirror n = 1) have d2 = 1, consistent.
  * UNIT-RECOVER: d2 = 1 forces rho = 0 and T_plus_lat = 1/2 for
    EVERY unit pair (any position, any det): K2368 UNIT-BAND's
    lattice content as a one-line corollary, mechanism identified
    (the modular parameter sigma_1/d2 vanishes when d2 = 1).
  * K2371's "scope boundary" is REFUTED at lattice level: non-basis
    primitive pairs (det not in {0, +-1}) have the same closed form;
    the basis condition was only ever needed for the (q1, d)
    parametrisation of domain membership, not for the lattice value.
    What remains genuinely open is g >= 2 (non-primitive d), where
    the rows live in gZ with spacing d/g (K2368 midrow territory).

Cross-walks (part G): the 44 published metallic mirror rows and 68
published metallic fwd rows (K2369/K2366 data, verbatim in data/)
are recomputed through the NEW d-only route (u1 found from d alone,
q1 never used) and match t_high row-by-row.

No floats: Fraction only. Deterministic: seeded LCG.
"""

import json
import math
import os
import sys
from fractions import Fraction as F

CHECKS = 0
FAILS = 0
FAIL_MSGS = []


def chk(cond, msg=""):
    global CHECKS, FAILS
    CHECKS += 1
    if not cond:
        FAILS += 1
        if len(FAIL_MSGS) < 40:
            FAIL_MSGS.append(msg)


def egcd_solve(a, b):
    """Return (x, y) with a*x + b*y = 1 for gcd(a, b) = 1 (any signs)."""
    (old_r, r) = (a, b)
    (old_s, s) = (1, 0)
    (old_t, t) = (0, 1)
    while r != 0:
        q = old_r // r
        (old_r, r) = (r, old_r - q * r)
        (old_s, s) = (s, old_s - q * s)
        (old_t, t) = (t, old_t - q * t)
    # old_r = gcd(a, b) = 1 (d primitive); Bezout: a*old_s + b*old_t = old_r
    assert old_r == 1 or old_r == -1, (a, b, old_r)
    return (old_s * old_r, old_t * old_r)


def vadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def vsub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def vdot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def vsmul(k, a):
    return (k * a[0], k * a[1])


def vdet(a, b):
    return a[0] * b[1] - a[1] * b[0]


def gcd2(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def floorF(x):
    return math.floor(x)


class LCG:
    def __init__(self, seed):
        self.s = seed

    def next(self):
        self.s = (self.s * 1103515245 + 12345) % (2 ** 31)
        return self.s

    def rand(self, lo, hi):
        return lo + self.next() % (hi - lo + 1)


class Pair:
    """A pair {q1, q1+d} with d primitive. Lattice data from d only."""

    def __init__(self, q1, d, tag):
        assert gcd2(d[0], d[1]) == 1 and d != (0, 0), tag
        self.tag = tag
        self.q1 = q1
        self.d = d
        self.q2 = vadd(q1, d)
        self.v = (-d[1], d[0])
        self.d2 = vdot(d, d)
        self.k = vdet(q1, d)  # det of the pair (any integer)
        # canonical u1: v.u1 = 1, 0 <= u1.d < d2 (extended gcd)
        u0 = egcd_solve(self.v[0], self.v[1])
        assert self.v[0] * u0[0] + self.v[1] * u0[1] == 1, tag
        ell = floorF(F(vdot(u0, d), self.d2))
        self.u1 = vsub(u0, vsmul(ell, d))
        self.sigma1 = vdot(self.u1, d)
        assert 0 <= self.sigma1 < self.d2, tag
        self.rho = F(self.sigma1, self.d2)
        self.T2u = vdot(self.u1, self.u1)  # = (sigma1^2+1)/d2
        self.Astar = self.T2u - self.sigma1  # = 1/d2 - d2*rho*(1-rho)
        self.Tplus = F(self.Astar, 2)
        self.pstar = vadd(q1, self.u1)

    def A_u(self, a, b):
        """A_p for u = a*u1 + b*d."""
        return a * a * self.T2u + a * (2 * b - 1) * self.sigma1 + \
            b * (b - 1) * self.d2

    def A_direct(self, p):
        return vdot(vsub(p, self.q1), vsub(p, self.q2))

    def B_direct(self, p):
        return vdot(self.v, vsub(p, self.q1))

    def u_coords(self, p):
        """u = p - q1 = a*u1 + b*d (exact, (u1,d) is a basis)."""
        dd = vdet(self.u1, self.d)  # == -1
        a = vdet(vsub(p, self.q1), self.d) // dd
        b = vdet(self.u1, vsub(p, self.q1)) // dd
        return (a, b)

    def f_of(self, p):
        return F(self.A_direct(p), 2 * self.B_direct(p))

    def binders(self):
        bs = [self.pstar]
        if self.rho == 0:
            bs.append(vadd(self.pstar, self.d))
        return bs

    def exact_rowmin(self, t):
        bstar = F(1, 2) - F(t * self.sigma1, self.d2)
        lo = floorF(bstar) - 2
        hi = floorF(bstar) + 3
        return min(self.A_u(t, b) for b in range(lo, hi + 1))


def convs(C, upto):
    cs = {-1: (0, 1), 0: (1, 0)}
    for n in range(1, upto + 1):
        cs[n] = vadd(vsmul(C, cs[n - 1]), cs[n - 2])
    return cs


# ---------- part A: canonical u1 and core identities ----------

def part_a(pairs):
    for pr in pairs:
        t = pr.tag
        chk(vdot(pr.v, pr.u1) == 1, f"{t}: v.u1=1")
        chk(0 <= pr.sigma1 < pr.d2, f"{t}: sigma1 range")
        chk(vdet(pr.u1, pr.d) == -1, f"{t}: det(u1,d)=-1")
        chk(pr.T2u * pr.d2 - pr.sigma1 ** 2 == 1, f"{t}: lagrange-u1")
        chk(pr.Astar == F(1, pr.d2) - pr.d2 * pr.rho * (1 - pr.rho),
            f"{t}: Astar form")
        # u1 canonical uniqueness mod d
        for ell in range(-3, 4):
            u = vadd(pr.u1, vsmul(ell, pr.d))
            s = vdot(u, pr.d)
            chk((0 <= s < pr.d2) == (ell == 0), f"{t}: canonical ell={ell}")
        # grid identities in (u1, d) coords
        for a in range(-2, 4):
            for b in range(-2, 4):
                u = vadd(vsmul(a, pr.u1), vsmul(b, pr.d))
                p = vadd(pr.q1, u)
                chk(pr.u_coords(p) == (a, b), f"{t}: u-coords")
                chk(pr.B_direct(p) == a, f"{t}: B=a")
                chk(pr.A_direct(p) == pr.A_u(a, b), f"{t}: A-form")
                if a != 0:
                    rhs = F(a * a, pr.d2) - F(pr.d2, 4) + \
                        pr.d2 * (F(a * pr.sigma1, pr.d2) + b - F(1, 2)) ** 2
                    chk(pr.A_u(a, b) == rhs, f"{t}: decomposition")
        # binder identities
        ps = pr.pstar
        chk(pr.u_coords(ps) == (1, 0), f"{t}: binder coords")
        chk(pr.A_direct(ps) == pr.Astar, f"{t}: binder A")
        chk(pr.B_direct(ps) == 1, f"{t}: binder B")
        chk(pr.A_u(1, 0) == pr.Astar, f"{t}: A(1,0)")
        prb = vadd(vadd(pr.q1, pr.d), vsub((0, 0), pr.u1))  # q1+d-u1
        chk(pr.A_direct(prb) == pr.A_direct(ps), f"{t}: refl A")
        chk(pr.B_direct(prb) == -1, f"{t}: refl B")
        chk(pr.f_of(prb) == -pr.Tplus, f"{t}: refl f")
        # sigma homomorphism: sigma(t) = t*sigma1 mod d2 along t*u1
        for tt in range(1, 41):
            s = vdot(vsmul(tt, pr.u1), pr.d)
            chk(s % pr.d2 == (tt * pr.sigma1) % pr.d2, f"{t}: sigma homo t={tt}")
        # TIE-ONLY-UNIT
        chk((pr.rho == 0) == (pr.d2 == 1), f"{t}: tie-only-unit")


# ---------- part B: Diff lemma rows t >= 2 (K2371, c = 0) ----------

def part_b(pairs, xmax=64):
    for pr in pairs:
        t, rho = pr.tag, pr.rho
        for x in range(2, xmax + 1):
            u = x * rho
            m = floorF(u)
            f = u - m
            chk(0 <= m <= x - 1, f"{t}: m-range x={x}")
            Diff = u * (x - u) - x * f * (1 - f)
            rhs = (x - 1) * (f - F(m, x - 1)) ** 2 + \
                F(m * x * (x - 1 - m), x - 1)
            chk(Diff == rhs, f"{t}: Diff identity x={x}")
            chk(Diff >= 0, f"{t}: Diff nonneg x={x}")
            chk((Diff == 0) == (rho == 0), f"{t}: Diff zero x={x}")
            rowmin = pr.exact_rowmin(x)
            eps2 = (f - F(1, 2)) ** 2
            chk(rowmin == F(x * x, pr.d2) - F(pr.d2, 4) + pr.d2 * eps2,
                f"{t}: rowmin closed x={x}")
            gap = rowmin - x * pr.Astar
            chk(gap == F(x * (x - 1), pr.d2) + pr.d2 * Diff / x,
                f"{t}: gap identity x={x}")
            chk(gap > 0, f"{t}: gap positive x={x}")


# ---------- part C: row-1 argmin and binder set ----------

def part_c(pairs):
    for pr in pairs:
        t = pr.tag
        bstar = F(1, 2) - pr.rho
        lo = floorF(bstar) - 6
        hi = floorF(bstar) + 7
        vals = [(pr.A_u(1, b), b) for b in range(lo, hi + 1)]
        mn = min(v for v, _ in vals)
        arg = sorted(b for v, b in vals if v == mn)
        if pr.rho > 0:
            chk(arg == [0], f"{t}: row1 argmin {arg}")
        else:
            chk(arg == [0, 1], f"{t}: row1 tie {arg}")
        chk(mn == pr.Astar, f"{t}: row1 min")
        for p in pr.binders():
            chk(pr.A_direct(p) == pr.Astar and pr.B_direct(p) == 1,
                f"{t}: binder world")


# ---------- part D: det-invariance of the lattice value ----------

def part_d(pairs_sel):
    # same d, different q1 (shifts and det changes): same T_plus, binder shifts
    by_d = {}
    for pr in pairs_sel:
        by_d.setdefault(pr.d, []).append(pr)
    checked = 0
    for d, group in by_d.items():
        if len(group) < 2:
            continue
        base = group[0]
        for pr in group[1:]:
            chk(pr.Tplus == base.Tplus, f"det-inv {pr.tag}: Tplus")
            chk(pr.sigma1 == base.sigma1 and pr.rho == base.rho,
                f"det-inv {pr.tag}: sigma1")
            chk(vsub(pr.pstar, pr.q1) == vsub(base.pstar, base.q1),
                f"det-inv {pr.tag}: binder offset")
            checked += 1
    return checked


# ---------- part E: brute-force box verification ----------

def part_e(pairs, cap=260):
    done = 0
    skipped = 0
    for pr in pairs:
        if done >= cap:
            break
        t = pr.tag
        prb_set = [vsub(vadd(pr.q1, pr.q2), p) for p in pr.binders()]
        R = 6
        for p in list(pr.binders()) + prb_set:
            R = max(R, abs(p[0]), abs(p[1]))
        if R + 4 > 40:
            skipped += 1
            continue
        R = R + 4
        done += 1
        fmin = None
        fmin2 = None
        fmax = None
        fmax2 = None
        bset = set(pr.binders())
        rset = set(prb_set)
        for x in range(-R, R + 1):
            for y in range(-R, R + 1):
                p = (x, y)
                B = pr.B_direct(p)
                if B > 0:
                    fv = pr.f_of(p)
                    if fmin is None or fv < fmin:
                        fmin = fv
                    if p not in bset and (fmin2 is None or fv < fmin2):
                        fmin2 = fv
                elif B < 0:
                    fv = pr.f_of(p)
                    if fmax is None or fv > fmax:
                        fmax = fv
                    if p not in rset and (fmax2 is None or fv > fmax2):
                        fmax2 = fv
        chk(fmin == pr.Tplus, f"{t}: brute min {fmin} vs {pr.Tplus}")
        chk(fmin2 > pr.Tplus, f"{t}: brute second min")
        chk(fmax == -pr.Tplus, f"{t}: brute max {fmax} vs {-pr.Tplus}")
        chk(fmax2 < -pr.Tplus, f"{t}: brute second max")
        for p in pr.binders():
            chk(pr.f_of(p) == pr.Tplus, f"{t}: binder value")
    return done, skipped


# ---------- part F: unit pairs and structured non-basis ----------

def part_f():
    # F1: ALL unit pairs on a grid: T_plus = 1/2, binders vertical neighbours
    cnt = 0
    for d in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
        v = (-d[1], d[0])
        for qx in range(-6, 7):
            for qy in range(-6, 7):
                pr = Pair((qx, qy), d, f"unit-{d}-{qx},{qy}")
                chk(pr.rho == 0, f"{pr.tag}: rho=0")
                chk(pr.Tplus == F(1, 2), f"{pr.tag}: Tplus=1/2")
                chk(sorted(pr.binders()) == sorted([vadd(pr.q1, v),
                                                    vadd(pr.q2, v)]),
                    f"{pr.tag}: vertical binders")
                cnt += 1
    # F2: structured non-basis primitive pairs (det not in {0,+-1}), rho>0
    nb = 0
    for d in [(2, 1), (1, 2), (2, 3), (3, 2), (1, 3), (3, 1), (2, -1),
              (3, -2), (4, 1), (1, 4), (3, 4), (5, 2)]:
        for q1 in [(0, 1), (1, 0), (0, 2), (2, 0), (1, 2), (0, -1),
                   (3, 1), (1, -2), (0, 3), (2, 2)]:
            if vdet(q1, d) in (0, 1, -1):
                continue
            pr = Pair(q1, d, f"nb-{d}-{q1}")
            chk(pr.d2 >= 2 and pr.rho > 0, f"{pr.tag}: non-unit rho>0")
            chk(pr.k not in (0, 1, -1), f"{pr.tag}: det non-basis")
            nb += 1
    # F3: basis pairs agree with K2371's q1-based formula
    rng = LCG(20261216)
    made = 0
    while made < 60:
        d = (rng.rand(-6, 6), rng.rand(-6, 6))
        if gcd2(d[0], d[1]) != 1:
            continue
        cands = [q for q in [(x, y) for x in range(-7, 8)
                             for y in range(-7, 8)]
                 if q != (0, 0) and vdet(q, d) == -1]
        if not cands:
            continue
        q1 = cands[rng.next() % len(cands)]
        pr = Pair(q1, d, f"bas-{made}")
        # K2371 formula: c = floor(tau/d2), w = q1 - c*d, (S-P)/2
        tau = vdot(q1, d)
        c = floorF(F(tau, pr.d2))
        w = vsub(q1, vsmul(c, d))
        chk(pr.Tplus == F(vdot(w, w) - vdot(w, d), 2),
            f"{pr.tag}: K2371 formula agreement")
        made += 1
    return cnt, nb, made


# ---------- part G: published cross-walks via the d-only route ----------

def part_g(data_dir):
    # mirror 44 rows: u1 from d = conv_{n-1} alone; q1 never used for the value
    with open(os.path.join(data_dir, "expected-mir-44.json")) as fh:
        mir44 = json.load(fh)
    for row in mir44["rows"]:
        C, n = row["c"], row["n"]
        cs = convs(C, 11)
        d = cs[n - 1]
        pr = Pair(vsub(cs[n], cs[n - 1]), d, f"mir44-C{C}-n{n}")
        chk(pr.Tplus == F(row["t_high"][0], row["t_high"][1]),
            f"mir44-C{C}-n{n}: t_high d-only route")
    # fwd 68 rows: d = conv_n
    with open(os.path.join(data_dir, "fwd-68.json")) as fh:
        fwd68 = json.load(fh)
    for row in fwd68:
        C, n = row["c"], row["n"]
        cs = convs(C, max(n, 2))
        d = cs[n]
        pr = Pair(cs[n - 1], d, f"fwd68-C{C}-n{n}")
        chk(pr.Tplus == F(row["t_high"][0], row["t_high"][1]),
            f"fwd68-C{C}-n{n}: t_high d-only route")
    # binder spot check for mirror rows (world coords via q1)
    for row in mir44["rows"][:12]:
        C, n = row["c"], row["n"]
        cs = convs(C, 11)
        q1 = vsub(cs[n], cs[n - 1])
        pr = Pair(q1, cs[n - 1], f"mirspot-C{C}-n{n}")
        chk(pr.pstar == vadd(q1, cs[n - 2]), f"mirspot-C{C}-n{n}: binder=q1+conv(n-2)")
    return len(mir44["rows"]), len(fwd68)


# ---------- instance families ----------

def build_pairs():
    pairs = []
    # random primitive pairs, det unconstrained
    rng = LCG(20261215)
    made = 0
    while made < 300:
        d = (rng.rand(-8, 8), rng.rand(-8, 8))
        if gcd2(d[0], d[1]) != 1:
            continue
        q1 = (rng.rand(-8, 8), rng.rand(-8, 8))
        pr = Pair(q1, d, f"rnd-{made}")
        pairs.append(pr)
        made += 1
    # random basis pairs (det = -1) for the K2371 agreement layer
    made = 0
    while made < 100:
        d = (rng.rand(-6, 6), rng.rand(-6, 6))
        if gcd2(d[0], d[1]) != 1:
            continue
        cands = [q for q in [(x, y) for x in range(-8, 9)
                             for y in range(-8, 9)]
                 if q != (0, 0) and vdet(q, d) == -1]
        if not cands:
            continue
        q1 = cands[rng.next() % len(cands)]
        pairs.append(Pair(q1, d, f"bas-r-{made}"))
        made += 1
    # unit pairs sample (heights and shifts)
    made = 0
    for d in [(1, 0), (0, 1)]:
        for h in range(-5, 6):
            q1 = (h, 2) if d == (1, 0) else (2, h)
            pairs.append(Pair(q1, d, f"unitp-{d}-{h}"))
            made += 1
    # structured non-basis
    for d in [(2, 1), (1, 2), (2, 3), (3, 2), (3, -2), (4, 1), (5, 2)]:
        for q1 in [(0, 1), (1, 1), (0, 2), (2, 1), (1, 2), (0, -1)]:
            if vdet(q1, d) in (0, 1, -1):
                continue
            pairs.append(Pair(q1, d, f"nbs-{d}-{q1}"))
    # metallic families (subset for the heavy parts)
    for C in range(1, 7):
        cs = convs(C, 9)
        for n in range(1, 10, 2):
            pairs.append(Pair(vsub(cs[n], cs[n - 1]), cs[n - 1],
                              f"mirp-C{C}-n{n}"))
        for n in range(2, 9, 2):
            pairs.append(Pair(cs[n - 1], cs[n], f"fwdp-C{C}-n{n}"))
    return pairs


def main():
    data_dir = sys.argv[1] if len(sys.argv) > 1 else "data"
    out_path = sys.argv[2] if len(sys.argv) > 2 else \
        "output/prim-thigh-log.json"

    pairs = build_pairs()
    fam = {}
    for pr in pairs:
        f = pr.tag.split("-")[0]
        fam[f] = fam.get(f, 0) + 1

    pre = (CHECKS, FAILS)
    part_a(pairs)
    a = (CHECKS - pre[0], FAILS - pre[1])

    pre = (CHECKS, FAILS)
    part_b(pairs, xmax=64)
    b = (CHECKS - pre[0], FAILS - pre[1])

    pre = (CHECKS, FAILS)
    part_c(pairs)
    c = (CHECKS - pre[0], FAILS - pre[1])

    pre = (CHECKS, FAILS)
    dchk = part_d(pairs)
    d = (CHECKS - pre[0], FAILS - pre[1])

    pre = (CHECKS, FAILS)
    sel_e = ([p for p in pairs if p.tag.startswith(("unitp", "nbs", "mirp",
                                                    "fwdp"))]
             + [p for p in pairs if p.tag.startswith("bas-r")][:60]
             + [p for p in pairs if p.tag.startswith("rnd")][:140])
    edone, eskipped = part_e(sel_e, cap=320)
    e = (CHECKS - pre[0], FAILS - pre[1])

    pre = (CHECKS, FAILS)
    fu, fnb, fbas = part_f()
    f = (CHECKS - pre[0], FAILS - pre[1])

    pre = (CHECKS, FAILS)
    nmir, nfwd = part_g(data_dir)
    g = (CHECKS - pre[0], FAILS - pre[1])

    result = {
        "theorem": "PRIM-THIGH",
        "pairs": len(pairs),
        "families": fam,
        "part_a_identities": {"checks": a[0], "failures": a[1]},
        "part_b_diff_rows": {"checks": b[0], "failures": b[1]},
        "part_c_row1": {"checks": c[0], "failures": c[1]},
        "part_d_det_invariance": {"checks": d[0], "failures": d[1],
                                  "groups_checked": dchk},
        "part_e_brute_box": {"checks": e[0], "failures": e[1],
                            "bruted": edone, "skipped_large": eskipped},
        "part_f_unit_nonbasis": {
            "checks": f[0], "failures": f[1],
            "unit_grid": fu, "nonbasis": fnb, "basis_agree": fbas,
        },
        "part_g_published": {
            "checks": g[0], "failures": g[1],
            "mirror44": nmir, "fwd68": nfwd,
        },
        "totals": {"checks": CHECKS, "failures": FAILS},
        "float_used": False,
        "deterministic": "LCG seed 20261215",
    }
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as fh:
        json.dump(result, fh, sort_keys=True, indent=1)
        fh.write("\n")
    if FAIL_MSGS:
        print("FAILURES (first 40):")
        for msg in FAIL_MSGS:
            print("  " + msg)
    status = "PRIMTHIGH_OK" if FAILS == 0 else "PRIMTHIGH_FAIL"
    print(f"{status} checks={CHECKS} failures={FAILS}")
    return 0 if FAILS == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
