#!/usr/bin/env python3
"""K2374 kit: LATTICE-2TIE-CLASSIFICATION -- the unrestricted-lattice
exact 2-tie trichotomy, closing the THIGH line at lattice level.

Framework (K2364): pair {q1, q2}, d = q2 - q1, v = perp(d),
A_p = (p-q1).(p-q2), B_p = v.(p-q1), phi_lam(p) = A_p - 2*lam*B_p
(= |p-s|^2 - R^2, the witness circle through q1, q2 at parameter lam).
EXACT 2-TIE at lam: phi_lam >= 0 on Z^2 with equality EXACTLY on
{q1, q2} (the pair ties for the minimum of phi_lam at 0, uniquely).

Band semantics (K2366/K2371/K2372/K2373): admissible lam form the open
band (T_minus_lat, T_plus_lat), where T_plus_lat = min f over B > 0,
T_minus_lat = max f over B < 0, f = A/(2B); T_minus_lat = -T_plus_lat.

Theorems of this kit (hand proofs; machine-checked here):

* TRICHOTOMY (from K2372/K2373 closed forms):
  - T_plus_lat > 0  iff  d in {+/-(1,0), (0,+-1)}   (axis unit, =1/2)
  - T_plus_lat = 0  iff  d in {(+-1,+-1)} (g=1, d2=2, sigma_1=1 forced)
                      or d in {+/-(2,0), (0,+-2)}   (g=2, d'2=1)
  - T_plus_lat < 0  otherwise.
  g=1 proof: T_plus = (1 - sigma_1*(d2 - sigma_1))/(2*d2);
  sigma_1 = 0 iff d2 = 1 (K2372 TIE-ONLY-UNIT) -> positive case;
  sigma_1*(d2-sigma_1) = 1 iff sigma_1 = 1, d2 = 2 -> zero case;
  otherwise the product is >= 2 -> negative. g>=2: K2373 BAND-EMPTY-G2.
* LATTICE-2TIE-CLASS: an exact 2-tie exists on the unrestricted lattice
  IFF d is an axis unit vector; the admissible band is (-1/2, 1/2).
  - If T_plus < 0 then T_minus = -T_plus > 0 > T_plus, so EVERY lam
    has a strictly-inside lattice point (lam > T_plus -> the binder,
    phi = 2B(T_plus - lam) < 0; lam <= T_plus < T_minus -> the
    reflected binder). No witness circle exists for any lam.
  - If T_plus = 0 then only lam = 0 has phi >= 0 everywhere, but the
    binder(s) and reflected binder(s) also give phi = 0 (>= 4-way tie);
    every lam != 0 has a strictly-inside point. No exact 2-tie.
  - If T_plus = 1/2 (axis unit): lam in (-1/2, 1/2) has phi > 0 off
    the pair (exact 2-tie); lam = +-1/2 adds the binder (3-way);
    |lam| > 1/2 has strictly-inside points.
  Hence TIEDIR(Z^2) = TIEDIR2(Z^2) = {+(1,0), -(1,0), +(0,1), -(0,1)}:
  the unrestricted lattice is the minimal tie-direction set, and every
  other tie direction (e.g. the diagonals of TIEDIR(H1), the metallic
  families) is intrinsically a DOMAIN phenomenon.
* COR-BOARD-220: on the 11x11 board the lattice-admissible pairs are
  exactly the 220 axis-adjacent pairs -- matching K2367 B1's census of
  nonempty board bands exactly. Trichotomy counts on the board (with
  d normalized to dx>0 or dx=0,dy>0 per unordered pair):
  220 POS / 398 ZERO / 6642 NEG (and g>=2: 2768, g=1: 4492, both
  matching K2367 B1's published numbers). Note the g=2 ZERO class
  (axis doubles) has a midrow killer strictly inside EVERY circle
  (B=0, A=-1), so even lam=0 admits no 2-tie -- K2368's midrow
  insight as the sharp boundary case of the trichotomy.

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
    n = floorF(x)
    d1 = x - n
    d2 = n + 1 - x
    return d1 if d1 <= d2 else d2


AXIS_UNITS = [(1, 0), (-1, 0), (0, 1), (0, -1)]
ZERO_DS = [(1, 1), (1, -1), (-1, 1), (-1, -1),
           (2, 0), (-2, 0), (0, 2), (0, -2)]


class GPair:
    """Lattice data of {q1, q1+d} for ANY d != 0 (K2373 GEN-THIGH)."""

    def __init__(self, q1, d, tag):
        assert d != (0, 0), tag
        self.tag = tag
        self.q1 = q1
        self.d = d
        self.g = gcd2(d[0], d[1])
        self.dg = (d[0] // self.g, d[1] // self.g)
        self.vg = (-self.dg[1], self.dg[0])
        self.v = (-d[1], d[0])
        self.d2g = vdot(self.dg, self.dg)
        self.d2 = vdot(d, d)
        w0 = egcd_solve(self.vg[0], self.vg[1])
        assert self.vg[0] * w0[0] + self.vg[1] * w0[1] == 1, tag
        self.w = w0
        self.sigr = vdot(w0, self.dg)
        self.sigma1 = self.sigr % self.d2g
        self.rho = F(self.sigma1, self.d2g)
        self.delta1 = distZ(self.rho - F(self.g, 2))
        self.Amin1 = F(1, self.d2g) - F(self.d2, 4) + self.d2g * self.delta1 ** 2
        self.Tplus = self.Amin1 / (2 * self.g)
        sstar = F(self.g, 2) - F(self.sigr, self.d2g)
        s0 = floorF(sstar)
        vals = [(self.Auu(vadd(self.w, vsmul(s, self.dg))), s)
                for s in range(s0 - 2, s0 + 4)]
        mn = min(v for v, _ in vals)
        self.binders_u = [vadd(self.w, vsmul(s, self.dg))
                          for s in sorted(s for v, s in vals if v == mn)]
        self.is_tie = (len(self.binders_u) == 2)
        self.klass = self.classify()

    def Auu(self, u):
        return vdot(u, vsub(u, self.d))

    def Buu(self, u):
        return vdot(self.v, u)

    def f_u(self, u):
        return F(self.Auu(u), 2 * self.Buu(u))

    def phi(self, u, lam):
        return self.Auu(u) - 2 * lam * self.Buu(u)

    def classify(self):
        if self.d in AXIS_UNITS:
            return "POS"
        if self.d in ZERO_DS:
            return "ZERO"
        return "NEG"

    def violator(self, lam):
        """Predicted strictly-inside point (u offset) for this lam."""
        if lam > self.Tplus:
            return self.binders_u[0]
        return vsub(self.d, self.binders_u[0])


# ---------- part A: trichotomy census ----------

def part_a():
    n = {"POS": 0, "ZERO": 0, "NEG": 0}
    for dx in range(-8, 9):
        for dy in range(-8, 9):
            if (dx, dy) == (0, 0):
                continue
            pr = GPair((3, -2), (dx, dy), f"census-{dx}-{dy}")
            k = pr.klass
            n[k] += 1
            if k == "POS":
                chk(pr.Tplus == F(1, 2), f"{pr.tag}: POS value")
                chk(pr.g == 1 and pr.d2 == 1, f"{pr.tag}: POS d2")
            elif k == "ZERO":
                chk(pr.Tplus == 0, f"{pr.tag}: ZERO value")
                if pr.g == 1:
                    chk(pr.d2 == 2 and pr.sigma1 == 1, f"{pr.tag}: ZERO g1")
                else:
                    chk(pr.g == 2 and pr.d2g == 1, f"{pr.tag}: ZERO g2")
            else:
                chk(pr.Tplus < 0, f"{pr.tag}: NEG value")
                if pr.g == 1:
                    chk(pr.sigma1 * (pr.d2 - pr.sigma1) >= 2,
                        f"{pr.tag}: NEG g1 product")
                    chk(pr.Tplus == F(1 - pr.sigma1 * (pr.d2 - pr.sigma1),
                                      2 * pr.d2), f"{pr.tag}: g1 closed")
                else:
                    chk(pr.d not in ZERO_DS and pr.d not in AXIS_UNITS,
                        f"{pr.tag}: NEG membership")
    chk(n["POS"] == 4, "census POS count")
    chk(n["ZERO"] == 8, "census ZERO count")
    chk(n["NEG"] == 288 - 12, "census NEG count")
    return n


# ---------- part B: admissibility brute (phi scan in a box) ----------

def part_b(pairs, lams):
    for pr in pairs:
        t = pr.tag
        c = (pr.d[0] // 2, pr.d[1] // 2)
        R = 8
        for u in list(pr.binders_u) + [vsub(pr.d, u) for u in pr.binders_u]:
            uu = vsub(u, c)
            R = max(R, abs(uu[0]), abs(uu[1]))
        R = R + 3
        box = [vadd(c, (x, y)) for x in range(-R, R + 1)
               for y in range(-R, R + 1)]
        for lam in lams:
            negs = [u for u in box if pr.phi(u, lam) < 0]
            zeros = set(u for u in box if pr.phi(u, lam) == 0)
            chk(pr.phi((0, 0), lam) == 0 and pr.phi(pr.d, lam) == 0,
                f"{t}: pair on circle lam={lam}")
            if pr.klass == "POS":
                if -F(1, 2) < lam < F(1, 2):
                    chk(len(negs) == 0, f"{t}: no inside lam={lam}")
                    chk(zeros == {(0, 0), pr.d}, f"{t}: exact2 lam={lam}")
                elif lam in (F(1, 2), F(-1, 2)):
                    chk(len(negs) == 0, f"{t}: boundary no inside lam={lam}")
                    chk(zeros > {(0, 0), pr.d}, f"{t}: 3way lam={lam}")
                else:
                    chk(len(negs) > 0, f"{t}: outside inside lam={lam}")
            elif pr.klass == "ZERO":
                if pr.g == 2:
                    # axis doubles: the midrow killer u = d/2 = d' has
                    # B = 0 and A = -1, so it is strictly inside EVERY
                    # circle (K2368 midrow insight): no lam admits.
                    chk(len(negs) > 0, f"{t}: g2 midrow inside lam={lam}")
                    mid = pr.dg
                    chk(pr.Buu(mid) == 0 and pr.Auu(mid) == -1,
                        f"{t}: midrow killer lam={lam}")
                    chk(pr.phi(mid, lam) == -1, f"{t}: midrow phi lam={lam}")
                else:
                    # g=1 diagonals: no midrow; lam=0 has phi = A >= 0
                    # everywhere but a 4-way tie on the circle.
                    if lam == 0:
                        chk(len(negs) == 0, f"{t}: zero-lam no inside")
                        chk(len(zeros) >= 4, f"{t}: zero-lam 4way")
                        chk(set(pr.binders_u) <= zeros and
                            {vsub(pr.d, u) for u in pr.binders_u} <= zeros,
                            f"{t}: zero-lam binders on circle")
                    else:
                        chk(len(negs) > 0, f"{t}: nonzero lam inside")
            else:
                chk(len(negs) > 0, f"{t}: NEG inside lam={lam}")
                vio = pr.violator(lam)
                chk(vio in box, f"{t}: violator in box lam={lam}")
                chk(pr.phi(vio, lam) < 0, f"{t}: violator phi<0 lam={lam}")
                # violator is a genuine lattice point of the row structure
                chk(pr.Buu(vio) != 0, f"{t}: violator B!=0 lam={lam}")


# ---------- part C: 11x11 board cross-walk ----------

def part_c():
    pts = [(x, y) for x in range(11) for y in range(11)]
    n = {"POS": 0, "ZERO": 0, "NEG": 0}
    ng2 = 0
    pos_pairs = []
    for i, p1 in enumerate(pts):
        for p2 in pts[i + 1:]:
            d = vsub(p2, p1)
            pr = GPair(p1, d, "board")
            n[pr.klass] += 1
            if pr.g >= 2:
                ng2 += 1
            if pr.klass == "POS":
                pos_pairs.append((p1, p2))
    chk(n["POS"] == 220, "board POS == 220 (K2367 B1)")
    chk(n["ZERO"] == 398, "board ZERO == 398 (normalized d)")
    chk(n["NEG"] == 6642, "board NEG == 6642")
    chk(ng2 == 2768, "board g>=2 == 2768 (K2367 B1)")
    chk(n["POS"] + n["ZERO"] + n["NEG"] == 7260, "board total 7260")
    # the POS pairs are exactly the axis-adjacent pairs
    adj = set()
    for (x, y) in pts:
        for e in [(1, 0), (0, 1)]:
            q = (x + e[0], y + e[1])
            if q in pts:
                adj.add(((x, y), q))
    chk(set(pos_pairs) == adj and len(adj) == 220, "POS == axis-adjacent")
    return n, ng2


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else \
        "output/lattice2tie-log.json"

    pre = (CHECKS, FAILS)
    census = part_a()
    a = (CHECKS - pre[0], FAILS - pre[1])

    # sample pairs for part B
    pairs = []
    for d in AXIS_UNITS:
        pairs.append(GPair((2, 1), d, f"pos-{d[0]}-{d[1]}"))
    for d in ZERO_DS:
        pairs.append(GPair((1, 2), d, f"zero-{d[0]}-{d[1]}"))
    for d in [(3, 0), (0, 3), (2, 3), (3, 2), (4, 1), (1, 4), (2, 2),
              (6, 4), (4, -6), (5, 5), (7, 0), (0, 7), (3, 3), (6, 6),
              (8, 2), (2, 8), (4, 3), (5, 2), (2, 6), (9, 3)]:
        pairs.append(GPair((-1, 1), d, f"neg-{d[0]}-{d[1]}"))
    lams = [F(-2), F(-1), F(-1, 2), F(-1, 4), F(-1, 8), F(-1, 16),
            F(0), F(1, 16), F(1, 8), F(1, 4), F(1, 2), F(1), F(2)]
    pre = (CHECKS, FAILS)
    part_b(pairs, lams)
    b = (CHECKS - pre[0], FAILS - pre[1])

    pre = (CHECKS, FAILS)
    bn, bg2 = part_c()
    c = (CHECKS - pre[0], FAILS - pre[1])

    result = {
        "theorem": "LATTICE-2TIE-CLASSIFICATION",
        "part_a_trichotomy_census": {
            "checks": a[0], "failures": a[1], "counts": census},
        "part_b_admissibility_brute": {
            "checks": b[0], "failures": b[1],
            "pairs": len(pairs), "lams": len(lams)},
        "part_c_board_crosswalk": {
            "checks": c[0], "failures": c[1],
            "board_counts": bn, "g2_pairs": bg2},
        "totals": {"checks": CHECKS, "failures": FAILS},
        "float_used": False,
        "deterministic": "fully static instances",
    }
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as fh:
        json.dump(result, fh, sort_keys=True, indent=1)
        fh.write("\n")
    if FAIL_MSGS:
        print("FAILURES (first 40):")
        for msg in FAIL_MSGS:
            print("  " + msg)
    status = "LATTICE2TIE_OK" if FAILS == 0 else "LATTICE2TIE_FAIL"
    print(f"{status} checks={CHECKS} failures={FAILS}")
    return 0 if FAILS == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
