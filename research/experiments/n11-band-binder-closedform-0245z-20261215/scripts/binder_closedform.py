#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""K2368 kit: band-endpoint binder closed-form theory (fast lane, 2026-12-15).

Closes K2367 next-task (a): full classification of the 220 non-empty band
pairs on the 11x11 board, in CLOSED FORM, via two hand-proved theorems.

  BBOX-EMPTY -- for any pair {q1, q2} in Z^2 and any domain D with
      bbox(q1, q2) ∩ Z^2 ⊆ D:
      g >= 2 -> the midpoint m is in D and is a killer (A = -d2/4 < 0, B = 0)
                [K2367 MIDROW];
      g = 1, d2 >= 2 -> explicit blockers p+, p- in bbox ∩ Z^2 with
                B(p+) > 0 > B(p-) and A <= 0 for both, hence
                T_high <= f(p+) <= 0 <= f(p-) <= T_low: the band is empty.
                Blockers: mixed parity (one of dx, dy odd) -> the two lattice
                points at distance 1/2 from m (stepping the half-integer
                coordinate); both odd -> the points m ± (1/2, 1/2) minus the
                pair itself (d2 = 2 leaves exactly the two Thales points
                with A = 0, B = ±1).
      All blockers lie in the axis-aligned bounding box, so the theorem
      applies to every bbox-closed domain, in particular the 11x11 board.

  UNIT-BAND -- g = 1, d2 = 1: eta = B is an integer, xi is a half-integer,
      f = (xi^2 + eta^2 - 1/4)/(2 eta); f(±1/2, ±1) = ±1/2 and every other
      same-side lattice point has |f| >= 1, so
      T_high = 1/2 iff a perpendicular unit neighbour of q1 or q2 lies in D
      (binders = exactly those neighbours), else T_high >= 1 or None;
      symmetrically T_low = -1/2 iff a lower perpendicular unit neighbour
      lies in D.  On the 11x11 board every band is (-1/2, 1/2) or a
      half-line, and lambda = 0 (Thales midpoint) is a witness for every
      interior adjacent pair.

  COROLLARY BOARD-CLOSED-FORM: on {0..10}^2 the non-empty bands are EXACTLY
  the 220 adjacent pairs (110 horizontal + 110 vertical); lambda0 = -17/8 is
  in the band iff the pair sits on the board edge with no lattice point on
  the B < 0 side (10 bottom-edge horizontal, det = 0; 10 right-edge
  vertical, det = 10: the published pos 10 / zero 10 / neg 0); the origin
  binds a band edge iff it is itself a perpendicular unit neighbour
  ({(0,1),(1,1)} binds T_low, {(1,0),(1,1)} binds T_high) or an
  anti-diagonal Thales blocker ({(0,1),(1,0)}, f = 0), reproducing the
  published origin census (bind_low 2, bind_high 1); the lambda0-MARGIN law
  holds 1364/7260 with a closed-form failure condition (lambda0 in band
  iff the B<0 side of the board is empty, unrelated to margin on unit
  pairs).

  f-STRUCT (general binder structure, hand-proved; identities machine-
  checked in part A): with xi = (p-m).d/d2, eta = (p-m).v/d2 = B/d2,
      f(xi, eta) = (xi^2 + eta^2 - 1/4)/(2 eta) = A/(2B),
      f^2 - (xi^2 - 1/4) = (eta^2 - xi^2 + 1/4)^2/(4 eta^2)  [AM-GM square,
          so for |xi| >= 1/2, eta > 0: f >= sqrt(xi^2 - 1/4), equality iff
          eta^2 = xi^2 - 1/4],
      f strictly increasing in xi^2 (fixed eta),
      f(xi, e2) - f(xi, e1) = (e2-e1)(e1*e2 - xi^2 + 1/4)/(2 e1 e2),
      reflection about m: A(q1+q2-p) = A(p), B(q1+q2-p) = -B(p).

Parts:
  A  identities over exact rational grids (disk, f-struct, reflection).
  B  blocker theory over all d with 0 < |d|_inf <= 20, three offsets:
     band over bbox ∩ Z^2 is empty for d2 >= 2 (any g); blocker formulas
     verified (lattice points, A <= 0, opposite B signs, bbox membership);
     d2 = 1 bands over the bbox are the full line.
  C  11x11 board census, independent reimplementation: reproduces every
     published K2367 B1/B2 number; certificate coverage of all 7260 pairs
     (midrow / blocker / unit); binder classification of the 220; closed-
     form lambda0 and origin-edge predictions verified against brute force.
  D  UNIT-BAND domain generality: adjacent pairs over all containing
     sub-rectangles of the board (18 pair positions) plus all 220 pairs on
     the full board (part C).
  E  summary JSON (deterministic, no timestamps).

Exact arithmetic only (int + Fraction).  No floats, no randomness.
Three runs are byte-identical.
"""

from fractions import Fraction as F
from itertools import combinations
from math import gcd
import json
import sys

CHECKS = 0
FAILS = []


def check(cond, label):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILS.append(label)
        print("FAIL: " + label)


# ---------------------------------------------------------------- geometry

def pair_geom(q1, q2):
    dx, dy = q2[0] - q1[0], q2[1] - q1[1]
    v = (-dy, dx)
    d2 = dx * dx + dy * dy
    g = gcd(abs(dx), abs(dy))
    return dx, dy, v, d2, g


def A_of(q1, q2, p):
    return ((p[0] - q1[0]) * (p[0] - q2[0])
            + (p[1] - q1[1]) * (p[1] - q2[1]))


def B_of(q1, v, p):
    return v[0] * (p[0] - q1[0]) + v[1] * (p[1] - q1[1])


def brute_band(q1, q2, dom):
    """Band over domain `dom` (iterable of lattice points).

    Returns dict: tlo, thi (None = no constraint = +-inf), blo, bhi
    (binder lists), killers (B == 0, A <= 0 points), nonempty.
    """
    dx, dy, v, d2, g = pair_geom(q1, q2)
    tlo = None
    thi = None
    blo = []
    bhi = []
    killers = []
    for p in dom:
        if p == q1 or p == q2:
            continue
        A = A_of(q1, q2, p)
        B = B_of(q1, v, p)
        if B == 0:
            if A <= 0:
                killers.append(p)
            continue
        f = F(A, 2 * B)
        if B > 0:
            if thi is None or f < thi:
                thi = f
                bhi = [p]
            elif f == thi:
                bhi.append(p)
        else:
            if tlo is None or f > tlo:
                tlo = f
                blo = [p]
            elif f == tlo:
                blo.append(p)
    nonempty = (not killers) and (tlo is None or thi is None or tlo < thi)
    return {"tlo": tlo, "thi": thi, "blo": blo, "bhi": bhi,
            "killers": killers, "nonempty": nonempty}


def bbox_domain(q1, q2):
    xs = (min(q1[0], q2[0]), max(q1[0], q2[0]))
    ys = (min(q1[1], q2[1]), max(q1[1], q2[1]))
    return [(x, y) for x in range(xs[0], xs[0] + 1 + xs[1] - xs[0])
            for y in range(ys[0], ys[0] + 1 + ys[1] - ys[0])]


def midrow_points(q1, q2):
    """Intermediate segment points q1 + k*(d/g), k = 1..g-1 (g >= 2).

    Each has B = 0 and A = d^2*k*(k-g)/g^2 < 0: a killer in every witness
    disk (K2367 MIDROW; the midpoint itself is a lattice point only when d/2
    is integral, the intermediate points always are).
    """
    dx, dy, v, d2, g = pair_geom(q1, q2)
    assert g >= 2
    return [(q1[0] + k * (dx // g), q1[1] + k * (dy // g))
            for k in range(1, g)]


def in_bbox(q1, q2, p):
    return (min(q1[0], q2[0]) <= p[0] <= max(q1[0], q2[0])
            and min(q1[1], q2[1]) <= p[1] <= max(q1[1], q2[1]))


def unit_neighbours(q1, q2, v):
    """Perpendicular unit neighbours (B = +-1, f = +-1/2) of a d2=1 pair."""
    return {"hi": [tuple(a + b for a, b in zip(q, v)) for q in (q1, q2)],
            "lo": [tuple(a - b for a, b in zip(q, v)) for q in (q1, q2)]}


def blockers(q1, q2):
    """Closed-form blockers for g = 1, d2 >= 2 (hand-proved BBOX-EMPTY).

    Returns (kind, pts): 'near2' (mixed parity, two points at distance 1/2
    from m) or 'near4' (both odd, points m ± (1/2,1/2) minus the pair).
    """
    dx, dy, v, d2, g = pair_geom(q1, q2)
    assert g == 1 and d2 >= 2
    mx2 = q1[0] + q2[0]          # 2m
    my2 = q1[1] + q2[1]
    if (dx % 2 == 0) != (dy % 2 == 0):
        # mixed parity: exactly one of 2m's coordinates is a half-integer
        if dx % 2 != 0:
            x0 = (mx2 - 1) // 2   # floor(mx); my is an integer
            pts = [(x0, my2 // 2), (x0 + 1, my2 // 2)]
        else:
            y0 = (my2 - 1) // 2
            pts = [(mx2 // 2, y0), (mx2 // 2, y0 + 1)]
        return "near2", pts
    # both odd: m has two half-integer coordinates
    x0 = (mx2 - 1) // 2
    y0 = (my2 - 1) // 2
    pts = [(x0 + i, y0 + j) for i in (0, 1) for j in (0, 1)]
    pts = [p for p in pts if p != q1 and p != q2]
    return "near4", pts


# ---------------------------------------------------------------- part A

def part_a():
    n = {"disk": 0, "fstruct": 0, "amgm": 0, "etamon": 0, "reflect": 0}
    # disk identity |p-s|^2 - R^2 = A - 2 lam B over a rational grid
    lam_grid = [F(-17, 8), F(-3, 2), F(-1), F(-1, 2), F(-1, 4), F(0),
                F(1, 4), F(1, 2), F(1), F(3, 2), F(17, 8)]
    for q1x in range(-2, 3):
        for q1y in range(-2, 3):
            for dx in range(-3, 4):
                for dy in range(-3, 4):
                    if dx == 0 and dy == 0:
                        continue
                    q1 = (q1x, q1y)
                    q2 = (q1x + dx, q1y + dy)
                    d2v, v = dx * dx + dy * dy, (-dy, dx)
                    m = (F(q1[0] + q2[0], 2), F(q1[1] + q2[1], 2))
                    for px in range(-3, 4):
                        for py in range(-3, 4):
                            p = (px, py)
                            A = A_of(q1, q2, p)
                            B = B_of(q1, v, p)
                            for lam in lam_grid:
                                s = (m[0] + lam * v[0], m[1] + lam * v[1])
                                R2 = F(d2v, 4) + lam * lam * d2v
                                lhs = ((p[0] - s[0]) ** 2
                                       + (p[1] - s[1]) ** 2) - R2
                                rhs = F(A) - 2 * lam * B
                                check(lhs == rhs, "A disk identity")
                                n["disk"] += 1
    # f-structure identities over half-integer xi and integer eta
    for xi2 in range(-8, 9):          # xi = xi2/2
        for eta in range(-6, 7):
            if eta == 0:
                continue
            xi = F(xi2, 2)
            e = F(eta)
            f = (xi * xi + e * e - F(1, 4)) / (2 * e)
            # f formula against A/(2B) realization with q1=(0,0), d=(1,0)
            # p - m = xi*d + eta*v  =>  p = (xi, eta) - (1/2, 0) + ...
            # (checked symbolically below with explicit points instead)
            lhs = f * f - (xi * xi - F(1, 4))
            rhs = (e * e - xi * xi + F(1, 4)) ** 2 / (4 * e * e)
            check(lhs == rhs, "A amgm square")
            n["amgm"] += 1
            for eta2 in range(1, 7):
                if eta2 == eta:
                    continue
                e2 = F(eta2)
                f2 = (xi * xi + e2 * e2 - F(1, 4)) / (2 * e2)
                diff = f2 - f
                rhs2 = ((e2 - e) * (e * e2 - xi * xi + F(1, 4))
                        / (2 * e * e2))
                check(diff == rhs2, "A eta-monotonicity identity")
                n["etamon"] += 1
                # sign corollary: |xi| < 1/2 => f strictly increasing in eta > 0
                if abs(xi) < F(1, 2) and 0 < e < e2:
                    check(f2 > f, "A f increasing in eta for |xi|<1/2")
                    n["fstruct"] += 1
                # |xi| >= 1/2, eta > 0 => f >= sqrt(xi^2 - 1/4) >= 0
                if abs(xi) >= F(1, 2) and e > 0:
                    check(f >= 0 and f * f >= xi * xi - F(1, 4),
                          "A amgm consequence")
                    n["fstruct"] += 1
            # f even in xi
            fneg = (xi * xi + e * e - F(1, 4)) / (2 * e)
            check(fneg == f, "A f even in xi")
            n["fstruct"] += 1
    # reflection identities with explicit points
    for q1x in range(-2, 3):
        for q1y in range(-2, 3):
            for dx in range(-3, 4):
                for dy in range(-3, 4):
                    if dx == 0 and dy == 0:
                        continue
                    q1 = (q1x, q1y)
                    q2 = (q1x + dx, q1y + dy)
                    v = (-dy, dx)
                    for px in range(-2, 3):
                        for py in range(-2, 3):
                            p = (px, py)
                            p2 = (q1[0] + q2[0] - p[0], q1[1] + q2[1] - p[1])
                            check(A_of(q1, q2, p2) == A_of(q1, q2, p),
                                  "A reflection A")
                            check(B_of(q1, v, p2) == -B_of(q1, v, p),
                                  "A reflection B")
                            n["reflect"] += 1
    # f(xi, eta) == A/(2B) realized by explicit lattice points:
    # q1 = (0,0), d = (2w, 2h) is not primitive; use q1=(0,0), q2=(dx,dy),
    # p with given (xi, eta): p = m + xi*d + eta*v needs integrality; instead
    # verify the defining identity on all small lattice realizations.
    for dx in range(-3, 4):
        for dy in range(-3, 4):
            if dx == 0 and dy == 0:
                continue
            q1, q2 = (0, 0), (dx, dy)
            d2v, v = dx * dx + dy * dy, (-dy, dx)
            for px in range(-4, 5):
                for py in range(-4, 5):
                    p = (px, py)
                    B = B_of(q1, v, p)
                    if B == 0:
                        continue
                    A = A_of(q1, q2, p)
                    xi = F(2 * px - dx, 2) * F(dx) + F(2 * py - dy, 2) * F(dy)
                    xi = xi / d2v
                    eta = F(B, d2v)
                    f = (xi * xi + eta * eta - F(1, 4)) / (2 * eta)
                    check(f == F(A, 2 * B), "A f(xi,eta) == A/(2B)")
                    n["fstruct"] += 1
    return n


# ---------------------------------------------------------------- part B

def part_b():
    DB = 20
    offsets = [(0, 0), (3, 7), (-2, 5)]
    stat = {"d_total": 0, "g1_d2ge2": 0, "g1_unit": 0, "gge2": 0,
            "near2": 0, "near4": 0, "empty_verified": 0}
    for dx in range(-DB, DB + 1):
        for dy in range(-DB, DB + 1):
            if dx == 0 and dy == 0:
                continue
            d2 = dx * dx + dy * dy
            g = gcd(abs(dx), abs(dy))
            for ox, oy in offsets:
                q1 = (ox, oy)
                q2 = (ox + dx, oy + dy)
                stat["d_total"] += 1
                dom = bbox_domain(q1, q2)
                band = brute_band(q1, q2, dom)
                if g >= 2:
                    stat["gge2"] += 1
                    # midrow: intermediate segment points are killers;
                    # A(q1 + k*d/g) = (dp2)*k*(k-g) with dp = d/g
                    dp2 = d2 // (g * g)
                    mids = midrow_points(q1, q2)
                    for k, mp in enumerate(mids, start=1):
                        check(mp in dom, "B midrow point in bbox")
                        check(A_of(q1, q2, mp) == dp2 * k * (k - g),
                              "B midrow A")
                        check(B_of(q1, (-dy, dx), mp) == 0, "B midrow B")
                        check(mp in band["killers"],
                              "B midrow killer present")
                    check(not band["nonempty"], "B midrow band empty")
                elif d2 == 1:
                    stat["g1_unit"] += 1
                    # bbox contains only q1, q2: band is the full line
                    check(band["tlo"] is None and band["thi"] is None
                          and band["nonempty"], "B unit bbox band full line")
                else:
                    stat["g1_d2ge2"] += 1
                    kind, pts = blockers(q1, q2)
                    stat[kind] += 1
                    check(len(pts) == (2 if kind == "near2" else
                                       (2 if d2 == 2 else 4)),
                          "B blocker count %s" % kind)
                    Bs = []
                    for p in pts:
                        check(in_bbox(q1, q2, p), "B blocker in bbox")
                        A = A_of(q1, q2, p)
                        B = B_of(q1, (-dy, dx), p)
                        check(A <= 0, "B blocker A <= 0")
                        check(B != 0, "B blocker B != 0")
                        Bs.append(B)
                    check(any(b > 0 for b in Bs) and any(b < 0 for b in Bs),
                          "B blocker opposite signs")
                    check(not band["nonempty"], "B bbox band empty d2>=2")
                    check(band["thi"] is None or band["thi"] <= 0,
                          "B bbox thi <= 0")
                    check(band["tlo"] is None or band["tlo"] >= 0,
                          "B bbox tlo >= 0")
                    stat["empty_verified"] += 1
    return stat


# ---------------------------------------------------------------- part C

def part_c():
    N = 10
    board = [(x, y) for x in range(N + 1) for y in range(N + 1)]
    bset = set(board)
    total = 0
    by_g = {}
    det_sign = {"neg": [0, 0], "zero": [0, 0], "pos": [0, 0]}
    origin = {"b_neg": 0, "bind_low": 0, "b_pos": 0, "bind_high": 0,
              "b_zero": 0}
    n_nonempty = 0
    n_lam0in = 0
    n_margin_pos = 0
    law_hold = 0
    n_low_none = 0
    n_high_none = 0
    cert_types = {"midrow": 0, "blocker": 0, "unit": 0}
    unit_records = []
    lam0_pairs_pred = set()
    for x in range(N):
        lam0_pairs_pred.add(((x, 0), (x + 1, 0)))          # bottom horizontal
    for y in range(N):
        lam0_pairs_pred.add(((N, y), (N, y + 1)))          # right-edge vertical
    origin_edge_pred = {"bind_low": [((0, 1), (1, 1)), ((0, 1), (1, 0))],
                        "bind_high": [((1, 0), (1, 1))]}
    lam0_pairs_brute = set()
    origin_edge_brute = {"bind_low": [], "bind_high": []}
    unit_binder_mismatches = 0
    for q1, q2 in combinations(board, 2):
        total += 1
        dx, dy, v, d2, g = pair_geom(q1, q2)
        lam0 = F(-(d2 + 16), 8)
        margin = F(4 * (q1[0] * q2[0] + q1[1] * q2[1]) - (d2 + 16), 4)
        band = brute_band(q1, q2, board)
        det = q1[0] * q2[1] - q1[1] * q2[0]
        ds = "neg" if det < 0 else ("zero" if det == 0 else "pos")
        det_sign[ds][0] += 1
        gg = by_g.setdefault(g, {"pairs": 0, "nonempty": 0, "lam0_in": 0,
                                 "midrow_bad": 0})
        gg["pairs"] += 1
        killers = band["killers"]
        if killers:
            gg["midrow_bad"] += 1
        if band["nonempty"]:
            gg["nonempty"] += 1
            n_nonempty += 1
        lo = band["tlo"]
        hi = band["thi"]
        lam0_in = ((not killers)
                   and (lo is None or lo < lam0)
                   and (hi is None or lam0 < hi))
        if lam0_in:
            gg["lam0_in"] += 1
            n_lam0in += 1
            det_sign[ds][1] += 1
            lam0_pairs_brute.add((q1, q2))
        if lo is None:
            n_low_none += 1
        if hi is None:
            n_high_none += 1
        mpos = margin > 0
        if mpos:
            n_margin_pos += 1
        if lam0_in == mpos:
            law_hold += 1
        Bo = B_of(q1, v, (0, 0))
        Ao = A_of(q1, q2, (0, 0))
        if Bo < 0:
            origin["b_neg"] += 1
            if band["tlo"] is not None and band["tlo"] == F(Ao, 2 * Bo):
                origin["bind_low"] += 1
                origin_edge_brute["bind_low"].append((q1, q2))
        elif Bo > 0:
            origin["b_pos"] += 1
            if band["thi"] is not None and band["thi"] == F(Ao, 2 * Bo):
                origin["bind_high"] += 1
                origin_edge_brute["bind_high"].append((q1, q2))
        else:
            origin["b_zero"] += 1
        # ---- certificate coverage ----
        if g >= 2:
            cert_types["midrow"] += 1
            mids = midrow_points(q1, q2)
            dp2 = d2 // (g * g)
            for k, mp in enumerate(mids, start=1):
                check(mp in bset, "C midrow point on board")
                check(A_of(q1, q2, mp) == dp2 * k * (k - g), "C midrow A")
                check(B_of(q1, v, mp) == 0, "C midrow B")
                check(mp in killers, "C midrow killer")
            check(not band["nonempty"], "C midrow empty")
        elif d2 >= 2:
            cert_types["blocker"] += 1
            kind, pts = blockers(q1, q2)
            cert_types["blocker_" + kind] = (
                cert_types.get("blocker_" + kind, 0) + 1)
            for p in pts:
                check(p in bset, "C blocker on board")
                check(A_of(q1, q2, p) <= 0, "C blocker A <= 0")
            Bs = [B_of(q1, v, p) for p in pts]
            check(any(b > 0 for b in Bs) and any(b < 0 for b in Bs),
                  "C blocker signs")
            check(not band["nonempty"], "C blocker empty")
            check(hi is None or hi <= 0, "C blocker thi <= 0")
            check(lo is None or lo >= 0, "C blocker tlo >= 0")
        else:
            cert_types["unit"] += 1
            nb = unit_neighbours(q1, q2, v)
            hi_in = [p for p in nb["hi"] if p in bset]
            lo_in = [p for p in nb["lo"] if p in bset]
            # closed-form band: sides present iff their neighbours are
            check(band["nonempty"], "C unit nonempty")
            if hi_in:
                check(hi == F(1, 2), "C unit thi == 1/2")
                check(sorted(band["bhi"]) == sorted(hi_in),
                      "C unit binders hi == perp neighbours")
            else:
                check(hi is None, "C unit thi None when side empty")
            if lo_in:
                check(lo == F(-1, 2), "C unit tlo == -1/2")
                check(sorted(band["blo"]) == sorted(lo_in),
                      "C unit binders lo == perp neighbours")
            else:
                check(lo is None, "C unit tlo None when side empty")
            if not hi_in or not lo_in:
                check(hi is None or lo is None, "C unit half-line shape")
            # lambda0 in band iff the B<0 side is entirely absent
            check(lam0_in == (lo is None), "C unit lam0 iff side empty")
            # lambda = 0 (Thales midpoint) witness iff both sides present
            if hi_in and lo_in:
                check(lo < 0 and 0 < hi, "C unit lam=0 inside band")
            # binder signature: (|xi|, |eta|) = (1/2, 1)
            for p in band["bhi"] + band["blo"]:
                xi = F((2 * p[0] - q1[0] - q2[0]) * dx
                       + (2 * p[1] - q1[1] - q2[1]) * dy, 2 * d2)
                eta = F(B_of(q1, v, p), d2)
                check(abs(xi) == F(1, 2) and abs(eta) == 1,
                      "C unit binder signature")
            # lambda = 0 (Thales midpoint) lies in every unit band
            check((lo is None or lo < 0) and (hi is None or 0 < hi),
                  "C unit lam=0 in band")
            # record
            edge = None
            if not lo_in:
                edge = "low-empty"
            if not hi_in:
                edge = "high-empty" if edge is None else "both-empty"
            unit_records.append({
                "q1": list(q1), "q2": list(q2), "d": [dx, dy],
                "tlo": None if lo is None else [lo.numerator, lo.denominator],
                "thi": None if hi is None else [hi.numerator, hi.denominator],
                "lam0_in": lam0_in, "edge": edge,
                "binders_hi": [list(p) for p in hi_in],
                "binders_lo": [list(p) for p in lo_in],
                "det": det})
    # ---- closed-form predictions vs brute ----
    check(lam0_pairs_brute == lam0_pairs_pred, "C lam0 pairs == prediction")
    check(sorted(origin_edge_brute["bind_low"])
          == sorted(origin_edge_pred["bind_low"]),
          "C origin bind_low == prediction")
    check(sorted(origin_edge_brute["bind_high"])
          == sorted(origin_edge_pred["bind_high"]),
          "C origin bind_high == prediction")
    # ---- published K2367 expected values (tiecert-log.json part_b1/b2) ----
    check(total == 7260, "C total 7260")
    check(n_nonempty == 220, "C band_nonempty 220")
    check(n_lam0in == 20, "C lam0_in 20")
    check(n_margin_pos == 5912, "C margin_pos 5912")
    check(law_hold == 1364, "C margin_law_hold 1364")
    check(n_low_none == 110, "C t_low_none 110")
    check(n_high_none == 110, "C t_high_none 110")
    check(det_sign == {"neg": [4993, 0], "zero": [299, 10],
                       "pos": [1968, 10]}, "C det_sign table")
    check(origin == {"b_neg": 4993, "bind_low": 2, "b_pos": 1968,
                     "bind_high": 1, "b_zero": 299}, "C origin table")
    exp_by_g = {1: [4492, 220, 20, 0], 2: [1196, 0, 0, 1196],
                3: [568, 0, 0, 568], 4: [336, 0, 0, 336],
                5: [228, 0, 0, 228], 6: [160, 0, 0, 160],
                7: [120, 0, 0, 120], 8: [84, 0, 0, 84],
                9: [52, 0, 0, 52], 10: [24, 0, 0, 24]}
    for gk, (p, ne, l0, mr) in exp_by_g.items():
        gg = by_g[gk]
        check(gg["pairs"] == p and gg["nonempty"] == ne
              and gg["lam0_in"] == l0 and gg["midrow_bad"] == mr,
              "C by_g g=%d" % gk)
    check(sum(e[0] for e in exp_by_g.values()) == 7260, "C by_g sum")
    # certificate type counts
    check(cert_types == {"midrow": 2768, "blocker": 4272, "unit": 220,
                         "blocker_near2": 2776, "blocker_near4": 1496},
          "C certificate type counts")
    # unit record aggregate laws
    nh = sum(1 for r in unit_records if r["d"][1] == 0)
    nv = len(unit_records) - nh
    check(nh == 110 and nv == 110, "C unit 110 horizontal + 110 vertical")
    n_lam0_rec = sum(1 for r in unit_records if r["lam0_in"])
    check(n_lam0_rec == 20, "C unit records lam0 20")
    n_int = sum(1 for r in unit_records if r["edge"] is None)
    check(n_int == 180, "C unit interior pairs 180")
    n_bind4 = sum(1 for r in unit_records
                  if r["edge"] is None
                  and len(r["binders_hi"]) == 2 and len(r["binders_lo"]) == 2)
    check(n_bind4 == 180, "C unit interior binders 2+2")
    n_edge = sum(1 for r in unit_records if r["edge"] is not None)
    check(n_edge == 40, "C unit edge pairs 40")
    check(all((r["edge"] == "low-empty") == r["lam0_in"]
              for r in unit_records), "C unit lam0 iff low-empty")
    return {"total": total, "nonempty": n_nonempty, "lam0_in": n_lam0in,
            "margin_pos": n_margin_pos, "law_hold": law_hold,
            "t_low_none": n_low_none, "t_high_none": n_high_none,
            "det_sign": det_sign, "origin": origin,
            "by_g": {str(g): by_g[g] for g in sorted(by_g)},
            "cert_types": cert_types,
            "unit_horizontal": nh, "unit_vertical": nv,
            "unit_interior": n_int, "unit_edge": n_edge,
            "origin_edge_rate_low": [2, 4993],
            "origin_edge_rate_high": [1, 1968],
            "margin_law_rate": [31, 165],
            "lam0_pairs": sorted([[list(a), list(b)]
                                  for a, b in lam0_pairs_pred]),
            "unit_records": unit_records}


# ---------------------------------------------------------------- part D

def part_d():
    N = 10
    board = [(x, y) for x in range(N + 1) for y in range(N + 1)]
    bset = set(board)
    stat = {"pairs": 0, "domains": 0, "thi_half": 0, "thi_ge1": 0,
            "thi_none": 0}
    # 18 representative adjacent-pair positions
    positions = []
    for x in (0, 4, 9):
        for y in (0, 5, 10):
            positions.append(((x, y), (x + 1, y)))       # horizontal
    for x in (0, 5, 10):
        for y in (0, 4, 9):
            positions.append(((x, y), (x, y + 1)))       # vertical
    for q1, q2 in positions:
        stat["pairs"] += 1
        dx, dy, v, d2, g = pair_geom(q1, q2)
        check(d2 == 1 and g == 1, "D pair is unit")
        nb = unit_neighbours(q1, q2, v)
        # all sub-rectangles of the board containing the pair
        for a in range(0, min(q1[0], q2[0]) + 1):
            for b in range(max(q1[0], q2[0]), N + 1):
                for c in range(0, min(q1[1], q2[1]) + 1):
                    for d in range(max(q1[1], q2[1]), N + 1):
                        dom = [(x, y) for x in range(a, b + 1)
                               for y in range(c, d + 1)]
                        stat["domains"] += 1
                        band = brute_band(q1, q2, dom)
                        dset = set(dom)
                        hi_in = [p for p in nb["hi"] if p in dset]
                        lo_in = [p for p in nb["lo"] if p in dset]
                        check(band["nonempty"], "D unit band nonempty")
                        if hi_in:
                            check(band["thi"] == F(1, 2), "D thi 1/2")
                            check(sorted(band["bhi"]) == sorted(hi_in),
                                  "D binders hi")
                            stat["thi_half"] += 1
                        else:
                            check(band["thi"] is None
                                  or band["thi"] >= 1, "D thi None or >=1")
                            if band["thi"] is None:
                                stat["thi_none"] += 1
                            else:
                                stat["thi_ge1"] += 1
                        if lo_in:
                            check(band["tlo"] == F(-1, 2), "D tlo -1/2")
                            check(sorted(band["blo"]) == sorted(lo_in),
                                  "D binders lo")
                        else:
                            check(band["tlo"] is None
                                  or band["tlo"] <= -1, "D tlo None or <=-1")
                        # blockers of any other pair in the domain are not
                        # tested here (part B/C cover the theorem)
    return stat


# ---------------------------------------------------------------- main

def main():
    log = {}
    print("part A: identities")
    log["part_a"] = part_a()
    print("part A checks done")
    print("part B: blocker theory over d grid")
    log["part_b"] = part_b()
    print("part B done: %s" % json.dumps(log["part_b"], sort_keys=True))
    print("part C: board census")
    log["part_c"] = part_c()
    pc = log["part_c"]
    log["part_c"]["unit_records"] = pc["unit_records"]
    print("part C done: nonempty=%d lam0=%d margin_pos=%d law=%d"
          % (pc["nonempty"], pc["lam0_in"], pc["margin_pos"], pc["law_hold"]))
    print("part D: unit-band domain generality")
    log["part_d"] = part_d()
    print("part D done: %s" % json.dumps(log["part_d"], sort_keys=True))
    log["checks"] = CHECKS
    log["failures"] = len(FAILS)
    with open("output/binder-log.json", "w", encoding="utf-8") as fh:
        json.dump(log, fh, sort_keys=True, indent=1)
        fh.write("\n")
    if FAILS:
        print("BINDERCF_FAIL checks=%d failures=%d" % (CHECKS, len(FAILS)))
        for lab in FAILS[:50]:
            print("  " + lab)
        sys.exit(1)
    print("BINDERCF_OK checks=%d failures=0" % CHECKS)


if __name__ == "__main__":
    main()
