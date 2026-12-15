#!/usr/bin/env python3
"""K2373 kit: GEN-THIGH -- lattice-wide band edges for ALL pairs, ANY g >= 1.

Theorem (hand proof; every identity and finite instance here is machine-checked):

  For ANY pair {q1, q2} in Z^2 with d := q2 - q1 != 0 and g = gcd(d) >= 1,
  let dg = d/g (primitive), vg = perp(dg) = (-dg_y, dg_x), v = perp(d),
  d2g = |dg|^2, d2 = |d|^2 = g^2*d2g. Let w be ANY solution of

      vg.w = 1                          (exists: vg primitive)

  and let sigma_1 = (w.dg) mod d2g in [0, d2g), rho = sigma_1/d2g,
  delta_1 = dist(rho - g/2, Z). Then:

    * rows: B_p = v.u = g*(vg.u), so rows are t' = vg.u in Z; on row t'
      every point is u = t'*w + s*dg (s in Z) and
      A(u) = d2g*(s - s*)^2 + t'^2/d2g - d2/4,
      s* = g/2 - t'*(w.dg)/d2g  (dist(s*,Z) = dist(t'*rho - g/2, Z));
    * **T_plus_lat = [1/d2g - d2/4 + d2g*delta_1^2] / (2g)** (row t' = 1),
      T_minus_lat = -T_plus_lat, binder = q1 + w + s1*dg with s1 the
      nearest integer(s) to g/2 - rho (two-way tie iff delta_1 = 1/2);
    * for g >= 2 every row t' >= 2 loses STRICTLY to row 1:
      A_min(t') - t'*A_min(1) >= d2g*(3t'-4)/4 > 0
      (proof: (t'^2-t')/d2g + (t'-1)*d2/4 >= (t'-1)*g^2*d2g/4
       >= t'*d2g/4 >= d2g*(t'*delta_1^2 - delta(t')^2), using
       delta(t')^2 >= 0 and t'*delta_1^2 <= t'/4);
      for g = 1 this is exactly K2372 (Diff identity);
    * UNIFIED closed form, all g >= 1:
      T_plus_lat = [1/d2g - d2/4 + d2g*dist(rho - g/2, Z)^2] / (2g)
      (g = 1 recovers K2372's (1/d2 - d2*rho*(1-rho))/2 verbatim);
    * TIE-CLASS-ALLG: two-way tie iff (g odd AND d2g = 1) or
      (g even AND d2g = 2). g = 1 recovers TIE-ONLY-UNIT. Proof of the
      new part: g odd tie needs sigma_1 = 0, i.e. rho = 0 for the
      primitive pair (0, dg), i.e. d2g = 1 by K2372; g even tie needs
      sigma_1 = d2g/2, then 2w = dg + (2/d2g)*vg in the orthogonal
      frame forces d2g | 2, and d2g = 1 gives sigma_1 = 1/2 not an
      integer, so d2g = 2 (rho = 1/2 forced).
    * BAND-EMPTY-G2: for g >= 2, T_plus_lat <= 0 with equality iff
      d in {+/-(2,0), +/-(0,2)}: T_plus <= [1/d2g - (g^2-1)*d2g/4]/(2g)
      using delta_1^2 <= 1/4; d2g >= 2 gives 1/d2g <= d2g/4 so the
      bracket is <= -d2g/2 < 0; d2g = 1 forces sigma_1 = 0, rho = 0,
      delta_1 = dist(-g/2, Z), bracket = 1 - g^2/4 + delta_1^2 which
      is 0 exactly at g = 2 and negative otherwise.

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


def gcd2(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def floorF(x):
    return math.floor(x)


def distZ(x):
    """dist(x, Z) for a Fraction x, as a Fraction in [0, 1/2]."""
    n = floorF(x)
    d1 = x - n
    d2 = n + 1 - x
    return d1 if d1 <= d2 else d2


class LCG:
    def __init__(self, seed):
        self.s = seed

    def next(self):
        self.s = (self.s * 1103515245 + 12345) % (2 ** 31)
        return self.s

    def rand(self, lo, hi):
        return lo + self.next() % (hi - lo + 1)


class GPair:
    """A pair {q1, q1+d} with ANY d != 0 (any g >= 1). Lattice data from d."""

    def __init__(self, q1, d, tag):
        assert d != (0, 0), tag
        self.tag = tag
        self.q1 = q1
        self.d = d
        self.g = gcd2(d[0], d[1])
        assert self.g >= 1
        self.dg = (d[0] // self.g, d[1] // self.g)
        self.vg = (-self.dg[1], self.dg[0])
        self.v = (-d[1], d[0])
        self.d2g = vdot(self.dg, self.dg)
        self.d2 = vdot(d, d)
        assert self.d2 == self.g * self.g * self.d2g, tag
        w0 = egcd_solve(self.vg[0], self.vg[1])
        assert self.vg[0] * w0[0] + self.vg[1] * w0[1] == 1, tag
        self.w = w0
        self.sigr = vdot(w0, self.dg)          # w.dg (any representative)
        self.sigma1 = self.sigr % self.d2g     # canonical in [0, d2g)
        self.rho = F(self.sigma1, self.d2g)
        self.delta1 = distZ(self.rho - F(self.g, 2))
        self.Amin1 = F(1, self.d2g) - F(self.d2, 4) + self.d2g * self.delta1 ** 2
        self.Tplus = self.Amin1 / (2 * self.g)
        # row-1 argmin over s (u = w + s*dg)
        sstar = F(self.g, 2) - F(self.sigr, self.d2g)
        s0 = floorF(sstar)
        vals = [(self.Auu(vadd(self.w, vsmul(s, self.dg))), s)
                for s in range(s0 - 2, s0 + 4)]
        mn = min(v for v, _ in vals)
        self.binder_s = sorted(s for v, s in vals if v == mn)
        self.binders_u = [vadd(self.w, vsmul(s, self.dg))
                          for s in self.binder_s]
        self.is_tie = (len(self.binder_s) == 2)

    # --- lattice quantities in offset coords u = p - q1 ---
    def Auu(self, u):
        return vdot(u, vsub(u, self.d))

    def Buu(self, u):
        return vdot(self.v, u)

    def f_u(self, u):
        return F(self.Auu(u), 2 * self.Buu(u))

    def row_points(self, tp, s):
        return vadd(vsmul(tp, self.w), vsmul(s, self.dg))

    def row_sstar(self, tp):
        return F(self.g, 2) - F(tp * self.sigr, self.d2g)

    def row_delta(self, tp):
        return distZ(F(tp * self.sigma1, self.d2g) - F(self.g, 2))

    def row_min(self, tp):
        """Exact min of A over row tp (scan s near s*)."""
        s0 = floorF(self.row_sstar(tp))
        return min(self.Auu(self.row_points(tp, s))
                   for s in range(s0 - 2, s0 + 4))

    def row_argmin(self, tp):
        s0 = floorF(self.row_sstar(tp))
        vals = [(self.Auu(self.row_points(tp, s)), s)
                for s in range(s0 - 2, s0 + 4)]
        mn = min(v for v, _ in vals)
        return mn, sorted(s for v, s in vals if v == mn)

    def tie_pred(self):
        return (self.g % 2 == 1 and self.d2g == 1) or \
               (self.g % 2 == 0 and self.d2g == 2)


# ---------- part A: core identities ----------

def part_a(pairs):
    for pr in pairs:
        t = pr.tag
        chk(vdot(pr.vg, pr.w) == 1, f"{t}: vg.w=1")
        chk(0 <= pr.sigma1 < pr.d2g, f"{t}: sigma1 range")
        chk(pr.d2 == pr.g * pr.g * pr.d2g, f"{t}: d2 = g^2 d2g")
        # row membership: vg.u = t' for u = t'*w + s*dg
        for tp in range(1, 7):
            for s in range(-3, 4):
                u = pr.row_points(tp, s)
                chk(vdot(pr.vg, u) == tp, f"{t}: row membership tp={tp}")
                chk(pr.Buu(u) == pr.g * tp, f"{t}: B = g*tp")
        # row quadratic decomposition (exact, all s)
        for tp in range(1, 7):
            sstar = pr.row_sstar(tp)
            for s in range(-3, 4):
                u = pr.row_points(tp, s)
                rhs = F(tp * tp, pr.d2g) - F(pr.d2, 4) + \
                    pr.d2g * (s - sstar) ** 2
                chk(pr.Auu(u) == rhs, f"{t}: row decomp tp={tp} s={s}")
        # sigma homomorphism along rows
        for tp in range(1, 25):
            chk(vdot(pr.row_points(tp, 0), pr.dg) % pr.d2g ==
                (tp * pr.sigma1) % pr.d2g, f"{t}: sigma homo tp={tp}")
        # dist(s*, Z) = dist(t'*rho - g/2, Z)
        for tp in range(1, 17):
            chk(distZ(pr.row_sstar(tp)) == pr.row_delta(tp),
                f"{t}: s* dist tp={tp}")
        # reflection symmetry u -> d - u: A same, B negated
        for u in [(0, 0), pr.d, pr.w, (1, 1), (-2, 3), (5, -4)]:
            ur = vsub(pr.d, u)
            chk(pr.Auu(ur) == pr.Auu(u), f"{t}: refl A")
            chk(pr.Buu(ur) == -pr.Buu(u), f"{t}: refl B")
        # label swap: pair {q2, q2 - d} has same T_plus, binder = reflected
        pr2 = GPair(vadd(pr.q1, pr.d), vsub((0, 0), pr.d), t + "-swap")
        chk(pr2.sigma1 == pr.sigma1 and pr2.delta1 == pr.delta1,
            f"{t}: swap sigma/delta")
        chk(pr2.Tplus == pr.Tplus, f"{t}: swap Tplus")
        # binder(label2) in WORLD coords == reflected binder(label1) in
        # world coords (offsets live in different frames: q2 vs q1)
        w2 = set(vadd(pr2.q1, u) for u in pr2.binders_u)
        w1r = set(vadd(pr.q1, vsub(pr.d, u)) for u in pr.binders_u)
        chk(w2 == w1r, f"{t}: swap binder world set")


# ---------- part B: rows t' >= 2 lose strictly (g >= 2 bound) ----------

def part_b(pairs, tpmax=16):
    for pr in pairs:
        t = pr.tag
        for tp in range(1, tpmax + 1):
            rm = pr.row_min(tp)
            closed = F(tp * tp, pr.d2g) - F(pr.d2, 4) + \
                pr.d2g * pr.row_delta(tp) ** 2
            chk(rm == closed, f"{t}: rowmin closed tp={tp}")
            if tp == 1:
                chk(rm == pr.Amin1, f"{t}: row1 = Amin1")
            else:
                gap = rm - tp * pr.Amin1
                chk(gap > 0, f"{t}: gap>0 tp={tp}")
                if pr.g >= 2:
                    chk(gap >= F(pr.d2g * (3 * tp - 4), 4),
                        f"{t}: gap bound tp={tp}")


# ---------- part C: row-1 argmin and binders ----------

def part_c(pairs):
    for pr in pairs:
        t = pr.tag
        mn, arg = pr.row_argmin(1)
        chk(mn == pr.Amin1, f"{t}: row1 min = Amin1")
        chk(pr.is_tie == (pr.delta1 == F(1, 2)), f"{t}: tie iff delta=1/2")
        chk(pr.is_tie == pr.tie_pred(), f"{t}: tie classification")
        if pr.is_tie:
            chk(arg == [pr.binder_s[0], pr.binder_s[0] + 1],
                f"{t}: tie consecutive s")
        else:
            chk(len(arg) == 1, f"{t}: unique argmin")
        for u in pr.binders_u:
            chk(pr.Auu(u) == pr.Amin1, f"{t}: binder A")
            chk(pr.Buu(u) == pr.g, f"{t}: binder B=g")
            ur = vsub(pr.d, u)
            chk(pr.f_u(ur) == -pr.Tplus, f"{t}: refl binder f")


# ---------- part D: tie census + band-empty census ----------

def part_d(census):
    ties = []
    zeros = []
    for pr in census:
        t = pr.tag
        chk(pr.is_tie == pr.tie_pred(), f"{t}: census tie class")
        chk(pr.is_tie == (pr.delta1 == F(1, 2)), f"{t}: census delta tie")
        if pr.g == 1:
            chk(pr.is_tie == (pr.d2 == 1), f"{t}: TIE-ONLY-UNIT")
        if pr.is_tie:
            ties.append(pr.d)
        if pr.g >= 2:
            chk(pr.Tplus <= 0, f"{t}: band-empty g2 Tplus<=0")
            if pr.Tplus == 0:
                zeros.append(pr.d)
                chk(pr.d in [(2, 0), (-2, 0), (0, 2), (0, -2)],
                    f"{t}: zero case")
            else:
                chk(pr.d not in [(2, 0), (-2, 0), (0, 2), (0, -2)],
                    f"{t}: nonzero case")
    chk(set(zeros) == {(2, 0), (-2, 0), (0, 2), (0, -2)},
        "zeros exactly the 4 axis doubles")
    return ties, zeros


# ---------- part E: brute-force box ----------

def part_e(pairs, cap_r=26):
    bruted = 0
    skipped = 0
    pts = 0
    for pr in pairs:
        t = pr.tag
        c = (pr.d[0] // 2, pr.d[1] // 2)
        R = 6
        for u in list(pr.binders_u) + [vsub(pr.d, u) for u in pr.binders_u]:
            uu = vsub(u, c)
            R = max(R, abs(uu[0]), abs(uu[1]))
        R += 3
        if R > cap_r:
            skipped += 1
            continue
        bruted += 1
        p_num = pr.Tplus.numerator
        p_den = pr.Tplus.denominator
        bset = set(pr.binders_u)
        rset = set(vsub(pr.d, u) for u in pr.binders_u)
        # integer tracking: f = A/(2B); compare via cross multiplication
        minAB = None   # (A, B) of current min on B>0
        min2f = None   # second smallest Fraction on B>0
        maxAB = None
        max2f = None
        amins = set()
        amaxes = set()
        for x in range(-R, R + 1):
            for y in range(-R, R + 1):
                u = vadd(c, (x, y))
                B = pr.Buu(u)
                if B == 0:
                    continue
                A = pr.Auu(u)
                pts += 1
                if B > 0:
                    chk(A * p_den >= 2 * B * p_num, f"{t}: box f>=Tplus")
                    if minAB is None or A * minAB[1] < minAB[0] * B:
                        minAB = (A, B)
                        amins = {u}
                    elif A * minAB[1] == minAB[0] * B:
                        amins.add(u)
                    else:
                        f = F(A, 2 * B)
                        if min2f is None or f < min2f:
                            min2f = f
                else:
                    chk(A * p_den >= -2 * B * p_num, f"{t}: box f<=Tminus")
                    if maxAB is None or A * maxAB[1] > maxAB[0] * B:
                        maxAB = (A, B)
                        amaxes = {u}
                    elif A * maxAB[1] == maxAB[0] * B:
                        amaxes.add(u)
                    else:
                        f = F(A, 2 * B)
                        if max2f is None or f > max2f:
                            max2f = f
        fmin = F(minAB[0], 2 * minAB[1])
        fmax = F(maxAB[0], 2 * maxAB[1])
        chk(fmin == pr.Tplus, f"{t}: box min = Tplus")
        chk(fmax == -pr.Tplus, f"{t}: box max = -Tplus")
        chk(amins == bset, f"{t}: box argmin = binders")
        chk(amaxes == rset, f"{t}: box argmax = refl binders")
        chk(len(amins) == (2 if pr.is_tie else 1), f"{t}: box tie count")
        chk(min2f is None or min2f > pr.Tplus, f"{t}: box second > min")
        chk(max2f is None or max2f < -pr.Tplus, f"{t}: box second < max")
    return bruted, skipped, pts


# ---------- part F: g = 1 unification with K2372 ----------

def part_f(pairs_g1):
    agree = 0
    for pr in pairs_g1:
        t = pr.tag
        chk(pr.g == 1, f"{t}: g1 family")
        # K2372 canonical u1: v.u1 = 1, 0 <= u1.d < d2
        u0 = egcd_solve(pr.v[0], pr.v[1])
        ell = floorF(F(vdot(u0, pr.d), pr.d2))
        u1 = vsub(u0, vsmul(ell, pr.d))
        chk(vdot(pr.v, u1) == 1, f"{t}: v.u1")
        chk(0 <= vdot(u1, pr.d) < pr.d2, f"{t}: u1.d range")
        chk(vdot(u1, pr.d) == pr.sigma1, f"{t}: u1.d = sigma1")
        T2u = vdot(u1, u1)
        chk(T2u * pr.d2 - pr.sigma1 ** 2 == 1, f"{t}: lagrange")
        kTplus = F(T2u - pr.sigma1, 2)
        chk(kTplus == pr.Tplus, f"{t}: K2372 Tplus agree")
        chk(pr.Amin1 == F(1, pr.d2) - pr.d2 * pr.rho * (1 - pr.rho),
            f"{t}: Astar form")
        kb = {vadd(pr.q1, u1)}
        if pr.rho == 0:
            kb.add(vadd(pr.q1, vadd(u1, pr.d)))
        chk(set(vadd(pr.q1, u) for u in pr.binders_u) == kb,
            f"{t}: binder set agree")
        chk((pr.rho == 0) == (pr.d2 == 1), f"{t}: tie-only-unit")
        agree += 1
    return agree


# ---------- pair construction ----------

def build_pairs():
    rng = LCG(20261215)
    pairs = []

    def rndq1():
        return (rng.rand(-6, 6), rng.rand(-6, 6))

    # rnd: random g >= 2 pairs
    for i in range(150):
        while True:
            a = rng.rand(-12, 12)
            b = rng.rand(-12, 12)
            if gcd2(a, b) == 1 and (a, b) != (0, 0):
                dgx, dgy = a, b
                break
        g = rng.rand(2, 9)
        pairs.append(GPair(rndq1(), (g * dgx, g * dgy), f"rnd-{i}"))
    # edge cases
    edges = [(2, 0), (0, 2), (-2, 0), (0, -2), (2, 2), (2, -2), (-2, 2),
             (-2, -2), (3, 0), (0, 3), (4, 0), (6, 0), (0, 6), (4, 2),
             (2, 4), (6, 3), (3, 3), (9, 3), (6, 2), (4, 4), (8, 4),
             (10, 5), (4, -2), (6, -6), (12, 8), (8, 12)]
    for i, d in enumerate(edges):
        pairs.append(GPair((1, 1), d, f"edge-{i}"))
    # unit dg family: d = g * unit
    for g in range(2, 10):
        pairs.append(GPair((2, -1), (g, 0), f"unitg-h{g}"))
        pairs.append(GPair((2, -1), (0, g), f"unitg-v{g}"))
    # diagonal family: d = g * (1, +-1)  (tie family for even g)
    for g in range(2, 10):
        pairs.append(GPair((-1, 2), (g, g), f"diag-pp{g}"))
        pairs.append(GPair((-1, 2), (g, -g), f"diag-pn{g}"))
    # g = 1 random (unification part F + general identities)
    for i in range(100):
        while True:
            a = rng.rand(-14, 14)
            b = rng.rand(-14, 14)
            if gcd2(a, b) == 1 and (a, b) != (0, 0):
                break
        pairs.append(GPair(rndq1(), (a, b), f"g1-{i}"))
    return pairs


def build_census():
    pairs = []
    for dx in range(-6, 7):
        for dy in range(-6, 7):
            if (dx, dy) == (0, 0):
                continue
            pairs.append(GPair((3, -2), (dx, dy), f"census-{dx}-{dy}"))
    return pairs


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else \
        "output/gen-thigh-log.json"

    pairs = build_pairs()
    census = build_census()
    fam = {}
    for pr in pairs:
        f = pr.tag.split("-")[0]
        fam[f] = fam.get(f, 0) + 1

    pre = (CHECKS, FAILS)
    part_a(pairs)
    a = (CHECKS - pre[0], FAILS - pre[1])

    pre = (CHECKS, FAILS)
    part_b(pairs, tpmax=16)
    b = (CHECKS - pre[0], FAILS - pre[1])

    pre = (CHECKS, FAILS)
    part_c(pairs)
    c = (CHECKS - pre[0], FAILS - pre[1])

    pre = (CHECKS, FAILS)
    ties, zeros = part_d(census)
    d = (CHECKS - pre[0], FAILS - pre[1])

    pre = (CHECKS, FAILS)
    sel_e = [p for p in pairs if not p.tag.startswith("g1")]
    edone, eskipped, epts = part_e(sel_e, cap_r=26)
    e = (CHECKS - pre[0], FAILS - pre[1])

    pre = (CHECKS, FAILS)
    fg1 = part_f([p for p in pairs if p.tag.startswith("g1")])
    f = (CHECKS - pre[0], FAILS - pre[1])

    result = {
        "theorem": "GEN-THIGH",
        "pairs": len(pairs),
        "families": fam,
        "census_pairs": len(census),
        "part_a_identities": {"checks": a[0], "failures": a[1]},
        "part_b_rows": {"checks": b[0], "failures": b[1]},
        "part_c_row1_binders": {"checks": c[0], "failures": c[1]},
        "part_d_tie_band_census": {
            "checks": d[0], "failures": d[1],
            "tie_ds": sorted(ties),
            "zero_Tplus_ds": sorted(set(zeros)),
        },
        "part_e_brute_box": {
            "checks": e[0], "failures": e[1],
            "bruted": edone, "skipped_large": eskipped,
            "points_scanned": epts,
        },
        "part_f_g1_unification": {
            "checks": f[0], "failures": f[1], "g1_pairs": fg1,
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
    status = "GENTHIGH_OK" if FAILS == 0 else "GENTHIGH_FAIL"
    print(f"{status} checks={CHECKS} failures={FAILS}")
    return 0 if FAILS == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
