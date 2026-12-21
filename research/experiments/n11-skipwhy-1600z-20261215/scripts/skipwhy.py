#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""K2402 kit (provisional number): SKIPWHY - the structural
reason consumed-unprobed boundary skips never improve
(SKIPWHY).

Long lane 1600z, 2026-12-15.  Closes K2401 next-task (b).

The published split/hybrid walks (K2389/K2390) consume a probe
before running the boundary fin / try_cert checks whose suffix
bounds exclude it, so the consumed-unprobed entry sits outside
the very bound that justifies skipping it (the K2401 latent
soundness gap).  The K2401 audit measured, on the same 229
synthetic census: walks 57,364 / skips 65,230 (fin 53,927,
cert 11,303) / on-board 50,739 / occupied 23,929 /
improving_at_skip 0 / improving_final 0 / pairs with skips
55,224 - and left open WHY no occupied skip ever improves.

This kit answers it with two measurements:

  * O0 BOUNDARY-CHAIN CENSUS (D-independent, exhaustive over
    all 440 board displacements): a skip happens exactly when
    a boundary check fires while fetching the FIRST entry of a
    new r4 class; that entry j is consumed unprobed.  Using the
    exact identity A = (r4 - d2)/4 (every probe entry of class
    r4 has the same A), the fin/cert bound that fired is
        running extreme value  <=  A_ip / sufB_ip
    (A_ip = A of the next entry, sufB_ip = max |B| over the
    remaining suffix), so the skip of entry j is sound for
    EVERY occupancy D whenever the boundary chain
        A4_ip * |B_j| <= A4_j * sufB_ip          (CHAIN)
    holds (A4 = r4 - d2 = 4A), because then
        A_j/|B_j| >= A_ip/sufB_ip >= extreme.
    O0 verifies (CHAIN) at EVERY class boundary of EVERY
    sign-split probe list over EVERY displacement of the
    11x11 board at which a fin/cert check can fire (next entry
    strictly outside the Thales disk, r4_ip > d2) - a finite,
    occupancy-free, complete check.  Boundaries are classified:
    chain-ok / Thales-entering (A4_j <= 0, only possible for
    single-entry classes) / B-domination failure / last-entry
    (no suffix; the fin fires trivially on exhaustion).

  * O1 AUDIT REPLICA (same 229 census, walk core verbatim from
    the published K2401 kit, fresh census driver): every skip
    of the published hybrid walk replica is re-recorded with
    its structural class and exact integer margins, pinned
    against all published audit aggregates, and the 23,929
    occupied skips are decomposed into
    bound-dominated (D-independent sound) vs the enumerated
    residual classes (last-entry; Thales-entering with
    nonpositive running extreme; B-domination failures).

Epistemic note: all measurements are proof-accounting on the
same disclosed synthetic census (229 positions, 568,836 pairs,
126,518 level-1-UNRESOLVED); nothing here consumes verdicts or
decides any position's outcome.  The 11x11 empty board remains
UNKNOWN; this kit measures certificate machinery on synthetic
positions only.  Exact integer arithmetic only; no floats, no
timestamps, no randomness beyond the disclosed fixed-seed LCG
position generators (verbatim from the published kits).
"""

from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt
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

REJ_MIDROW, REJ_BLOCKER, AVAIL_UNIT, UNRESOLVED = 0, 1, 2, 3

H_MAX = 4


# ---------------------------------------------------------------- geometry
def pair_geom(q1, q2):
    dx = q2[0] - q1[0]
    dy = q2[1] - q1[1]
    return dx, dy, (-dy, dx), dx * dx + dy * dy, gcd(abs(dx), abs(dy))


def B_of(q1, v, p):
    return v[0] * (p[0] - q1[0]) + v[1] * (p[1] - q1[1])


def ceil_sqrt(d2):
    s = isqrt(d2)
    if s * s < d2:
        s += 1
    return s


def blocker_points(q1, q2):
    """Closed-form bbox blockers for g = 1, d2 >= 2 (K2368 BBOX-EMPTY)."""
    dx, dy, v, d2, g = pair_geom(q1, q2)
    assert g == 1 and d2 >= 2
    if (dx % 2) != (dy % 2):
        if dx % 2 != 0:
            my = q1[1] + dy // 2
            x0 = q1[0] + (dx - 1) // 2
            return "near2", [(x0, my), (x0 + 1, my)]
        mx = q1[0] + dx // 2
        y0 = q1[1] + (dy - 1) // 2
        return "near2", [(mx, y0), (mx, y0 + 1)]
    x0 = q1[0] + (dx - 1) // 2
    y0 = q1[1] + (dy - 1) // 2
    pts = [(x0 + i, y0 + j) for i in (0, 1) for j in (0, 1)]
    return "near4", [p for p in pts if p != q1 and p != q2]


def prune1(D, q1, q2):
    """Level-1 O(1) pruning (K2370, verbatim interface)."""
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


# ------------------------------------------------- full-board probe lists
PROBE_MEMO = {}


def probe_list_full(dx, dy):
    """Full-board ordered probe list + suffix arrays (K2378/K2398
    verbatim construction: published H = 4 window list including
    offsets off-board for every q1, then every board-reachable
    beyond-window offset; sorted by (r4, ux, uy))."""
    key = (dx, dy)
    cached = PROBE_MEMO.get(key)
    if cached is not None:
        return cached
    d2 = dx * dx + dy * dy
    vx, vy = -dy, dx
    s = ceil_sqrt(d2)
    r = s + 2 * H_MAX
    lim = r * r
    ux0 = (dx - r + 1) // 2
    ux1 = (dx + r) // 2
    uy0 = (dy - r + 1) // 2
    uy1 = (dy + r) // 2
    lst = []
    for ux in range(ux0, ux1 + 1):
        for uy in range(uy0, uy1 + 1):
            if (ux == 0 and uy == 0) or (ux == dx and uy == dy):
                continue
            B = vx * ux + vy * uy
            if B == 0:
                continue
            r4 = (2 * ux - dx) ** 2 + (2 * uy - dy) ** 2
            if r4 > lim:
                continue
            A = ux * (ux - dx) + uy * (uy - dy)
            lst.append((r4, ux, uy, A, B))
    for ux in range(-N, N + 1):
        for uy in range(-N, N + 1):
            if (ux == 0 and uy == 0) or (ux == dx and uy == dy):
                continue
            B = vx * ux + vy * uy
            if B == 0:
                continue
            r4 = (2 * ux - dx) ** 2 + (2 * uy - dy) ** 2
            if r4 <= lim:
                continue
            A = ux * (ux - dx) + uy * (uy - dy)
            lst.append((r4, ux, uy, A, B))
    lst.sort()
    n = len(lst)
    suf_absB = [0] * (n + 1)
    suf_pos = [0] * (n + 1)
    suf_neg = [0] * (n + 1)
    suf_arg = [n] * (n + 1)
    for i in range(n - 1, -1, -1):
        B = lst[i][4]
        suf_absB[i] = max(suf_absB[i + 1], abs(B))
        suf_pos[i] = 1 if (B > 0 or suf_pos[i + 1]) else 0
        suf_neg[i] = 1 if (B < 0 or suf_neg[i + 1]) else 0
        if abs(B) >= suf_absB[i + 1]:
            suf_arg[i] = i
        else:
            suf_arg[i] = suf_arg[i + 1]
    cached = (lst, suf_absB, suf_pos, suf_neg, suf_arg)
    PROBE_MEMO[key] = cached
    return cached


SPLIT_MEMO = {}


def split_lists(dx, dy):
    """Memoized per-side sublists + suffix max|B| arrays (verbatim)."""
    key = (dx, dy)
    cached = SPLIT_MEMO.get(key)
    if cached is not None:
        return cached
    lst = probe_list_full(dx, dy)[0]
    pos = [e for e in lst if e[4] > 0]
    neg = [e for e in lst if e[4] < 0]
    npos, nneg = len(pos), len(neg)
    sufB_pos = [0] * (npos + 1)
    for i in range(npos - 1, -1, -1):
        sufB_pos[i] = max(sufB_pos[i + 1], abs(pos[i][4]))
    sufB_neg = [0] * (nneg + 1)
    for i in range(nneg - 1, -1, -1):
        sufB_neg[i] = max(sufB_neg[i + 1], abs(neg[i][4]))
    cached = (pos, neg, sufB_pos, sufB_neg)
    SPLIT_MEMO[key] = cached
    return cached


# ------------------------------------------------------- GEN-THIGH binders
LAT_MEMO = {}


def ext_gcd_solve(a, b):
    old_r, r = a, b
    old_x, x = 1, 0
    old_y, y = 0, 1
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_x, x = x, old_x - q * x
        old_y, y = y, old_y - q * y
    if old_r < 0:
        old_x, old_y = -old_x, -old_y
        old_r = -old_r
    assert old_r == 1
    return old_x, old_y


def lat_band(dx, dy):
    """GEN-THIGH binder offsets (K2373, verbatim; only the binder
    offsets are needed for the ONE/BOTH route filter)."""
    key = (dx, dy)
    cached = LAT_MEMO.get(key)
    if cached is not None:
        return cached
    g = gcd(abs(dx), abs(dy))
    dpx, dpy = dx // g, dy // g
    dp2 = dpx * dpx + dpy * dpy
    vpx, vpy = -dpy, dpx
    wx, wy = ext_gcd_solve(vpx, vpy)
    s1p = wx * dpx + wy * dpy
    s_star = F(g, 2) - F(s1p, dp2)
    fl = s_star.numerator // s_star.denominator
    frac = s_star - fl
    if frac == F(1, 2):
        s_list = [fl, fl + 1]
    elif frac > F(1, 2):
        s_list = [fl + 1]
    else:
        s_list = [fl]
    binders = [(wx + s * dpx, wy + s * dpy) for s in s_list]
    cached = {"g": g, "binders": binders}
    LAT_MEMO[key] = cached
    return cached


# ---------------------------------------------------------------- positions
class LCG:
    """Deterministic 64-bit LCG (verbatim from the published kits)."""
    M = 1 << 64
    A = 6364136223846793005
    C = 1442695040888963407

    def __init__(self, seed):
        self.x = (seed * 0x9E3779B97F4A7C15 + 0x1234) % self.M

    def next(self):
        self.x = (self.A * self.x + self.C) % self.M
        return self.x


def uniform_position(board, n_occ, seed):
    occ = set()
    rng = LCG(seed)
    while len(occ) < n_occ:
        occ.add(board[rng.next() % len(board)])
    return sorted(p for p in board if p not in occ)


CLUSTER_ORDER = sorted(BOARD,
                       key=lambda p: ((p[0] - 5) ** 2 + (p[1] - 5) ** 2, p))
ROW_ORDER = sorted(BOARD, key=lambda p: (p[1], p[0]))
CHECKER_ORDER = sorted(BOARD, key=lambda p: ((p[0] + p[1]) % 2, p[1], p[0]))


def ordered_position(order, n_occ):
    occ = set(order[:n_occ])
    return sorted(p for p in BOARD if p not in occ)


def occ_grid(D):
    grid = [[0] * (N + 1) for _ in range(N + 1)]
    for (x, y) in D:
        grid[x][y] = 1
    return grid


FILLS = [6, 12, 24, 36, 48, 61, 73, 85, 97, 109, 115]


def entry_reachable(dx, dy, ux, uy):
    """Does there exist a valid placement q1 with q1, q2 = q1+d
    and p = q1+u all on the 11x11 board?  (D-independent
    on-board feasibility of a probe offset.)"""
    lo_x = max(0, -dx, -ux)
    hi_x = min(N, N - dx, N - ux)
    lo_y = max(0, -dy, -uy)
    hi_y = min(N, N - dy, N - uy)
    return lo_x <= hi_x and lo_y <= hi_y


# =============================================== O0: boundary-chain census
def boundary_chain_census():
    """D-independent exhaustive classification of every class
    boundary of every sign-split probe list over every
    displacement of the 11x11 board.

    A skip can occur only at a boundary (entering a new r4
    class) whose check fires.  The fin check for the walked side
    can fire only when the next entry is strictly outside the
    Thales disk (a4min = r4_ip - d2 > 0) or the side list is
    exhausted (ip >= nS, the last-entry residual).  At every
    fire-capable boundary the consumed first-of-class entry j
    is bound-dominated iff
        A4_ip * |B_j| <= A4_j * sufB_ip        (CHAIN)
    with A4 = r4 - d2 = 4A exactly; then A_j/|B_j| >=
    A_ip/sufB_ip >= the running extreme value at the firing,
    so the skip is sound for every occupancy D.
    """
    st = {"displacements": 0, "boundaries": 0, "fire_capable": 0,
          "chain_ok": 0, "thales_enter": 0, "bdom_fail": 0,
          "last_entry": 0, "nofire": 0,
          "thales_a4j_zero": 0, "thales_a4j_neg": 0,
          "thales_a4j_neg_examples": [],
          "bdom_fail_examples": [], "last_entry_sites": [],
          "thales_sites": 0,
          "last_entry_reachable": 0,
          "bdom_fail_reachable": 0,
          "thales_a4j_neg_reachable": 0}
    for dx in range(-N, N + 1):
        for dy in range(-N, N + 1):
            if dx == 0 and dy == 0:
                continue
            st["displacements"] += 1
            d2 = dx * dx + dy * dy
            pos, neg, sufB_pos, sufB_neg = split_lists(dx, dy)
            for side, lstS, suf in (("pos", pos, sufB_pos),
                                    ("neg", neg, sufB_neg)):
                nS = len(lstS)
                for j in range(nS):
                    if j == 0:
                        # first entry of the list: prevr4 is None,
                        # no boundary check, always probed
                        continue
                    if lstS[j][0] == lstS[j - 1][0]:
                        continue  # not a class boundary
                    st["boundaries"] += 1
                    ip = j + 1
                    r4j = lstS[j][0]
                    a4j = r4j - d2
                    Bj = lstS[j][4]
                    if ip >= nS:
                        st["last_entry"] += 1
                        rch = entry_reachable(dx, dy,
                                              lstS[j][1],
                                              lstS[j][2])
                        if rch:
                            st["last_entry_reachable"] += 1
                        st["last_entry_sites"].append(
                            {"dx": dx, "dy": dy, "side": side,
                             "r4": r4j, "ux": lstS[j][1],
                             "uy": lstS[j][2], "B": Bj,
                             "reachable": rch})
                        continue
                    a4ip = lstS[ip][0] - d2
                    if a4ip <= 0:
                        # fin cannot fire (a4min <= 0): no skip possible
                        st["nofire"] += 1
                        continue
                    st["fire_capable"] += 1
                    sufb = suf[ip]
                    if a4j <= 0:
                        # single-entry Thales class followed by a
                        # post-Thales class.  a4j == 0 (the Thales
                        # boundary circle r4 = d2): THALES-SKIP
                        # theorem - the firing fin implies the
                        # side extreme exists and is <= 0 (>= 0 on
                        # the neg side) because every entry probed
                        # before the boundary has r4 <= d2, and the
                        # consumed entry has f = A/B = 0 exactly, so
                        # it can never strictly improve - sound for
                        # every D.  a4j < 0 (a strictly-inside
                        # single-entry class): residual.
                        st["thales_enter"] += 1
                        if a4j == 0:
                            st["thales_a4j_zero"] += 1
                        else:
                            st["thales_a4j_neg"] += 1
                            rch = entry_reachable(dx, dy,
                                                  lstS[j][1],
                                                  lstS[j][2])
                            if rch:
                                st["thales_a4j_neg_reachable"] += 1
                            if len(st["thales_a4j_neg_examples"]) < 20:
                                st["thales_a4j_neg_examples"].append(
                                    {"dx": dx, "dy": dy, "side": side,
                                     "r4j": r4j, "a4j": a4j, "Bj": Bj,
                                     "r4ip": lstS[ip][0], "a4ip": a4ip,
                                     "sufb": sufb,
                                     "reachable": rch})
                        continue
                    if a4ip * abs(Bj) <= a4j * sufb:
                        st["chain_ok"] += 1
                    else:
                        st["bdom_fail"] += 1
                        rch = entry_reachable(dx, dy,
                                              lstS[j][1],
                                              lstS[j][2])
                        if rch:
                            st["bdom_fail_reachable"] += 1
                        if len(st["bdom_fail_examples"]) < 20:
                            st["bdom_fail_examples"].append(
                                {"dx": dx, "dy": dy, "side": side,
                                 "r4j": r4j, "a4j": a4j, "Bj": Bj,
                                 "r4ip": lstS[ip][0], "a4ip": a4ip,
                                 "sufb": sufb, "reachable": rch})
    return st


# =============================================== O1: audit walk with records
def hyb_gap_audit_why(occ, q1, q2, first):
    """Instrumented replica of the published hybrid_walk_trace /
    K2401 hyb_gap_audit (identical walk and counters; walk core
    verbatim) that records, for every probe consumed unprobed at
    a boundary try_cert / fin firing, the full structural data:
    side / reason / phase / r4 / A4 / B / suffix bound / class
    size / running extreme / exact integer margins."""
    q1x, q1y = q1
    dx = q2[0] - q1x
    dy = q2[1] - q1y
    d2 = dx * dx + dy * dy
    s = ceil_sqrt(d2)
    win_lim = (s + 2 * H_MAX) ** 2
    pos, neg, sufB_pos, sufB_neg = split_lists(dx, dy)
    npos, nneg = len(pos), len(neg)
    state = {"hi": None, "lo": None, "probes": 0, "evals": 0,
             "bchecks": 0, "idx": {"pos": 0, "neg": 0},
             "prevr4": {"pos": None, "neg": None}}
    closed = {"v": False}
    cert_pair = [None]
    certified = {"v": False, "r4": None, "in_win": False}
    term_type = [None]
    L = {"pos": pos, "neg": neg}
    SUF = {"pos": sufB_pos, "neg": sufB_neg}
    skips = []

    def hi_fin():
        ip = state["idx"]["pos"]
        if ip >= npos:
            return True
        hi = state["hi"]
        if hi is None:
            return False
        a4min = pos[ip][0] - d2
        if a4min <= 0:
            return False
        return 4 * hi[0] * sufB_pos[ip] <= a4min * hi[1]

    def lo_fin():
        in_ = state["idx"]["neg"]
        if in_ >= nneg:
            return True
        lo = state["lo"]
        if lo is None:
            return False
        a4min = neg[in_][0] - d2
        if a4min <= 0:
            return False
        return 4 * lo[0] * sufB_neg[in_] <= -a4min * lo[1]

    def fin(side):
        return hi_fin() if side == "pos" else lo_fin()

    def try_cert(r4):
        if hi_fin() and lo_fin():
            certified["v"] = True
            certified["r4"] = r4
            certified["in_win"] = r4 <= win_lim
            term_type[0] = "certified"
            return True
        return False

    def crossed():
        hi = state["hi"]
        lo = state["lo"]
        return (hi is not None and lo is not None
                and hi[0] * lo[1] >= lo[0] * hi[1])

    def record_skip(side, r4, A, B, ux, uy, reason, phase):
        px = q1x + ux
        py = q1y + uy
        on_board = 0 <= px <= N and 0 <= py <= N
        occupied = on_board and occ[px][py]
        lstS = L[side]
        nS = len(lstS)
        j = state["idx"][side] - 1
        ip = state["idx"][side]
        last = ip >= nS
        # class size of the entered class within the side list
        cls = 0
        k = j
        while k < nS and lstS[k][0] == r4:
            cls += 1
            k += 1
        a4j = r4 - d2
        rec = {"side": side, "reason": reason, "phase": phase,
               "r4j": r4, "a4j": a4j, "Bj": B, "cls": cls,
               "last": last, "occ": occupied, "onb": on_board}
        if not last:
            r4ip = lstS[ip][0]
            a4ip = r4ip - d2
            sufb = SUF[side][ip]
            rec["a4ip"] = a4ip
            rec["sufb"] = sufb
            rec["bcover"] = abs(B) <= sufb
            if a4ip > 0:
                rec["chain"] = (a4ip * abs(B) <= a4j * sufb)
            else:
                rec["chain"] = None  # fin cannot fire here
        else:
            rec["a4ip"] = None
            rec["sufb"] = None
            rec["bcover"] = None
            rec["chain"] = None
        if side == "pos":
            hi = state["hi"]
            rec["ext_none"] = hi is None
            if hi is not None:
                # improving iff A*Bh < Ah*B ; sound margin Ah*B - A*Bh
                rec["margin"] = hi[0] * B - A * hi[1]
                rec["imp"] = occupied and (A * hi[1] < hi[0] * B)
                rec["ext_a4"] = 4 * hi[0]
                rec["ext_b"] = hi[1]
            else:
                rec["margin"] = None
                rec["imp"] = occupied
                rec["ext_a4"] = None
                rec["ext_b"] = None
        else:
            lo = state["lo"]
            rec["ext_none"] = lo is None
            if lo is not None:
                # improving iff A*Blo > A lo*B ; imp_cross = A*Blo - A lo*B
                rec["margin"] = A * lo[1] - lo[0] * B
                rec["imp"] = occupied and (A * lo[1] > lo[0] * B)
                rec["ext_a4"] = 4 * lo[0]
                rec["ext_b"] = lo[1]
            else:
                rec["margin"] = None
                rec["imp"] = occupied
                rec["ext_a4"] = None
                rec["ext_b"] = None
        if not rec["ext_none"]:
            # uniform consistency: imp iff imp_cross > 0
            check(rec["imp"] == (occupied and rec["margin"] > 0),
                  "O1 margin/imp consistency")
        rec["d2"] = d2
        skips.append(rec)

    def walk_side_fin(side):
        lstS = L[side]
        nS = len(lstS)
        while state["idx"][side] < nS:
            (r4, ux, uy, A, B) = lstS[state["idx"][side]]
            state["idx"][side] += 1
            if (state["prevr4"][side] is not None
                    and r4 != state["prevr4"][side]):
                state["bchecks"] += 1
                if try_cert(r4):
                    record_skip(side, r4, A, B, ux, uy, "cert", 1)
                    return "term"
                if fin(side):
                    record_skip(side, r4, A, B, ux, uy, "fin", 1)
                    return "fin"
            state["prevr4"][side] = r4
            state["probes"] += 1
            px = q1x + ux
            py = q1y + uy
            if 0 <= px <= N and 0 <= py <= N and occ[px][py]:
                state["evals"] += 1
                if side == "pos":
                    hi = state["hi"]
                    if hi is None or A * hi[1] < hi[0] * B:
                        state["hi"] = (A, B, (px, py))
                        if crossed():
                            closed["v"] = True
                            cert_pair[0] = (state["hi"][2],
                                            state["lo"][2])
                            term_type[0] = "closed"
                            return "term"
                        state["bchecks"] += 1
                        if hi_fin():
                            return "fin"
                else:
                    lo = state["lo"]
                    if lo is None or A * lo[1] > lo[0] * B:
                        state["lo"] = (A, B, (px, py))
                        if crossed():
                            closed["v"] = True
                            cert_pair[0] = (state["hi"][2],
                                            state["lo"][2])
                            term_type[0] = "closed"
                            return "term"
                        state["bchecks"] += 1
                        if lo_fin():
                            return "fin"
        last_r4 = lstS[-1][0] if lstS else d2
        if try_cert(last_r4):
            return "term"
        return "fin"

    def walk_side(side, phase):
        lstS = L[side]
        nS = len(lstS)
        while state["idx"][side] < nS:
            (r4, ux, uy, A, B) = lstS[state["idx"][side]]
            state["idx"][side] += 1
            if (state["prevr4"][side] is not None
                    and r4 != state["prevr4"][side]):
                state["bchecks"] += 1
                if try_cert(r4):
                    record_skip(side, r4, A, B, ux, uy, "cert", phase)
                    return "term"
            state["prevr4"][side] = r4
            state["probes"] += 1
            px = q1x + ux
            py = q1y + uy
            if 0 <= px <= N and 0 <= py <= N and occ[px][py]:
                state["evals"] += 1
                if side == "pos":
                    hi = state["hi"]
                    if hi is None or A * hi[1] < hi[0] * B:
                        state["hi"] = (A, B, (px, py))
                        if crossed():
                            closed["v"] = True
                            cert_pair[0] = (state["hi"][2],
                                            state["lo"][2])
                            term_type[0] = "closed"
                            return "term"
                else:
                    lo = state["lo"]
                    if lo is None or A * lo[1] > lo[0] * B:
                        state["lo"] = (A, B, (px, py))
                        if crossed():
                            closed["v"] = True
                            cert_pair[0] = (state["hi"][2],
                                            state["lo"][2])
                            term_type[0] = "closed"
                            return "term"
        last_r4 = lstS[-1][0] if lstS else d2
        if try_cert(last_r4):
            return "term"
        return None

    second = {"neg": "pos", "pos": "neg"}[first]
    r = walk_side_fin(first)
    if r != "term":
        r = walk_side(second, 2)
    if r != "term":
        r = walk_side(first, 3)
    if term_type[0] is None:
        term_type[0] = "exhausted"
    u = state["probes"] + state["evals"] + state["bchecks"]
    hi_f = state["hi"]
    lo_f = state["lo"]
    imp_final = 0
    for rec in skips:
        if not rec["occ"]:
            continue
        # A = a4j / 4 exactly; cross-multiplied test below
        if rec["side"] == "pos":
            if hi_f is None or rec["a4j"] * hi_f[1] < 4 * hi_f[0] * rec["Bj"]:
                imp_final += 1
        else:
            if lo_f is None or rec["a4j"] * lo_f[1] > 4 * lo_f[0] * rec["Bj"]:
                imp_final += 1
    walk = {"probes": state["probes"], "evals": state["evals"],
            "bchecks": state["bchecks"], "closed": closed["v"],
            "cert": cert_pair[0], "hi": hi_f, "lo": lo_f,
            "certified": certified["v"],
            "certified_r4": certified["r4"],
            "certified_in_window": certified["in_win"],
            "term_type": term_type[0], "term_cost": u}
    stats = {"skips": len(skips),
             "onboard": sum(1 for r_ in skips if r_["onb"]),
             "occupied": sum(1 for r_ in skips if r_["occ"]),
             "improving_at_skip":
                 sum(1 for r_ in skips if r_["imp"]),
             "improving_final": imp_final,
             "by_reason": {
                 "fin": sum(1 for r_ in skips
                            if r_["reason"] == "fin"),
                 "cert": sum(1 for r_ in skips
                             if r_["reason"] == "cert")}}
    return walk, stats, skips


# ------------------------------------------------------ O1 census driver
def census_audit():
    """Fresh census driver over the same 229 published positions;
    NONE pairs only (level-1 UNRESOLVED, binder/reflection free),
    pinned against the published K2401 audit aggregates.  All
    skip records are collected and analyzed in one post pass."""
    pin_none = 28682
    pin_walks = 57364
    pin_skips = 65230
    pin_fin = 53927
    pin_cert = 11303
    pin_onboard = 50739
    pin_occupied = 23929
    pin_imp_skip = 0
    pin_imp_final = 0
    pin_pairs_skips = 55224

    tot = {"walks": 0, "skips": 0, "onboard": 0, "occupied": 0,
           "improving_at_skip": 0, "improving_final": 0,
           "pairs_with_skips": 0}
    by_reason = {"fin": 0, "cert": 0}
    by_phase = {1: 0, 2: 0, 3: 0}
    all_recs = []
    none_cnt = 0
    pair_count = 0
    pid = 0

    def process(D):
        nonlocal none_cnt, pair_count
        Dset = set(D)
        occ = occ_grid(D)
        for q1, q2 in combinations(D, 2):
            pair_count += 1
            if prune1(Dset, q1, q2)[0] != UNRESOLVED:
                continue
            dx, dy, v, d2, g = pair_geom(q1, q2)
            info = lat_band(dx, dy)
            hi_pts = [(q1[0] + bx, q1[1] + by)
                      for (bx, by) in info["binders"]]
            lo_pts = [(q1[0] + dx - bx, q1[1] + dy - by)
                      for (bx, by) in info["binders"]]
            bind_in = any(p in Dset for p in hi_pts)
            refl_in = any(p in Dset for p in lo_pts)
            if bind_in or refl_in:
                continue
            none_cnt += 1
            for first in ("neg", "pos"):
                walk, st, recs = hyb_gap_audit_why(occ, q1, q2,
                                                   first)
                tot["walks"] += 1
                tot["skips"] += st["skips"]
                tot["onboard"] += st["onboard"]
                tot["occupied"] += st["occupied"]
                tot["improving_at_skip"] += st["improving_at_skip"]
                tot["improving_final"] += st["improving_final"]
                by_reason["fin"] += st["by_reason"]["fin"]
                by_reason["cert"] += st["by_reason"]["cert"]
                if st["skips"]:
                    tot["pairs_with_skips"] += 1
                check(st["improving_final"] == 0,
                      "O1 audit improving_final zero")
                hi_f = walk["hi"]
                lo_f = walk["lo"]
                for rec in recs:
                    rec["first"] = first
                    rec["term"] = walk["term_type"]
                    rec["q1"] = list(q1)
                    rec["q2"] = list(q2)
                    if rec["occ"]:
                        if rec["side"] == "pos":
                            rec["impfinal"] = (
                                hi_f is None
                                or rec["a4j"] * hi_f[1]
                                < 4 * hi_f[0] * rec["Bj"])
                        else:
                            rec["impfinal"] = (
                                lo_f is None
                                or rec["a4j"] * lo_f[1]
                                > 4 * lo_f[0] * rec["Bj"])
                    else:
                        rec["impfinal"] = False
                    all_recs.append(rec)

    for n_occ in FILLS:
        for seed in range(1, 21):
            process(uniform_position(BOARD, n_occ, seed))
            pid += 1
        print("O1 fill %d done" % n_occ, flush=True)
    for name, order in (("cluster", CLUSTER_ORDER),
                       ("rows", ROW_ORDER),
                       ("checker", CHECKER_ORDER)):
        for n_occ in (24, 48, 73):
            process(ordered_position(order, n_occ))
            pid += 1
        print("O1 family %s done" % name, flush=True)
    check(pid == 229, "O1 position count 229")
    check(pair_count == 568836, "O1 pair count pin")
    check(none_cnt == pin_none, "O1 none count pin")
    check(tot["walks"] == pin_walks, "O1 walks pin")
    check(tot["skips"] == pin_skips, "O1 skips pin")
    check(by_reason["fin"] == pin_fin, "O1 fin pin")
    check(by_reason["cert"] == pin_cert, "O1 cert pin")
    check(tot["onboard"] == pin_onboard, "O1 onboard pin")
    check(tot["occupied"] == pin_occupied, "O1 occupied pin")
    check(tot["improving_at_skip"] == pin_imp_skip,
          "O1 improving_at_skip pin")
    check(tot["improving_final"] == pin_imp_final,
          "O1 improving_final pin")
    check(tot["pairs_with_skips"] == pin_pairs_skips,
          "O1 pairs_with_skips pin")

    # ---------------- post-analysis over all skip records ----------------
    def cls_of(rec):
        if rec["last"]:
            return "last_entry"
        if rec["chain"] is None:
            return "nofire"
        if rec["a4j"] <= 0:
            return "thales_enter"
        if rec["chain"]:
            return "chain_ok"
        return "bdom_fail"

    dec = {}
    for key in ("chain_ok", "last_entry", "thales_enter",
                "bdom_fail", "nofire"):
        dec[key] = {"all": 0, "occ": 0, "imp": 0, "impfinal": 0,
                    "onb": 0}
    cross_max = {}   # closest to improving per class (occupied)
    cross_min = {}
    for rec in all_recs:
        c = cls_of(rec)
        by_phase[rec["phase"]] += 1
        dec[c]["all"] += 1
        if rec["onb"]:
            dec[c]["onb"] += 1
        if rec["occ"]:
            dec[c]["occ"] += 1
        if rec["imp"]:
            dec[c]["imp"] += 1
        if rec["impfinal"]:
            dec[c]["impfinal"] += 1
        if rec["occ"] and not rec["ext_none"]:
            m = rec["margin"]
            if c not in cross_max or m > cross_max[c]:
                cross_max[c] = m
            if c not in cross_min or m < cross_min[c]:
                cross_min[c] = m
    check(dec["nofire"]["all"] == 0, "O1 nofire zero")
    covered = sum(dec[k]["all"] for k in dec)
    check(covered == tot["skips"], "O1 decomposition covers skips")
    occ_covered = sum(dec[k]["occ"] for k in dec)
    check(occ_covered == tot["occupied"],
          "O1 decomposition covers occupied")
    impf_covered = sum(dec[k]["impfinal"] for k in dec)
    check(impf_covered == tot["improving_final"],
          "O1 decomposition covers improving_final")

    # ---- THALES structure: with x = d2 - r4_j >= 0 and
    # y = d2 - r4_h >= 0 (extreme class r4_h <= r4_j because the
    # extreme was probed earlier on the same side), the
    # improvement cross is
    #     cross4 = x * |B_ext| - y * |B_j|   (4 * imp_cross)
    # so an occupied Thales-entering skip can improve only if
    # x > 0 AND |B_ext| > |B_j| (else cross4 <= 0 structurally:
    # x = 0 gives -y|B_j| <= 0; |B_ext| <= |B_j| gives
    # (x - y)|B_j| <= 0).
    th = {"all": 0, "occ": 0, "ext_none": 0,
          "x_zero": {"all": 0, "occ": 0},
          "x_pos": {"all": 0, "occ": 0,
                    "bext_le_bj": 0, "bext_gt_bj": 0,
                    "at_risk": 0, "cross4_max": None},
          "ext_nonpos": 0}
    th_examples = []
    for rec in all_recs:
        if cls_of(rec) != "thales_enter":
            continue
        th["all"] += 1
        if rec["ext_none"]:
            th["ext_none"] += 1
            continue
        check(rec["ext_a4"] <= 0, "O1 thales ext nonpositive")
        th["ext_nonpos"] += 1
        x = -rec["a4j"]
        y = -rec["ext_a4"]
        check(0 <= x <= y, "O1 thales x<=y")
        if rec["occ"]:
            th["occ"] += 1
        bext = abs(rec["ext_b"])
        bj = abs(rec["Bj"])
        cross4 = x * bext - y * bj
        check(4 * rec["margin"] == cross4,
              "O1 thales cross4 identity")
        if x == 0:
            th["x_zero"]["all"] += 1
            if rec["occ"]:
                th["x_zero"]["occ"] += 1
        else:
            th["x_pos"]["all"] += 1
            if rec["occ"]:
                th["x_pos"]["occ"] += 1
                if bext <= bj:
                    th["x_pos"]["bext_le_bj"] += 1
                else:
                    th["x_pos"]["bext_gt_bj"] += 1
                    th["x_pos"]["at_risk"] += 1
                    if (th["x_pos"]["cross4_max"] is None
                            or cross4 > th["x_pos"]["cross4_max"]):
                        th["x_pos"]["cross4_max"] = cross4
                    if len(th_examples) < 12:
                        th_examples.append(rec)
    # structural soundness classes cover all occupied thales skips
    check(th["x_zero"]["occ"] + th["x_pos"]["occ"] == th["occ"],
          "O1 thales occ cover")
    check(th["x_zero"]["all"] + th["x_pos"]["all"]
          + th["ext_none"] == th["all"],
          "O1 thales all cover")

    # ---- residual-class near-miss details ----
    resid = {"last_entry": {"onb": dec["last_entry"]["onb"],
                            "occ": dec["last_entry"]["occ"]},
             "bdom_fail": {"onb": dec["bdom_fail"]["onb"],
                           "occ": dec["bdom_fail"]["occ"]}}
    resid_examples = {"last_entry": [], "bdom_fail": []}
    for rec in all_recs:
        c = cls_of(rec)
        if c in resid_examples and len(resid_examples[c]) < 12:
            resid_examples[c].append(rec)

    # ---- occupied chain_ok margin extremes ----
    chain_ok_occ = {"count": dec["chain_ok"]["occ"],
                   "cross_max": cross_max.get("chain_ok"),
                   "cross_min": cross_min.get("chain_ok"),
                   "cross_zero": sum(
                       1 for r_ in all_recs
                       if cls_of(r_) == "chain_ok" and r_["occ"]
                       and not r_["ext_none"]
                       and r_["margin"] == 0)}

    return {"tot": tot, "by_reason": by_reason, "by_phase": by_phase,
            "dec": dec, "cross_max": cross_max,
            "cross_min": cross_min,
            "thales": th, "thales_examples": th_examples,
            "residual": resid, "residual_examples": resid_examples,
            "chain_ok_occ": chain_ok_occ}


def main():
    print("O0 boundary-chain census start", flush=True)
    o0 = boundary_chain_census()
    print("O0 done: %s" % json.dumps(
        {k: v for k, v in o0.items()
         if k not in ("bdom_fail_examples", "last_entry_sites")},
        sort_keys=True), flush=True)
    print("O1 census audit start", flush=True)
    o1 = census_audit()
    log = {"part_o0": o0, "part_o1": o1,
           "checks": CHECKS, "failures": len(FAILS)}
    with open("output/skipwhy-log.json", "w",
              encoding="utf-8") as fh:
        json.dump(log, fh, sort_keys=True, indent=1)
    print("O0 displacements %d boundaries %d fire_capable %d "
          "chain_ok %d thales_enter %d bdom_fail %d last_entry %d "
          "nofire %d"
          % (o0["displacements"], o0["boundaries"],
             o0["fire_capable"], o0["chain_ok"],
             o0["thales_enter"], o0["bdom_fail"],
             o0["last_entry"], o0["nofire"]), flush=True)
    print("O1 walks %d skips %d onboard %d occupied %d "
          "improving_at_skip %d improving_final %d "
          "(pairs with skips %d)"
          % (o1["tot"]["walks"], o1["tot"]["skips"],
             o1["tot"]["onboard"], o1["tot"]["occupied"],
             o1["tot"]["improving_at_skip"],
             o1["tot"]["improving_final"],
             o1["tot"]["pairs_with_skips"]), flush=True)
    print("O1 decomposition (all/onb/occ/imp): %s"
          % json.dumps(o1["dec"], sort_keys=True), flush=True)
    print("O1 by_phase %s by_reason %s"
          % (json.dumps(o1["by_phase"], sort_keys=True),
             json.dumps(o1["by_reason"], sort_keys=True)),
          flush=True)
    print("O1 thales structure: %s"
          % json.dumps(o1["thales"], sort_keys=True), flush=True)
    print("O1 occupied margins (imp_cross, >0 = improving): "
          "chain_ok %s | thales x_pos cross4_max %s | "
          "residual %s"
          % (json.dumps(o1["chain_ok_occ"], sort_keys=True),
             o1["thales"]["x_pos"]["cross4_max"],
             json.dumps(o1["residual"], sort_keys=True)),
          flush=True)
    if FAILS:
        print("SKIPWHY_FAIL checks=%d failures=%d"
              % (CHECKS, len(FAILS)), flush=True)
        for lab in FAILS[:20]:
            print("  " + lab, flush=True)
        sys.exit(1)
    print("SKIPWHY_OK checks=%d failures=0" % CHECKS)


if __name__ == "__main__":
    main()
