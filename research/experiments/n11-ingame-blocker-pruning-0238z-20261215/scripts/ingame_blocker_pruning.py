#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""K2370 kit: in-game domain blocker pruning effectiveness (IGPRUNE).

Long lane 0238z, 2026-12-15. Closes K2368 next-task (b) / the remainder of
K2367 next-task (b): effectiveness measurement of the O(1) two-tie
candidate pruning on in-game domains (subsets of the 11x11 board
modelling partially filled positions), plus a third-party independent
replication of the published empty-board census (K2367 B1/B2, K2368
part C) with a fresh implementation (integer cross-multiplication
comparisons instead of Fraction-based band tracking).

Pruning interface (coordinator-facing design):

    prune(D, q1, q2) -> (verdict, certificate, tests)
      REJECT_MIDROW: one intermediate segment point q1 + k*(d/g) lies
          in D (B = 0, A = (d2/g^2)*k*(k-g) < 0: a killer in every
          witness disk; ANY single such point empties the band).
      REJECT_BLOCKER: closed-form bbox blockers of both B-signs lie in
          D (mixed parity: the two lattice points at distance 1/2 from
          m; both odd: m +- (1/2,1/2) minus the pair; then
          f(p+) <= f(p-) <= ... i.e. T_high <= f(p+) <= f(p-) <= T_low).
      AVAILABLE_UNIT: d2 = 1; lambda = 0 (Thales midpoint) is a
          witness for every domain (K2368 UNIT-BAND).
      UNRESOLVED: fall back to the exact band computation (brute over
          D in O(|D|), or the K2367 row engine).

Certificate verification is O(1) and independent:
    killer:  p in D, p not in {q1,q2}, B(p) = 0, A(p) <= 0.
    blocker: p+, p- in D, B(p+) > 0 > B(p-), A(p+)*B(p-) >= A(p-)*B(p+).
EMPTY-CERT-UNIVERSAL (lemma, hand proof from the band definition):
whenever the band of {q1, q2} over D is empty, either a killer lies in
D, or both B-sides are nonempty and the band binders p-, p+ satisfy
f(p+) <= f(p-) -- in both cases an O(1)-verifiable emptiness
certificate exists.  Machine-checked here on every empty pair of every
measured position and of the full board.

In-game positions are modelled as D = board minus occupied points.
Families: uniform random fill (deterministic 64-bit LCG, constants
below, disclosed; seeds 1..10 per fill level), and structured
deterministic fills (central cluster, row-major, checkerboard).

Parts:
  A  identities and closed-form killer/blocker formulas over a d-grid
     (independent re-derivation, machine-checked), plus the integer
     cross-multiplication comparison laws against Fraction references.
  B  empty-board third-party replication: pruner census + exact band
     census vs every published K2367 B1/B2 and K2368 part C number.
  C  in-game measurement, uniform fill sweep: pruner vs exact brute,
     certificate verification, EMPTY-CERT-UNIVERSAL, witness
     verification, residual accounting (missed prunes, non-unit
     non-empty pairs), cost accounting (membership tests vs point
     evaluations).
  D  structured families + overall summary.

Exact arithmetic only (int + Fraction).  No floats, no timestamps.
LCG constants: x = (6364136223846793005*x + 1442695040888963407) mod 2^64,
seed scrambling x0 = seed*0x9E3779B97F4A7C15 + 0x1234.  Three runs are
byte-identical.
"""

from fractions import Fraction as F
from itertools import combinations
from math import gcd
import json
import os
import sys

CHECKS = 0
FAILS = []


def check(cond, label):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILS.append(label)
        print("FAIL: " + label)


# ---------------------------------------------------------------- board
N = 10
BOARD = [(x, y) for x in range(N + 1) for y in range(N + 1)]
BOARDSET = frozenset(BOARD)

REJ_MIDROW, REJ_BLOCKER, AVAIL_UNIT, UNRESOLVED = 0, 1, 2, 3
VNAMES = ["REJECT_MIDROW", "REJECT_BLOCKER", "AVAILABLE_UNIT", "UNRESOLVED"]


# ---------------------------------------------------------------- geometry
def pair_geom(q1, q2):
    dx = q2[0] - q1[0]
    dy = q2[1] - q1[1]
    return dx, dy, (-dy, dx), dx * dx + dy * dy, gcd(abs(dx), abs(dy))


def A_of(q1, q2, p):
    return ((p[0] - q1[0]) * (p[0] - q2[0])
            + (p[1] - q1[1]) * (p[1] - q2[1]))


def B_of(q1, v, p):
    return v[0] * (p[0] - q1[0]) + v[1] * (p[1] - q1[1])


def in_bbox(q1, q2, p):
    return (min(q1[0], q2[0]) <= p[0] <= max(q1[0], q2[0])
            and min(q1[1], q2[1]) <= p[1] <= max(q1[1], q2[1]))


def brute_band(q1, q2, dom):
    """Exact band over dom by integer cross-multiplication tracking.

    Returns dict: nonempty, killer (first B=0, A<=0 point or None),
    lo = (A, B, p) maximizing f = A/(2B) over B < 0 (or None),
    hi = (A, B, p) minimizing f over B > 0 (or None), evals.
    Comparison laws (machine-checked in part A):
      B>0 min:  f_new < f_cur  <=>  A_new*B_cur < A_cur*B_new
      B<0 max:  f_new > f_cur  <=>  A_new*B_cur > A_cur*B_new
      T- < T+ (lo=(Al,Bl), hi=(Ah,Bh))  <=>  Al*Bh > Ah*Bl
    """
    dx, dy, v, d2, g = pair_geom(q1, q2)
    vx, vy = v
    q1x, q1y = q1
    q2x, q2y = q2
    killer = None
    lo = None
    hi = None
    evals = 0
    for p in dom:
        if p == q1 or p == q2:
            continue
        evals += 1
        ax = p[0] - q1x
        ay = p[1] - q1y
        A = (p[0] - q1x) * (p[0] - q2x) + (p[1] - q1y) * (p[1] - q2y)
        B = vx * ax + vy * ay
        if B == 0:
            if A <= 0 and killer is None:
                killer = p
            continue
        if B > 0:
            if hi is None or A * hi[1] < hi[0] * B:
                hi = (A, B, p)
        else:
            if lo is None or A * lo[1] > lo[0] * B:
                lo = (A, B, p)
    nonempty = (killer is None
                and (lo is None or hi is None or lo[0] * hi[1] > hi[0] * lo[1]))
    return {"nonempty": nonempty, "killer": killer, "lo": lo, "hi": hi,
            "evals": evals}


def blocker_points(q1, q2):
    """Closed-form bbox blockers for g = 1, d2 >= 2 (K2368 BBOX-EMPTY).

    Returns (kind, pts): 'near2' (mixed parity: the two lattice points at
    distance 1/2 from m, stepping the half-integer coordinate) or
    'near4' (both odd: m +- (1/2,1/2) minus the pair; 2 points when
    d2 = 2, else 4).  Independent re-derivation via floor/ceil of the
    half-integer midpoint coordinates.
    """
    dx, dy, v, d2, g = pair_geom(q1, q2)
    assert g == 1 and d2 >= 2
    if (dx % 2) != (dy % 2):
        if dx % 2 != 0:
            my = q1[1] + dy // 2            # dy even: exact
            x0 = q1[0] + (dx - 1) // 2      # floor(m_x); dx odd
            return "near2", [(x0, my), (x0 + 1, my)]
        mx = q1[0] + dx // 2                # dx even: exact
        y0 = q1[1] + (dy - 1) // 2          # floor(m_y); dy odd
        return "near2", [(mx, y0), (mx, y0 + 1)]
    x0 = q1[0] + (dx - 1) // 2
    y0 = q1[1] + (dy - 1) // 2
    pts = [(x0 + i, y0 + j) for i in (0, 1) for j in (0, 1)]
    return "near4", [p for p in pts if p != q1 and p != q2]


def prune(D, q1, q2):
    """Coordinator-facing O(1) pruning interface.

    Returns (verdict, certificate, tests).  `tests` counts domain
    membership tests beyond the pair itself (the interface also checks
    q1, q2 in D; pairs are assumed subset of D by the caller contract
    and that check is not counted).  Certificate formats:
    ('killer', p) | ('blocker', p_pos, p_neg) | ('unit',) | None.
    """
    dx, dy, v, d2, g = pair_geom(q1, q2)
    if d2 == 1:
        return AVAIL_UNIT, ("unit",), 0
    if g >= 2:
        sx = dx // g
        sy = dy // g
        tests = 0
        for k in range(1, g):
            p = (q1[0] + k * sx, q1[1] + k * sy)
            tests += 1
            if p in D:
                return REJ_MIDROW, ("killer", p), tests
        return UNRESOLVED, None, tests
    kind, pts = blocker_points(q1, q2)
    tests = 0
    ppos = None
    pneg = None
    for p in pts:
        tests += 1
        if p in D:
            b = B_of(q1, v, p)
            if b > 0:
                if ppos is None:
                    ppos = p
            elif b < 0:
                if pneg is None:
                    pneg = p
            if ppos is not None and pneg is not None:
                return REJ_BLOCKER, ("blocker", ppos, pneg), tests
    return UNRESOLVED, None, tests


def verify_cert(D, q1, q2, cert):
    """Independent O(1) verification of a pruning certificate."""
    dx, dy, v, d2, g = pair_geom(q1, q2)
    kind = cert[0]
    if kind == "killer":
        p = cert[1]
        if p not in D or p == q1 or p == q2:
            return False
        return B_of(q1, v, p) == 0 and A_of(q1, q2, p) <= 0
    if kind == "blocker":
        ppos, pneg = cert[1], cert[2]
        if ppos not in D or pneg not in D:
            return False
        Ap = A_of(q1, q2, ppos)
        Bp = B_of(q1, v, ppos)
        An = A_of(q1, q2, pneg)
        Bn = B_of(q1, v, pneg)
        return Bp > 0 > Bn and Ap * Bn >= An * Bp
    if kind == "unit":
        return d2 == 1
    return False


def empty_cert(band):
    """O(1) emptiness certificate derived from an exact band record."""
    if band["killer"] is not None:
        return ("killer", band["killer"])
    lo, hi = band["lo"], band["hi"]
    # empty without killer <=> both sides present and T+ <= T-
    # <=> NOT(T- < T+) <=> Al*Bh <= Ah*Bl
    if lo is not None and hi is not None and lo[0] * hi[1] <= hi[0] * lo[1]:
        return ("blocker", hi[2], lo[2])
    return None


def band_witness(q1, q2, band):
    """A rational witness lambda for a nonempty band (verification aid)."""
    dx, dy, v, d2, g = pair_geom(q1, q2)
    lo, hi = band["lo"], band["hi"]
    if d2 == 1:
        return F(0)
    if lo is None and hi is None:
        return F(0)
    if lo is None:
        return F(hi[0], 2 * hi[1]) - 1
    if hi is None:
        return F(lo[0], 2 * lo[1]) + 1
    return (F(lo[0], 2 * lo[1]) + F(hi[0], 2 * hi[1])) / 2


# ---------------------------------------------------------------- positions
class LCG:
    """Deterministic 64-bit LCG (constants disclosed; not cryptographic)."""
    M = 1 << 64
    A = 6364136223846793005
    C = 1442695040888963407

    def __init__(self, seed):
        self.x = (seed * 0x9E3779B97F4A7C15 + 0x1234) % self.M

    def next(self):
        self.x = (self.A * self.x + self.C) % self.M
        return self.x


def uniform_position(n_occ, seed):
    occ = set()
    rng = LCG(seed)
    while len(occ) < n_occ:
        occ.add(BOARD[rng.next() % 121])
    return sorted(p for p in BOARD if p not in occ)


CLUSTER_ORDER = sorted(BOARD,
                        key=lambda p: ((p[0] - 5) ** 2 + (p[1] - 5) ** 2, p))
ROW_ORDER = sorted(BOARD, key=lambda p: (p[1], p[0]))
CHECKER_ORDER = sorted(BOARD, key=lambda p: ((p[0] + p[1]) % 2, p[1], p[0]))


def ordered_position(order, n_occ):
    occ = set(order[:n_occ])
    return sorted(p for p in BOARD if p not in occ)


# ---------------------------------------------------------------- part A
def part_a():
    n = {"disk": 0, "killer": 0, "blocker": 0, "cmp": 0,
         "killer_instances": 0, "blocker_instances": 0}
    # disk identity |p-s|^2 - R^2 = A - 2 lam B (offsets x d x p x lambda)
    lam_grid = [F(-17, 8), F(-2), F(-1, 2), F(0), F(1, 2), F(2), F(17, 8)]
    for (ox, oy) in ((0, 0), (2, -1)):
        for dx in range(-3, 4):
            for dy in range(-3, 4):
                if dx == 0 and dy == 0:
                    continue
                q1 = (ox, oy)
                q2 = (ox + dx, oy + dy)
                d2 = dx * dx + dy * dy
                v = (-dy, dx)
                m = (F(q1[0] + q2[0], 2), F(q1[1] + q2[1], 2))
                for px in range(-2, 3):
                    for py in range(-2, 3):
                        p = (px, py)
                        A = A_of(q1, q2, p)
                        B = B_of(q1, v, p)
                        for lam in lam_grid:
                            s = (m[0] + lam * v[0], m[1] + lam * v[1])
                            R2 = F(d2, 4) + lam * lam * d2
                            lhs = ((p[0] - s[0]) ** 2
                                   + (p[1] - s[1]) ** 2) - R2
                            check(lhs == F(A) - 2 * lam * B, "A disk identity")
                            n["disk"] += 1
    # killer formula over composite d (|d|_inf <= 20), two offsets
    for (ox, oy) in ((0, 0), (3, 7)):
        for dx in range(-20, 21):
            for dy in range(-20, 21):
                if dx == 0 and dy == 0:
                    continue
                g = gcd(abs(dx), abs(dy))
                if g < 2:
                    continue
                q1 = (ox, oy)
                q2 = (ox + dx, oy + dy)
                d2 = dx * dx + dy * dy
                v = (-dy, dx)
                sx, sy = dx // g, dy // g
                dp2 = d2 // (g * g)
                for k in range(1, g):
                    p = (q1[0] + k * sx, q1[1] + k * sy)
                    check(A_of(q1, q2, p) == dp2 * k * (k - g),
                          "A killer A formula")
                    check(B_of(q1, v, p) == 0, "A killer B zero")
                    check(in_bbox(q1, q2, p), "A killer in bbox")
                    n["killer"] += 3
                    n["killer_instances"] += 1
    # blocker formulas over primitive d2 >= 2 (|d|_inf <= 20), three offsets
    for (ox, oy) in ((0, 0), (3, 7), (-2, 5)):
        for dx in range(-20, 21):
            for dy in range(-20, 21):
                if dx == 0 and dy == 0:
                    continue
                g = gcd(abs(dx), abs(dy))
                d2 = dx * dx + dy * dy
                if g != 1 or d2 < 2:
                    continue
                q1 = (ox, oy)
                q2 = (ox + dx, oy + dy)
                v = (-dy, dx)
                kind, pts = blocker_points(q1, q2)
                n["blocker_instances"] += 1
                exp_len = 2 if kind == "near2" else (2 if d2 == 2 else 4)
                check(len(pts) == exp_len, "A blocker count")
                n["blocker"] += 1
                Bs = []
                for p in pts:
                    check(p != q1 and p != q2, "A blocker not pair")
                    check(in_bbox(q1, q2, p), "A blocker in bbox")
                    A = A_of(q1, q2, p)
                    B = B_of(q1, v, p)
                    check(A <= 0, "A blocker A <= 0")
                    check(B != 0, "A blocker B != 0")
                    n["blocker"] += 4
                    if kind == "near2":
                        check(4 * A == 1 - d2, "A near2 A formula")
                        even = dy if dx % 2 != 0 else dx
                        check(2 * abs(B) == abs(even), "A near2 B formula")
                        n["blocker"] += 2
                    elif d2 == 2:
                        check(A == 0 and abs(B) == 1, "A thales formula")
                        n["blocker"] += 1
                    else:
                        check(4 * A == 2 - d2, "A near4 A formula")
                        check(2 * abs(B) in (abs(dx + dy), abs(dx - dy)),
                              "A near4 B formula")
                        n["blocker"] += 2
                    Bs.append(B)
                check(any(b > 0 for b in Bs) and any(b < 0 for b in Bs),
                      "A blocker opposite signs")
                n["blocker"] += 1
                if len(pts) == 2:
                    check(Bs[0] == -Bs[1], "A near2 B antisymmetric")
                    n["blocker"] += 1
    # integer cross-multiplication comparison laws vs Fraction reference
    for A1 in range(-4, 5):
        for B1 in range(-4, 5):
            if B1 == 0:
                continue
            f1 = F(A1, 2 * B1)
            for A2 in range(-4, 5):
                for B2 in range(-4, 5):
                    if B2 == 0:
                        continue
                    f2 = F(A2, 2 * B2)
                    if B1 > 0 and B2 > 0:
                        check((f2 < f1) == (A2 * B1 < A1 * B2),
                              "A cmp min law")
                        n["cmp"] += 1
                    if B1 < 0 and B2 < 0:
                        check((f2 > f1) == (A2 * B1 > A1 * B2),
                              "A cmp max law")
                        n["cmp"] += 1
                    if B1 < 0 < B2:
                        check((f1 < f2) == (A1 * B2 > A2 * B1),
                              "A cmp cross law")
                        n["cmp"] += 1
                    if B2 < 0 < B1:
                        check((f1 <= f2) == (A1 * B2 >= A2 * B1),
                              "A cmp cert law")
                        n["cmp"] += 1
    return n


# ---------------------------------------------------------------- part B
def part_b():
    D = BOARD
    Dset = BOARDSET
    total = 0
    nonempty = 0
    lam0_in = 0
    margin_pos = 0
    law_hold = 0
    t_low_none = 0
    t_high_none = 0
    det_sign = {"neg": [0, 0], "zero": [0, 0], "pos": [0, 0]}
    origin = {"b_neg": 0, "b_zero": 0, "b_pos": 0, "bind_low": 0,
              "bind_high": 0}
    by_g = {}
    pruner = {"REJECT_MIDROW": 0, "REJECT_BLOCKER": 0, "AVAILABLE_UNIT": 0,
              "UNRESOLVED": 0, "blocker_near2": 0, "blocker_near4": 0}
    lam0_pairs = set()
    bind_low_pairs = set()
    bind_high_pairs = set()
    unit = {"horizontal": 0, "vertical": 0, "interior": 0, "edge": 0}
    certs = 0
    empty_certs = 0
    witness_pts = 0
    tests_total = 0
    brute_evals = 0
    for q1, q2 in combinations(BOARD, 2):
        total += 1
        dx, dy, v, d2, g = pair_geom(q1, q2)
        band = brute_band(q1, q2, D)
        brute_evals += band["evals"]
        verdict, cert, tests = prune(Dset, q1, q2)
        tests_total += tests
        pruner[VNAMES[verdict]] += 1
        det = q1[0] * q2[1] - q1[1] * q2[0]
        ds = "neg" if det < 0 else ("zero" if det == 0 else "pos")
        det_sign[ds][0] += 1
        gg = by_g.setdefault(g, [0, 0, 0, 0])
        gg[0] += 1
        killer = band["killer"]
        if killer is not None:
            gg[3] += 1
        lo, hi = band["lo"], band["hi"]
        if lo is None:
            t_low_none += 1
        if hi is None:
            t_high_none += 1
        if band["nonempty"]:
            nonempty += 1
            gg[1] += 1
        # lambda0 in band: band-endpoint method (integer tests)
        # f < lam0 <=> (4A + (d2+16)B)*B < 0 ; f > lam0 <=> ... > 0
        lam_in_band = (killer is None
                       and (lo is None
                            or (4 * lo[0] + (d2 + 16) * lo[1]) * lo[1] < 0)
                       and (hi is None
                            or (4 * hi[0] + (d2 + 16) * hi[1]) * hi[1] > 0))
        # per-point method: A - 2*lam0*B > 0 <=> 4A + (d2+16)B > 0 (B != 0)
        lam_pp = killer is None
        if lam_pp:
            for p in D:
                if p == q1 or p == q2:
                    continue
                Ap = A_of(q1, q2, p)
                Bp = B_of(q1, v, p)
                if Bp == 0:
                    if Ap <= 0:
                        lam_pp = False
                        break
                elif 4 * Ap + (d2 + 16) * Bp <= 0:
                    lam_pp = False
                    break
        check(lam_in_band == lam_pp, "B lam0 two methods agree")
        if lam_in_band:
            lam0_in += 1
            gg[2] += 1
            det_sign[ds][1] += 1
            lam0_pairs.add((q1, q2))
        mpos = 4 * (q1[0] * q2[0] + q1[1] * q2[1]) - d2 - 16 > 0
        if mpos:
            margin_pos += 1
        if lam_in_band == mpos:
            law_hold += 1
        Bo = B_of(q1, v, (0, 0))
        Ao = A_of(q1, q2, (0, 0))
        if Bo < 0:
            origin["b_neg"] += 1
            if lo is not None and Ao * lo[1] == lo[0] * Bo:
                origin["bind_low"] += 1
                bind_low_pairs.add((q1, q2))
        elif Bo > 0:
            origin["b_pos"] += 1
            if hi is not None and Ao * hi[1] == hi[0] * Bo:
                origin["bind_high"] += 1
                bind_high_pairs.add((q1, q2))
        else:
            origin["b_zero"] += 1
        # pruner consistency + certificates
        if verdict == REJ_MIDROW or verdict == REJ_BLOCKER:
            certs += 1
            check(verify_cert(Dset, q1, q2, cert), "B cert verify")
            check(not band["nonempty"], "B no false reject")
            if verdict == REJ_BLOCKER:
                kind, _ = blocker_points(q1, q2)
                pruner["blocker_" + kind] += 1
        elif verdict == AVAIL_UNIT:
            check(band["nonempty"], "B no false available")
            check(d2 == 1, "B avail unit d2")
            if dy == 0:
                unit["horizontal"] += 1
            else:
                unit["vertical"] += 1
            nb_hi = [(q1[0] + v[0], q1[1] + v[1]), (q2[0] + v[0], q2[1] + v[1])]
            nb_lo = [(q1[0] - v[0], q1[1] - v[1]), (q2[0] - v[0], q2[1] - v[1])]
            hi_in = [p for p in nb_hi if p in BOARDSET]
            lo_in = [p for p in nb_lo if p in BOARDSET]
            if hi_in and lo_in:
                unit["interior"] += 1
            else:
                unit["edge"] += 1
            check(lam_in_band == (len(lo_in) == 0),
                  "B unit lam0 iff low side empty")
        else:
            check(False, "B pruner unresolved on full board")
        # EMPTY-CERT-UNIVERSAL / witness
        if band["nonempty"]:
            lam = band_witness(q1, q2, band)
            ok = True
            for p in D:
                if p == q1 or p == q2:
                    continue
                witness_pts += 1
                if A_of(q1, q2, p) - 2 * lam * B_of(q1, v, p) <= 0:
                    ok = False
                    check(False, "B witness point")
                    break
            check(ok, "B witness valid")
        else:
            c2 = empty_cert(band)
            check(c2 is not None and verify_cert(Dset, q1, q2, c2),
                  "B empty cert universal")
            empty_certs += 1
    # ---- published expected values (K2367 B1/B2, K2368 part C) ----
    check(total == 7260, "B total 7260")
    check(nonempty == 220, "B nonempty 220")
    check(lam0_in == 20, "B lam0_in 20")
    check(margin_pos == 5912, "B margin_pos 5912")
    check(law_hold == 1364, "B law_hold 1364")
    check(t_low_none == 110, "B t_low_none 110")
    check(t_high_none == 110, "B t_high_none 110")
    check(det_sign == {"neg": [4993, 0], "zero": [299, 10],
                       "pos": [1968, 10]}, "B det_sign table")
    check(origin == {"b_neg": 4993, "b_zero": 299, "b_pos": 1968,
                     "bind_low": 2, "bind_high": 1}, "B origin table")
    exp_by_g = {1: [4492, 220, 20, 0], 2: [1196, 0, 0, 1196],
                3: [568, 0, 0, 568], 4: [336, 0, 0, 336],
                5: [228, 0, 0, 228], 6: [160, 0, 0, 160],
                7: [120, 0, 0, 120], 8: [84, 0, 0, 84],
                9: [52, 0, 0, 52], 10: [24, 0, 0, 24]}
    check({k: v for k, v in by_g.items()} == exp_by_g, "B by_g table")
    check(pruner == {"REJECT_MIDROW": 2768, "REJECT_BLOCKER": 4272,
                     "AVAILABLE_UNIT": 220, "UNRESOLVED": 0,
                     "blocker_near2": 2776, "blocker_near4": 1496},
          "B pruner census")
    exp_lam0 = set()
    for x in range(10):
        exp_lam0.add(((x, 0), (x + 1, 0)))
    for y in range(10):
        exp_lam0.add(((10, y), (10, y + 1)))
    check(lam0_pairs == exp_lam0, "B lam0 pairs exact")
    check(bind_low_pairs == {((0, 1), (1, 1)), ((0, 1), (1, 0))},
          "B bind_low pairs")
    check(bind_high_pairs == {((1, 0), (1, 1))}, "B bind_high pairs")
    check(unit == {"horizontal": 110, "vertical": 110, "interior": 180,
                   "edge": 40}, "B unit split")
    return {"total": total, "nonempty": nonempty, "lam0_in": lam0_in,
            "margin_pos": margin_pos, "law_hold": law_hold,
            "t_low_none": t_low_none, "t_high_none": t_high_none,
            "det_sign": det_sign, "origin": origin,
            "by_g": {str(g): by_g[g] for g in sorted(by_g)},
            "pruner_census": pruner, "unit": unit,
            "certs_verified": certs, "empty_certs": empty_certs,
            "witness_points": witness_pts, "pruner_tests": tests_total,
            "brute_evals": brute_evals,
            "lam0_pairs": sorted([[list(a), list(b)]
                                  for a, b in lam0_pairs]),
            "bind_low_pairs": sorted([[list(a), list(b)]
                                      for a, b in bind_low_pairs]),
            "bind_high_pairs": sorted([[list(a), list(b)]
                                       for a, b in bind_high_pairs])}


# ---------------------------------------------------------------- measure
def measure_position(fam, n_occ, seed, D):
    Dset = set(D)
    st = {"family": fam, "n_occ": n_occ, "seed": seed, "dsize": len(D),
          "pairs": 0, "rej_midrow": 0, "rej_blocker": 0, "avail_unit": 0,
          "unresolved": 0, "unres_empty": 0, "unres_nonempty": 0,
          "nonunit_nonempty": 0, "tests": 0, "brute_evals": 0,
          "certs_verified": 0, "empty_certs": 0, "witness_points": 0,
          "false_reject": 0, "false_avail": 0}
    for q1, q2 in combinations(D, 2):
        st["pairs"] += 1
        verdict, cert, tests = prune(Dset, q1, q2)
        st["tests"] += tests
        band = brute_band(q1, q2, D)
        st["brute_evals"] += band["evals"]
        dx, dy, v, d2, g = pair_geom(q1, q2)
        if verdict == REJ_MIDROW or verdict == REJ_BLOCKER:
            if verdict == REJ_MIDROW:
                st["rej_midrow"] += 1
            else:
                st["rej_blocker"] += 1
            check(verify_cert(Dset, q1, q2, cert), "C cert verify")
            st["certs_verified"] += 1
            if band["nonempty"]:
                st["false_reject"] += 1
                check(False, "C no false reject")
        elif verdict == AVAIL_UNIT:
            st["avail_unit"] += 1
            if not band["nonempty"]:
                st["false_avail"] += 1
                check(False, "C no false available")
        else:
            st["unresolved"] += 1
            if band["nonempty"]:
                st["unres_nonempty"] += 1
                if d2 > 1:
                    st["nonunit_nonempty"] += 1
            else:
                st["unres_empty"] += 1
        if band["nonempty"]:
            lam = band_witness(q1, q2, band)
            ok = True
            if lam == 0:
                for p in D:
                    if p == q1 or p == q2:
                        continue
                    st["witness_points"] += 1
                    if A_of(q1, q2, p) <= 0:
                        ok = False
                        check(False, "C witness point")
                        break
            else:
                two_lam = 2 * lam
                for p in D:
                    if p == q1 or p == q2:
                        continue
                    st["witness_points"] += 1
                    if A_of(q1, q2, p) - two_lam * B_of(q1, v, p) <= 0:
                        ok = False
                        check(False, "C witness point")
                        break
            check(ok, "C witness valid")
        else:
            c2 = empty_cert(band)
            check(c2 is not None and verify_cert(Dset, q1, q2, c2),
                  "C empty cert universal")
            st["empty_certs"] += 1
    st["naive_evals"] = st["pairs"] * max(0, len(D) - 2)
    st["pipeline_evals"] = st["tests"] + st["unresolved"] * max(0, len(D) - 2)
    return st


AGG_KEYS = ["pairs", "rej_midrow", "rej_blocker", "avail_unit", "unresolved",
            "unres_empty", "unres_nonempty", "nonunit_nonempty", "tests",
            "brute_evals", "naive_evals", "pipeline_evals",
            "certs_verified", "empty_certs", "witness_points",
            "false_reject", "false_avail"]


def aggregate(rows):
    agg = {"positions": len(rows)}
    dsizes = set(r["dsize"] for r in rows)
    agg["dsize"] = dsizes.pop() if len(dsizes) == 1 else None
    for k in AGG_KEYS:
        agg[k] = sum(r[k] for r in rows)
    p = agg["pairs"]
    rej = agg["rej_midrow"] + agg["rej_blocker"]
    agg["reject_rate"] = [rej, p]
    agg["avail_rate"] = [agg["avail_unit"], p]
    agg["unresolved_rate"] = [agg["unresolved"], p]
    agg["missed_prune_rate"] = [agg["unres_empty"], p]
    agg["residual_nonempty_rate"] = [agg["nonunit_nonempty"], p]
    agg["pipeline_over_naive"] = [agg["pipeline_evals"], agg["naive_evals"]]
    return agg


# ---------------------------------------------------------------- part C
def part_c():
    fills = [6, 12, 24, 36, 48, 61, 73, 85, 97, 109, 115]
    positions = []
    for n_occ in fills:
        for seed in range(1, 21):
            D = uniform_position(n_occ, seed)
            positions.append(measure_position("uniform", n_occ, seed, D))
        print("part C fill %d done" % n_occ)
    summary = {}
    for n_occ in fills:
        rows = [r for r in positions if r["n_occ"] == n_occ]
        summary[str(n_occ)] = aggregate(rows)
    return {"positions": positions, "summary_by_fill": summary}


# ---------------------------------------------------------------- part D
def part_d():
    positions = []
    for name, order in (("cluster", CLUSTER_ORDER), ("rows", ROW_ORDER),
                        ("checker", CHECKER_ORDER)):
        for n_occ in (24, 48, 73):
            D = ordered_position(order, n_occ)
            positions.append(measure_position(name, n_occ, 0, D))
        print("part D family %s done" % name)
    summary = {}
    for name in ("cluster", "rows", "checker"):
        rows = [r for r in positions if r["family"] == name]
        summary[name] = aggregate(rows)
    return {"positions": positions, "summary_by_family": summary}


# ---------------------------------------------------------------- main
def main():
    os.makedirs("output", exist_ok=True)
    log = {}
    print("part A: identities and closed-form formulas")
    log["part_a"] = part_a()
    print("part A done: %s" % json.dumps(log["part_a"], sort_keys=True))
    print("part B: empty-board third-party replication")
    log["part_b"] = part_b()
    pb = log["part_b"]
    print("part B done: nonempty=%d lam0=%d margin_pos=%d law=%d" %
          (pb["nonempty"], pb["lam0_in"], pb["margin_pos"], pb["law_hold"]))
    print("part C: in-game uniform fill sweep")
    log["part_c"] = part_c()
    print("part D: structured families")
    log["part_d"] = part_d()
    # overall in-game summary (parts C+D)
    allrows = log["part_c"]["positions"] + log["part_d"]["positions"]
    log["overall_ingame"] = aggregate(allrows)
    log["checks"] = CHECKS
    log["failures"] = len(FAILS)
    with open("output/igprune-log.json", "w", encoding="utf-8") as fh:
        json.dump(log, fh, sort_keys=True, indent=1)
        fh.write("\n")
    if FAILS:
        print("IGPRUNE_FAIL checks=%d failures=%d" % (CHECKS, len(FAILS)))
        for lab in FAILS[:50]:
            print("  " + lab)
        sys.exit(1)
    print("IGPRUNE_OK checks=%d failures=0" % CHECKS)


if __name__ == "__main__":
    main()
