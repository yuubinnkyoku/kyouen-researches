#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""K2423 kit (provisional number): TSMI-POS1SRC - the
source of the out-of-sample value of pos_1, measuring
K2419 next-task (a) (= K2422 next-task (a)).

Long lane 2002z continuation, 2026-12-15.  K2419 (part
Y) found that the new picks of the size-5 -> size-9 key
flow concentrate on pos_1 (41/78 better keys at K=7)
and pos_8 (24/78); this kit isolates pos_1 as the sixth
implemented variant on the published (dm2,d2,wk)-key OOS
framework and anatomizes the cells whose train-argmin
pick switches to pos_1.

The K2422 kit (xc_maskg.py) is reused verbatim (parts
O/P/Q/R/S/T/U/V/W/X/Y/Z with every published pin).  This
kit adds one measurement (part AA):

  * AA1: isolation curves: for every K in {3,5,7,10}
    (fold = pos_idx % K, a-priori disclosed), the OOS
    total of the published size-5 prefix SUB5 = {tsmxm,
    pos_2, pos_4, neg_1, neg_16} against SUB5+pos_1,
    SUB5+pos_8, SUB5+pos_32 (= the published size-6
    prefix), SUB5+neg_32, SUB5+pos_1+pos_8, and the
    published size-7 prefix; SUB5 / size-6 / size-7 are
    pinned to the published K2418 X2 curve;
  * AA2: switch anatomy: the cells whose train-argmin
    pick switches to pos_1 (n, train margin, test delta,
    displaced pick histogram, top cells by test delta),
    with the flow pinned to the AA1 curve difference,
    plus the same counts for pos_8, pos_32 and neg_32;
  * AA3: population contrast: pair-weighted a-priori
    feature means (dm2, d2, g, wk, bk, nbd as exact
    rationals) and merged-tt histograms of the pairs in
    switching vs staying cells.

Epistemic note: all measurements are proof-accounting on the
same disclosed synthetic census (229 positions, 568,836
pairs, 126,518 level-1-UNRESOLVED, 28,682 NONE pairs);
nothing here consumes verdicts or decides any position's
outcome.  The 11x11 empty board remains UNKNOWN; this kit
measures certificate machinery on synthetic positions only.
Every table measured here is a cost selection among sound
walk orders and certificates, so any selection is sound.
Exact integer arithmetic only; no floats, no timestamps, no
randomness beyond the disclosed fixed-seed LCG position
generators (verbatim from the published kits).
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

def dist_to_int(x):
    """dist(x, Z) for a Fraction x, exact."""
    fl = x.numerator // x.denominator
    frac = x - fl
    if frac > F(1, 2):
        return 1 - frac
    return frac


def lat_band(dx, dy):
    """GEN-THIGH closed form (K2373), memoized per d-class.

    Row-1 lattice {w + s*d' : s in Z} (B = g exactly); with
    s* = g/2 - w.d'/d'^2 the exact quadratic minimizer,
      A(w + s*d') = d'^2 (s - s*)^2 + 1/d'^2 - d^2/4
    (Lagrange: |w|^2 d'^2 - (w.d')^2 = (v'.w)^2 = 1), so
      T_hi^lat = [1/d'^2 - d^2/4 + d'^2 delta1^2] / (2g),
      delta1 = dist(s*, Z),
    achieved at the binder(s) w + s1*d', s1 = nearest integer to s*
    (two binders iff s* is a half-integer).  The published reduced
    form (sigma1 = w.d' mod d'^2, rho' = sigma1/d'^2,
    delta1 = dist(rho' - g/2, Z)) is cross-checked equal.

    Returns dict with g, dp2, s_star (Fraction), delta1, t_hi,
    t_lo = -t_hi, binders (offset list), w, dp.
    """
    key = (dx, dy)
    cached = LAT_MEMO.get(key)
    if cached is not None:
        return cached
    g = gcd(abs(dx), abs(dy))
    dpx, dpy = dx // g, dy // g
    d2 = dx * dx + dy * dy
    dp2 = dpx * dpx + dpy * dpy
    vpx, vpy = -dpy, dpx
    wx, wy = ext_gcd_solve(vpx, vpy)
    check(vpx * wx + vpy * wy == 1, "A lat extgcd identity")
    s1p = wx * dpx + wy * dpy
    s_star = F(g, 2) - F(s1p, dp2)
    delta1 = dist_to_int(s_star)
    t_hi = (F(1, dp2) - F(d2, 4) + dp2 * delta1 * delta1) / (2 * g)
    # published reduced-form cross-check (K2373)
    sigma1 = s1p % dp2
    rho = F(sigma1, dp2)
    delta1_pub = dist_to_int(rho - F(g, 2))
    t_hi_pub = (F(1, dp2) - F(d2, 4)
                + dp2 * delta1_pub * delta1_pub) / (2 * g)
    check(t_hi == t_hi_pub, "A lat t_hi reduced == unreduced")
    # binder s1 = nearest integer(s*), tie -> both
    fl = s_star.numerator // s_star.denominator
    frac = s_star - fl
    if frac == F(1, 2):
        s_list = [fl, fl + 1]
    elif frac > F(1, 2):
        s_list = [fl + 1]
    else:
        s_list = [fl]
    binders = [(wx + s * dpx, wy + s * dpy) for s in s_list]
    check(min(abs(F(s) - s_star) for s in s_list) == delta1,
          "A lat binder nearest")
    for (bx, by) in binders:
        A = bx * (bx - dx) + by * (by - dy)
        B = (-dy) * bx + dx * by
        check(B == g, "A lat binder B=g")
        check(F(A, 2 * g) == t_hi, "A lat binder achieves t_hi")
    cached = {"g": g, "dp2": dp2, "s_star": s_star, "delta1": delta1,
              "t_hi": t_hi, "t_lo": -t_hi, "binders": binders,
              "w": (wx, wy), "dp": (dpx, dpy)}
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


def A_of(q1, q2, p):
    return ((p[0] - q1[0]) * (p[0] - q2[0])
            + (p[1] - q1[1]) * (p[1] - q2[1]))

def shell_of(r4, d2, s):
    """Shell index: 0 = Thales disk (r4 <= d2); k >= 1 smallest with
    r4 <= (s+2k)^2.  Monotone in r4."""
    if r4 <= d2:
        return 0
    k = 1
    while r4 > (s + 2 * k) ** 2:
        k += 1
    return k


def verify_cert(D, q1, q2, cert):
    """Independent O(1) verification of a killer/blocker certificate."""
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



def band_walk_trace(occ, q1, q2):
    """Identical walk to band_walk(occ, q1, q2, use_final=True), plus
    a per-eval cumulative-cost trace (same keys as
    routed_walk_trace)."""
    q1x, q1y = q1
    dx = q2[0] - q1x
    dy = q2[1] - q1y
    d2 = dx * dx + dy * dy
    s = ceil_sqrt(d2)
    win_lim = (s + 2 * H_MAX) ** 2
    lst, suf_absB, suf_pos, suf_neg, suf_arg = probe_list_full(dx, dy)
    hi = None
    lo = None
    probes = 0
    evals = 0
    bchecks = 0
    closed = False
    cert = None
    certified = False
    certified_r4 = None
    certified_in_window = False
    prev_r4 = None
    n = len(lst)
    r4 = None
    events = []
    closed_at = None
    term_type = None
    term_cost = None
    term_after = None
    for i in range(n):
        (r4, ux, uy, A, B) = lst[i]
        if prev_r4 is not None and r4 != prev_r4:
            bchecks += 1
            a4min = r4 - d2
            if a4min > 0:
                bmax = suf_absB[i]
                if hi is None:
                    hi_fin = not suf_pos[i]
                else:
                    hi_fin = 4 * hi[0] * bmax <= a4min * hi[1]
                if lo is None:
                    lo_fin = not suf_neg[i]
                else:
                    lo_fin = 4 * lo[0] * bmax <= -a4min * lo[1]
                if hi_fin and lo_fin:
                    certified = True
                    certified_r4 = r4
                    certified_in_window = r4 <= win_lim
                    term_type = "certified"
                    term_cost = probes + evals + bchecks
                    term_after = len(events)
                    break
        prev_r4 = r4
        probes += 1
        px = q1x + ux
        py = q1y + uy
        if px < 0 or px > N or py < 0 or py > N:
            continue
        if not occ[px][py]:
            continue
        evals += 1
        if B > 0:
            if hi is None or A * hi[1] < hi[0] * B:
                hi = (A, B, (px, py))
        else:
            if lo is None or A * lo[1] > lo[0] * B:
                lo = (A, B, (px, py))
        events.append(probes + evals + bchecks)
        if hi is not None and lo is not None and hi[0] * lo[1] >= lo[0] * hi[1]:
            closed = True
            cert = (hi[2], lo[2])
            closed_at = len(events)
            term_type = "closed"
            term_cost = probes + evals + bchecks
            term_after = len(events)
            break
    if term_type is None:
        term_type = "exhausted"
        term_cost = probes + evals + bchecks
        term_after = len(events)
    walk = {"probes": probes, "evals": evals, "bchecks": bchecks}
    if closed:
        walk["closed"] = True
        walk["cert"] = cert
        walk["shell_found"] = 0 if r4 <= d2 else shell_of(r4, d2, s)
        walk["probes_close"] = probes
        walk["evals_close"] = evals
        walk["closed_in_window"] = r4 <= win_lim
    else:
        walk["closed"] = False
        walk["cert"] = None
        walk["hi"] = hi
        walk["lo"] = lo
        walk["certified"] = certified
        walk["certified_r4"] = certified_r4
        walk["certified_in_window"] = certified_in_window
    trace = {"events": events, "closed_at": closed_at,
             "term_type": term_type, "term_cost": term_cost,
             "term_after": term_after}
    return trace, walk


K_GRID_M = [1, 2, 4, 8, 16, 32]



def inter_walk_trace(occ, q1, q2, first, k):
    """Interleave-k sign-split walk; returns (trace, walk) like
    hybrid_walk_trace.  first in {"neg", "pos"} selects the side
    of the first turn; k (>= 1) is the per-turn budget of entered
    r4 classes."""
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
    NS = {"pos": npos, "neg": nneg}
    OTHER = {"neg": "pos", "pos": "neg"}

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

    def walk_turn(side):
        """Walk side until k new r4 classes are entered, or the
        side exhausts, or closure / certification / finality
        fires.  Returns "term" | "fin" | "switch" | "done"."""
        classes = 0
        nS = NS[side]
        while state["idx"][side] < nS:
            (r4, ux, uy, A, B) = L[side][state["idx"][side]]
            if (state["prevr4"][side] is not None
                    and r4 != state["prevr4"][side]):
                state["bchecks"] += 1
                classes += 1
                if try_cert(r4):
                    return "term"
                if fin(side):
                    return "fin"
                if classes >= k:
                    # register the boundary without probing
                    state["prevr4"][side] = r4
                    return "switch"
            state["idx"][side] += 1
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
                        if try_cert(r4):
                            return "term"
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
                        if try_cert(r4):
                            return "term"
                        if lo_fin():
                            return "fin"
        last_r4 = L[side][-1][0] if L[side] else d2
        if try_cert(last_r4):
            return "term"
        return "done"

    fin_flag = {"pos": False, "neg": False}
    cur = first
    while True:
        r = walk_turn(cur)
        if r == "term":
            break
        if r == "fin":
            # try_cert was checked at the same accounting point,
            # so the other side is not final; walk it next and
            # never walk this side again.
            fin_flag[cur] = True
            cur = OTHER[cur]
            continue
        if r == "switch":
            nxt = OTHER[cur]
            if not fin_flag[nxt]:
                cur = nxt
            continue
        # r == "done": side exhausted without term; try_cert at
        # its exhaustion did not fire, so the other side is not
        # final; switch to it (an exhausted side is final).
        fin_flag[cur] = True
        cur = OTHER[cur]
    u = state["probes"] + state["evals"] + state["bchecks"]
    walk = {"probes": state["probes"], "evals": state["evals"],
            "bchecks": state["bchecks"], "closed": closed["v"],
            "cert": cert_pair[0], "hi": state["hi"], "lo": state["lo"],
            "certified": certified["v"], "certified_r4": certified["r4"],
            "certified_in_window": certified["in_win"]}
    trace = {"term_type": term_type[0], "term_cost": u}
    return trace, walk


TSM_MEMO = {}


def tsm_lists(dx, dy):
    """Memoized per-side EXACT suffix min/max of A/B values.
    sufMin_pos[i] = (A, B) attaining min A/B over pos[j:], j >= i
    (None past the end; B > 0); sufMax_neg[i] likewise max A/B
    (B < 0).  Exact: the suffix min of the listed A/B values is
    >= the geometric minA/sufB bound at the same index, so a TSM
    fin check fires no later than the published geometric one over
    the same suffix, and it is sound because the occupied probes
    are a subset of the listed probes."""
    key = (dx, dy)
    cached = TSM_MEMO.get(key)
    if cached is not None:
        return cached
    pos, neg, sufB_pos, sufB_neg = split_lists(dx, dy)
    npos, nneg = len(pos), len(neg)
    sufMin_pos = [None] * (npos + 1)
    for i in range(npos - 1, -1, -1):
        A, B = pos[i][3], pos[i][4]
        cur = sufMin_pos[i + 1]
        if cur is None or A * cur[1] < cur[0] * B:
            sufMin_pos[i] = (A, B)
        else:
            sufMin_pos[i] = cur
    sufMax_neg = [None] * (nneg + 1)
    for i in range(nneg - 1, -1, -1):
        A, B = neg[i][3], neg[i][4]
        cur = sufMax_neg[i + 1]
        if cur is None or A * cur[1] > cur[0] * B:
            sufMax_neg[i] = (A, B)
        else:
            sufMax_neg[i] = cur
    cached = (sufMin_pos, sufMax_neg)
    TSM_MEMO[key] = cached
    return cached


def sound_hybrid_walk_trace(occ, q1, q2, first, bound):
    """Sound-boundary phase-1-extended sign-split walk; returns
    (trace, walk) like hybrid_walk_trace.  bound in {"geo", "tsm"}
    selects the per-side suffix fin bound (the published geometric
    bound, or the exact TSM suffix min/max).  Identical to
    hybrid_walk_trace except that the boundary try_cert / fin
    checks evaluate their suffix bounds AT THE FETCHED PROBE'S
    index (base = idx - 1 after the consume), so a probe consumed
    unprobed at a firing boundary is inside the bound (sound
    skip); the other side's fin check uses its own unchanged
    index.  Post-update fin checks use the current index (the
    update's probe was probed).  Soundness otherwise identical to
    the published hybrid walk; the resolution and final extremes
    equal the merged walk's (machine-checked per pair in part N).
    With bound="tsm" the walk is constructively <= the bound="geo"
    walk per pair (same structure, tighter bound at the same
    index; machine-checked)."""
    q1x, q1y = q1
    dx = q2[0] - q1x
    dy = q2[1] - q1y
    d2 = dx * dx + dy * dy
    s = ceil_sqrt(d2)
    win_lim = (s + 2 * H_MAX) ** 2
    pos, neg, sufB_pos, sufB_neg = split_lists(dx, dy)
    sufMin_pos, sufMax_neg = tsm_lists(dx, dy)
    npos, nneg = len(pos), len(neg)
    state = {"hi": None, "lo": None, "probes": 0, "evals": 0,
             "bchecks": 0, "idx": {"pos": 0, "neg": 0},
             "prevr4": {"pos": None, "neg": None}}
    events = []
    closed = {"v": False}
    cert_pair = [None]
    certified = {"v": False, "r4": None, "in_win": False}
    term_type = [None]
    L = {"pos": pos, "neg": neg}

    def hi_fin_at(ip):
        if ip >= npos:
            return True
        hi = state["hi"]
        if hi is None:
            return False
        if bound == "geo":
            a4min = pos[ip][0] - d2
            if a4min <= 0:
                return False
            return 4 * hi[0] * sufB_pos[ip] <= a4min * hi[1]
        sm = sufMin_pos[ip]
        return sm[0] * hi[1] >= hi[0] * sm[1]

    def lo_fin_at(in_):
        if in_ >= nneg:
            return True
        lo = state["lo"]
        if lo is None:
            return False
        if bound == "geo":
            a4min = neg[in_][0] - d2
            if a4min <= 0:
                return False
            return 4 * lo[0] * sufB_neg[in_] <= -a4min * lo[1]
        sm = sufMax_neg[in_]
        return sm[0] * lo[1] <= lo[0] * sm[1]

    def try_cert_at(r4, side, base):
        ip = base if side == "pos" else state["idx"]["pos"]
        in_ = base if side == "neg" else state["idx"]["neg"]
        if hi_fin_at(ip) and lo_fin_at(in_):
            certified["v"] = True
            certified["r4"] = r4
            certified["in_win"] = r4 <= win_lim
            term_type[0] = "certified"
            return True
        return False

    def fin_at(side, base):
        if side == "pos":
            return hi_fin_at(base)
        return lo_fin_at(base)

    def crossed():
        hi = state["hi"]
        lo = state["lo"]
        return (hi is not None and lo is not None
                and hi[0] * lo[1] >= lo[0] * hi[1])

    def walk_side_fin(side):
        lstS = L[side]
        nS = len(lstS)
        while state["idx"][side] < nS:
            (r4, ux, uy, A, B) = lstS[state["idx"][side]]
            state["idx"][side] += 1
            if (state["prevr4"][side] is not None
                    and r4 != state["prevr4"][side]):
                state["bchecks"] += 1
                base = state["idx"][side] - 1
                if try_cert_at(r4, side, base):
                    return "term"
                if fin_at(side, base):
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
                        events.append(state["probes"]
                                      + state["evals"]
                                      + state["bchecks"])
                        if crossed():
                            closed["v"] = True
                            cert_pair[0] = (state["hi"][2],
                                            state["lo"][2])
                            term_type[0] = "closed"
                            return "term"
                        state["bchecks"] += 1
                        if fin_at(side, state["idx"][side]):
                            return "fin"
                else:
                    lo = state["lo"]
                    if lo is None or A * lo[1] > lo[0] * B:
                        state["lo"] = (A, B, (px, py))
                        events.append(state["probes"]
                                      + state["evals"]
                                      + state["bchecks"])
                        if crossed():
                            closed["v"] = True
                            cert_pair[0] = (state["hi"][2],
                                            state["lo"][2])
                            term_type[0] = "closed"
                            return "term"
                        state["bchecks"] += 1
                        if fin_at(side, state["idx"][side]):
                            return "fin"
        last_r4 = lstS[-1][0] if lstS else d2
        if try_cert_at(last_r4, side, state["idx"][side]):
            return "term"
        return "fin"

    def walk_side(side):
        lstS = L[side]
        nS = len(lstS)
        while state["idx"][side] < nS:
            (r4, ux, uy, A, B) = lstS[state["idx"][side]]
            state["idx"][side] += 1
            if (state["prevr4"][side] is not None
                    and r4 != state["prevr4"][side]):
                state["bchecks"] += 1
                base = state["idx"][side] - 1
                if try_cert_at(r4, side, base):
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
                        events.append(state["probes"]
                                      + state["evals"]
                                      + state["bchecks"])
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
                        events.append(state["probes"]
                                      + state["evals"]
                                      + state["bchecks"])
                        if crossed():
                            closed["v"] = True
                            cert_pair[0] = (state["hi"][2],
                                            state["lo"][2])
                            term_type[0] = "closed"
                            return "term"
        last_r4 = lstS[-1][0] if lstS else d2
        if try_cert_at(last_r4, side, state["idx"][side]):
            return "term"
        return None

    second = {"neg": "pos", "pos": "neg"}[first]
    r = walk_side_fin(first)
    if r != "term":
        r = walk_side(second)
    if r != "term":
        r = walk_side(first)
    if term_type[0] is None:
        term_type[0] = "exhausted"
    u = state["probes"] + state["evals"] + state["bchecks"]
    walk = {"probes": state["probes"], "evals": state["evals"],
            "bchecks": state["bchecks"], "closed": closed["v"],
            "cert": cert_pair[0], "hi": state["hi"], "lo": state["lo"],
            "certified": certified["v"], "certified_r4": certified["r4"],
            "certified_in_window": certified["in_win"]}
    trace = {"events": events, "term_type": term_type[0],
             "term_cost": u}
    return trace, walk


def hybs_walk_trace(occ, q1, q2, first):
    """Sound-boundary hybrid walk, geometric fin bound."""

def tsmhyb_walk_trace(occ, q1, q2, first):
    """Sound-boundary hybrid walk, exact TSM fin bound."""
    return sound_hybrid_walk_trace(occ, q1, q2, first, "tsm")



def tsm_inter_walk_trace(occ, q1, q2, first, k):
    """Interleave-k sign-split walk with the EXACT TSM fin bound
    (K2403).  Identical to the published inter_walk_trace except
    that hi_fin/lo_fin evaluate the exact per-side suffix
    min/max of A/B (tsm_lists) at the peeked index instead of the
    geometric a4min/(4*sufB) bound.  The interleave walk peeks
    before consuming (published structure, sound), and the exact
    suffix bound covers every listed (hence every occupied)
    remaining entry, so fin and try_cert are sound for every
    occupancy; being exact it needs no Thales guard.  first in
    {"neg", "pos"} selects the side of the first turn; k (>= 1)
    is the per-turn budget of entered r4 classes."""
    q1x, q1y = q1
    dx = q2[0] - q1x
    dy = q2[1] - q1y
    d2 = dx * dx + dy * dy
    s = ceil_sqrt(d2)
    win_lim = (s + 2 * H_MAX) ** 2
    pos, neg, sufB_pos, sufB_neg = split_lists(dx, dy)
    sufMin_pos, sufMax_neg = tsm_lists(dx, dy)
    npos, nneg = len(pos), len(neg)
    state = {"hi": None, "lo": None, "probes": 0, "evals": 0,
             "bchecks": 0, "idx": {"pos": 0, "neg": 0},
             "prevr4": {"pos": None, "neg": None}}
    closed = {"v": False}
    cert_pair = [None]
    certified = {"v": False, "r4": None, "in_win": False}
    term_type = [None]
    L = {"pos": pos, "neg": neg}
    NS = {"pos": npos, "neg": nneg}
    OTHER = {"neg": "pos", "pos": "neg"}

    def hi_fin():
        ip = state["idx"]["pos"]
        if ip >= npos:
            return True
        hi = state["hi"]
        if hi is None:
            return False
        sm = sufMin_pos[ip]
        return sm[0] * hi[1] >= hi[0] * sm[1]

    def lo_fin():
        in_ = state["idx"]["neg"]
        if in_ >= nneg:
            return True
        lo = state["lo"]
        if lo is None:
            return False
        sm = sufMax_neg[in_]
        return sm[0] * lo[1] <= lo[0] * sm[1]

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

    def walk_turn(side):
        """Walk side until k new r4 classes are entered, or the
        side exhausts, or closure / certification / finality
        fires.  Returns "term" | "fin" | "switch" | "done"."""
        classes = 0
        nS = NS[side]
        while state["idx"][side] < nS:
            (r4, ux, uy, A, B) = L[side][state["idx"][side]]
            if (state["prevr4"][side] is not None
                    and r4 != state["prevr4"][side]):
                state["bchecks"] += 1
                classes += 1
                if try_cert(r4):
                    return "term"
                if fin(side):
                    return "fin"
                if classes >= k:
                    # register the boundary without probing
                    state["prevr4"][side] = r4
                    return "switch"
            state["idx"][side] += 1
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
                        if try_cert(r4):
                            return "term"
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
                        if try_cert(r4):
                            return "term"
                        if lo_fin():
                            return "fin"
        last_r4 = L[side][-1][0] if L[side] else d2
        if try_cert(last_r4):
            return "term"
        return "done"

    fin_flag = {"pos": False, "neg": False}
    cur = first
    while True:
        r = walk_turn(cur)
        if r == "term":
            break
        if r == "fin":
            # try_cert was checked at the same accounting point,
            # so the other side is not final; walk it next and
            # never walk this side again.
            fin_flag[cur] = True
            cur = OTHER[cur]
            continue
        if r == "switch":
            nxt = OTHER[cur]
            if not fin_flag[nxt]:
                cur = nxt
            continue
        # r == "done": side exhausted without term; try_cert at
        # its exhaustion did not fire, so the other side is not
        # final; switch to it (an exhausted side is final).
        fin_flag[cur] = True
        cur = OTHER[cur]
    u = state["probes"] + state["evals"] + state["bchecks"]
    walk = {"probes": state["probes"], "evals": state["evals"],
            "bchecks": state["bchecks"], "closed": closed["v"],
            "cert": cert_pair[0], "hi": state["hi"], "lo": state["lo"],
            "certified": certified["v"], "certified_r4": certified["r4"],
            "certified_in_window": certified["in_win"]}
    trace = {"term_type": term_type[0], "term_cost": u}
    return trace, walk

D2_BUCKETS = [4, 8, 16, 32, 64, 128, 10 ** 9]


def d2_bucket(d2):
    for bi in range(len(D2_BUCKETS)):
        if d2 <= D2_BUCKETS[bi]:
            return bi
    return len(D2_BUCKETS) - 1

W_THRESH = [F(-8), F(-4), F(-2), F(-1), F(-1, 2), F(-1, 4),
            F(0), F(1, 4), F(1, 2), F(1), F(2), F(4), F(8)]


def w_bucket(t_hi):
    """Sign+magnitude bucket of the lattice band half-width T_hi."""
    for wi in range(len(W_THRESH)):
        if t_hi <= W_THRESH[wi]:
            return wi
    return len(W_THRESH)

def split_walk_trace(occ, q1, q2, first):
    """Sign-split walk; returns (trace, walk) like band_walk_trace.

    first in {"neg", "pos"} selects the side walked first (until
    its first extreme update, or side exhaustion)."""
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
    events = []
    closed = {"v": False}
    cert_pair = [None]
    certified = {"v": False, "r4": None, "in_win": False}
    term_type = [None]
    L = {"pos": pos, "neg": neg}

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

    def walk_side(side, until_first):
        lstS = L[side]
        nS = len(lstS)
        while state["idx"][side] < nS:
            (r4, ux, uy, A, B) = lstS[state["idx"][side]]
            state["idx"][side] += 1
            if (state["prevr4"][side] is not None
                    and r4 != state["prevr4"][side]):
                state["bchecks"] += 1
                if try_cert(r4):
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
                        events.append(state["probes"] + state["evals"]
                                      + state["bchecks"])
                        if crossed():
                            closed["v"] = True
                            cert_pair[0] = (state["hi"][2],
                                            state["lo"][2])
                            term_type[0] = "closed"
                            return "term"
                        if until_first:
                            return "first"
                else:
                    lo = state["lo"]
                    if lo is None or A * lo[1] > lo[0] * B:
                        state["lo"] = (A, B, (px, py))
                        events.append(state["probes"] + state["evals"]
                                      + state["bchecks"])
                        if crossed():
                            closed["v"] = True
                            cert_pair[0] = (state["hi"][2],
                                            state["lo"][2])
                            term_type[0] = "closed"
                            return "term"
                        if until_first:
                            return "first"
        last_r4 = lstS[-1][0] if lstS else d2
        if try_cert(last_r4):
            return "term"
        return None

    second = {"neg": "pos", "pos": "neg"}[first]
    r = walk_side(first, True)
    if r != "term":
        fr = L[first]
        fi = state["idx"][first]
        if try_cert(fr[fi][0] if fi < len(fr) else d2):
            r = "term"
    if r != "term":
        r = walk_side(second, False)
    if r != "term":
        r = walk_side(first, False)
    if term_type[0] is None:
        term_type[0] = "exhausted"
    u = state["probes"] + state["evals"] + state["bchecks"]
    walk = {"probes": state["probes"], "evals": state["evals"],
            "bchecks": state["bchecks"], "closed": closed["v"],
            "cert": cert_pair[0], "hi": state["hi"], "lo": state["lo"],
            "certified": certified["v"], "certified_r4": certified["r4"],
            "certified_in_window": certified["in_win"]}
    trace = {"events": events, "term_type": term_type[0],
             "term_cost": u}
    return trace, walk

def hybrid_walk_trace(occ, q1, q2, first, cap=None):
    """Phase-1-extended sign-split walk; returns (trace, walk)
    like split_walk_trace.  first in {"neg", "pos"} selects the
    side walked first (until its per-side suffix bound fires,
    or the side exhausts).  cap (cost units) optionally stops
    phase 1 early once the accumulated cost reaches the cap;
    the cap only moves the switch point, so soundness and the
    final resolution are unchanged."""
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
    events = []
    closed = {"v": False}
    cert_pair = [None]
    certified = {"v": False, "r4": None, "in_win": False}
    term_type = [None]
    L = {"pos": pos, "neg": neg}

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

    def walk_side_fin(side):
        """Phase 1: walk the side until fin(side) fires (class
        boundary: free inside the bcheck; extreme update: one
        bcheck unit), or closure / certification, or exhaustion
        (which finalizes the extreme)."""
        lstS = L[side]
        nS = len(lstS)
        while state["idx"][side] < nS:
            (r4, ux, uy, A, B) = lstS[state["idx"][side]]
            state["idx"][side] += 1
            if (state["prevr4"][side] is not None
                    and r4 != state["prevr4"][side]):
                state["bchecks"] += 1
                if try_cert(r4):
                    return "term"
                if fin(side):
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
                        events.append(state["probes"] + state["evals"]
                                      + state["bchecks"])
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
                        events.append(state["probes"] + state["evals"]
                                      + state["bchecks"])
                        if crossed():
                            closed["v"] = True
                            cert_pair[0] = (state["hi"][2],
                                            state["lo"][2])
                            term_type[0] = "closed"
                            return "term"
                        state["bchecks"] += 1
                        if lo_fin():
                            return "fin"
            if cap is not None and (state["probes"]
                                    + state["evals"]
                                    + state["bchecks"]) >= cap:
                return "cap"
        last_r4 = lstS[-1][0] if lstS else d2
        if try_cert(last_r4):
            return "term"
        return "fin"

    def walk_side(side):
        """Phase 2/3: identical to the split walk's full-side walk
        (closure / certification only; no fin checks)."""
        lstS = L[side]
        nS = len(lstS)
        while state["idx"][side] < nS:
            (r4, ux, uy, A, B) = lstS[state["idx"][side]]
            state["idx"][side] += 1
            if (state["prevr4"][side] is not None
                    and r4 != state["prevr4"][side]):
                state["bchecks"] += 1
                if try_cert(r4):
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
                        events.append(state["probes"] + state["evals"]
                                      + state["bchecks"])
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
                        events.append(state["probes"] + state["evals"]
                                      + state["bchecks"])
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
        r = walk_side(second)
    if r != "term":
        r = walk_side(first)
    if term_type[0] is None:
        term_type[0] = "exhausted"
    u = state["probes"] + state["evals"] + state["bchecks"]
    walk = {"probes": state["probes"], "evals": state["evals"],
            "bchecks": state["bchecks"], "closed": closed["v"],
            "cert": cert_pair[0], "hi": state["hi"], "lo": state["lo"],
            "certified": certified["v"], "certified_r4": certified["r4"],
            "certified_in_window": certified["in_win"]}
    trace = {"events": events, "term_type": term_type[0],
             "term_cost": u}
    return trace, walk

TSMM_MEMO = {}


def tsm_merged_lists(dx, dy):
    """Memoized per-side EXACT suffix min/max of A/B over the
    merged (r4, ux, uy) list: sufMinP[i] = (A, B) attaining min A/B
    over pos entries at merged index >= i (None if none);
    sufMaxN[i] likewise max A/B over neg entries."""
    key = (dx, dy)
    cached = TSMM_MEMO.get(key)
    if cached is not None:
        return cached
    lst, suf_absB, suf_pos, suf_neg, suf_arg = probe_list_full(dx, dy)
    n = len(lst)
    sufMinP = [None] * (n + 1)
    sufMaxN = [None] * (n + 1)
    for i in range(n - 1, -1, -1):
        A, B = lst[i][3], lst[i][4]
        cp = sufMinP[i + 1]
        cn = sufMaxN[i + 1]
        if B > 0:
            if cp is None or A * cp[1] < cp[0] * B:
                sufMinP[i] = (A, B)
            else:
                sufMinP[i] = cp
            sufMaxN[i] = cn
        else:
            if cn is None or A * cn[1] > cn[0] * B:
                sufMaxN[i] = (A, B)
            else:
                sufMaxN[i] = cn
            sufMinP[i] = cp
    cached = (sufMinP, sufMaxN)
    TSMM_MEMO[key] = cached
    return cached


def tsm_merged_walk_trace(occ, q1, q2):
    """Merged-order walk with the certification check
    strengthened from the published global BAND-FINAL bound to
    the per-side EXACT suffix bounds (TSM).  Identical probe
    order; the boundary check runs before probing entry i with a
    suffix INCLUDING entry i (the published merged walk's sound
    structure), so closed pairs close at identical points
    (machine-checked per pair) and certification fires no later
    than the published merged walk (the global bound implies the
    exact per-side bound at the same index), so the walk's cost is
    constructively <= the published merged walk's per pair."""
    q1x, q1y = q1
    dx = q2[0] - q1x
    dy = q2[1] - q1y
    d2 = dx * dx + dy * dy
    s = ceil_sqrt(d2)
    win_lim = (s + 2 * H_MAX) ** 2
    lst, suf_absB, suf_pos, suf_neg, suf_arg = probe_list_full(dx, dy)
    sufMinP, sufMaxN = tsm_merged_lists(dx, dy)
    hi = None
    lo = None
    probes = 0
    evals = 0
    bchecks = 0
    closed = False
    cert = None
    certified = False
    certified_r4 = None
    certified_in_window = False
    prev_r4 = None
    n = len(lst)
    r4 = None
    term_type = None
    term_cost = None
    for i in range(n):
        (r4, ux, uy, A, B) = lst[i]
        if prev_r4 is not None and r4 != prev_r4:
            bchecks += 1
            if hi is None:
                hi_fin = not suf_pos[i]
            else:
                sm = sufMinP[i]
                hi_fin = (sm is None
                          or sm[0] * hi[1] >= hi[0] * sm[1])
            if lo is None:
                lo_fin = not suf_neg[i]
            else:
                sm = sufMaxN[i]
                lo_fin = (sm is None
                          or sm[0] * lo[1] <= lo[0] * sm[1])
            if hi_fin and lo_fin:
                certified = True
                certified_r4 = r4
                certified_in_window = r4 <= win_lim
                term_type = "certified"
                term_cost = probes + evals + bchecks
                break
        prev_r4 = r4
        probes += 1
        px = q1x + ux
        py = q1y + uy
        if px < 0 or px > N or py < 0 or py > N:
            continue
        if not occ[px][py]:
            continue
        evals += 1
        if B > 0:
            if hi is None or A * hi[1] < hi[0] * B:
                hi = (A, B, (px, py))
        else:
            if lo is None or A * lo[1] > lo[0] * B:
                lo = (A, B, (px, py))
        if (hi is not None and lo is not None
                and hi[0] * lo[1] >= lo[0] * hi[1]):
            closed = True
            cert = (hi[2], lo[2])
            term_type = "closed"
            term_cost = probes + evals + bchecks
            break
    if term_type is None:
        term_type = "exhausted"
        term_cost = probes + evals + bchecks
    walk = {"probes": probes, "evals": evals, "bchecks": bchecks,
            "closed": closed, "cert": cert, "hi": hi, "lo": lo,
            "certified": certified, "certified_r4": certified_r4,
            "certified_in_window": certified_in_window}
    trace = {"term_type": term_type, "term_cost": term_cost}
    return trace, walk


def tsmixc_walk_trace(occ, q1, q2, first, k):
    """Interleave-k sign-split walk with the exact TSM fin bound
    (K2403) plus the never-cross cert bound (part Q).  Identical
    to tsm_inter_walk_trace (same probe order, same fin / side
    switching, same accounting) except that at every accounting
    point where try_cert is evaluated (r4 class boundaries,
    post-update checks, side exhaustion) an additional xcert
    check runs after try_cert: with hp = the best (minimum)
    A/B value the hi extreme can still attain (the minimum of
    the current hi and the exact pos-side suffix minimum
    sufMin_pos at the current unconsumed index; when the pos
    side is exhausted with hi unset, hp is None = hi can never
    be set) and lp = the best (maximum) A/B value the lo
    extreme can still attain (the maximum of the current lo
    and sufMax_neg; None when the neg side is exhausted with
    lo unset), the walk terminates with term_type "xcert" when
    hp > lp as A/B values (hp[0] * lp[1] < lp[0] * hp[1] for
    the stored (A, B) pairs; a None side means that extreme can
    never be set, so crossing can never fire).  Soundness:
    every future hi value is >= hp and every future lo value
    is <= lp, hence hi > lo at all future times and the
    crossing condition (hi <= lo) never fires - the pair's
    non-closure is certified.  The accounting points are the
    published ones (each already one bcheck, which covers the
    fin bound evaluations there); xcert adds no accounting
    unit.  try_cert is evaluated first, so at a both-fin point
    the term is "certified" as before and "xcert" fires
    strictly earlier.  Returns (trace, walk, fin_at_fire):
    fin_at_fire is True / False when xcert fired (whether at
    least one side was already fin-al at the fire point) and
    None for the other terms."""
    q1x, q1y = q1
    dx = q2[0] - q1x
    dy = q2[1] - q1y
    d2 = dx * dx + dy * dy
    s = ceil_sqrt(d2)
    win_lim = (s + 2 * H_MAX) ** 2
    pos, neg, sufB_pos, sufB_neg = split_lists(dx, dy)
    sufMin_pos, sufMax_neg = tsm_lists(dx, dy)
    npos, nneg = len(pos), len(neg)
    state = {"hi": None, "lo": None, "probes": 0, "evals": 0,
             "bchecks": 0, "idx": {"pos": 0, "neg": 0},
             "prevr4": {"pos": None, "neg": None}}
    closed = {"v": False}
    cert_pair = [None]
    certified = {"v": False, "r4": None, "in_win": False}
    term_type = [None]
    L = {"pos": pos, "neg": neg}
    NS = {"pos": npos, "neg": nneg}
    OTHER = {"neg": "pos", "pos": "neg"}

    def hi_fin():
        ip = state["idx"]["pos"]
        if ip >= npos:
            return True
        hi = state["hi"]
        if hi is None:
            return False
        sm = sufMin_pos[ip]
        return sm[0] * hi[1] >= hi[0] * sm[1]

    def lo_fin():
        in_ = state["idx"]["neg"]
        if in_ >= nneg:
            return True
        lo = state["lo"]
        if lo is None:
            return False
        sm = sufMax_neg[in_]
        return sm[0] * lo[1] <= lo[0] * sm[1]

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

    def xcert():
        """Never-cross cert bound (part Q).  hp / lp are the
        best A/B values the extremes can still attain; hp > lp
        certifies the crossing condition can never fire."""
        ip = state["idx"]["pos"]
        in_ = state["idx"]["neg"]
        hi = state["hi"]
        lo = state["lo"]
        if ip >= npos:
            # pos side fully consumed: hi is final, or can
            # never be set (None = hi impossible => fire).
            hp = hi
        else:
            sm = sufMin_pos[ip]
            hp = (sm if hi is None
                  else (hi if hi[0] * sm[1] <= sm[0] * hi[1]
                        else sm))
        if in_ >= nneg:
            lp = lo
        else:
            sm = sufMax_neg[in_]
            lp = (sm if lo is None
                  else (lo if lo[0] * sm[1] >= sm[0] * lo[1]
                        else sm))
        if hp is None or lp is None:
            return True
        # hp > lp as A/B values (hp B > 0, lp B < 0).
        return hp[0] * lp[1] < lp[0] * hp[1]

    def crossed():
        hi = state["hi"]
        lo = state["lo"]
        return (hi is not None and lo is not None
                and hi[0] * lo[1] >= lo[0] * hi[1])

    def walk_turn(side):
        """Walk side until k new r4 classes are entered, or the
        side exhausts, or closure / certification / finality /
        xcert fires.  Returns "term" | "fin" | "switch" |
        "done"."""
        classes = 0
        nS = NS[side]
        while state["idx"][side] < nS:
            (r4, ux, uy, A, B) = L[side][state["idx"][side]]
            if (state["prevr4"][side] is not None
                    and r4 != state["prevr4"][side]):
                state["bchecks"] += 1
                classes += 1
                if try_cert(r4):
                    return "term"
                if xcert():
                    term_type[0] = "xcert"
                    return "term"
                if fin(side):
                    return "fin"
                if classes >= k:
                    # register the boundary without probing
                    state["prevr4"][side] = r4
                    return "switch"
            state["idx"][side] += 1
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
                        if try_cert(r4):
                            return "term"
                        if xcert():
                            term_type[0] = "xcert"
                            return "term"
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
                        if try_cert(r4):
                            return "term"
                        if xcert():
                            term_type[0] = "xcert"
                            return "term"
                        if lo_fin():
                            return "fin"
        last_r4 = L[side][-1][0] if L[side] else d2
        if try_cert(last_r4):
            return "term"
        if xcert():
            term_type[0] = "xcert"
            return "term"
        return "done"

    fin_flag = {"pos": False, "neg": False}
    cur = first
    while True:
        r = walk_turn(cur)
        if r == "term":
            break
        if r == "fin":
            # try_cert was checked at the same accounting point,
            # so the other side is not final; walk it next and
            # never walk this side again.
            fin_flag[cur] = True
            cur = OTHER[cur]
            continue
        if r == "switch":
            nxt = OTHER[cur]
            if not fin_flag[nxt]:
                cur = nxt
            continue
        # r == "done": side exhausted without term; try_cert and
        # xcert at its exhaustion did not fire, so the other side
        # is not final; switch to it (an exhausted side is final).
        fin_flag[cur] = True
        cur = OTHER[cur]
    u = state["probes"] + state["evals"] + state["bchecks"]
    fin_at_fire = (None if term_type[0] != "xcert"
                   else (fin_flag["pos"] or fin_flag["neg"]))
    walk = {"probes": state["probes"], "evals": state["evals"],
            "bchecks": state["bchecks"], "closed": closed["v"],
            "cert": cert_pair[0], "hi": state["hi"], "lo": state["lo"],
            "certified": certified["v"], "certified_r4": certified["r4"],
            "certified_in_window": certified["in_win"],
            "xcert": term_type[0] == "xcert"}
    trace = {"term_type": term_type[0], "term_cost": u}
    return trace, walk, fin_at_fire


def tsmxm_walk_trace(occ, q1, q2):
    """Merged-order walk with the exact per-side TSM suffix bounds
    (tsm_merged_walk_trace) plus the never-cross cert bound at
    the same boundary accounting points (part Q).  Identical to
    tsm_merged_walk_trace (same probe order, same boundary
    accounting, suffix bounds including entry i) except that
    after the both-fin certification check an xcert check runs:
    hp = min(hi, sufMinP[i]) (None when hi is unset and no pos
    entries remain: hi can never be set), lp = max(lo,
    sufMaxN[i]) (None likewise for the neg side), and hp > lp
    (or a None side) terminates with term_type "xcert": every
    future hi >= hp > lp >= every future lo, so the crossing
    condition never fires and the pair's non-closure is
    certified before the both-sides-final point.  The boundary
    accounting is the published one (one bcheck per boundary);
    xcert adds no accounting unit.  try_cert is evaluated
    first, so "certified" reports at both-fin points and
    "xcert" fires strictly earlier.  Returns (trace, walk)."""
    q1x, q1y = q1
    dx = q2[0] - q1x
    dy = q2[1] - q1y
    d2 = dx * dx + dy * dy
    s = ceil_sqrt(d2)
    win_lim = (s + 2 * H_MAX) ** 2
    lst, suf_absB, suf_pos, suf_neg, suf_arg = probe_list_full(dx, dy)
    sufMinP, sufMaxN = tsm_merged_lists(dx, dy)
    hi = None
    lo = None
    probes = 0
    evals = 0
    bchecks = 0
    closed = False
    cert = None
    certified = False
    certified_r4 = None
    certified_in_window = False
    prev_r4 = None
    n = len(lst)
    r4 = None
    term_type = None
    term_cost = None
    for i in range(n):
        (r4, ux, uy, A, B) = lst[i]
        if prev_r4 is not None and r4 != prev_r4:
            bchecks += 1
            if hi is None:
                hi_fin = not suf_pos[i]
            else:
                sm = sufMinP[i]
                hi_fin = (sm is None
                          or sm[0] * hi[1] >= hi[0] * sm[1])
            if lo is None:
                lo_fin = not suf_neg[i]
            else:
                sm = sufMaxN[i]
                lo_fin = (sm is None
                          or sm[0] * lo[1] <= lo[0] * sm[1])
            if hi_fin and lo_fin:
                certified = True
                certified_r4 = r4
                certified_in_window = r4 <= win_lim
                term_type = "certified"
                term_cost = probes + evals + bchecks
                break
            # part Q: never-cross cert bound at the same
            # boundary accounting point (suffix includes i).
            smP = sufMinP[i]
            smN = sufMaxN[i]
            if hi is None:
                hp = smP
            elif smP is None:
                hp = hi
            else:
                hp = (hi if hi[0] * smP[1] <= smP[0] * hi[1]
                      else smP)
            if lo is None:
                lp = smN
            elif smN is None:
                lp = lo
            else:
                lp = (lo if lo[0] * smN[1] >= smN[0] * lo[1]
                      else smN)
            if (hp is None or lp is None
                    or hp[0] * lp[1] < lp[0] * hp[1]):
                term_type = "xcert"
                term_cost = probes + evals + bchecks
                break
        prev_r4 = r4
        probes += 1
        px = q1x + ux
        py = q1y + uy
        if px < 0 or px > N or py < 0 or py > N:
            continue
        if not occ[px][py]:
            continue
        evals += 1
        if B > 0:
            if hi is None or A * hi[1] < hi[0] * B:
                hi = (A, B, (px, py))
        else:
            if lo is None or A * lo[1] > lo[0] * B:
                lo = (A, B, (px, py))
        if (hi is not None and lo is not None
                and hi[0] * lo[1] >= lo[0] * hi[1]):
            closed = True
            cert = (hi[2], lo[2])
            term_type = "closed"
            term_cost = probes + evals + bchecks
            break
    if term_type is None:
        term_type = "exhausted"
        term_cost = probes + evals + bchecks
    walk = {"probes": probes, "evals": evals, "bchecks": bchecks,
            "closed": closed, "cert": cert, "hi": hi, "lo": lo,
            "certified": certified, "certified_r4": certified_r4,
            "certified_in_window": certified_in_window,
            "xcert": term_type == "xcert"}
    trace = {"term_type": term_type, "term_cost": term_cost}
    return trace, walk

# =============================================== measurement (K2404)
# Pins: all 34 published blanket totals, the published
# term-type cost splits where published (merged / TSM-HYB /
# interleave / TSMI / TSM-MERGED), the published floors
# (pub17 / sound18 / all22 / sound15), the published TSMI-12
# hindsight and argmin15 first-winner histogram (K2403), the
# published all22 per-group menus at all five a-priori keys
# and the published sound18 menu at (dm2, d2bucket) (K2401
# part N).
PIN_PAIRS = 568836
PIN_UNRES = 126518
PIN_NONE = 28682
PIN_TT_CNT = {"closed": 22999, "certified": 4944, "exhausted": 739}
PIN_TOT = {
    "merged": 1541607,
    "ss_nf": 2253473, "ss_pf": 2281690,
    "hyb_nf": 1869703, "hyb_pf": 1872787,
    "inter_neg_1": 1329521, "inter_neg_2": 1344642,
    "inter_neg_4": 1445568, "inter_neg_8": 1660938,
    "inter_neg_16": 1845193, "inter_neg_32": 1899035,
    "inter_pos_1": 1328980, "inter_pos_2": 1342450,
    "inter_pos_4": 1442251, "inter_pos_8": 1658212,
    "inter_pos_16": 1844895, "inter_pos_32": 1900656,
    "hybs_neg": 1898727, "hybs_pos": 1901726,
    "tsmhyb_neg": 1093220, "tsmhyb_pos": 1081818,
    "tsm_merged": 1142463,
    "tsmi_neg_1": 919565, "tsmi_neg_2": 929666,
    "tsmi_neg_4": 988976, "tsmi_neg_8": 1062003,
    "tsmi_neg_16": 1085313, "tsmi_neg_32": 1089706,
    "tsmi_pos_1": 917356, "tsmi_pos_2": 924777,
    "tsmi_pos_4": 980403, "tsmi_pos_8": 1050011,
    "tsmi_pos_16": 1072348, "tsmi_pos_32": 1076442,
}
PIN_TT_COST = {
    "merged": {"closed": 406255, "certified": 733096,
               "exhausted": 402256},
    "tsmhyb_neg": {"closed": 633698, "certified": 231194,
                   "exhausted": 228328},
    "tsmhyb_pos": {"closed": 620602, "certified": 232969,
                   "exhausted": 228247},
    "tsm_merged": {"closed": 406255, "certified": 333984},
    "inter_neg_1": {"closed": 502019, "certified": 579449,
                    "exhausted": 248053},
    "inter_neg_2": {"closed": 517140, "certified": 579449,
                    "exhausted": 248053},
    "inter_neg_4": {"closed": 618066, "certified": 579449,
                    "exhausted": 248053},
    "inter_neg_8": {"closed": 833436, "certified": 579449,
                    "exhausted": 248053},
    "inter_neg_16": {"closed": 1017691, "certified": 579449,
                     "exhausted": 248053},
    "inter_neg_32": {"closed": 1071533, "certified": 579449,
                     "exhausted": 248053},
    "inter_pos_1": {"closed": 501478, "certified": 579449,
                    "exhausted": 248053},
    "inter_pos_2": {"closed": 514948, "certified": 579449,
                    "exhausted": 248053},
    "inter_pos_4": {"closed": 614749, "certified": 579449,
                    "exhausted": 248053},
    "inter_pos_8": {"closed": 830710, "certified": 579449,
                    "exhausted": 248053},
    "inter_pos_16": {"closed": 1017393, "certified": 579449,
                     "exhausted": 248053},
    "inter_pos_32": {"closed": 1073154, "certified": 579449,
                     "exhausted": 248053},
    "tsmi_neg_1": {"closed": 462186, "certified": 229271,
                   "exhausted": 228108},
    "tsmi_neg_2": {"closed": 472287, "certified": 229271,
                   "exhausted": 228108},
    "tsmi_neg_4": {"closed": 531597, "certified": 229271,
                   "exhausted": 228108},
    "tsmi_neg_8": {"closed": 604624, "certified": 229271,
                   "exhausted": 228108},
    "tsmi_neg_16": {"closed": 627934, "certified": 229271,
                    "exhausted": 228108},
    "tsmi_neg_32": {"closed": 632327, "certified": 229271,
                    "exhausted": 228108},
    "tsmi_pos_1": {"closed": 459977, "certified": 229271,
                   "exhausted": 228108},
    "tsmi_pos_2": {"closed": 467398, "certified": 229271,
                   "exhausted": 228108},
    "tsmi_pos_4": {"closed": 523024, "certified": 229271,
                   "exhausted": 228108},
    "tsmi_pos_8": {"closed": 592632, "certified": 229271,
                   "exhausted": 228108},
    "tsmi_pos_16": {"closed": 614969, "certified": 229271,
                    "exhausted": 228108},
    "tsmi_pos_32": {"closed": 619063, "certified": 229271,
                    "exhausted": 228108},
}
PIN_FLOORS = {"pub17": 1122179, "sound18": 812448,
              "all22": 777516, "sound15": 812573}
PIN_TSMI12_HINDSIGHT = 847223
PIN_MENU_ALL22 = {"dm2": 1033852, "dm2_bucket": 830909,
                  "g": 1049394, "wk": 862385, "g_wk": 858825}
PIN_MENU_SOUND18_DB = 891317
PIN_GROUPS = {"dm2": 11, "dm2_bucket": 76, "g": 10, "wk": 7,
              "g_wk": 31}
PIN_ARGMIN15 = {
    "merged": 15374, "tsmhyb_neg": 5766, "tsmhyb_pos": 3914,
    "tsmi_neg_1": 1695, "tsmi_neg_2": 173, "tsmi_neg_4": 261,
    "tsmi_neg_8": 92, "tsmi_neg_16": 31, "tsmi_neg_32": 0,
    "tsmi_pos_1": 666, "tsmi_pos_2": 232, "tsmi_pos_4": 341,
    "tsmi_pos_8": 106, "tsmi_pos_16": 30, "tsmi_pos_32": 1,
}
PIN_ARGMIN15_TT = {
    "certified": {"merged": 3, "tsmhyb_neg": 2836,
                   "tsmhyb_pos": 1048, "tsmi_neg_1": 1057},
    "closed": {"merged": 15371, "tsmhyb_neg": 2465,
               "tsmhyb_pos": 2592, "tsmi_neg_1": 638,
               "tsmi_neg_16": 31, "tsmi_neg_2": 173,
               "tsmi_neg_4": 261, "tsmi_neg_8": 92,
               "tsmi_pos_1": 666, "tsmi_pos_16": 30,
               "tsmi_pos_2": 232, "tsmi_pos_32": 1,
               "tsmi_pos_4": 341, "tsmi_pos_8": 106},
    "exhausted": {"tsmhyb_neg": 465, "tsmhyb_pos": 274},
}

TSMI_VARIANTS = [(f, k) for f in ("neg", "pos") for k in K_GRID_M]

VARS34 = (["merged", "ss_nf", "ss_pf", "hyb_nf", "hyb_pf"]
          + ["inter_%s_%d" % (f, k)
             for f in ("neg", "pos") for k in K_GRID_M]
          + ["hybs_neg", "hybs_pos", "tsmhyb_neg", "tsmhyb_pos",
             "tsm_merged"]
          + ["tsmi_%s_%d" % (f, k)
             for f in ("neg", "pos") for k in K_GRID_M])

# part R: the 13 never-cross xcert variants appended to the
# 34-variant census vector (47 total; indices 34..46, in the
# part Q Q_VARS order: tsmixc_neg_k then tsmixc_pos_k then
# tsmxm_merged).
R_VARS = (["tsmixc_%s_%d" % (f, k)
           for f in ("neg", "pos") for k in K_GRID_M]
          + ["tsmxm_merged"])
VARS47 = VARS34 + R_VARS
NV47 = len(VARS47)
RXC13 = list(range(34, 47))
RXCI12 = list(range(34, 46))
RXCORE3 = [34, 40, 46]      # tsmixc_neg_1, tsmixc_pos_1, tsmxm
ALL47 = list(range(47))

# published K2409 part Q totals (hard pins for this kit)
PIN_Q_TOT = {
    "tsmixc_neg_1": 548152, "tsmixc_neg_2": 558739,
    "tsmixc_neg_4": 626352, "tsmixc_neg_8": 706303,
    "tsmixc_neg_16": 736972, "tsmixc_neg_32": 751641,
    "tsmixc_pos_1": 545589, "tsmixc_pos_2": 553487,
    "tsmixc_pos_4": 618336, "tsmixc_pos_8": 696618,
    "tsmixc_pos_16": 727714, "tsmixc_pos_32": 742405,
    "tsmxm_merged": 523462,
}


def measure_menu():
    """Part O census driver: the same 229 published positions,
    NONE pairs only, all 34 walk variants measured per pair with
    per-pair soundness machine checks, per-group hindsight-best
    menus at the five a-priori keys for eight variant families,
    and the published aggregates pinned."""
    nv = len(VARS34)
    vidx = {v: i for i, v in enumerate(VARS34)}
    INTER_IDX = [vidx["inter_%s_%d" % fk] for fk in TSMI_VARIANTS]
    TSMI_IDX = [vidx["tsmi_%s_%d" % fk] for fk in TSMI_VARIANTS]
    PUB17_IDX = ([vidx["merged"], vidx["ss_nf"], vidx["ss_pf"],
                  vidx["hyb_nf"], vidx["hyb_pf"]] + INTER_IDX)
    SOUND18_IDX = ([vidx["merged"]] + INTER_IDX
                   + [vidx[v] for v in ("hybs_neg", "hybs_pos",
                                        "tsmhyb_neg", "tsmhyb_pos",
                                        "tsm_merged")])
    ALL22_IDX = list(range(22))
    SOUND15_IDX = ([vidx["merged"], vidx["tsmhyb_neg"],
                    vidx["tsmhyb_pos"]] + TSMI_IDX)
    SOUND30_IDX = SOUND18_IDX + TSMI_IDX
    ALL34_IDX = list(range(nv))
    CORE4_IDX = [vidx[v] for v in ("merged", "tsm_merged",
                                   "tsmi_neg_1", "tsmi_pos_1")]
    CORE6_IDX = (CORE4_IDX + [vidx["tsmhyb_neg"],
                              vidx["tsmhyb_pos"]])
    check(len(PUB17_IDX) == 17, "O pub17 size")
    check(len(SOUND18_IDX) == 18, "O sound18 size")
    check(len(ALL22_IDX) == 22, "O all22 size")
    check(len(SOUND15_IDX) == 15, "O sound15 size")
    check(len(SOUND30_IDX) == 30, "O sound30 size")
    check(len(CORE4_IDX) == 4, "O core4 size")
    check(len(CORE6_IDX) == 6, "O core6 size")
    check(len(ALL34_IDX) == 34, "O all34 size")
    FAMILIES = (("pub17", PUB17_IDX), ("sound18", SOUND18_IDX),
                ("all22", ALL22_IDX), ("sound15", SOUND15_IDX),
                ("sound30", SOUND30_IDX), ("core4", CORE4_IDX),
                ("core6", CORE6_IDX), ("all34", ALL34_IDX))
    # part R families over the 47-vector (xcert variants at
    # indices 34..46; sound43 = published sound30 + xc13)
    R_FAMILIES = (("xc13", RXC13), ("xci12", RXCI12),
                  ("xcore3", RXCORE3),
                  ("sound43", SOUND30_IDX + RXC13),
                  ("all47", ALL47))
    check(len(R_FAMILIES[0][1]) == 13, "R xc13 size")
    check(len(R_FAMILIES[1][1]) == 12, "R xci12 size")
    check(len(R_FAMILIES[2][1]) == 3, "R xcore3 size")
    check(len(R_FAMILIES[3][1]) == 43, "R sound43 size")
    check(len(R_FAMILIES[4][1]) == 47, "R all47 size")
    tot = [0] * nv
    tt_cost = {t: [0] * nv
               for t in ("closed", "certified", "exhausted")}
    tt_cnt = {"closed": 0, "certified": 0, "exhausted": 0}
    floors = {fam: 0 for fam, _ in FAMILIES}
    hind_tsmi12 = 0
    argmin15 = {}
    argmin15_tt = {t: {} for t in tt_cnt}
    argmin30 = {}
    argmin30_tt = {t: {} for t in tt_cnt}
    groups = {k: {} for k in
              ("dm2", "dm2_bucket", "g", "wk", "g_wk")}
    # part P fold accumulators (position-level 5-fold CV)
    N_FOLDS = 5
    fold_groups = {f: {k: {} for k in
                       ("dm2", "dm2_bucket", "g", "wk", "g_wk")}
                   for f in range(N_FOLDS)}
    fold_tot = [[0] * nv for _ in range(N_FOLDS)]
    fold_none = [0] * N_FOLDS
    pos_idx = 0
    none_cnt = 0
    pair_count = 0
    unres_cnt = 0
    exh_pairs = 0
    exh_all_cert = 0
    tsmi_exh_occ = 0
    # part Q accumulators (never-cross xcert walks)
    Q_VARS = (["tsmixc_%s_%d" % fk for fk in TSMI_VARIANTS]
              + ["tsmxm_merged"])
    q_tot = {vn: 0 for vn in Q_VARS}
    q_term_cnt = {vn: {"closed": 0, "certified": 0, "xcert": 0,
                       "exhausted": 0} for vn in Q_VARS}
    q_term_cost = {vn: {"closed": 0, "certified": 0, "xcert": 0,
                        "exhausted": 0} for vn in Q_VARS}
    q_tt_cost = {t: {vn: 0 for vn in Q_VARS} for t in tt_cnt}
    q_fires = {vn: 0 for vn in Q_VARS}
    q_fires_fin = {}
    q_fires_nofin = {}
    q_fires_tt = {t: {vn: 0 for vn in Q_VARS} for t in tt_cnt}
    q_saving = {vn: 0 for vn in Q_VARS}
    q739_tsmi = {vn: 0 for vn in Q_VARS}
    q739_x = {vn: 0 for vn in Q_VARS}
    q739_fires = {vn: 0 for vn in Q_VARS}
    # part R accumulators (xcert menus / floors / CV)
    r_tot = [0] * NV47
    r_floors = {}
    r_argmin13 = {}
    r_argmin13_tt = {t: {} for t in tt_cnt}
    r_argmin43 = {}
    r_argmin43_tt = {t: {} for t in tt_cnt}
    r_groups = {k: {} for k in
                ("dm2", "dm2_bucket", "g", "wk", "g_wk")}
    r_fold_groups = {f: {k: {} for k in
                        ("dm2", "dm2_bucket", "g", "wk", "g_wk")}
                    for f in range(N_FOLDS)}
    r_fold_tot = [[0] * NV47 for _ in range(N_FOLDS)]
    # part S accumulators (xcert residual dissection)
    r_none_groups = {k: {} for k in
                     ("dm2", "dm2_bucket", "g", "wk", "g_wk")}
    r_floor_groups = {k: {} for k in
                      ("dm2", "dm2_bucket", "g", "wk", "g_wk")}
    r_floor_tt = {t: 0 for t in tt_cnt}
    r_att13_hist = {}
    r_tie13 = 0
    r_tie13_tt = {t: 0 for t in tt_cnt}
    # part T accumulators (per-pair records: fold, merged tt,
    # dm2, d2, g, wk, bk, nbd, dp2, delta1 num/den, xc13 costs)
    t_records = []

    def validate(vname, w, walk_m, Dset, q1, q2):
        check(w["closed"] == walk_m["closed"],
              "O %s closed agreement" % vname)
        if walk_m["closed"]:
            check(w["cert"] is not None
                  and verify_cert(Dset, q1, q2,
                                  ("blocker", w["cert"][0],
                                   w["cert"][1])),
                  "O %s cert verify" % vname)
        else:
            check(w["hi"] == walk_m["hi"]
                  and w["lo"] == walk_m["lo"],
                  "O %s extremes agreement" % vname)

    def process(D):
        nonlocal none_cnt, pair_count, unres_cnt, hind_tsmi12
        nonlocal exh_pairs, exh_all_cert, tsmi_exh_occ
        nonlocal pos_idx
        nonlocal r_tie13
        fold = pos_idx % N_FOLDS
        p_idx = pos_idx
        pos_idx += 1
        Dset = set(D)
        occ = occ_grid(D)
        dm2 = max(0, len(D) - 2)
        for q1, q2 in combinations(D, 2):
            pair_count += 1
            if prune1(Dset, q1, q2)[0] != UNRESOLVED:
                continue
            unres_cnt += 1
            dx, dy, v, d2, g = pair_geom(q1, q2)
            info = lat_band(dx, dy)
            hi_pts = [(q1[0] + bx, q1[1] + by)
                      for (bx, by) in info["binders"]]
            lo_pts = [(q1[0] + dx - bx, q1[1] + dy - by)
                      for (bx, by) in info["binders"]]
            if any(p in Dset for p in hi_pts):
                continue
            if any(p in Dset for p in lo_pts):
                continue
            none_cnt += 1
            bk = d2_bucket(d2)
            wk = w_bucket(info["t_hi"])
            trace_m, walk_m = band_walk_trace(occ, q1, q2)
            u_m = trace_m["term_cost"]
            tt_m = trace_m["term_type"]
            check(tt_m in ("closed", "certified", "exhausted"),
                  "O merged term type valid")
            tt_cnt[tt_m] += 1
            costs = [0] * nv
            costs[vidx["merged"]] = u_m
            validate("merged", walk_m, walk_m, Dset, q1, q2)
            # published SS walks (unsound boundary gap, pinned
            # by totals; closed/extremes agreement checked)
            for f, vn in (("neg", "ss_nf"), ("pos", "ss_pf")):
                tr, w = split_walk_trace(occ, q1, q2, f)
                check(tr["term_type"]
                      in ("closed", "certified", "exhausted"),
                      "O %s term type valid" % vn)
                costs[vidx[vn]] = tr["term_cost"]
                validate(vn, w, walk_m, Dset, q1, q2)
            # published HYB walks
            for f, vn in (("neg", "hyb_nf"), ("pos", "hyb_pf")):
                tr, w = hybrid_walk_trace(occ, q1, q2, f)
                check(tr["term_type"]
                      in ("closed", "certified", "exhausted"),
                      "O %s term type valid" % vn)
                costs[vidx[vn]] = tr["term_cost"]
                validate(vn, w, walk_m, Dset, q1, q2)
            # published interleave walks
            u_inter = {}
            for f, k in TSMI_VARIANTS:
                vn = "inter_%s_%d" % (f, k)
                tr, w = inter_walk_trace(occ, q1, q2, f, k)
                check(tr["term_type"] in ("closed", "certified"),
                      "O %s term type valid" % vn)
                u = tr["term_cost"]
                u_inter[(f, k)] = u
                costs[vidx[vn]] = u
                validate(vn, w, walk_m, Dset, q1, q2)
            # HYB-S (sound geometric) and TSM-HYB walks
            u_hybs = {}
            u_hyb = {}
            for f in ("neg", "pos"):
                tr, w = sound_hybrid_walk_trace(occ, q1, q2,
                                                f, "geo")
                check(tr["term_type"] in ("closed", "certified"),
                      "O hybs_%s term type valid" % f)
                u_g = tr["term_cost"]
                u_hybs[f] = u_g
                costs[vidx["hybs_%s" % f]] = u_g
                validate("hybs_%s" % f, w, walk_m, Dset, q1, q2)
                tr, w = sound_hybrid_walk_trace(occ, q1, q2,
                                                f, "tsm")
                check(tr["term_type"] in ("closed", "certified"),
                      "O tsmhyb_%s term type valid" % f)
                u_t = tr["term_cost"]
                u_hyb[f] = u_t
                costs[vidx["tsmhyb_%s" % f]] = u_t
                validate("tsmhyb_%s" % f, w, walk_m, Dset, q1,
                         q2)
                check(u_t <= u_g, "O tsmhyb<=hybs %s" % f)
            # TSM-MERGED walk
            tr, w = tsm_merged_walk_trace(occ, q1, q2)
            check(tr["term_type"]
                  in ("closed", "certified", "exhausted"),
                  "O tsm_merged term type valid")
            u_tm = tr["term_cost"]
            costs[vidx["tsm_merged"]] = u_tm
            validate("tsm_merged", w, walk_m, Dset, q1, q2)
            if walk_m["closed"]:
                check(u_tm == u_m, "O tsm_merged closed cost")
            else:
                check(u_tm <= u_m, "O tsm_merged dominance")
            # TSMI walks
            u_ti = {}
            tt_ti = {}
            for f, k in TSMI_VARIANTS:
                vn = "tsmi_%s_%d" % (f, k)
                tr, w = tsm_inter_walk_trace(occ, q1, q2, f, k)
                check(tr["term_type"] in ("closed", "certified"),
                      "O %s term type valid" % vn)
                if tr["term_type"] == "exhausted":
                    tsmi_exh_occ += 1
                u = tr["term_cost"]
                u_ti[(f, k)] = u
                tt_ti[(f, k)] = tr["term_type"]
                costs[vidx[vn]] = u
                validate(vn, w, walk_m, Dset, q1, q2)
                check(u <= u_inter[(f, k)],
                      "O tsmi <= inter same variant")
            # part Q: never-cross xcert walks (12 TSMI variants)
            xc_u = {}
            for f, k in TSMI_VARIANTS:
                vn = "tsmixc_%s_%d" % (f, k)
                tr, w, ff = tsmixc_walk_trace(occ, q1, q2, f, k)
                tt_x = tr["term_type"]
                check(tt_x in ("closed", "certified", "xcert"),
                      "Q %s term type valid" % vn)
                u_x = tr["term_cost"]
                xc_u[vn] = u_x
                u_ref = u_ti[(f, k)]
                check(u_x <= u_ref, "Q %s dominance" % vn)
                check(w["closed"] == walk_m["closed"],
                      "Q %s closed agreement" % vn)
                if tt_x == "closed":
                    check(w["cert"] is not None
                          and verify_cert(Dset, q1, q2,
                                          ("blocker", w["cert"][0],
                                           w["cert"][1])),
                          "Q %s cert verify" % vn)
                    check(u_x == u_ref,
                          "Q %s closed cost equal" % vn)
                elif tt_x == "certified":
                    check(u_x == u_ref,
                          "Q %s certified cost equal" % vn)
                    check(w["hi"] == walk_m["hi"]
                          and w["lo"] == walk_m["lo"],
                          "Q %s extremes agreement" % vn)
                else:
                    check(not walk_m["closed"],
                          "Q %s fire merged not closed" % vn)
                    check(tt_ti[(f, k)] != "closed",
                          "Q %s fire tsmi not closed" % vn)
                    q_fires[vn] += 1
                    q_fires_tt[tt_m][vn] += 1
                    if ff:
                        q_fires_fin[vn] = q_fires_fin.get(vn, 0) + 1
                    else:
                        q_fires_nofin[vn] = \
                            q_fires_nofin.get(vn, 0) + 1
                    q_saving[vn] += u_ref - u_x
                q_tot[vn] += u_x
                q_term_cnt[vn][tt_x] += 1
                q_term_cost[vn][tt_x] += u_x
                q_tt_cost[tt_m][vn] += u_x
                if tt_m == "exhausted":
                    q739_tsmi[vn] += u_ref
                    q739_x[vn] += u_x
                    if tt_x == "xcert":
                        q739_fires[vn] += 1
            # part Q: merged-order xcert walk
            vn = "tsmxm_merged"
            tr, w = tsmxm_walk_trace(occ, q1, q2)
            tt_x = tr["term_type"]
            check(tt_x in ("closed", "certified", "xcert",
                           "exhausted"),
                  "Q tsmxm term type valid")
            u_x = tr["term_cost"]
            xc_u["tsmxm_merged"] = u_x
            check(u_x <= u_tm, "Q tsmxm dominance")
            check(w["closed"] == walk_m["closed"],
                  "Q tsmxm closed agreement")
            if tt_x == "closed":
                check(w["cert"] is not None
                      and verify_cert(Dset, q1, q2,
                                      ("blocker", w["cert"][0],
                                       w["cert"][1])),
                      "Q tsmxm cert verify")
                check(u_x == u_tm, "Q tsmxm closed cost equal")
            elif tt_x in ("certified", "exhausted"):
                check(u_x == u_tm, "Q tsmxm cost equal")
                check(w["hi"] == walk_m["hi"]
                      and w["lo"] == walk_m["lo"],
                      "Q tsmxm extremes agreement")
            else:
                check(not walk_m["closed"],
                      "Q tsmxm fire merged not closed")
                q_fires[vn] += 1
                q_fires_tt[tt_m][vn] += 1
                q_saving[vn] += u_tm - u_x
            q_tot[vn] += u_x
            q_term_cnt[vn][tt_x] += 1
            q_term_cost[vn][tt_x] += u_x
            q_tt_cost[tt_m][vn] += u_x
            if tt_m == "exhausted":
                q739_tsmi[vn] += u_tm
                q739_x[vn] += u_x
                if tt_x == "xcert":
                    q739_fires[vn] += 1
            if tt_m == "exhausted":
                exh_pairs += 1
                if all(tt_ti[fk] == "certified"
                       for fk in TSMI_VARIANTS):
                    exh_all_cert += 1
            # aggregation
            check(sum(costs) > 0, "O cost vector nonzero")
            for i, c in enumerate(costs):
                tot[i] += c
                tt_cost[tt_m][i] += c
            for fam, idxs in FAMILIES:
                floors[fam] += min(costs[i] for i in idxs)
            hind_tsmi12 += min(costs[i] for i in TSMI_IDX)
            # argmin15 (published first-winner order: merged,
            # tsmhyb_neg, tsmhyb_pos, tsmi in TSMI_VARIANTS
            # order)
            cands15 = ([("merged", u_m),
                        ("tsmhyb_neg", u_hyb["neg"]),
                        ("tsmhyb_pos", u_hyb["pos"])]
                       + [("tsmi_%s_%d" % fk, u_ti[fk])
                          for fk in TSMI_VARIANTS])
            best15 = min(u for _, u in cands15)
            for vn, u in cands15:
                if u == best15:
                    argmin15[vn] = argmin15.get(vn, 0) + 1
                    d = argmin15_tt[tt_m]
                    d[vn] = d.get(vn, 0) + 1
                    break
            # argmin30 (first-winner over SOUND30_IDX order)
            am30 = min(SOUND30_IDX, key=lambda i: costs[i])
            vn30 = VARS34[am30]
            argmin30[vn30] = argmin30.get(vn30, 0) + 1
            d = argmin30_tt[tt_m]
            d[vn30] = d.get(vn30, 0) + 1
            # groups
            for gname, keyv in (("dm2", dm2),
                               ("dm2_bucket", (dm2, bk)),
                               ("g", g), ("wk", wk),
                               ("g_wk", (g, wk))):
                e = groups[gname].get(keyv)
                if e is None:
                    e = [0] * nv
                    groups[gname][keyv] = e
                for i, c in enumerate(costs):
                    e[i] += c
            # part P fold accumulation
            fold_none[fold] += 1
            ft = fold_tot[fold]
            for i, c in enumerate(costs):
                ft[i] += c
            for gname, keyv in (("dm2", dm2),
                               ("dm2_bucket", (dm2, bk)),
                               ("g", g), ("wk", wk),
                               ("g_wk", (g, wk))):
                e = fold_groups[fold][gname].get(keyv)
                if e is None:
                    e = [0] * nv
                    fold_groups[fold][gname][keyv] = e
                for i, c in enumerate(costs):
                    e[i] += c
            # part R aggregation (xcert 47-vector)
            costs47 = costs + [xc_u[vn] for vn in R_VARS]
            check(len(costs47) == NV47, "R cost vector size")
            for i, c in enumerate(costs47):
                r_tot[i] += c
            for fam, idxs in R_FAMILIES:
                r_floors[fam] = r_floors.get(fam, 0) \
                    + min(costs47[i] for i in idxs)
            best13 = min(costs47[i] for i in RXC13)
            for i in RXC13:
                if costs47[i] == best13:
                    nm = VARS47[i]
                    r_argmin13[nm] = r_argmin13.get(nm, 0) + 1
                    d = r_argmin13_tt[tt_m]
                    d[nm] = d.get(nm, 0) + 1
                    break
            # part S aggregation (winner ambiguity / floors)
            att13 = sum(1 for i in RXC13
                        if costs47[i] == best13)
            r_att13_hist[att13] = \
                r_att13_hist.get(att13, 0) + 1
            if att13 > 1:
                r_tie13 += 1
                r_tie13_tt[tt_m] += 1
            r_floor_tt[tt_m] += best13
            for gname, keyv in (("dm2", dm2),
                               ("dm2_bucket", (dm2, bk)),
                               ("g", g), ("wk", wk),
                               ("g_wk", (g, wk))):
                r_none_groups[gname][keyv] = \
                    r_none_groups[gname].get(keyv, 0) + 1
                r_floor_groups[gname][keyv] = \
                    r_floor_groups[gname].get(keyv, 0) + best13
            s43 = R_FAMILIES[3][1]
            best43 = min(costs47[i] for i in s43)
            for i in s43:
                if costs47[i] == best43:
                    nm = VARS47[i]
                    r_argmin43[nm] = r_argmin43.get(nm, 0) + 1
                    d = r_argmin43_tt[tt_m]
                    d[nm] = d.get(nm, 0) + 1
                    break
            for gname, keyv in (("dm2", dm2),
                               ("dm2_bucket", (dm2, bk)),
                               ("g", g), ("wk", wk),
                               ("g_wk", (g, wk))):
                e = r_groups[gname].get(keyv)
                if e is None:
                    e = [0] * NV47
                    r_groups[gname][keyv] = e
                for i, c in enumerate(costs47):
                    e[i] += c
            ft = r_fold_tot[fold]
            for i, c in enumerate(costs47):
                ft[i] += c
            for gname, keyv in (("dm2", dm2),
                               ("dm2_bucket", (dm2, bk)),
                               ("g", g), ("wk", wk),
                               ("g_wk", (g, wk))):
                e = r_fold_groups[fold][gname].get(keyv)
                if e is None:
                    e = [0] * NV47
                    r_fold_groups[fold][gname][keyv] = e
                for i, c in enumerate(costs47):
                    e[i] += c
            # part T: per-pair record (a-priori features and
            # the thirteen xc13 walk costs); K2418 adds the
            # disclosed a-priori field rec[12] = pos_idx
            t_records.append(
                (fold, tt_m, dm2, d2, g, wk, bk,
                 len(info["binders"]), info["dp2"],
                 info["delta1"].numerator,
                 info["delta1"].denominator,
                 tuple(costs47[34:47]), p_idx))

    for n_occ in FILLS:
        for seed in range(1, 21):
            process(uniform_position(BOARD, n_occ, seed))
        print("fill %d done" % n_occ, flush=True)
    for name, order in (("cluster", CLUSTER_ORDER),
                       ("rows", ROW_ORDER),
                       ("checker", CHECKER_ORDER)):
        for n_occ in (24, 48, 73):
            process(ordered_position(order, n_occ))
        print("family %s done" % name, flush=True)

    # ---- pins (published aggregates) ----
    check(pair_count == PIN_PAIRS, "O pairs pin")
    check(unres_cnt == PIN_UNRES, "O unresolved pin")
    check(none_cnt == PIN_NONE, "O none pin")
    for t, val in PIN_TT_CNT.items():
        check(tt_cnt[t] == val, "O tt cnt pin %s" % t)
    for name, val in PIN_TOT.items():
        check(tot[vidx[name]] == val,
              "O %s total pin" % name)
    for name, splits in PIN_TT_COST.items():
        for t, val in splits.items():
            check(tt_cost[t][vidx[name]] == val,
                  "O %s tt cost pin %s" % (name, t))
    for fam, val in PIN_FLOORS.items():
        check(floors[fam] == val, "O floor %s pin" % fam)
    check(hind_tsmi12 == PIN_TSMI12_HINDSIGHT,
          "O tsmi12 hindsight pin")
    for vn, val in PIN_ARGMIN15.items():
        check(argmin15.get(vn, 0) == val,
              "O argmin15 pin %s" % vn)
    check(sum(argmin15.values()) == PIN_NONE,
          "O argmin15 total pin")
    for t, hist in PIN_ARGMIN15_TT.items():
        for vn, val in hist.items():
            check(argmin15_tt[t].get(vn, 0) == val,
                  "O argmin15 tt pin %s/%s" % (t, vn))
    check(tsmi_exh_occ == 0, "O tsmi exhausted zero")
    check(exh_pairs == PIN_TT_CNT["exhausted"],
          "O exhausted pair count pin")
    check(exh_all_cert == PIN_TT_CNT["exhausted"],
          "O exhausted all certified by tsmi pin")

    # ---- menus (per-group hindsight-best single variant) ----
    def menu(gdict, idxs):
        total = 0
        hist = {}
        for keyv, sums in gdict.items():
            best = min(idxs, key=lambda i: sums[i])
            total += sums[best]
            name = VARS34[best]
            hist[name] = hist.get(name, 0) + 1
        return total, hist

    menus = {}
    for gname in ("dm2", "dm2_bucket", "g", "wk", "g_wk"):
        check(len(groups[gname]) == PIN_GROUPS[gname],
              "O groups pin %s" % gname)
        menus[gname] = {}
        for fam, idxs in FAMILIES:
            m, hist = menu(groups[gname], idxs)
            menus[gname][fam] = {"total": m,
                                 "argmin_hist": hist}
    for gname, val in PIN_MENU_ALL22.items():
        check(menus[gname]["all22"]["total"] == val,
              "O menu all22 pin %s" % gname)
    check(menus["dm2_bucket"]["sound18"]["total"]
          == PIN_MENU_SOUND18_DB, "O menu sound18 db pin")
    for gname in menus:
        for fam in ("sound30", "all22", "sound18"):
            check(menus[gname][fam]["total"]
                  <= menus[gname]["pub17"]["total"],
                  "O menu monotonic %s/%s" % (gname, fam))
    check(menus["dm2_bucket"]["sound30"]["total"]
          <= PIN_MENU_SOUND18_DB,
          "O sound30 <= sound18 db")
    merged_total = tot[vidx["merged"]]
    floor30 = floors["sound30"]

    def menu_out(m):
        return {"menu_total": m,
                "recoverable": merged_total - m,
                "per_pair_residual": m - floor30}

    res = {
        "pairs": pair_count, "unresolved": unres_cnt,
        "none": none_cnt,
        "variants": VARS34,
        "families": {fam: [VARS34[i] for i in idxs]
                     for fam, idxs in FAMILIES},
        "totals": {name: tot[vidx[name]] for name in VARS34},
        "merged_tt_cnt": tt_cnt,
        "tt_cost": {name: {t: tt_cost[t][vidx[name]]
                           for t in tt_cnt}
                    for name in VARS34},
        "floors": {fam: floors[fam] for fam, _ in FAMILIES},
        "tsmi12_hindsight": hind_tsmi12,
        "argmin15": argmin15,
        "argmin15_by_merged_tt": argmin15_tt,
        "argmin30": argmin30,
        "argmin30_by_merged_tt": argmin30_tt,
        "menus": menus,
        "menu_decomposition_sound30": {
            gname: menu_out(menus[gname]["sound30"]["total"])
            for gname in menus},
        "menu_deltas": {
            gname: {
                "sound30_minus_sound18":
                    menus[gname]["sound30"]["total"]
                    - menus[gname]["sound18"]["total"],
                "sound18_minus_all22":
                    menus[gname]["sound18"]["total"]
                    - menus[gname]["all22"]["total"],
                "core6_minus_sound30":
                    menus[gname]["core6"]["total"]
                    - menus[gname]["sound30"]["total"],
                "core4_minus_sound30":
                    menus[gname]["core4"]["total"]
                    - menus[gname]["sound30"]["total"]}
            for gname in menus},
        "floor_deltas": {
            "sound30_minus_sound18":
                floors["sound30"] - floors["sound18"],
            "sound30_minus_all22":
                floors["sound30"] - floors["all22"],
            "sound30_minus_sound15":
                floors["sound30"] - floors["sound15"]},
        "exhausted_pairs": exh_pairs,
        "exhausted_all_certified": exh_all_cert,
        "tsmi_exhausted_occurrences": tsmi_exh_occ,
    }

    # ---- part P: position-level 5-fold cross-validation ----
    check(pos_idx == 229, "P position count")
    check(sum(fold_none) == PIN_NONE, "P fold none sum pin")
    for f in range(N_FOLDS):
        for gname in ("dm2", "dm2_bucket", "g", "wk", "g_wk"):
            gsum = 0
            for sums in fold_groups[f][gname].values():
                for i in range(nv):
                    gsum += sums[i]
            check(gsum == sum(fold_tot[f]),
                  "P fold %d %s sum consistency" % (f, gname))
    cv = {}
    for gname in ("dm2", "dm2_bucket", "g", "wk", "g_wk"):
        cv[gname] = {}
        all_keys = sorted(groups[gname].keys(), key=repr)
        for fam, idxs in FAMILIES:
            cv_menu = 0
            cv_oracle_menu = 0
            empty_train = 0
            pick_hist = {f: {} for f in range(N_FOLDS)}
            for f in range(N_FOLDS):
                train = [g for g in range(N_FOLDS) if g != f]
                test_g = fold_groups[f][gname]
                for keyv in all_keys:
                    te = test_g.get(keyv)
                    if te is None:
                        continue
                    tr = [0] * nv
                    for g in train:
                        e = fold_groups[g][gname].get(keyv)
                        if e is not None:
                            for i in idxs:
                                tr[i] += e[i]
                    if not any(tr[i] for i in idxs):
                        empty_train += 1
                    pick = min(idxs, key=lambda i: tr[i])
                    cv_menu += te[pick]
                    name = VARS34[pick]
                    pick_hist[f][name] = \
                        pick_hist[f].get(name, 0) + 1
                    oracle = min(idxs, key=lambda i: te[i])
                    cv_oracle_menu += te[oracle]
            cv_single = 0
            cv_oracle_single = 0
            for f in range(N_FOLDS):
                train = [g for g in range(N_FOLDS) if g != f]
                tr = [0] * nv
                for g in train:
                    for i in idxs:
                        tr[i] += fold_tot[g][i]
                pick = min(idxs, key=lambda i: tr[i])
                cv_single += fold_tot[f][pick]
                oracle = min(idxs, key=lambda i: fold_tot[f][i])
                cv_oracle_single += fold_tot[f][oracle]
            check(cv_menu >= cv_oracle_menu,
                  "P cv_menu >= oracle %s/%s" % (gname, fam))
            check(cv_single >= cv_oracle_single,
                  "P cv_single >= oracle %s/%s" % (gname, fam))
            cv[gname][fam] = {
                "cv_menu": cv_menu,
                "cv_single": cv_single,
                "cv_oracle_menu": cv_oracle_menu,
                "cv_oracle_single": cv_oracle_single,
                "in_sample_menu": menus[gname][fam]["total"],
                "in_sample_single": min(tot[i] for i in idxs),
                "menu_inflation": cv_menu
                    - menus[gname][fam]["total"],
                "single_inflation": cv_single
                    - min(tot[i] for i in idxs),
                "menu_oos_advantage": cv_single - cv_menu,
                "empty_train_groups": empty_train,
                "fold_pick_hist": pick_hist,
            }
    part_p = {
        "folds": N_FOLDS,
        "fold_none": fold_none,
        "positions": pos_idx,
        "cv": cv,
    }

    # ---- part Q pins and assembly (never-cross xcert) ----
    pin_tm_739 = (PIN_TOT["tsm_merged"]
                  - PIN_TT_COST["tsm_merged"]["closed"]
                  - PIN_TT_COST["tsm_merged"]["certified"])
    for f, k in TSMI_VARIANTS:
        vn = "tsmixc_%s_%d" % (f, k)
        tvn = "tsmi_%s_%d" % (f, k)
        check(q_tt_cost["closed"][vn]
              == PIN_TT_COST[tvn]["closed"],
              "Q %s closed cost pin" % vn)
        check(q739_tsmi[vn]
              == PIN_TT_COST[tvn]["exhausted"],
              "Q %s 739 baseline pin" % vn)
        check(q_tot[vn] <= PIN_TOT[tvn],
              "Q %s total dominance pin" % vn)
        check(q_fires[vn] == q_term_cnt[vn]["xcert"],
              "Q %s fire count consistency" % vn)
        check(q_fires_tt["closed"][vn] == 0,
              "Q %s no fires on merged-closed" % vn)
        check(q_fires_fin.get(vn, 0)
              + q_fires_nofin.get(vn, 0) == q_fires[vn],
              "Q %s fire fin split consistency" % vn)
    check(q_tt_cost["closed"]["tsmxm_merged"]
          == PIN_TT_COST["merged"]["closed"],
          "Q tsmxm closed cost pin")
    check(q739_tsmi["tsmxm_merged"] == pin_tm_739,
          "Q tsmxm 739 baseline pin")
    check(q_tot["tsmxm_merged"] <= PIN_TOT["tsm_merged"],
          "Q tsmxm total dominance pin")
    check(q_fires["tsmxm_merged"]
          == q_term_cnt["tsmxm_merged"]["xcert"],
          "Q tsmxm fire count consistency")
    check(q_fires_tt["closed"]["tsmxm_merged"] == 0,
          "Q tsmxm no fires on merged-closed")
    for vn in Q_VARS:
        check(q_term_cnt[vn]["closed"]
              + q_term_cnt[vn]["certified"]
              + q_term_cnt[vn]["xcert"]
              + q_term_cnt[vn]["exhausted"] == PIN_NONE,
              "Q %s term count sum pin" % vn)
        check(q_term_cost[vn]["closed"]
              + q_term_cost[vn]["certified"]
              + q_term_cost[vn]["xcert"]
              + q_term_cost[vn]["exhausted"] == q_tot[vn],
              "Q %s term cost sum pin" % vn)
        for t in tt_cnt:
            check(q_tt_cost[t][vn] >= 0,
                  "Q %s tt cost nonneg %s" % (vn, t))
    part_q = {
        "design": ("never-cross cert bound: hp = min(hi, "
                   "sufMin_pos[idx_pos]) (pos exhausted with hi "
                   "unset => hp None = hi impossible), lp = "
                   "max(lo, sufMax_neg[idx_neg]) (likewise); "
                   "fire iff hp > lp as A/B values (or a None "
                   "side): every future hi >= hp > lp >= every "
                   "future lo, so the crossing condition "
                   "hi <= lo never fires; xcert runs at the "
                   "published accounting points after try_cert "
                   "and adds no accounting unit"),
        "variants": Q_VARS,
        "totals": q_tot,
        "term_cnt": q_term_cnt,
        "term_cost": q_term_cost,
        "tt_cost": q_tt_cost,
        "fires": {vn: {"total": q_fires[vn],
                       "with_fin": q_fires_fin.get(vn),
                       "before_fin": q_fires_nofin.get(vn)}
                  for vn in Q_VARS},
        "fires_by_merged_tt": q_fires_tt,
        "savings": q_saving,
        "exhausted_739": {vn: {"baseline": q739_tsmi[vn],
                               "xcert": q739_x[vn],
                               "saving": q739_tsmi[vn] - q739_x[vn],
                               "fires": q739_fires[vn]}
                          for vn in Q_VARS},
        "tsm_merged_739_baseline": pin_tm_739,
    }

    # ---- part R: xcert menus / floors / CV ----
    for i in range(34):
        check(r_tot[i] == tot[i], "R base total %s" % VARS47[i])
    for vn, val in PIN_Q_TOT.items():
        check(q_tot[vn] == val, "R q pin %s" % vn)
    for j, vn in enumerate(R_VARS):
        check(r_tot[34 + j] == q_tot[vn],
              "R total consistency %s" % vn)
    for gname in ("dm2", "dm2_bucket", "g", "wk", "g_wk"):
        check(len(r_groups[gname]) == PIN_GROUPS[gname],
              "R groups pin %s" % gname)
        gsum = [0] * NV47
        for sums in r_groups[gname].values():
            for i in range(NV47):
                gsum[i] += sums[i]
        check(gsum == r_tot,
              "R group sum consistency %s" % gname)
    for i in range(NV47):
        check(sum(r_fold_tot[f][i] for f in range(N_FOLDS))
              == r_tot[i], "R fold sum consistency %s"
              % VARS47[i])
    for f in range(N_FOLDS):
        for gname in ("dm2", "dm2_bucket", "g", "wk", "g_wk"):
            gsum = 0
            for sums in r_fold_groups[f][gname].values():
                for i in range(NV47):
                    gsum += sums[i]
            check(gsum == sum(r_fold_tot[f]),
                  "R fold %d %s sum consistency" % (f, gname))
    check(sum(r_argmin13.values()) == PIN_NONE,
          "R argmin13 total pin")
    check(sum(r_argmin43.values()) == PIN_NONE,
          "R argmin43 total pin")
    for t in tt_cnt:
        check(sum(r_argmin13_tt[t].values())
              == PIN_TT_CNT[t], "R argmin13 tt pin %s" % t)
        check(sum(r_argmin43_tt[t].values())
              == PIN_TT_CNT[t], "R argmin43 tt pin %s" % t)
    check(r_floors["xc13"] <= q_tot["tsmxm_merged"],
          "R floor xc13 <= tsmxm total")
    check(r_floors["xc13"] <= r_floors["xcore3"],
          "R floor xc13 <= xcore3")
    check(r_floors["sound43"] <= floors["sound30"],
          "R floor sound43 <= sound30")
    check(r_floors["all47"] <= floors["all34"],
          "R floor all47 <= all34")

    def r_menu(gdict, idxs):
        total = 0
        hist = {}
        for keyv, sums in gdict.items():
            best = min(idxs, key=lambda i: sums[i])
            total += sums[best]
            name = VARS47[best]
            hist[name] = hist.get(name, 0) + 1
        return total, hist

    r_menus = {}
    for gname in ("dm2", "dm2_bucket", "g", "wk", "g_wk"):
        r_menus[gname] = {}
        for fam, idxs in R_FAMILIES:
            m, hist = r_menu(r_groups[gname], idxs)
            r_menus[gname][fam] = {"total": m,
                                   "argmin_hist": hist}
    for gname in r_menus:
        check(r_menus[gname]["sound43"]["total"]
              <= menus[gname]["sound30"]["total"],
              "R menu sound43 <= sound30 %s" % gname)
        check(r_menus[gname]["all47"]["total"]
              <= menus[gname]["all34"]["total"],
              "R menu all47 <= all34 %s" % gname)
        check(r_menus[gname]["xc13"]["total"]
              <= r_menus[gname]["xci12"]["total"],
              "R menu xc13 <= xci12 %s" % gname)
        check(r_menus[gname]["xc13"]["total"]
              <= r_menus[gname]["xcore3"]["total"],
              "R menu xc13 <= xcore3 %s" % gname)
        for fam, idxs in R_FAMILIES:
            check(r_menus[gname][fam]["total"]
                  <= min(r_tot[i] for i in idxs),
                  "R menu <= single %s/%s" % (gname, fam))
    r_cv = {}
    for gname in ("dm2", "dm2_bucket", "g", "wk", "g_wk"):
        r_cv[gname] = {}
        all_keys = sorted(r_groups[gname].keys(), key=repr)
        for fam, idxs in R_FAMILIES:
            cv_menu = 0
            cv_oracle_menu = 0
            empty_train = 0
            pick_hist = {f: {} for f in range(N_FOLDS)}
            for f in range(N_FOLDS):
                train = [g for g in range(N_FOLDS) if g != f]
                test_g = r_fold_groups[f][gname]
                for keyv in all_keys:
                    te = test_g.get(keyv)
                    if te is None:
                        continue
                    tr = [0] * NV47
                    for g in train:
                        e = r_fold_groups[g][gname].get(keyv)
                        if e is not None:
                            for i in idxs:
                                tr[i] += e[i]
                    if not any(tr[i] for i in idxs):
                        empty_train += 1
                    pick = min(idxs, key=lambda i: tr[i])
                    cv_menu += te[pick]
                    name = VARS47[pick]
                    pick_hist[f][name] = \
                        pick_hist[f].get(name, 0) + 1
                    oracle = min(idxs, key=lambda i: te[i])
                    cv_oracle_menu += te[oracle]
            cv_single = 0
            cv_oracle_single = 0
            for f in range(N_FOLDS):
                train = [g for g in range(N_FOLDS) if g != f]
                tr = [0] * NV47
                for g in train:
                    for i in idxs:
                        tr[i] += r_fold_tot[g][i]
                pick = min(idxs, key=lambda i: tr[i])
                cv_single += r_fold_tot[f][pick]
                oracle = min(idxs, key=lambda i: r_fold_tot[f][i])
                cv_oracle_single += r_fold_tot[f][oracle]
            check(cv_menu >= cv_oracle_menu,
                  "R cv_menu >= oracle %s/%s" % (gname, fam))
            check(cv_single >= cv_oracle_single,
                  "R cv_single >= oracle %s/%s" % (gname, fam))
            r_cv[gname][fam] = {
                "cv_menu": cv_menu,
                "cv_single": cv_single,
                "cv_oracle_menu": cv_oracle_menu,
                "cv_oracle_single": cv_oracle_single,
                "in_sample_menu": r_menus[gname][fam]["total"],
                "in_sample_single": min(r_tot[i] for i in idxs),
                "menu_inflation": cv_menu
                    - r_menus[gname][fam]["total"],
                "single_inflation": cv_single
                    - min(r_tot[i] for i in idxs),
                "menu_oos_advantage": cv_single - cv_menu,
                "empty_train_groups": empty_train,
                "fold_pick_hist": pick_hist,
            }
    part_r = {
        "variants": VARS47,
        "families": {fam: [VARS47[i] for i in idxs]
                     for fam, idxs in R_FAMILIES},
        "totals": {VARS47[i]: r_tot[i] for i in range(NV47)},
        "floors": dict(r_floors),
        "argmin13": r_argmin13,
        "argmin13_by_merged_tt": r_argmin13_tt,
        "argmin43": r_argmin43,
        "argmin43_by_merged_tt": r_argmin43_tt,
        "menus": r_menus,
        "menu_deltas": {gname: {
            "xc13_minus_xcore3":
                r_menus[gname]["xc13"]["total"]
                - r_menus[gname]["xcore3"]["total"],
            "sound43_minus_sound30":
                r_menus[gname]["sound43"]["total"]
                - menus[gname]["sound30"]["total"],
            "xc13_minus_tsmxm_single":
                r_menus[gname]["xc13"]["total"]
                - q_tot["tsmxm_merged"]}
            for gname in r_menus},
        "floor_deltas": {
            "xc13_minus_tsmxm_single":
                r_floors["xc13"] - q_tot["tsmxm_merged"],
            "sound43_minus_sound30":
                r_floors["sound43"] - floors["sound30"],
            "all47_minus_all34":
                r_floors["all47"] - floors["all34"]},
        "cv": r_cv,
    }

    # ---- part S: xcert residual dissection ----
    for gname in ("dm2", "dm2_bucket", "g", "wk", "g_wk"):
        check(sum(r_none_groups[gname].values()) == PIN_NONE,
              "S none groups pin %s" % gname)
        check(sum(r_floor_groups[gname].values())
              == r_floors["xc13"],
              "S floor groups pin %s" % gname)
    check(sum(r_floor_tt.values()) == r_floors["xc13"],
          "S floor tt pin")
    check(sum(r_att13_hist.values()) == PIN_NONE,
          "S att13 hist pin")
    check(r_tie13 == sum(r_tie13_tt.values()),
          "S tie13 consistency")
    resid_tables = {}
    for gname in ("dm2", "dm2_bucket", "g", "wk", "g_wk"):
        rows = []
        total_resid = 0
        for keyv, sums in r_groups[gname].items():
            pick = min(RXC13, key=lambda i: sums[i])
            menu_c = sums[pick]
            fl = r_floor_groups[gname][keyv]
            resid = menu_c - fl
            total_resid += resid
            rows.append({"key": repr(keyv),
                         "none": r_none_groups[gname][keyv],
                         "pick": VARS47[pick],
                         "menu": menu_c, "floor": fl,
                         "residual": resid})
        check(total_resid
              == r_menus[gname]["xc13"]["total"]
              - r_floors["xc13"],
              "S residual total pin %s" % gname)
        rows.sort(key=lambda rr: -rr["residual"])
        top5 = sum(rr["residual"] for rr in rows[:5])
        resid_tables[gname] = {
            "total_residual": total_resid,
            "menu_xc13": r_menus[gname]["xc13"]["total"],
            "floor_xc13": r_floors["xc13"],
            "top5_residual": top5,
            "n_groups": len(rows),
            "groups_top15": rows[:15],
        }
    part_s = {
        "floor_by_merged_tt": dict(r_floor_tt),
        "tsmxm_by_merged_tt": {t: q_tt_cost[t]["tsmxm_merged"]
                               for t in tt_cnt},
        "headroom_by_merged_tt": {
            t: q_tt_cost[t]["tsmxm_merged"] - r_floor_tt[t]
            for t in tt_cnt},
        "att13_hist": {str(k): v for k, v in
                       sorted(r_att13_hist.items())},
        "tie13": r_tie13,
        "tie13_by_merged_tt": dict(r_tie13_tt),
        "residual_tables": resid_tables,
    }

    # ---- part T: EXC-RULE xcert (K2411 next-task (a)) ----
    # Published K2410 hard pins for this part (the xc13 menus
    # at the five a-priori keys and the xc13 floor).
    PIN_XC13_FLOOR = 440234
    PIN_XC13_MENU = {"dm2": 510695, "dm2_bucket": 503499,
                     "g": 515942, "wk": 511420,
                     "g_wk": 508060}
    check(r_floors["xc13"] == PIN_XC13_FLOOR,
          "T xc13 floor pin")
    for gname, val in PIN_XC13_MENU.items():
        check(r_menus[gname]["xc13"]["total"] == val,
              "T xc13 menu pin %s" % gname)

    def frac_str(x):
        return "%d/%d" % (x.numerator, x.denominator)

    check(len(t_records) == PIN_NONE, "T record count pin")
    t_tt_cnt = {t: 0 for t in tt_cnt}
    fold_recs = [[] for _ in range(N_FOLDS)]
    for rec in t_records:
        t_tt_cnt[rec[1]] += 1
        fold_recs[rec[0]].append(rec)
    for t, val in PIN_TT_CNT.items():
        check(t_tt_cnt[t] == val, "T record tt pin %s" % t)
    for f in range(N_FOLDS):
        check(len(fold_recs[f]) == fold_none[f],
              "T fold record count pin %d" % f)

    T_NEW_KEYS = ("d2", "d2_wk", "dm2_d2", "d2_g")

    def t_keyv(kname, rec):
        if kname == "dm2_bucket":
            return (rec[2], rec[6])
        if kname == "d2":
            return rec[3]
        if kname == "d2_wk":
            return (rec[3], rec[5])
        if kname == "dm2_d2":
            return (rec[2], rec[3])
        return (rec[3], rec[4])

    # group tables (13-vector per group) from the records
    t_groups = {k: {} for k in T_NEW_KEYS}
    t_fold_groups = {f: {k: {} for k in T_NEW_KEYS}
                     for f in range(N_FOLDS)}
    t_db_groups = {}
    t_db_fold_groups = {f: {} for f in range(N_FOLDS)}
    fold_c13_tot = [[0] * 13 for _ in range(N_FOLDS)]

    def t_add(gdict, kv, c13):
        e = gdict.get(kv)
        if e is None:
            e = [0] * 13
            gdict[kv] = e
        for j in range(13):
            e[j] += c13[j]

    for rec in t_records:
        c13 = rec[11]
        for kname in T_NEW_KEYS:
            t_add(t_groups[kname], t_keyv(kname, rec), c13)
            t_add(t_fold_groups[rec[0]][kname],
                  t_keyv(kname, rec), c13)
        t_add(t_db_groups, (rec[2], rec[6]), c13)
        t_add(t_db_fold_groups[rec[0]], (rec[2], rec[6]), c13)
        for j in range(13):
            fold_c13_tot[rec[0]][j] += c13[j]
    # record tables reproduce the streaming aggregation
    check(len(t_db_groups) == len(r_groups["dm2_bucket"]),
          "T db group count consistency")
    for kv, e in t_db_groups.items():
        src = r_groups["dm2_bucket"][kv]
        for j in range(13):
            check(e[j] == src[34 + j],
                  "T db record consistency %r" % (kv,))
    for f in range(N_FOLDS):
        for j in range(13):
            check(fold_c13_tot[f][j]
                  == r_fold_tot[f][34 + j],
                  "T fold c13 total consistency %d/%d"
                  % (f, j))
        for kv, e in t_db_fold_groups[f].items():
            src = r_fold_groups[f]["dm2_bucket"][kv]
            for j in range(13):
                check(e[j] == src[34 + j],
                      "T db fold record consistency")

    # ---- T1: xc13 menus at finer a-priori keys ----
    def t_menu(gdict):
        total = 0
        hist = {}
        for kv, sums in gdict.items():
            best = min(range(13), key=lambda j: sums[j])
            total += sums[best]
            nm = VARS47[34 + best]
            hist[nm] = hist.get(nm, 0) + 1
        return total, hist

    t1_menus = {}
    for kname in T_NEW_KEYS:
        m, hist = t_menu(t_groups[kname])
        check(m >= r_floors["xc13"], "T menu >= floor %s"
              % kname)
        check(m <= q_tot["tsmxm_merged"],
              "T menu <= tsmxm single %s" % kname)
        t1_menus[kname] = {
            "total": m,
            "n_groups": len(t_groups[kname]),
            "argmin_hist": hist,
            "minus_db_menu": m - PIN_XC13_MENU["dm2_bucket"],
            "minus_floor": m - r_floors["xc13"],
        }
    check(t1_menus["dm2_d2"]["total"]
          <= PIN_XC13_MENU["dm2_bucket"],
          "T refine dm2_d2 <= dm2_bucket")
    check(t1_menus["d2_wk"]["total"] <= PIN_XC13_MENU["wk"],
          "T refine d2_wk <= wk")
    check(t1_menus["d2_g"]["total"] <= PIN_XC13_MENU["g"],
          "T refine d2_g <= g")

    # ---- T2: saving feature decomposition (dm2_bucket base)
    db_pick = {}
    for kv, sums in t_db_groups.items():
        db_pick[kv] = min(range(13), key=lambda j: sums[j])
    d2_cnt = {}
    for rec in t_records:
        d2_cnt[rec[3]] = d2_cnt.get(rec[3], 0) + 1
    FEATS = ("d2", "cnt", "wk", "bk", "g", "dm2", "nbd",
             "dp2", "delta1")
    feat_acc = {f: {} for f in FEATS}
    tot_s = 0
    tot_s2 = 0
    for rec in t_records:
        kv = (rec[2], rec[6])
        s = rec[11][db_pick[kv]] - min(rec[11])
        tot_s += s
        tot_s2 += s * s
        fv = {"d2": rec[3], "cnt": d2_cnt[rec[3]],
              "wk": rec[5], "bk": rec[6], "g": rec[4],
              "dm2": rec[2], "nbd": rec[7], "dp2": rec[8],
              "delta1": (rec[9], rec[10])}
        for f in FEATS:
            v = fv[f]
            a = feat_acc[f].get(v)
            if a is None:
                a = [0, 0]
                feat_acc[f][v] = a
            a[0] += 1
            a[1] += s
    check(tot_s == part_s["residual_tables"]["dm2_bucket"]
          ["total_residual"], "T saving total pin")
    n_R = len(t_records)
    total_ss = F(tot_s2) - F(tot_s * tot_s, n_R)
    check(total_ss > 0, "T total ss positive")
    t2_feature_ss = {}
    for f in FEATS:
        between = F(0)
        cnt_sum = 0
        for v, (cv_, sv) in feat_acc[f].items():
            between += F(sv * sv, cv_)
            cnt_sum += cv_
        check(cnt_sum == n_R, "T ss count pin %s" % f)
        between -= F(tot_s * tot_s, n_R)
        within = total_ss - between
        check(within >= 0, "T ss within nonneg %s" % f)
        t2_feature_ss[f] = {
            "between": frac_str(between),
            "within": frac_str(within),
            "total": frac_str(total_ss),
            "ratio": frac_str(between / total_ss),
            "n_values": len(feat_acc[f]),
        }

    def strong_layers(f, minc, topn):
        rows = []
        for v, (cv_, sv) in feat_acc[f].items():
            if cv_ >= minc:
                rows.append((F(sv, cv_), cv_, sv, v))
        rows.sort(key=lambda rr: (-rr[0], repr(rr[3])))
        out = []
        for mean, cv_, sv, v in rows[:topn]:
            out.append({"value": repr(v), "count": cv_,
                        "sum": sv, "mean": frac_str(mean)})
        return out

    t2_strong_layers = {
        "d2_min10_top8": strong_layers("d2", 10, 8),
        "wk_min10_top8": strong_layers("wk", 10, 8),
        "dm2_min10_top8": strong_layers("dm2", 10, 8),
    }

    # ---- T3: exception rules on the dm2_bucket base ----
    NEG1, POS1 = 0, 6
    base_total = r_menus["dm2_bucket"]["xc13"]["total"]
    check(base_total == PIN_XC13_MENU["dm2_bucket"],
          "T base menu pin")
    cell = {}
    for rec in t_records:
        kv = (rec[2], rec[6])
        c = cell.get(rec[3])
        if c is None:
            c = [0, 0, 0, 0]
            cell[rec[3]] = c
        c[0] += 1
        c[1] += rec[11][db_pick[kv]]
        c[2] += rec[11][NEG1]
        c[3] += rec[11][POS1]
    check(sum(c[0] for c in cell.values()) == n_R,
          "T cell count pin")

    def rule_eval(choice):
        """choice: d2 -> target index or None (keep pick)."""
        total = 0
        overrides = 0
        neg_pairs = 0
        neg_sum = 0
        saving = 0
        for rec in t_records:
            kv = (rec[2], rec[6])
            pc = rec[11][db_pick[kv]]
            t = choice(rec[3])
            if t is None:
                total += pc
            else:
                tc = rec[11][t]
                total += tc
                overrides += 1
                saving += pc - tc
                if tc > pc:
                    neg_pairs += 1
                    neg_sum += tc - pc
        check(total == base_total - saving,
              "T rule accounting")
        return {"total": total, "overrides": overrides,
                "saving": saving,
                "negative_pairs": neg_pairs,
                "negative_sum": neg_sum,
                "recovered_of_residual": saving,
                "remaining_vs_floor":
                    total - r_floors["xc13"]}

    def mk_mean_rule(target):
        tcol = {NEG1: 2, POS1: 3}

        def choice(d2v):
            c = cell.get(d2v)
            if c is None:
                return None
            if F(c[1] - c[tcol[target]], c[0]) > 0:
                return target
            return None
        return choice

    def mk_best2_rule():
        def choice(d2v):
            c = cell.get(d2v)
            if c is None:
                return None
            m_neg = F(c[1] - c[2], c[0])
            m_pos = F(c[1] - c[3], c[0])
            if m_neg >= m_pos:
                if m_neg > 0:
                    return NEG1
            elif m_pos > 0:
                return POS1
            return None
        return choice

    def mk_hindsight_restricted():
        cache = {}
        for d2v, c in cell.items():
            opts = [(c[1], None), (c[2], NEG1),
                    (c[3], POS1)]
            best = min(opts, key=lambda o: o[0])
            cache[d2v] = best[1]
        return lambda d2v: cache.get(d2v)

    t3_rules = {
        "mean_neg_1": rule_eval(mk_mean_rule(NEG1)),
        "mean_pos_1": rule_eval(mk_mean_rule(POS1)),
        "mean_best2": rule_eval(mk_best2_rule()),
        "hindsight_restricted":
            rule_eval(mk_hindsight_restricted()),
    }
    for rn, rr in t3_rules.items():
        check(rr["total"] >= r_floors["xc13"],
              "T rule >= floor %s" % rn)
        check(rr["total"] <= base_total,
              "T rule <= base %s" % rn)
    check(t3_rules["hindsight_restricted"]["total"]
          <= t3_rules["mean_best2"]["total"],
          "T hindsight <= mean_best2")
    check(t3_rules["mean_best2"]["total"]
          <= min(t3_rules["mean_neg_1"]["total"],
                 t3_rules["mean_pos_1"]["total"]),
          "T best2 <= single-target means")

    # top-N curve over d2 cells by cell hindsight saving
    curve_cells = []
    for d2v, c in cell.items():
        gain = c[1] - min(c[2], c[3])
        if gain > 0:
            tgt = (NEG1 if c[2] <= c[3] else POS1)
            curve_cells.append((gain, d2v, tgt))
    curve_cells.sort(key=lambda rr: (-rr[0], rr[1]))
    topn_curve = []
    prev_total = None
    N_GRID = (5, 10, 20, 40, 80, 160, 280, 560, 10000)
    for n in N_GRID:
        subset = {d2v: tgt
                  for _, d2v, tgt in curve_cells[:n]}
        rr = rule_eval(lambda d2v, ss=subset: ss.get(d2v))
        if prev_total is not None:
            check(rr["total"] <= prev_total,
                  "T curve monotone at %d" % n)
        prev_total = rr["total"]
        topn_curve.append({"n_cells": min(n, len(curve_cells)),
                           "total": rr["total"],
                           "overrides": rr["overrides"],
                           "saving": rr["saving"]})
    check(topn_curve[-1]["total"]
          == t3_rules["hindsight_restricted"]["total"],
          "T curve endpoint == hindsight restricted")
    n_pos_cells = len(curve_cells)
    check(n_pos_cells <= len(cell), "T curve cells bound")

    # ---- T4: position-split 5-fold CV ----
    # (a) new-key menus
    t4_cv_menus = {}
    for kname in T_NEW_KEYS:
        all_keys = sorted(t_groups[kname].keys(), key=repr)
        cv_menu = 0
        cv_oracle_menu = 0
        empty_train = 0
        for f in range(N_FOLDS):
            train = [g for g in range(N_FOLDS) if g != f]
            for kv in all_keys:
                te = t_fold_groups[f][kname].get(kv)
                if te is None:
                    continue
                tr = [0] * 13
                for g in train:
                    e = t_fold_groups[g][kname].get(kv)
                    if e is not None:
                        for j in range(13):
                            tr[j] += e[j]
                if not any(tr):
                    empty_train += 1
                pick = min(range(13), key=lambda j: tr[j])
                cv_menu += te[pick]
                cv_oracle_menu += min(te)
        cv_single = 0
        for f in range(N_FOLDS):
            train = [g for g in range(N_FOLDS) if g != f]
            tr = [0] * 13
            for g in train:
                for j in range(13):
                    tr[j] += fold_c13_tot[g][j]
            pick = min(range(13), key=lambda j: tr[j])
            cv_single += fold_c13_tot[f][pick]
        check(cv_menu >= cv_oracle_menu,
              "T cv_menu >= oracle %s" % kname)
        check(cv_single >= r_floors["xc13"],
              "T cv_single >= floor %s" % kname)
        t4_cv_menus[kname] = {
            "cv_menu": cv_menu,
            "cv_oracle_menu": cv_oracle_menu,
            "cv_single": cv_single,
            "in_sample_menu": t1_menus[kname]["total"],
            "menu_inflation": cv_menu
                - t1_menus[kname]["total"],
            "menu_oos_advantage": cv_single - cv_menu,
            "empty_train_groups": empty_train,
        }

    # (b) rule CV on the fold-back base (in-sample table)
    def fold_cell_acc(recs, pick_of):
        acc = {}
        for rec in recs:
            kv = (rec[2], rec[6])
            c = acc.get(rec[3])
            if c is None:
                c = [0, 0, 0, 0]
                acc[rec[3]] = c
            c[0] += 1
            c[1] += rec[11][pick_of(kv)]
            c[2] += rec[11][NEG1]
            c[3] += rec[11][POS1]
        return acc

    def cell_choice(acc):
        cache = {}
        for d2v, c in acc.items():
            m_neg = F(c[1] - c[2], c[0])
            m_pos = F(c[1] - c[3], c[0])
            tgt = None
            if m_neg >= m_pos:
                if m_neg > 0:
                    tgt = NEG1
            elif m_pos > 0:
                tgt = POS1
            cache[d2v] = tgt
        return cache

    cv_rule_fb = 0
    cv_oracle_fb = 0
    cv_rule_refit = 0
    cv_base_refit = 0
    cv_oracle_refit = 0
    refit_empty_groups = 0
    for f in range(N_FOLDS):
        train = [g for g in range(N_FOLDS) if g != f]
        train_recs = [r_ for g in train
                      for r_ in fold_recs[g]]
        test_recs = fold_recs[f]
        # fold-back base: in-sample dm2_bucket pick
        insample = lambda kv: db_pick[kv]
        acc = fold_cell_acc(train_recs, insample)
        choice = cell_choice(acc)
        fold_cost = 0
        for rec in test_recs:
            kv = (rec[2], rec[6])
            pc = rec[11][db_pick[kv]]
            t = choice.get(rec[3])
            fold_cost += (rec[11][t] if t is not None
                          else pc)
        tacc = fold_cell_acc(test_recs, insample)
        oracle = sum(min(c[1], c[2], c[3])
                     for c in tacc.values())
        check(fold_cost >= oracle,
              "T cv fb fold %d oracle" % f)
        cv_rule_fb += fold_cost
        cv_oracle_fb += oracle
        # re-fit base: train-fitted dm2_bucket pick
        tsums = {}
        for rec in train_recs:
            kv = (rec[2], rec[6])
            e = tsums.get(kv)
            if e is None:
                e = [0] * 13
                tsums[kv] = e
            for j in range(13):
                e[j] += rec[11][j]
        tpick = {kv: min(range(13), key=lambda j: e[j])
                 for kv, e in tsums.items()}
        # empty-train convention: first xc13 index
        # (tsmixc_neg_1), matching the part P/R convention
        get_tpick = lambda kv: tpick.get(kv, 0)
        empty_groups = sum(1 for rec in test_recs
                           if (rec[2], rec[6]) not in tpick)
        refit_empty_groups += empty_groups
        base_cost = 0
        for rec in test_recs:
            kv = (rec[2], rec[6])
            base_cost += rec[11][get_tpick(kv)]
        cv_base_refit += base_cost
        acc2 = fold_cell_acc(train_recs, get_tpick)
        choice2 = cell_choice(acc2)
        rule_cost = 0
        for rec in test_recs:
            kv = (rec[2], rec[6])
            pc = rec[11][get_tpick(kv)]
            t = choice2.get(rec[3])
            rule_cost += (rec[11][t] if t is not None
                          else pc)
        tacc2 = fold_cell_acc(test_recs, get_tpick)
        oracle2 = sum(min(c[1], c[2], c[3])
                      for c in tacc2.values())
        check(rule_cost >= oracle2,
              "T cv refit fold %d oracle" % f)
        cv_rule_refit += rule_cost
        cv_oracle_refit += oracle2
    check(cv_base_refit
          == r_cv["dm2_bucket"]["xc13"]["cv_menu"],
          "T cv base refit pin")
    check(cv_rule_fb >= cv_oracle_fb,
          "T cv rule fb oracle pin")
    check(cv_rule_refit >= cv_oracle_refit,
          "T cv rule refit oracle pin")
    t4_cv_rules = {
        "fold_back_base": {
            "base_total": base_total,
            "cv_rule": cv_rule_fb,
            "cv_oracle": cv_oracle_fb,
            "oos_recovery":
                base_total - cv_rule_fb,
        },
        "refit_base": {
            "cv_base": cv_base_refit,
            "cv_rule": cv_rule_refit,
            "cv_oracle": cv_oracle_refit,
            "oos_rule_delta":
                cv_rule_refit - cv_base_refit,
            "empty_train_group_pairs":
                refit_empty_groups,
        },
    }

    # ---- T2b: saving and finer-key recovery by merged tt ----
    # (first half of K2411 next-task (b): where does the
    # closed-pair headroom 48,178 sit feature-wise, and how
    # much of it does the (dm2,d2) key recover)
    dd_pick = {}
    for kv, sums in t_groups["dm2_d2"].items():
        dd_pick[kv] = min(range(13), key=lambda j: sums[j])
    TT_FEATS = ("d2", "g", "bk", "wk", "dm2")
    tt_n = {t: 0 for t in tt_cnt}
    tt_s = {t: 0 for t in tt_cnt}
    tt_s2 = {t: 0 for t in tt_cnt}
    tt_best = {t: 0 for t in tt_cnt}
    tt_dd_rec = {t: 0 for t in tt_cnt}
    tt_feat = {t: {f: {} for f in TT_FEATS}
               for t in tt_cnt}

    def rec_feat(rec):
        return {"d2": rec[3], "g": rec[4], "bk": rec[6],
                "wk": rec[5], "dm2": rec[2]}

    for rec in t_records:
        pc = rec[11][db_pick[(rec[2], rec[6])]]
        dc = rec[11][dd_pick[(rec[2], rec[3])]]
        b = min(rec[11])
        s = pc - b
        t = rec[1]
        tt_n[t] += 1
        tt_s[t] += s
        tt_s2[t] += s * s
        tt_best[t] += b
        tt_dd_rec[t] += pc - dc
        fv = rec_feat(rec)
        for f in TT_FEATS:
            v = fv[f]
            a = tt_feat[t][f].get(v)
            if a is None:
                a = [0, 0]
                tt_feat[t][f][v] = a
            a[0] += 1
            a[1] += s
    check(sum(tt_n.values()) == n_R, "T tt n pin")
    check(sum(tt_s.values()) == tot_s, "T tt saving pin")
    check(sum(tt_best.values()) == r_floors["xc13"],
          "T tt floor pin")
    check(sum(tt_dd_rec.values())
          == PIN_XC13_MENU["dm2_bucket"]
          - t1_menus["dm2_d2"]["total"],
          "T tt dm2_d2 recovery pin")
    by_tt = {}
    for t in tt_cnt:
        n_t = tt_n[t]
        total_ss_t = (F(tt_s2[t])
                     - F(tt_s[t] * tt_s[t], n_t))
        entry = {"n": n_t, "saving_sum": tt_s[t],
                 "floor_sum": tt_best[t],
                 "dm2_d2_recovery": tt_dd_rec[t],
                 "ss_total": frac_str(total_ss_t)}
        for f in TT_FEATS:
            between_t = F(0)
            for v, (cv_, sv) in tt_feat[t][f].items():
                between_t += F(sv * sv, cv_)
            between_t -= F(tt_s[t] * tt_s[t], n_t)
            within_t = total_ss_t - between_t
            check(within_t >= 0,
                  "T tt ss within nonneg %s/%s" % (t, f))
            if total_ss_t > 0:
                entry["ss_ratio_" + f] = \
                    frac_str(between_t / total_ss_t)
            else:
                check(tt_s2[t] == 0,
                      "T tt zero ss consistency %s" % t)
                entry["ss_ratio_" + f] = "0/1"
        by_tt[t] = entry

    part_t = {
        "design": ("EXC-RULE xcert: per-pair records of the "
                   "thirteen xc13 costs with a-priori "
                   "features; T1 finer-key menus, T2 exact "
                   "SS decomposition of the dm2_bucket "
                   "residual saving, T3 restricted-target "
                   "exception rules (tsmixc_neg_1 / "
                   "tsmixc_pos_1) with per-d2-cell mean "
                   "rules and the hindsight frontier, T4 "
                   "position-split 5-fold CV of the new "
                   "keys and rules on fold-back and re-fit "
                   "bases (fold = position index % 5, "
                   "verbatim part P split)"),
        "records": n_R,
        "saving_total": tot_s,
        "pins": {"xc13_floor": PIN_XC13_FLOOR,
                 "xc13_menus": PIN_XC13_MENU},
        "t1_menus": t1_menus,
        "t2_feature_ss": t2_feature_ss,
        "t2_strong_layers": t2_strong_layers,
        "t2_by_merged_tt": by_tt,
        "t3": {"base_menu": base_total,
               "floor": r_floors["xc13"],
               "residual": base_total
                   - r_floors["xc13"],
               "n_d2_cells": len(cell),
               "n_positive_cells": n_pos_cells,
               "rules": t3_rules,
               "topn_curve": topn_curve},
        "t4_cv_menus": t4_cv_menus,
        "t4_cv_rules": t4_cv_rules,
    }

    # ---- part U: XEXC (K2414) - exception refinement of the
    # (dm2,d2) menu, closed-pair anatomy and the att13 tie
    # anatomy (K2413 next-tasks (a)/(d), K2411 next-task (b)
    # second half) ----
    PIN_U_DD_MENU = 491332
    PIN_U_DD_RESID = 51098
    PIN_U_CLOSED_HEADROOM = 48178
    PIN_U_CLOSED_DB_SAVING = 48941
    PIN_U_ATT12 = 3088
    PIN_U_ATT13F = 312
    PIN_U_ATT1 = 15798
    check(t1_menus["dm2_d2"]["total"] == PIN_U_DD_MENU,
          "U dd menu pin")
    check(PIN_U_DD_MENU - r_floors["xc13"] == PIN_U_DD_RESID,
          "U dd residual pin")
    check(part_s["headroom_by_merged_tt"]["closed"]
          == PIN_U_CLOSED_HEADROOM, "U closed headroom pin")
    check(part_t["t2_by_merged_tt"]["closed"]["saving_sum"]
          == PIN_U_CLOSED_DB_SAVING,
          "U closed db saving pin")
    XM = 12                    # tsmxm_merged, c13-local index
    U_FEATS = ("wk", "bk", "g", "cnt", "dp2", "delta1",
               "nbd")
    FEAT_POS = {"wk": 0, "bk": 1, "g": 2, "cnt": 3,
                "dp2": 4, "delta1": 5, "nbd": 6}

    # per-pair feature vectors (wk, bk, g, cnt, dp2, delta1,
    # nbd), aligned with t_records and pre-split by the
    # verbatim position fold
    u_pairs_by_fold = [[] for _ in range(N_FOLDS)]
    for rec in t_records:
        fv = (rec[5], rec[6], rec[4], d2_cnt[rec[3]],
              rec[8], (rec[9], rec[10]), rec[7])
        u_pairs_by_fold[rec[0]].append((rec, fv))
    check(sum(len(p) for p in u_pairs_by_fold) == n_R,
          "U pair split pin")

    # ---- U1/U2 shared tables: per feature, per ((dm2,d2),
    # fval) cell, the 13-vector cost sums, overall and per
    # position fold ----
    u_tabs = {f: {} for f in U_FEATS}
    u_fold_tabs = {f: [{} for _ in range(N_FOLDS)]
                   for f in U_FEATS}
    for f in U_FEATS:
        fi = FEAT_POS[f]
        tab = u_tabs[f]
        ftabs = u_fold_tabs[f]
        for fd in range(N_FOLDS):
            for rec, fv in u_pairs_by_fold[fd]:
                key = ((rec[2], rec[3]), fv[fi])
                e = tab.get(key)
                if e is None:
                    e = [0] * 13
                    tab[key] = e
                e2 = ftabs[fd].get(key)
                if e2 is None:
                    e2 = [0] * 13
                    ftabs[fd][key] = e2
                c13 = rec[11]
                for j in range(13):
                    e[j] += c13[j]
                    e2[j] += c13[j]

    # key-independent CV single-variant baseline (train-fold
    # argmin applied to the test fold), pinned to the part T
    # value
    u_cv_single = 0
    for fd in range(N_FOLDS):
        tr = [0] * 13
        for g in range(N_FOLDS):
            if g == fd:
                continue
            for j in range(13):
                tr[j] += fold_c13_tot[g][j]
        pick = min(range(13), key=lambda j: tr[j])
        u_cv_single += fold_c13_tot[fd][pick]
    check(u_cv_single == t4_cv_menus["dm2_d2"]["cv_single"],
          "U cv single pin")

    # ---- U1: refined menus at (dm2, d2, f) ----
    u1_menus = {}
    for f in U_FEATS:
        total = 0
        hist = {}
        for key, sums in u_tabs[f].items():
            best = min(range(13), key=lambda j: sums[j])
            total += sums[best]
            nm = VARS47[34 + best]
            hist[nm] = hist.get(nm, 0) + 1
        check(total <= PIN_U_DD_MENU, "U1 menu <= dd %s" % f)
        check(total >= r_floors["xc13"],
              "U1 menu >= floor %s" % f)
        all_keys = sorted(u_tabs[f].keys(), key=repr)
        cv_menu = 0
        empty_train = 0
        for fd in range(N_FOLDS):
            for key in all_keys:
                te = u_fold_tabs[f][fd].get(key)
                if te is None:
                    continue
                tr = [0] * 13
                for g in range(N_FOLDS):
                    if g == fd:
                        continue
                    e = u_fold_tabs[f][g].get(key)
                    if e is not None:
                        for j in range(13):
                            tr[j] += e[j]
                if not any(tr):
                    empty_train += 1
                pick = min(range(13), key=lambda j: tr[j])
                cv_menu += te[pick]
        check(cv_menu >= r_floors["xc13"],
              "U1 cv menu >= floor %s" % f)
        u1_menus[f] = {
            "total": total,
            "n_groups": len(u_tabs[f]),
            "argmin_hist": hist,
            "minus_dd_menu": total - PIN_U_DD_MENU,
            "minus_floor": total - r_floors["xc13"],
            "cv_menu": cv_menu,
            "cv_single": u_cv_single,
            "menu_inflation": cv_menu - total,
            "menu_oos_advantage": u_cv_single - cv_menu,
            "empty_train_groups": empty_train,
        }

    # ---- U2: k=1 conditional switch rules on the (dm2,d2)
    # base: per-group best single (value, target) switch ----
    U_TARGETS = {"all13": list(range(13)),
                 "restricted": [NEG1, POS1]}

    def u2_eval_rule(rule, pick_of, fi):
        """per-pair evaluation of a switch rule on the base
        given by pick_of; exact accounting."""
        total = 0
        overrides = 0
        neg_pairs = 0
        neg_sum = 0
        saving = 0
        for fd in range(N_FOLDS):
            for rec, fv in u_pairs_by_fold[fd]:
                g = (rec[2], rec[3])
                pc = rec[11][pick_of(g)]
                r = rule.get(g)
                if r is not None and fv[fi] == r[0]:
                    tc = rec[11][r[1]]
                    total += tc
                    overrides += 1
                    saving += pc - tc
                    if tc > pc:
                        neg_pairs += 1
                        neg_sum += tc - pc
                else:
                    total += pc
        return {"total": total, "overrides": overrides,
                "saving": saving, "negative_pairs": neg_pairs,
                "negative_sum": neg_sum}

    # feature-independent re-fit base: train-fitted (dm2,d2)
    # picks per fold (empty-train first-index convention),
    # with the cv base pinned to the part T dm2_d2
    # cross-validated menu
    fold_tpick = []
    for fd in range(N_FOLDS):
        tsums = {}
        for g in range(N_FOLDS):
            if g == fd:
                continue
            for rec, _fv in u_pairs_by_fold[g]:
                kk = (rec[2], rec[3])
                e = tsums.get(kk)
                if e is None:
                    e = [0] * 13
                    tsums[kk] = e
                c13 = rec[11]
                for j in range(13):
                    e[j] += c13[j]
        fold_tpick.append(
            {kk: min(range(13), key=lambda j: e[j])
             for kk, e in tsums.items()})
    cv_base = 0
    for fd in range(N_FOLDS):
        for rec, _fv in u_pairs_by_fold[fd]:
            cv_base += rec[11][
                fold_tpick[fd].get((rec[2], rec[3]), 0)]
    check(cv_base == t4_cv_menus["dm2_d2"]["cv_menu"],
          "U2 cv base pin")

    u2 = {}
    for f in U_FEATS:
        fi = FEAT_POS[f]
        tab = u_tabs[f]
        entry = {"n_groups": len({g for g, _ in tab})}
        # per-fold train switch tables (shared by the target
        # sets)
        fold_stabs = []
        for fd in range(N_FOLDS):
            tab_f = {}
            for g in range(N_FOLDS):
                if g == fd:
                    continue
                for rec, fv in u_pairs_by_fold[g]:
                    key = ((rec[2], rec[3]), fv[fi])
                    e = tab_f.get(key)
                    if e is None:
                        e = [0] * 13
                        tab_f[key] = e
                    c13 = rec[11]
                    for j in range(13):
                        e[j] += c13[j]
            fold_stabs.append(tab_f)
        for tname, tset in U_TARGETS.items():
            # in-sample: base pick = published (dm2,d2) pick
            by_g = {}
            for (g, v), e in tab.items():
                by_g.setdefault(g, []).append((v, e))
            rule = {}
            n_switch_groups = 0
            for g, lst in by_g.items():
                p = dd_pick[g]
                bg = None
                for v, e in lst:
                    for t in tset:
                        sv = e[p] - e[t]
                        if bg is None or sv > bg[0]:
                            bg = (sv, v, t)
                if bg is not None and bg[0] > 0:
                    rule[g] = (bg[1], bg[2])
                    n_switch_groups += 1
            rr = u2_eval_rule(rule, lambda g: dd_pick[g], fi)
            check(rr["total"] == PIN_U_DD_MENU - rr["saving"],
                  "U2 accounting %s/%s" % (f, tname))
            check(0 <= rr["saving"] <= PIN_U_DD_RESID,
                  "U2 saving cap %s/%s" % (f, tname))
            rr["n_switch_groups"] = n_switch_groups
            # global single (v, t) rule across all groups
            gv_a = {}
            gv_b = {}
            for fd in range(N_FOLDS):
                for rec, fv in u_pairs_by_fold[fd]:
                    v = fv[fi]
                    gv_a[v] = gv_a.get(v, 0) \
                        + rec[11][dd_pick[(rec[2], rec[3])]]
                    e = gv_b.get(v)
                    if e is None:
                        e = [0] * 13
                        gv_b[v] = e
                    c13 = rec[11]
                    for j in range(13):
                        e[j] += c13[j]
            bgv = None
            for v in gv_a:
                for t in tset:
                    sv = gv_a[v] - gv_b[v][t]
                    if bgv is None or sv > bgv[0]:
                        bgv = (sv, v, t)
            g_total = PIN_U_DD_MENU
            g_sav = 0
            g_over = 0
            g_neg = 0
            g_negs = 0
            if bgv is not None and bgv[0] > 0:
                vv, tw = bgv[1], bgv[2]
                for fd in range(N_FOLDS):
                    for rec, fv in u_pairs_by_fold[fd]:
                        pc = rec[11][dd_pick[(rec[2], rec[3])]]
                        if fv[fi] == vv:
                            tc = rec[11][tw]
                            g_total += tc - pc
                            g_over += 1
                            g_sav += pc - tc
                            if tc > pc:
                                g_neg += 1
                                g_negs += tc - pc
                check(g_total == PIN_U_DD_MENU - g_sav,
                      "U2 global accounting %s/%s"
                      % (f, tname))
                check(0 <= g_sav <= PIN_U_DD_RESID,
                      "U2 global cap %s/%s" % (f, tname))
            rr["global_single"] = {
                "total": g_total, "saving": g_sav,
                "overrides": g_over, "negative_pairs": g_neg,
                "negative_sum": g_negs,
                "value": repr(bgv[1]) if bgv else None,
                "target": VARS47[34 + bgv[2]] if bgv else None}
            # re-fit CV: train-fitted picks and train-fitted
            # switches
            cv_rule = 0
            for fd in range(N_FOLDS):
                tpick = fold_tpick[fd]
                by_g = {}
                for (g, v), e in fold_stabs[fd].items():
                    by_g.setdefault(g, []).append((v, e))
                rule_f = {}
                for g, lst in by_g.items():
                    p = tpick[g]
                    bg = None
                    for v, e in lst:
                        for t in tset:
                            sv = e[p] - e[t]
                            if bg is None or sv > bg[0]:
                                bg = (sv, v, t)
                    if bg is not None and bg[0] > 0:
                        rule_f[g] = (bg[1], bg[2])
                for rec, fv in u_pairs_by_fold[fd]:
                    g = (rec[2], rec[3])
                    pc = rec[11][tpick.get(g, 0)]
                    r = rule_f.get(g)
                    if (r is not None
                            and fv[fi] == r[0]):
                        cv_rule += rec[11][r[1]]
                    else:
                        cv_rule += pc
            rr["cv"] = {"cv_base": cv_base, "cv_rule": cv_rule,
                        "oos_delta": cv_rule - cv_base}
            entry[tname] = rr
        u2[f] = entry

    # ---- U3: per-tt headroom / residual anatomy ----
    u3_by_tt = {}
    for t in tt_cnt:
        recs_t = [(rec, fv) for fd in range(N_FOLDS)
                  for rec, fv in u_pairs_by_fold[fd]
                  if rec[1] == t]
        n_t = len(recs_t)
        check(n_t == part_t["t2_by_merged_tt"][t]["n"],
              "U3 n pin %s" % t)
        h_hist = {}
        sdd_hist = {}
        sdb_sum = 0
        sdd_sum = 0
        h_sum = 0
        best_sum = 0
        sdd_pos = 0
        winner_hp = {}
        att_t = {}
        f0 = [0] * 7
        fp = [0] * 7
        n0 = 0
        npp = 0
        for rec, _fv in recs_t:
            c13 = rec[11]
            b = min(c13)
            h = c13[XM] - b
            sdd = c13[dd_pick[(rec[2], rec[3])]] - b
            sdb = c13[db_pick[(rec[2], rec[6])]] - b
            h_hist[h] = h_hist.get(h, 0) + 1
            sdd_hist[sdd] = sdd_hist.get(sdd, 0) + 1
            h_sum += h
            sdd_sum += sdd
            sdb_sum += sdb
            best_sum += b
            if sdd > 0:
                sdd_pos += 1
            att = sum(1 for x in c13 if x == b)
            att_t[att] = att_t.get(att, 0) + 1
            fsum = (rec[2], rec[3], rec[4], rec[5], rec[6],
                    rec[7], rec[8])
            if h > 0:
                npp += 1
                for i in range(7):
                    fp[i] += fsum[i]
                nm = VARS47[34 + c13.index(b)]
                winner_hp[nm] = winner_hp.get(nm, 0) + 1
            else:
                n0 += 1
                for i in range(7):
                    f0[i] += fsum[i]
        check(h_sum == part_s["headroom_by_merged_tt"][t],
              "U3 headroom pin %s" % t)
        check(sdb_sum
              == part_t["t2_by_merged_tt"][t]["saving_sum"],
              "U3 sdb pin %s" % t)
        check(sdb_sum - sdd_sum == tt_dd_rec[t],
              "U3 recovery pin %s" % t)
        check(best_sum
              == part_t["t2_by_merged_tt"][t]["floor_sum"],
              "U3 floor pin %s" % t)
        check(n0 + npp == n_t, "U3 contrast count %s" % t)
        u3_by_tt[t] = {
            "n": n_t,
            "headroom_sum": h_sum,
            "h_hist": dict(sorted(h_hist.items())),
            "sdd_sum": sdd_sum,
            "sdd_hist": dict(sorted(sdd_hist.items())),
            "sdd_pos_pairs": sdd_pos,
            "sdb_sum": sdb_sum,
            "floor_sum": best_sum,
            "att_hist": dict(sorted(att_t.items())),
            "winner_among_h_pos": winner_hp,
            "h_zero_pairs": n0,
            "h_pos_pairs": npp,
            "feat_means_h_zero":
                [frac_str(F(f0[i], n0)) for i in range(7)],
            "feat_means_h_pos":
                [frac_str(F(fp[i], npp)) for i in range(7)],
        }
    check(sum(u3_by_tt[t]["headroom_sum"] for t in tt_cnt)
          == sum(part_s["headroom_by_merged_tt"].values()),
          "U3 headroom total pin")
    check(sum(u3_by_tt[t]["sdd_sum"] for t in tt_cnt)
          == PIN_U_DD_RESID, "U3 sdd total pin")

    # closed (dm2,d2)-cell concentration of the residual
    cell_sdd = {}
    cell_n = {}
    for fd in range(N_FOLDS):
        for rec, _fv in u_pairs_by_fold[fd]:
            if rec[1] != "closed":
                continue
            c13 = rec[11]
            b = min(c13)
            sdd = c13[dd_pick[(rec[2], rec[3])]] - b
            kv = (rec[2], rec[3])
            cell_sdd[kv] = cell_sdd.get(kv, 0) + sdd
            cell_n[kv] = cell_n.get(kv, 0) + 1
    check(sum(cell_sdd.values())
          == u3_by_tt["closed"]["sdd_sum"],
          "U3 cell sum pin")
    rows = sorted(cell_sdd.items(),
                  key=lambda rr: (-rr[1], repr(rr[0])))
    u3_closed_cells = {
        "n_cells": len(cell_sdd),
        "n_cells_pos":
            sum(1 for v in cell_sdd.values() if v > 0),
        "top15": [{"key": repr(k), "closed_n": cell_n[k],
                   "closed_sdd": v} for k, v in rows[:15]],
        "top5_share": frac_str(
            F(sum(v for _, v in rows[:5]),
              u3_by_tt["closed"]["sdd_sum"])),
        "top10_share": frac_str(
            F(sum(v for _, v in rows[:10]),
              u3_by_tt["closed"]["sdd_sum"])),
    }

    # ---- U4: att13 tie anatomy ----
    att_hist_u = {}
    att12_worse = {}
    att12_gap = {}
    att12_tt = {}
    att12_d2 = {}
    att13f_tt = {}
    att13f_floor = 0
    att13f_n = 0
    att13f_cells = {}
    att13f_feat = [0] * 7
    att1_winner = {}
    att1_winner_closed = {}
    for fd in range(N_FOLDS):
        for rec, _fv in u_pairs_by_fold[fd]:
            c13 = rec[11]
            b = min(c13)
            att = sum(1 for x in c13 if x == b)
            att_hist_u[att] = att_hist_u.get(att, 0) + 1
            if att == 12:
                worse = [j for j in range(13) if c13[j] > b]
                check(len(worse) == 1,
                      "U4 att12 unique worse")
                w = worse[0]
                nm = VARS47[34 + w]
                att12_worse[nm] = att12_worse.get(nm, 0) + 1
                gap = c13[w] - b
                att12_gap[gap] = att12_gap.get(gap, 0) + 1
                att12_tt[rec[1]] = att12_tt.get(rec[1], 0) + 1
                att12_d2[rec[3]] = \
                    att12_d2.get(rec[3], 0) + 1
            elif att == 13:
                att13f_n += 1
                att13f_tt[rec[1]] = \
                    att13f_tt.get(rec[1], 0) + 1
                att13f_floor += b
                kv = (rec[2], rec[3])
                att13f_cells[kv] = \
                    att13f_cells.get(kv, 0) + 1
                for i, x in enumerate((rec[2], rec[3], rec[4],
                                       rec[5], rec[6], rec[7],
                                       rec[8])):
                    att13f_feat[i] += x
            elif att == 1:
                nm = VARS47[34 + c13.index(b)]
                att1_winner[nm] = \
                    att1_winner.get(nm, 0) + 1
                if rec[1] == "closed":
                    att1_winner_closed[nm] = \
                        att1_winner_closed.get(nm, 0) + 1
    check({str(k): v for k, v in att_hist_u.items()}
          == part_s["att13_hist"], "U4 att hist pin")
    check(att_hist_u.get(12, 0) == PIN_U_ATT12,
          "U4 att12 pin")
    check(att_hist_u.get(13, 0) == PIN_U_ATT13F,
          "U4 att13f pin")
    check(att_hist_u.get(1, 0) == PIN_U_ATT1,
          "U4 att1 pin")
    check(sum(att12_worse.values()) == PIN_U_ATT12,
          "U4 att12 worse sum pin")
    check(sum(att1_winner.values()) == PIN_U_ATT1,
          "U4 att1 winner sum pin")
    check(att13f_n == PIN_U_ATT13F, "U4 att13f n pin")
    check(sum(att12_tt.values()) == PIN_U_ATT12,
          "U4 att12 tt sum pin")
    check(sum(att13f_tt.values()) == PIN_U_ATT13F,
          "U4 att13f tt sum pin")
    gap_keys = sorted(att12_gap)
    gap_sum = sum(g * c_ for g, c_ in att12_gap.items())
    att12_d2_rows = sorted(att12_d2.items(),
                          key=lambda rr: (-rr[1], rr[0]))
    att13f_rows = sorted(att13f_cells.items(),
                         key=lambda rr: (-rr[1], repr(rr[0])))
    u4_ties = {
        "att_hist": {str(k): v
                     for k, v in sorted(att_hist_u.items())},
        "att12": {
            "n": PIN_U_ATT12,
            "worse_variant_hist": att12_worse,
            "gap_hist": {str(g): att12_gap[g]
                         for g in gap_keys},
            "gap_min": gap_keys[0],
            "gap_max": gap_keys[-1],
            "gap_mean": frac_str(F(gap_sum, PIN_U_ATT12)),
            "by_tt": att12_tt,
            "d2_top8": [{"d2": k, "n": v}
                        for k, v in att12_d2_rows[:8]],
        },
        "att13full": {
            "n": att13f_n,
            "by_tt": att13f_tt,
            "floor_sum": att13f_floor,
            "cells_top8": [{"key": repr(k), "n": v}
                            for k, v in att13f_rows[:8]],
            "feat_means": [frac_str(F(att13f_feat[i],
                                       att13f_n))
                           for i in range(7)],
        },
        "att1": {
            "n": PIN_U_ATT1,
            "winner_hist": att1_winner,
            "winner_hist_closed": att1_winner_closed,
        },
    }

    part_u = {
        "design": ("XEXC: U1 refined (dm2,d2,f) xc13 menus "
                   "with position-split 5-fold CV, U2 "
                   "per-(dm2,d2)-group k=1 conditional switch "
                   "rules (all13 and restricted targets, "
                   "global single rule, re-fit CV), U3 per-tt "
                   "headroom and (dm2,d2) residual anatomy "
                   "with closed-cell concentration and "
                   "h-positive winner/feature contrast, U4 "
                   "att13 tie anatomy; all computed from the "
                   "part T per-pair records"),
        "records": n_R,
        "pins": {"dd_menu": PIN_U_DD_MENU,
                 "dd_residual": PIN_U_DD_RESID,
                 "closed_headroom": PIN_U_CLOSED_HEADROOM,
                 "closed_db_saving": PIN_U_CLOSED_DB_SAVING,
                 "att12": PIN_U_ATT12,
                 "att13full": PIN_U_ATT13F,
                 "att1": PIN_U_ATT1},
        "u1_menus": u1_menus,
        "u2_switches": u2,
        "u3_by_tt": u3_by_tt,
        "u3_closed_cells": u3_closed_cells,
        "u4_ties": u4_ties,
    }


    # ---- part V: KTIE (K2415) - interleave-period tie
    # structure, tsmxm polarization contrast and the greedy
    # variant-inclusion chains (K2414 next-tasks (a)/(b)) ----
    PIN_V_TSMXM_ATT12 = 3086
    PIN_V_TSMXM_ATT1 = 13664
    PIN_V_ATT1 = 15798
    PIN_V_DDWK_MENU = 490182
    PIN_V_FLOOR = 440234
    PIN_V_TSMXM_SINGLE = 523462
    check(u4_ties["att12"]["worse_variant_hist"]["tsmxm_merged"]
          == PIN_V_TSMXM_ATT12, "V att12 tsmxm pin")
    check(u4_ties["att1"]["winner_hist"]["tsmxm_merged"]
          == PIN_V_TSMXM_ATT1, "V att1 tsmxm pin")
    check(u4_ties["att1"]["n"] == PIN_V_ATT1, "V att1 pin")
    check(u1_menus["wk"]["total"] == PIN_V_DDWK_MENU,
          "V ddwk menu pin")
    check(r_floors["xc13"] == PIN_V_FLOOR, "V floor pin")
    check(PIN_Q_TOT["tsmxm_merged"] == PIN_V_TSMXM_SINGLE,
          "V tsmxm single pin")
    K_GRID_V = K_GRID_M          # [1, 2, 4, 8, 16, 32]
    XMV = 12                     # tsmxm_merged, c13-local

    # ---- V1: interleave-family tie structure ----
    att12i_hist = {}
    att12i_tt = {t: {} for t in tt_cnt}
    mask_hist = {}
    same_sign = 0
    cross_sign = 0
    kspan_hist = {}
    n_not_full = 0
    for fd in range(N_FOLDS):
        for rec, _fv in u_pairs_by_fold[fd]:
            c13 = rec[11]
            m12 = min(c13[j] for j in range(12))
            winners = [j for j in range(12)
                       if c13[j] == m12]
            att = len(winners)
            att12i_hist[att] = att12i_hist.get(att, 0) + 1
            t = rec[1]
            d = att12i_tt[t]
            d[att] = d.get(att, 0) + 1
            if att < 12:
                n_not_full += 1
                mask_hist[repr(tuple(winners))] = \
                    mask_hist.get(repr(tuple(winners)), 0) + 1
                signs = set(0 if j < 6 else 1 for j in winners)
                if len(signs) == 1:
                    same_sign += 1
                else:
                    cross_sign += 1
                ks = [K_GRID_V[j % 6] for j in winners]
                span = max(ks) - min(ks)
                kspan_hist[span] = kspan_hist.get(span, 0) + 1
    check(sum(att12i_hist.values()) == n_R, "V1 count pin")
    check(n_not_full == same_sign + cross_sign,
          "V1 sign split pin")
    check(att12i_hist.get(12, 0) + n_not_full == n_R,
          "V1 full-tie pin")
    # the fully-tied interleave pairs include every pair whose
    # 13-variant att was 12 or 13 (tsmxm strictly worse or
    # equal): att12i = 12 whenever tsmxm >= m12, which is
    # always true (tsmxm is never strictly better than the
    # interleave family minimum on a tie) -- instead pin the
    # complement: att12i < 12 pairs all have tsmxm > m12
    v1_mask_rows = sorted(mask_hist.items(),
                          key=lambda rr: (-rr[1], rr[0]))
    v1 = {
        "att12i_hist": {str(k): v
                        for k, v in sorted(att12i_hist.items())},
        "att12i_by_tt": {t: {str(k): v for k, v
                             in sorted(d.items())}
                         for t, d in att12i_tt.items()},
        "n_not_full_tie": n_not_full,
        "same_sign_winners": same_sign,
        "cross_sign_winners": cross_sign,
        "kspan_hist": {str(k): v
                       for k, v in sorted(kspan_hist.items())},
        "mask_top20": [{"winners": k, "n": v}
                        for k, v in v1_mask_rows[:20]],
        "n_masks": len(mask_hist),
    }

    # ---- V2: tsmxm polarization contrast ----
    def feat7(rec):
        return (rec[2], rec[3], rec[4], rec[5], rec[6],
                rec[7], rec[8])

    pops = {"tsmxm_unique_winner": {"n": 0, "tt": {},
                                    "fsum": [0] * 7,
                                    "margin": {}},
            "inter_unique_winner": {"n": 0, "tt": {},
                                    "fsum": [0] * 7,
                                    "margin": {}},
            "tsmxm_unique_loser": {"n": 0, "tt": {},
                                   "fsum": [0] * 7,
                                   "margin": {}}}
    for fd in range(N_FOLDS):
        for rec, _fv in u_pairs_by_fold[fd]:
            c13 = rec[11]
            b = min(c13)
            att = sum(1 for x in c13 if x == b)
            if att != 1:
                if att == 12 and c13[XMV] > b:
                    pop = pops["tsmxm_unique_loser"]
                    pop["n"] += 1
                    pop["tt"][rec[1]] = \
                        pop["tt"].get(rec[1], 0) + 1
                    f = feat7(rec)
                    for i in range(7):
                        pop["fsum"][i] += f[i]
                    g = c13[XMV] - b
                    pop["margin"][g] = \
                        pop["margin"].get(g, 0) + 1
                continue
            w = c13.index(b)
            if w == XMV:
                pop = pops["tsmxm_unique_winner"]
                margin = min(c13[j] for j in range(12)) - b
            else:
                pop = pops["inter_unique_winner"]
                margin = c13[XMV] - b
            pop["n"] += 1
            pop["tt"][rec[1]] = pop["tt"].get(rec[1], 0) + 1
            f = feat7(rec)
            for i in range(7):
                pop["fsum"][i] += f[i]
            pop["margin"][margin] = \
                pop["margin"].get(margin, 0) + 1
    check(pops["tsmxm_unique_winner"]["n"]
          == PIN_V_TSMXM_ATT1, "V2 tsmxm winner pin")
    check(pops["inter_unique_winner"]["n"]
          == PIN_V_ATT1 - PIN_V_TSMXM_ATT1,
          "V2 inter winner pin")
    check(pops["tsmxm_unique_loser"]["n"]
          == PIN_V_TSMXM_ATT12, "V2 tsmxm loser pin")
    v2 = {}
    for name, pop in pops.items():
        n_p = pop["n"]
        check(n_p > 0, "V2 pop nonempty %s" % name)
        check(sum(pop["tt"].values()) == n_p,
              "V2 tt pin %s" % name)
        check(sum(pop["margin"].values()) == n_p,
              "V2 margin pin %s" % name)
        mk = sorted(pop["margin"])
        msum = sum(g * c_ for g, c_
                   in pop["margin"].items())
        v2[name] = {
            "n": n_p,
            "by_tt": dict(sorted(pop["tt"].items())),
            "feat_means": [frac_str(F(pop["fsum"][i], n_p))
                           for i in range(7)],
            "margin_hist": {str(g): pop["margin"][g]
                            for g in mk},
            "margin_min": mk[0],
            "margin_max": mk[-1],
            "margin_mean": frac_str(F(msum, n_p)),
        }

    # ---- V3: greedy variant-inclusion chains ----
    # menu chain on the published (dm2,d2,wk) groups
    # (u_tabs["wk"]: key ((dm2,d2), wk) -> 13 sums)
    wk_groups = list(u_tabs["wk"].values())
    check(len(wk_groups) == u1_menus["wk"]["n_groups"],
          "V3 group count pin")

    def menu_over(subset):
        tot = 0
        for sums in wk_groups:
            tot += min(sums[j] for j in subset)
        return tot

    def floor_over(subset):
        tot = 0
        for fd in range(N_FOLDS):
            for rec, _fv in u_pairs_by_fold[fd]:
                tot += min(rec[11][j] for j in subset)
        return tot

    check(menu_over([XMV]) == PIN_V_TSMXM_SINGLE,
          "V3 tsmxm single menu pin")
    check(menu_over(list(range(13))) == PIN_V_DDWK_MENU,
          "V3 all13 menu pin")
    check(floor_over(list(range(13))) == PIN_V_FLOOR,
          "V3 all13 floor pin")
    check(floor_over([XMV]) == PIN_V_TSMXM_SINGLE,
          "V3 tsmxm single floor pin")

    def greedy_chain(chain_fn, base_fn):
        order = []
        subset = []
        remaining = list(range(13))
        # first pick: best single variant
        best_j = min(remaining,
                     key=lambda j: (base_fn([j]), j))
        order.append(best_j)
        subset.append(best_j)
        remaining.remove(best_j)
        steps = [{"added": VARS47[34 + best_j],
                  "size": 1,
                  "total": base_fn(subset)}]
        while remaining:
            best_j = None
            best_tot = None
            for j in remaining:
                tot = chain_fn(subset + [j])
                if (best_tot is None or tot < best_tot
                        or (tot == best_tot and j < best_j)):
                    best_tot = tot
                    best_j = j
            order.append(best_j)
            subset.append(best_j)
            remaining.remove(best_j)
            steps.append({"added": VARS47[34 + best_j],
                          "size": len(subset),
                          "total": best_tot})
        return order, steps

    menu_order, menu_steps = greedy_chain(menu_over, menu_over)
    floor_order, floor_steps = greedy_chain(floor_over,
                                            floor_over)
    prev = None
    for st in menu_steps:
        check(prev is None or st["total"] <= prev,
              "V3 menu chain monotone")
        prev = st["total"]
    prev = None
    for st in floor_steps:
        check(prev is None or st["total"] <= prev,
              "V3 floor chain monotone")
        prev = st["total"]
    check(menu_steps[-1]["total"] == PIN_V_DDWK_MENU,
          "V3 menu endpoint pin")
    check(floor_steps[-1]["total"] == PIN_V_FLOOR,
          "V3 floor endpoint pin")
    v3 = {
        "menu_chain": {"order":
                       [VARS47[34 + j] for j in menu_order],
                       "steps": menu_steps},
        "floor_chain": {"order":
                        [VARS47[34 + j] for j in floor_order],
                        "steps": floor_steps},
    }

    part_v = {
        "design": ("KTIE: V1 interleave-family tie structure "
                   "(att12i histogram, winner masks, sign "
                   "split, k-span), V2 tsmxm polarization "
                   "contrast (three populations with exact "
                   "feature means and margin/gap histograms), "
                   "V3 greedy variant-inclusion chains on the "
                   "(dm2,d2,wk) menu and the per-pair floor; "
                   "all computed from the part T per-pair "
                   "records"),
        "records": n_R,
        "pins": {"att12_tsmxm": PIN_V_TSMXM_ATT12,
                 "att1_tsmxm": PIN_V_TSMXM_ATT1,
                 "att1": PIN_V_ATT1,
                 "ddwk_menu": PIN_V_DDWK_MENU,
                 "floor": PIN_V_FLOOR,
                 "tsmxm_single": PIN_V_TSMXM_SINGLE},
        "v1_interleave_ties": v1,
        "v2_polarization": v2,
        "v3_greedy_chains": v3,
    }

    # ---- part W: TWOCV (K2417) - variant-subset menus and
    # floors on the (dm2,d2,wk) key with the verbatim
    # position 5-fold CV, plus the out-of-sample
    # implementation-order curves (train-greedy and
    # published-fixed-order); measures K2416 next-task (b) ----
    PIN_W_ALL13_MENU = 490182
    PIN_W_ALL13_CV = 499847
    PIN_W_TSMXM_SINGLE = 523462
    PIN_W_M2_MENU = 493333
    PIN_W_M3_MENU = 491926
    PIN_W_FLOOR = 440234
    PIN_W_F2_FLOOR = 464068
    PIN_W_F3_FLOOR = 449854
    check(u1_menus["wk"]["cv_menu"] == PIN_W_ALL13_CV,
          "W all13 cv pin")
    check(u1_menus["wk"]["total"] == PIN_W_ALL13_MENU,
          "W all13 menu pin")
    check(u_cv_single == PIN_W_TSMXM_SINGLE,
          "W cv single pin")
    check(menu_steps[1]["total"] == PIN_W_M2_MENU,
          "W menu step2 pin")
    check(menu_steps[2]["total"] == PIN_W_M3_MENU,
          "W menu step3 pin")
    check(floor_steps[1]["total"] == PIN_W_F2_FLOOR,
          "W floor step2 pin")
    check(floor_steps[2]["total"] == PIN_W_F3_FLOOR,
          "W floor step3 pin")

    wk_tab = u_tabs["wk"]
    wk_ftabs = u_fold_tabs["wk"]
    all_keys_w = sorted(wk_tab.keys(), key=repr)
    check(len(wk_tab) == u1_menus["wk"]["n_groups"],
          "W group count pin")
    check(len(wk_tab) == u1_menus["wk"]["n_groups"]
          and all_keys_w == sorted(wk_tab.keys(), key=repr),
          "W key order pin")

    # c13-local indices: 0..5 = tsmixc_neg 1,2,4,8,16,32;
    # 6..11 = tsmixc_pos 1,2,4,8,16,32; 12 = tsmxm_merged
    W_SUBSETS = (
        ("tsmxm", [XMV]),
        ("tsmxm_pos2", [XMV, 7]),
        ("tsmxm_pos16", [XMV, 10]),
        ("tsmxm_pos2_pos4", [XMV, 7, 8]),
        ("tsmxm_pos2_pos16", [XMV, 7, 10]),
        ("tsmxm_pos16_neg32", [XMV, 10, 5]),
        ("tsmxm_pos2_pos4_neg1", [XMV, 7, 8, 0]),
        ("all13", list(range(13))),
    )

    def w_cv(subset):
        cv = 0
        empty = 0
        for fd in range(N_FOLDS):
            for key in all_keys_w:
                te = wk_ftabs[fd].get(key)
                if te is None:
                    continue
                tr = [0] * 13
                for g in range(N_FOLDS):
                    if g == fd:
                        continue
                    e = wk_ftabs[g].get(key)
                    if e is not None:
                        for j in range(13):
                            tr[j] += e[j]
                if not any(tr[j] for j in subset):
                    empty += 1
                pick = min(subset, key=lambda j: (tr[j], j))
                cv += te[pick]
        return cv, empty

    w1 = {}
    for name, subset in W_SUBSETS:
        tot = menu_over(subset)
        cv, empty = w_cv(subset)
        check(tot >= PIN_W_FLOOR, "W1 menu >= floor %s" % name)
        check(cv >= PIN_W_FLOOR, "W1 cv >= floor %s" % name)
        w1[name] = {
            "variants": [VARS47[34 + j] for j in subset],
            "menu": tot,
            "cv_menu": cv,
            "menu_inflation": cv - tot,
            "empty_train_groups": empty,
        }
    check(w1["tsmxm"]["menu"] == PIN_W_TSMXM_SINGLE,
          "W1 single menu pin")
    check(w1["all13"]["menu"] == PIN_W_ALL13_MENU,
          "W1 all13 menu pin")
    check(w1["all13"]["cv_menu"] == PIN_W_ALL13_CV,
          "W1 all13 cv pin")
    check(w1["tsmxm_pos2"]["menu"] == PIN_W_M2_MENU,
          "W1 m2 menu pin")
    check(w1["tsmxm_pos2_pos4"]["menu"] == PIN_W_M3_MENU,
          "W1 m3 menu pin")
    W_CHAIN_A = ("tsmxm", "tsmxm_pos2", "tsmxm_pos2_pos4",
                 "tsmxm_pos2_pos4_neg1", "all13")
    W_CHAIN_B = ("tsmxm", "tsmxm_pos16",
                 "tsmxm_pos16_neg32", "all13")
    W_CHAIN_C = ("tsmxm", "tsmxm_pos2", "tsmxm_pos2_pos16",
                 "all13")
    for chain in (W_CHAIN_A, W_CHAIN_B, W_CHAIN_C):
        for a, b in zip(chain, chain[1:]):
            check(w1[b]["menu"] <= w1[a]["menu"],
                  "W1 menu chain monotone %s->%s" % (a, b))

    w2 = {}
    for name, subset in W_SUBSETS:
        fl = floor_over(subset)
        check(fl >= PIN_W_FLOOR, "W2 floor >= all13 %s" % name)
        w2[name] = {
            "floor": fl,
            "headroom_vs_single": fl - PIN_W_TSMXM_SINGLE,
            "recovery_of_headroom":
                PIN_W_TSMXM_SINGLE - fl,
        }
    check(w2["all13"]["floor"] == PIN_W_FLOOR,
          "W2 all13 floor pin")
    check(w2["tsmxm_pos16"]["floor"] == PIN_W_F2_FLOOR,
          "W2 pos16 floor pin")
    check(w2["tsmxm_pos16_neg32"]["floor"] == PIN_W_F3_FLOOR,
          "W2 pos16neg32 floor pin")
    for chain in (W_CHAIN_A, W_CHAIN_B, W_CHAIN_C):
        for a, b in zip(chain, chain[1:]):
            check(w2[b]["floor"] <= w2[a]["floor"],
                  "W2 floor chain monotone %s->%s" % (a, b))

    def w_train_tab(fd):
        tab = {}
        for g in range(N_FOLDS):
            if g == fd:
                continue
            for key, e in wk_ftabs[g].items():
                t = tab.get(key)
                if t is None:
                    t = [0] * 13
                    tab[key] = t
                for j in range(13):
                    t[j] += e[j]
        return tab

    def w_tab_menu(tab, subset):
        tot = 0
        for sums in tab.values():
            tot += min(sums[j] for j in subset)
        return tot

    def w_greedy_order(tab):
        order = []
        subset = []
        remaining = list(range(13))
        best_j = min(remaining,
                     key=lambda j: (w_tab_menu(tab, [j]), j))
        order.append(best_j)
        subset.append(best_j)
        remaining.remove(best_j)
        while remaining:
            best_j = None
            best_tot = None
            for j in remaining:
                tot = w_tab_menu(tab, subset + [j])
                if (best_tot is None or tot < best_tot
                        or (tot == best_tot and j < best_j)):
                    best_tot = tot
                    best_j = j
            order.append(best_j)
            subset.append(best_j)
            remaining.remove(best_j)
        return order

    def w_ois(order_fn):
        curves = [0] * 13
        fold_orders = []
        for fd in range(N_FOLDS):
            tr_tab = w_train_tab(fd)
            te_tab = wk_ftabs[fd]
            order = order_fn(tr_tab)
            fold_orders.append(
                [VARS47[34 + j] for j in order])
            subset = []
            for k, j in enumerate(order):
                subset.append(j)
                tot = 0
                for key, te in te_tab.items():
                    tr = tr_tab.get(key)
                    if tr is None:
                        pick = min(subset)
                    else:
                        pick = min(subset,
                                   key=lambda jj: (tr[jj], jj))
                    tot += te[pick]
                curves[k] += tot
        return fold_orders, curves

    fold_orders_g, curves_g = w_ois(w_greedy_order)
    fold_orders_f, curves_f = w_ois(
        lambda tr_tab: list(menu_order))
    check(curves_g[0] == u_cv_single, "W3 size1 pin")
    check(curves_g[12] == PIN_W_ALL13_CV, "W3 size13 pin")
    check(curves_f[0] == PIN_W_TSMXM_SINGLE, "W4 size1 pin")
    check(curves_f[12] == PIN_W_ALL13_CV, "W4 size13 pin")
    check(len(fold_orders_g) == N_FOLDS, "W3 fold count pin")

    part_w = {
        "design": ("TWOCV: W1 variant-subset menus on the "
                   "(dm2,d2,wk) key with the verbatim position "
                   "5-fold CV (subset-restricted train argmin, "
                   "empty-train first-index convention), W2 the "
                   "per-pair floors of the same subsets, W3 the "
                   "out-of-sample train-greedy implementation-"
                   "order curve, W4 the same curve under the "
                   "published in-sample greedy order; computed "
                   "from the part T per-pair records and the "
                   "part U fold tables"),
        "records": n_R,
        "pins": {
            "all13_menu": PIN_W_ALL13_MENU,
            "all13_cv": PIN_W_ALL13_CV,
            "tsmxm_single": PIN_W_TSMXM_SINGLE,
            "m2_menu": PIN_W_M2_MENU,
            "m3_menu": PIN_W_M3_MENU,
            "floor": PIN_W_FLOOR,
            "f2_floor": PIN_W_F2_FLOOR,
            "f3_floor": PIN_W_F3_FLOOR,
        },
        "w1_subset_menus": w1,
        "w2_subset_floors": w2,
        "w3_oos_greedy": {"fold_orders": fold_orders_g,
                          "curve": curves_g},
        "w4_oos_fixed": {
            "order": [VARS47[34 + j] for j in menu_order],
            "curve": curves_f},
    }

    # ---- part X: TWOFOLD (K2418) - fold stability of the
    # out-of-sample coordinator-table ordering published in
    # K2417; measures K2417 next-task (a) ----
    PIN_X_W4_CURVE = [523462, 502455, 500520, 499734,
                      499111, 499432, 499866, 499861,
                      499726, 499748, 499815, 499862,
                      499847]
    check(curves_f == PIN_X_W4_CURVE, "X W4 curve pin")
    check(len(t_records) == n_R, "X record count pin")
    for rec in t_records:
        if len(rec) != 13:
            check(False, "X record arity pin")
            break
    else:
        check(True, "X record arity pin")
    check(sum(1 for rec in t_records
              if rec[0] != rec[12] % N_FOLDS) == 0,
          "X fold arity pin")

    # X1: per-fold decomposition of the published W4 curve
    x1_rows = []
    for fd in range(N_FOLDS):
        tr_tab = w_train_tab(fd)
        te_tab = wk_ftabs[fd]
        row = [0] * 13
        subset = []
        for k, j in enumerate(menu_order):
            subset.append(j)
            tot = 0
            for key, te in te_tab.items():
                tr = tr_tab.get(key)
                if tr is None:
                    pick = min(subset)
                else:
                    pick = min(subset,
                               key=lambda jj: (tr[jj], jj))
                tot += te[pick]
            row[k] = tot
        x1_rows.append(row)
    for k in range(13):
        check(sum(x1_rows[fd][k] for fd in range(N_FOLDS))
              == PIN_X_W4_CURVE[k], "X1 row sum pin %d" % k)
    x1 = {
        "w4_curve_per_fold": x1_rows,
        "size5_minus_size13_per_fold":
            [x1_rows[fd][4] - x1_rows[fd][12]
             for fd in range(N_FOLDS)],
    }

    # X2: K-fold sweep, fold = pos_idx % K
    def x_fold_tables(K):
        ftabs = [{} for _ in range(K)]
        for rec in t_records:
            fd = rec[12] % K
            key = ((rec[2], rec[3]), rec[5])
            e = ftabs[fd].get(key)
            if e is None:
                e = [0] * 13
                ftabs[fd][key] = e
            c13 = rec[11]
            for j in range(13):
                e[j] += c13[j]
        return ftabs

    def x_train_tab(ftabs, K, fd):
        tr_tab = {}
        for g in range(K):
            if g == fd:
                continue
            for key, e in ftabs[g].items():
                t = tr_tab.get(key)
                if t is None:
                    t = [0] * 13
                    tr_tab[key] = t
                for jj in range(13):
                    t[jj] += e[jj]
        return tr_tab

    def x_fixed_curve(ftabs, K):
        tr_tabs = [x_train_tab(ftabs, K, fd)
                   for fd in range(K)]
        empty_cells = 0
        for fd in range(K):
            for key in ftabs[fd]:
                if key not in tr_tabs[fd]:
                    empty_cells += 1
        curves = [0] * 13
        subset = []
        for k, j in enumerate(menu_order):
            subset.append(j)
            for fd in range(K):
                tot = 0
                for key, te in ftabs[fd].items():
                    tr = tr_tabs[fd].get(key)
                    if tr is None:
                        pick = min(subset)
                    else:
                        pick = min(subset,
                                   key=lambda jj: (tr[jj],
                                                   jj))
                    tot += te[pick]
                curves[k] += tot
        return curves, empty_cells

    X_KFOLDS = (3, 5, 7, 10)
    x2 = {}
    for K in X_KFOLDS:
        ftabs = x_fold_tables(K)
        if K == N_FOLDS:
            same = True
            for fd in range(K):
                if (sorted(ftabs[fd].keys(), key=repr)
                        != sorted(wk_ftabs[fd].keys(),
                                  key=repr)):
                    same = False
                else:
                    for key in ftabs[fd]:
                        if (list(ftabs[fd][key])
                                != list(wk_ftabs[fd][key])):
                            same = False
                            break
                if not same:
                    break
            check(same, "X2 K=5 table rebuild pin")
        merged = {}
        for fd in range(K):
            for key, e in ftabs[fd].items():
                t = merged.get(key)
                if t is None:
                    t = [0] * 13
                    merged[key] = t
                for jj in range(13):
                    t[jj] += e[jj]
        same = (sorted(merged.keys(), key=repr)
                == sorted(wk_tab.keys(), key=repr))
        if same:
            for key in merged:
                if list(merged[key]) != list(wk_tab[key]):
                    same = False
                    break
        check(same, "X2 merged table pin K=%d" % K)
        curves, empty_cells = x_fixed_curve(ftabs, K)
        for k in range(13):
            check(curves[k] >= PIN_W_FLOOR,
                  "X2 curve >= floor K=%d size %d" % (K, k))
        if K == N_FOLDS:
            check(curves == PIN_X_W4_CURVE,
                  "X2 K=5 curve pin")
            check(empty_cells == 59,
                  "X2 K=5 empty cells pin")
        x2[str(K)] = {
            "curve": curves,
            "empty_train_cells": empty_cells,
            "n_fold_keys": [len(ftabs[fd]) for fd in range(K)],
        }

    # X3: leave-two-out on the published 5-fold tables
    # (test = 2 folds, train = 3, all 10 splits; each pair
    # appears in exactly 4 of the 10 test splits, but the
    # per-key pick can differ per split, so the raw sum is
    # NOT a multiple of any per-pair-scale curve; the
    # per-split curves are reported individually and the
    # ordering statistics are summarized)
    l2o_curves = []
    l2o_floors = []
    for t1, t2 in combinations(range(N_FOLDS), 2):
        te_tab = {}
        for key in (set(wk_ftabs[t1].keys())
                    | set(wk_ftabs[t2].keys())):
            e = [0] * 13
            for src in (t1, t2):
                s = wk_ftabs[src].get(key)
                if s is not None:
                    for j in range(13):
                        e[j] += s[j]
            te_tab[key] = e
        tr_tab = {}
        for g in range(N_FOLDS):
            if g in (t1, t2):
                continue
            for key, e in wk_ftabs[g].items():
                t = tr_tab.get(key)
                if t is None:
                    t = [0] * 13
                    tr_tab[key] = t
                for jj in range(13):
                    t[jj] += e[jj]
        curve = [0] * 13
        subset = []
        for k, j in enumerate(menu_order):
            subset.append(j)
            tot = 0
            for key, te in te_tab.items():
                tr = tr_tab.get(key)
                if tr is None:
                    pick = min(subset)
                else:
                    pick = min(subset,
                               key=lambda jj: (tr[jj], jj))
                tot += te[pick]
            curve[k] = tot
        floor_split = 0
        for key, te in te_tab.items():
            floor_split += min(te)
        l2o_curves.append(curve)
        l2o_floors.append(floor_split)
    check(len(l2o_curves) == 10, "X3 split count pin")
    check(sum(l2o_floors) >= 4 * PIN_W_FLOOR,
          "X3 split floor sum pin")
    for si in range(10):
        for k in range(13):
            check(l2o_curves[si][k] >= l2o_floors[si],
                  "X3 curve >= split floor split %d size %d"
                  % (si, k))
    x3 = {
        "n_splits": 10,
        "test_pairs": [list(tp)
                       for tp in combinations(range(N_FOLDS),
                                              2)],
        "split_floors": l2o_floors,
        "curves": l2o_curves,
        "argmin_size_per_split":
            [min(range(13),
                 key=lambda k: (cv[k], k))
             for cv in l2o_curves],
        "n_splits_size5_lt_size13":
            sum(1 for cv in l2o_curves if cv[4] < cv[12]),
        "n_splits_size5_lt_size4":
            sum(1 for cv in l2o_curves if cv[4] < cv[3]),
        "n_splits_size4_lt_size13":
            sum(1 for cv in l2o_curves if cv[3] < cv[12]),
        "n_splits_size2_lt_size13":
            sum(1 for cv in l2o_curves if cv[1] < cv[12]),
    }

    part_x = {
        "design": ("TWOFOLD: X1 per-fold decomposition of "
                   "the published W4 fixed-order curve, X2 "
                   "K-fold sweep (fold = pos_idx % K, K in "
                   "{3,5,7,10}) of the same published-order "
                   "OOS curve on the (dm2,d2,wk) key, X3 "
                   "leave-two-out split-granularity contrast "
                   "on the published 5-fold tables (per-split "
                   "curves); the K=5 rebuild is pinned to "
                   "the published fold tables and curve"),
        "records": n_R,
        "pins": {"w4_curve": PIN_X_W4_CURVE},
        "x1_w4_per_fold": x1,
        "x2_kfold_sweep": x2,
        "x3_leave_two_out": x3,
    }

    # ---- part Y: K7MECH (K2419) - the mechanism of the
    # K=7 reversal in the K2418 fold sweep; measures
    # K2418 next-task (a) ----
    PIN_X2_K5 = [523462, 502455, 500520, 499734, 499111,
                 499432, 499866, 499861, 499726, 499748,
                 499815, 499862, 499847]
    PIN_X2_K3 = [523462, 502529, 500843, 500448, 500099,
                 500906, 500994, 500734, 500715, 500774,
                 500878, 500824, 500884]
    PIN_X2_K7 = [523462, 502819, 501468, 501420, 500481,
                 500666, 500469, 500407, 500342, 500435,
                 500401, 500469, 500437]
    PIN_X2_K10 = [523462, 502523, 500973, 500394, 499520,
                  499773, 499691, 499754, 499658, 499635,
                  499595, 499599, 499567]
    check(x2["3"]["curve"] == PIN_X2_K3, "Y K3 pin")
    check(x2["5"]["curve"] == PIN_X2_K5, "Y K5 pin")
    check(x2["7"]["curve"] == PIN_X2_K7, "Y K7 pin")
    check(x2["10"]["curve"] == PIN_X2_K10, "Y K10 pin")

    SUB5 = list(menu_order[:5])
    SUB9 = list(menu_order[:9])
    SUB13 = list(menu_order)
    check(SUB5 == [XMV, 7, 8, 0, 4], "Y subset5 pin")
    check(SUB9 == [XMV, 7, 8, 0, 4, 11, 6, 9, 5],
          "Y subset9 pin")

    def y_pick(tr, subset):
        if tr is None:
            return min(subset)
        return min(subset, key=lambda jj: (tr[jj], jj))

    y1 = {}
    y2 = {}
    for K in X_KFOLDS:
        ftabs = x_fold_tables(K)
        per_fold = []
        for fd in range(K):
            tr_tab = x_train_tab(ftabs, K, fd)
            row = [0] * 13
            subset = []
            for k, j in enumerate(menu_order):
                subset.append(j)
                tot = 0
                for key, te in ftabs[fd].items():
                    pick = y_pick(tr_tab.get(key), subset)
                    tot += te[pick]
                row[k] = tot
            per_fold.append(row)
        for k in range(13):
            check(sum(per_fold[fd][k] for fd in range(K))
                  == x2[str(K)]["curve"][k],
                  "Y1 per-fold sum pin K=%d size %d"
                  % (K, k))
        y1[str(K)] = {
            "per_fold_curve": per_fold,
            "size5_minus_size9_per_fold":
                [per_fold[fd][4] - per_fold[fd][8]
                 for fd in range(K)],
            "size5_minus_size13_per_fold":
                [per_fold[fd][4] - per_fold[fd][12]
                 for fd in range(K)],
        }
        # Y2: key-level pick-change flows
        stats = {"59": [0, 0, 0, 0, 0, {}],
                 "5_13": [0, 0, 0, 0, 0, {}]}
        for fd in range(K):
            tr_tab = x_train_tab(ftabs, K, fd)
            for key, te in ftabs[fd].items():
                tr = tr_tab.get(key)
                p5 = y_pick(tr, SUB5)
                p9 = y_pick(tr, SUB9)
                p13 = y_pick(tr, SUB13)
                for tag, pa, pb in (("59", p5, p9),
                                    ("5_13", p5, p13)):
                    d = te[pa] - te[pb]
                    st = stats[tag]
                    if d > 0:
                        st[0] += 1
                        st[3] += d
                        nm = VARS47[34 + pb]
                        st[5][nm] = st[5].get(nm, 0) + 1
                    elif d < 0:
                        st[1] += 1
                        st[4] += -d
                    else:
                        st[2] += 1
        n_keys = sum(len(ftabs[fd]) for fd in range(K))
        for tag, (nb, nw, ns, sg, sl, hist) in stats.items():
            check(nb + nw + ns == n_keys,
                  "Y2 key count pin K=%d %s" % (K, tag))
        check(stats["59"][3] - stats["59"][4]
              == x2[str(K)]["curve"][4]
              - x2[str(K)]["curve"][8],
              "Y2 flow pin K=%d 59" % K)
        check(stats["5_13"][3] - stats["5_13"][4]
              == x2[str(K)]["curve"][4]
              - x2[str(K)]["curve"][12],
              "Y2 flow pin K=%d 5_13" % K)
        y2[str(K)] = {
            "flow_5_to_9": {
                "n_better": stats["59"][0],
                "n_worse": stats["59"][1],
                "n_unchanged": stats["59"][2],
                "gross_gain": stats["59"][3],
                "gross_loss": stats["59"][4],
                "new_pick_hist":
                    dict(sorted(stats["59"][5].items())),
            },
            "flow_5_to_13": {
                "n_better": stats["5_13"][0],
                "n_worse": stats["5_13"][1],
                "n_unchanged": stats["5_13"][2],
                "gross_gain": stats["5_13"][3],
                "gross_loss": stats["5_13"][4],
                "new_pick_hist":
                    dict(sorted(stats["5_13"][5].items())),
            },
        }

    part_y = {
        "design": ("K7MECH: Y1 per-fold decomposition of "
                   "the published-order OOS curve for every "
                   "K in {3,5,7,10}, Y2 key-level pick-"
                   "change flows between the size-5 prefix "
                   "and the size-9 prefix and between the "
                   "size-5 prefix and all 13, per K, with "
                   "gross gain/loss sums pinned to the "
                   "published K2418 X2 curve differences"),
        "records": n_R,
        "pins": {"x2_k3": PIN_X2_K3, "x2_k5": PIN_X2_K5,
                 "x2_k7": PIN_X2_K7, "x2_k10": PIN_X2_K10},
        "y1_per_fold": y1,
        "y2_pick_change_flows": y2,
    }

    # ---- part Z: MASKGEO (K2420) - geometric character-
    # ization of the 56 interleave winner masks; measures
    # K2416 next-task (a) ----
    PIN_Z_NNF = 23233
    PIN_Z_SAME = 19695
    PIN_Z_CROSS = 3538
    PIN_Z_NMASK = 56
    check(n_not_full == PIN_Z_NNF, "Z not-full pin")
    check(same_sign == PIN_Z_SAME, "Z same pin")
    check(cross_sign == PIN_Z_CROSS, "Z cross pin")
    check(v1["n_masks"] == PIN_Z_NMASK, "Z mask count pin")

    Z_FEATS = ("dm2", "d2", "g", "wk", "bk", "nbd")
    Z_FPOS = (2, 3, 4, 5, 6, 7)

    def z_new_row(sign):
        return {"n": 0, "sign": sign, "tt": {},
                "fsum": [0] * 6}

    z_rows = {}
    z_d2_all = []
    z_wk_all = []
    z_pop = {"same": z_new_row("same"),
             "cross": z_new_row("cross")}
    for fd in range(N_FOLDS):
        for rec, _fv in u_pairs_by_fold[fd]:
            c13 = rec[11]
            m12 = min(c13[j] for j in range(12))
            winners = [j for j in range(12)
                       if c13[j] == m12]
            if len(winners) == 12:
                continue
            key = repr(tuple(winners))
            signs = set(0 if j < 6 else 1
                        for j in winners)
            sign = "same" if len(signs) == 1 else "cross"
            row = z_rows.get(key)
            if row is None:
                row = z_new_row(sign)
                z_rows[key] = row
            row["n"] += 1
            t = rec[1]
            row["tt"][t] = row["tt"].get(t, 0) + 1
            for fi, pos in enumerate(Z_FPOS):
                row["fsum"][fi] += rec[pos]
            pop = z_pop[sign]
            pop["n"] += 1
            pop["tt"][t] = pop["tt"].get(t, 0) + 1
            for fi, pos in enumerate(Z_FPOS):
                pop["fsum"][fi] += rec[pos]
            z_d2_all.append(rec[3])
            z_wk_all.append(rec[5])
    check(len(z_rows) == PIN_Z_NMASK, "Z row count pin")
    check(sum(r["n"] for r in z_rows.values())
          == PIN_Z_NNF, "Z row total pin")
    for key, row in z_rows.items():
        check(row["n"] == mask_hist[key],
              "Z mask hist pin %s" % key)
    check(z_pop["same"]["n"] == PIN_Z_SAME,
          "Z pop same pin")
    check(z_pop["cross"]["n"] == PIN_Z_CROSS,
          "Z pop cross pin")
    check(len(z_d2_all) == PIN_Z_NNF, "Z d2 count pin")

    z_d2_all.sort()
    z_wk_all.sort()
    med_d2 = z_d2_all[PIN_Z_NNF // 2]
    med_wk = z_wk_all[PIN_Z_NNF // 2]

    def z_quad(sign):
        q = [[0, 0], [0, 0]]
        for fd in range(N_FOLDS):
            for rec, _fv in u_pairs_by_fold[fd]:
                c13 = rec[11]
                m12 = min(c13[j] for j in range(12))
                winners = [j for j in range(12)
                           if c13[j] == m12]
                if len(winners) == 12:
                    continue
                signs = set(0 if j < 6 else 1
                            for j in winners)
                s = "same" if len(signs) == 1 else "cross"
                if s != sign:
                    continue
                q[0 if rec[3] > med_d2 else 1][
                    0 if rec[5] > med_wk else 1] += 1
        return q

    z2 = {}
    for sign in ("same", "cross"):
        pop = z_pop[sign]
        q = z_quad(sign)
        check(q[0][0] + q[0][1] + q[1][0] + q[1][1]
              == pop["n"], "Z quad sum pin %s" % sign)
        z2[sign] = {
            "n": pop["n"],
            "feat_means":
                [frac_str(F(pop["fsum"][i], pop["n"]))
                 for i in range(6)],
            "tt": dict(sorted(pop["tt"].items())),
            "d2_wk_quadrant":
                {"median_d2": med_d2, "median_wk": med_wk,
                 "hi_d2_hi_wk": q[0][0],
                 "hi_d2_lo_wk": q[0][1],
                 "lo_d2_hi_wk": q[1][0],
                 "lo_d2_lo_wk": q[1][1]},
        }

    z1_rows = []
    for key, row in sorted(z_rows.items(),
                           key=lambda kv: (-kv[1]["n"],
                                           kv[0])):
        z1_rows.append({
            "winners": key,
            "n": row["n"],
            "sign": row["sign"],
            "feat_means":
                [frac_str(F(row["fsum"][i], row["n"]))
                 for i in range(6)],
            "tt": dict(sorted(row["tt"].items())),
        })

    part_z = {
        "design": ("MASKGEO: Z1 per-mask geometry of the 56 "
                   "interleave winner masks (n, sign, exact "
                   "feature means over dm2/d2/g/wk/bk/nbd, "
                   "merged-tt histogram, counts pinned to "
                   "the part V mask histogram), Z2 same-"
                   "sign vs cross-sign population contrast "
                   "with an exact median-quadrant separation "
                   "table on the (d2, wk) plane"),
        "records": n_R,
        "pins": {"not_full": PIN_Z_NNF, "same": PIN_Z_SAME,
                 "cross": PIN_Z_CROSS, "n_masks": PIN_Z_NMASK,
                 "median_d2": med_d2, "median_wk": med_wk},
        "z1_mask_rows": z1_rows,
        "z2_sign_contrast": z2,
    }

    # ---- part AA: POS1SRC (K2423 provisional) - the source
    # of the out-of-sample value of pos_1; measures K2419
    # next-task (a) (= K2422 next-task (a)) ----
    P1 = 6                      # tsmixc_pos_1, c13-local
    P8 = 9                      # tsmixc_pos_8
    N32 = 5                     # tsmixc_neg_32
    P32 = 11                    # tsmixc_pos_32
    check(VARS47[34 + P1] == "tsmixc_pos_1", "AA name pin pos_1")
    check(VARS47[34 + P8] == "tsmixc_pos_8", "AA name pin pos_8")
    check(VARS47[34 + N32] == "tsmixc_neg_32",
          "AA name pin neg_32")
    check(VARS47[34 + P32] == "tsmixc_pos_32",
          "AA name pin pos_32")
    check(menu_order[5] == P32 and menu_order[6] == P1
          and menu_order[7] == P8, "AA published order pin")
    SUB6P = list(SUB5) + [P1]
    SUB6X = list(SUB5) + [P8]
    SUB6N = list(SUB5) + [N32]
    SUB7PX = list(SUB5) + [P1, P8]
    AA_FPOS = (2, 3, 4, 5, 6, 7)   # dm2 d2 g wk bk nbd

    aa1 = {}
    aa2 = {}
    aa3 = {}
    for K in X_KFOLDS:
        ftabs = x_fold_tables(K)
        feats = [dict() for _ in range(K)]
        for rec in t_records:
            fd = rec[12] % K
            key = ((rec[2], rec[3]), rec[5])
            e = feats[fd].get(key)
            if e is None:
                e = {"n": 0, "fsum": [0] * 6, "tt": {}}
                feats[fd][key] = e
            e["n"] += 1
            for fi, pos in enumerate(AA_FPOS):
                e["fsum"][fi] += rec[pos]
            e["tt"][rec[1]] = e["tt"].get(rec[1], 0) + 1
        check(sum(e["n"] for fd in range(K)
                  for e in feats[fd].values()) == n_R,
              "AA feat total pin K=%d" % K)

        tot = {"sub5": 0, "sub5_pos1": 0, "sub5_pos8": 0,
               "sub5_pos32": 0, "sub5_neg32": 0,
               "sub5_pos1_pos8": 0, "pub_size7": 0}
        pop_sw = {"n": 0, "fsum": [0] * 6, "tt": {}}
        pop_st = {"n": 0, "fsum": [0] * 6, "tt": {}}
        n_cells = 0
        n_switch = 0
        n_zero_margin = 0
        sum_tr_margin = 0
        sum_te_delta = 0
        n_te_pos = 0
        n_te_neg = 0
        n_te_zero = 0
        zm_pos = 0
        zm_neg = 0
        zm_zero = 0
        zm_delta = 0
        st_pos = 0
        st_neg = 0
        st_zero = 0
        st_delta = 0
        disp_hist = {}
        n_switch8 = 0
        sum_te_delta8 = 0
        n_switch32 = 0
        sum_te_delta32 = 0
        n_switchn = 0
        n_switchn_zm = 0
        sum_te_deltan = 0
        disp_hist_n = {}
        sw_rows = []
        for fd in range(K):
            tr_tab = x_train_tab(ftabs, K, fd)
            for key, te in ftabs[fd].items():
                tr = tr_tab.get(key)
                p5 = y_pick(tr, SUB5)
                p6 = y_pick(tr, SUB6P)
                p8 = y_pick(tr, SUB6X)
                p32 = y_pick(tr, menu_order[:6])
                tot["sub5"] += te[p5]
                tot["sub5_pos1"] += te[p6]
                tot["sub5_pos8"] += te[p8]
                tot["sub5_pos32"] += te[p32]
                tot["sub5_neg32"] += te[y_pick(tr, SUB6N)]
                tot["pub_size7"] += te[y_pick(tr,
                                             menu_order[:7])]
                tot["sub5_pos1_pos8"] += te[y_pick(tr, SUB7PX)]
                n_cells += 1
                fe = feats[fd][key]
                if p6 == P1:
                    n_switch += 1
                    margin = tr[p5] - tr[P1]
                    delta = te[p5] - te[P1]
                    if margin == 0:
                        n_zero_margin += 1
                    sum_tr_margin += margin
                    sum_te_delta += delta
                    if delta > 0:
                        n_te_pos += 1
                    elif delta < 0:
                        n_te_neg += 1
                    else:
                        n_te_zero += 1
                    if margin == 0:
                        zm_delta += delta
                        if delta > 0:
                            zm_pos += 1
                        elif delta < 0:
                            zm_neg += 1
                        else:
                            zm_zero += 1
                    else:
                        st_delta += delta
                        if delta > 0:
                            st_pos += 1
                        elif delta < 0:
                            st_neg += 1
                        else:
                            st_zero += 1
                    nm = VARS47[34 + p5]
                    disp_hist[nm] = disp_hist.get(nm, 0) + 1
                    pop = pop_sw
                    sw_rows.append({
                        "key": [list(key[0]), key[1]],
                        "fold": fd, "n": fe["n"],
                        "train_margin": margin,
                        "test_delta": delta,
                        "displaced": nm})
                else:
                    pop = pop_st
                pop["n"] += fe["n"]
                for fi in range(6):
                    pop["fsum"][fi] += fe["fsum"][fi]
                for t, c in fe["tt"].items():
                    pop["tt"][t] = pop["tt"].get(t, 0) + c
                if p8 == P8:
                    n_switch8 += 1
                    sum_te_delta8 += te[p5] - te[P8]
                if p32 == P32:
                    n_switch32 += 1
                    sum_te_delta32 += te[p5] - te[P32]
                pn = y_pick(tr, SUB6N)
                if pn == N32:
                    n_switchn += 1
                    nmargin = tr[p5] - tr[N32]
                    if nmargin == 0:
                        n_switchn_zm += 1
                    sum_te_deltan += te[p5] - te[N32]
                    nmn = VARS47[34 + p5]
                    disp_hist_n[nmn] = (disp_hist_n.get(nmn, 0)
                                        + 1)
        cur = x2[str(K)]["curve"]
        check(tot["sub5"] == cur[4], "AA sub5 pin K=%d" % K)
        check(tot["sub5_pos32"] == cur[5], "AA pub6 pin K=%d" % K)
        check(tot["pub_size7"] == cur[6], "AA pub7 pin K=%d" % K)
        check(sum_te_delta == tot["sub5"] - tot["sub5_pos1"],
              "AA flow pin K=%d" % K)
        check(sum_te_delta8 == tot["sub5"] - tot["sub5_pos8"],
              "AA flow8 pin K=%d" % K)
        check(sum_te_delta32 == tot["sub5"] - tot["sub5_pos32"],
              "AA flow32 pin K=%d" % K)
        check(sum_te_deltan == tot["sub5"] - tot["sub5_neg32"],
              "AA flown pin K=%d" % K)
        check(sum(disp_hist_n.values()) == n_switchn,
              "AA displaced-n hist pin K=%d" % K)
        check(sum(disp_hist.values()) == n_switch,
              "AA displaced hist pin K=%d" % K)
        check(pop_sw["n"] + pop_st["n"] == n_R,
              "AA population pin K=%d" % K)
        check(n_te_pos + n_te_neg + n_te_zero == n_switch,
              "AA delta sign pin K=%d" % K)
        check(zm_delta + st_delta == sum_te_delta,
              "AA margin split flow pin K=%d" % K)
        check((zm_pos + zm_neg + zm_zero + st_pos + st_neg
               + st_zero) == n_switch,
              "AA margin split count pin K=%d" % K)
        row1 = dict(tot)
        row1["deltas_vs_sub5"] = {
            "pos1": tot["sub5"] - tot["sub5_pos1"],
            "pos8": tot["sub5"] - tot["sub5_pos8"],
            "pos32": tot["sub5"] - tot["sub5_pos32"],
            "neg32": tot["sub5"] - tot["sub5_neg32"],
            "pos1_pos8": tot["sub5"] - tot["sub5_pos1_pos8"],
            "pub_size7": tot["sub5"] - tot["pub_size7"]}
        aa1[str(K)] = row1
        aa2[str(K)] = {
            "n_cells": n_cells,
            "n_switch_to_pos1": n_switch,
            "n_zero_train_margin": n_zero_margin,
            "sum_train_margin": sum_tr_margin,
            "sum_test_delta": sum_te_delta,
            "test_delta_signs": {
                "gain": n_te_pos, "loss": n_te_neg,
                "zero": n_te_zero},
            "test_delta_signs_zero_margin": {
                "gain": zm_pos, "loss": zm_neg, "zero": zm_zero,
                "sum": zm_delta},
            "test_delta_signs_strict_margin": {
                "gain": st_pos, "loss": st_neg, "zero": st_zero,
                "sum": st_delta},
            "displaced_pick_hist": dict(sorted(disp_hist.items())),
            "n_switch_to_pos8": n_switch8,
            "sum_test_delta_pos8": sum_te_delta8,
            "n_switch_to_pos32": n_switch32,
            "sum_test_delta_pos32": sum_te_delta32,
            "n_switch_to_neg32": n_switchn,
            "n_zero_train_margin_neg32": n_switchn_zm,
            "sum_test_delta_neg32": sum_te_deltan,
            "displaced_pick_hist_neg32":
                dict(sorted(disp_hist_n.items())),
            "top_switch_cells": sorted(
                sw_rows, key=lambda r: (-r["test_delta"],
                                        repr(r["key"])))[:10]}
        aa3[str(K)] = {
            "switch": {"n": pop_sw["n"],
                       "feat_means":
                           ([frac_str(F(pop_sw["fsum"][i],
                                        pop_sw["n"]))
                             for i in range(6)]
                            if pop_sw["n"] else None),
                       "tt": dict(sorted(pop_sw["tt"].items()))},
            "stay": {"n": pop_st["n"],
                     "feat_means":
                         ([frac_str(F(pop_st["fsum"][i],
                                      pop_st["n"]))
                           for i in range(6)]
                          if pop_st["n"] else None),
                     "tt": dict(sorted(pop_st["tt"].items()))}}

    part_aa = {
        "design": ("POS1SRC: AA1 the isolation of pos_1 as "
                   "the sixth implemented variant on the "
                   "published (dm2,d2,wk)-key OOS framework "
                   "(SUB5 prefix vs SUB5+pos_1, SUB5+pos_8, "
                   "SUB5+pos_32 = the published size-6 prefix, "
                   "SUB5+neg_32, SUB5+pos_1+pos_8, and the "
                   "published size-7 prefix; per K in "
                   "{3,5,7,10}, fold = pos_idx % K, a-priori "
                   "disclosed), AA2 the anatomy of the cells "
                   "whose train-argmin pick switches to pos_1 "
                   "(train margin, test delta, displaced pick, "
                   "top cells; flow pinned to the AA1 curve "
                   "difference) with the same counts for "
                   "pos_8, pos_32 and neg_32 (neg_32 with its "
                   "zero-margin count and displaced-pick "
                   "histogram), AA3 the pair-population feature "
                   "contrast between switching and staying "
                   "cells"),
        "records": n_R,
        "pins": {"sub5": "x2 curve[4]", "pub6": "x2 curve[5]",
                 "pub7": "x2 curve[6]"},
        "aa1_isolation": aa1,
        "aa2_switch_anatomy": aa2,
        "aa3_population_contrast": aa3,
    }

    return {"part_o": res, "part_p": part_p, "part_q": part_q,
            "part_r": part_r, "part_s": part_s,
            "part_t": part_t, "part_u": part_u,
            "part_v": part_v, "part_w": part_w,
            "part_x": part_x, "part_y": part_y,
            "part_z": part_z, "part_aa": part_aa}


def main():
    os.makedirs("output", exist_ok=True)
    print("TSMI-POS1SRC measure start", flush=True)
    out = measure_menu()
    res = out["part_o"]
    log = {"part_o": res, "part_p": out["part_p"],
           "part_q": out["part_q"], "part_r": out["part_r"],
           "part_s": out["part_s"], "part_t": out["part_t"],
           "part_u": out["part_u"], "part_v": out["part_v"],
           "part_w": out["part_w"], "part_x": out["part_x"],
           "part_y": out["part_y"], "part_z": out["part_z"],
           "part_aa": out["part_aa"],
           "checks": CHECKS, "failures": len(FAILS)}
    with open("output/xcpos1-log.json", "w",
              encoding="utf-8") as fh:
        json.dump(log, fh, sort_keys=True, indent=1)
        fh.write("\n")
    print("pairs %d unresolved %d none %d"
          % (res["pairs"], res["unresolved"], res["none"]),
          flush=True)
    print("floors: %s" % json.dumps(res["floors"],
                                    sort_keys=True), flush=True)
    print("floor deltas: %s"
          % json.dumps(res["floor_deltas"], sort_keys=True),
          flush=True)
    print("tsmi12 hindsight %d" % res["tsmi12_hindsight"],
          flush=True)
    for gname in ("dm2_bucket", "dm2", "g", "wk", "g_wk"):
        print("menus %s: %s"
              % (gname,
                 json.dumps({fam:
                             res["menus"][gname][fam]["total"]
                             for fam in res["menus"][gname]},
                            sort_keys=True)), flush=True)
    pp = out["part_p"]
    print("fold none: %s" % json.dumps(pp["fold_none"],
                                       sort_keys=True),
          flush=True)
    for gname in ("dm2_bucket", "dm2", "g", "wk", "g_wk"):
        print("cv %s: %s"
              % (gname,
                 json.dumps({fam: {
                     "cv_menu": pp["cv"][gname][fam]["cv_menu"],
                     "cv_single":
                         pp["cv"][gname][fam]["cv_single"],
                     "in_menu":
                         pp["cv"][gname][fam]["in_sample_menu"],
                     "in_single":
                         pp["cv"][gname][fam]["in_sample_single"]}
                     for fam in pp["cv"][gname]},
                    sort_keys=True)), flush=True)
    pq = out["part_q"]
    print("xcert totals: %s"
          % json.dumps(pq["totals"], sort_keys=True), flush=True)
    print("xcert fires: %s"
          % json.dumps({vn: pq["fires"][vn]["total"]
                        for vn in pq["variants"]},
                       sort_keys=True), flush=True)
    print("xcert 739: %s"
          % json.dumps({vn: {
              "baseline": pq["exhausted_739"][vn]["baseline"],
              "xcert": pq["exhausted_739"][vn]["xcert"],
              "saving": pq["exhausted_739"][vn]["saving"]}
              for vn in pq["variants"]},
          sort_keys=True), flush=True)
    pr = out["part_r"]
    print("xcert floors: %s"
          % json.dumps(pr["floors"], sort_keys=True), flush=True)
    print("xcert floor deltas: %s"
          % json.dumps(pr["floor_deltas"], sort_keys=True),
          flush=True)
    print("argmin13: %s"
          % json.dumps(pr["argmin13"], sort_keys=True), flush=True)
    for gname in ("dm2_bucket", "dm2", "g", "wk", "g_wk"):
        print("rmenus %s: %s"
              % (gname,
                 json.dumps({fam:
                             pr["menus"][gname][fam]["total"]
                             for fam in pr["menus"][gname]},
                            sort_keys=True)), flush=True)
    for gname in ("dm2_bucket", "dm2", "g", "wk", "g_wk"):
        print("rcv %s: %s"
              % (gname,
                 json.dumps({fam: {
                     "cv_menu": pr["cv"][gname][fam]["cv_menu"],
                     "cv_single":
                         pr["cv"][gname][fam]["cv_single"],
                     "in_menu":
                         pr["cv"][gname][fam]["in_sample_menu"],
                     "in_single":
                         pr["cv"][gname][fam]["in_sample_single"]}
                     for fam in pr["cv"][gname]},
                    sort_keys=True)), flush=True)
    if FAILS:
        print("XCRES_FAIL checks=%d failures=%d"
              % (CHECKS, len(FAILS)), flush=True)
        for lab in FAILS[:20]:
            print("  " + lab, flush=True)
        sys.exit(1)
    ps = out["part_s"]
    print("xcert floor by tt: %s"
          % json.dumps(ps["floor_by_merged_tt"], sort_keys=True),
          flush=True)
    print("xcert headroom by tt: %s"
          % json.dumps(ps["headroom_by_merged_tt"],
                       sort_keys=True), flush=True)
    print("att13 hist: %s"
          % json.dumps(ps["att13_hist"], sort_keys=True),
          flush=True)
    print("tie13: %d %s"
          % (ps["tie13"],
             json.dumps(ps["tie13_by_merged_tt"], sort_keys=True)),
          flush=True)
    for gname in ("dm2_bucket", "dm2", "g", "wk", "g_wk"):
        rt = ps["residual_tables"][gname]
        print("resid %s: total %d top5 %d groups %d top1 %s"
              % (gname, rt["total_residual"], rt["top5_residual"],
                 rt["n_groups"],
                 json.dumps(rt["groups_top15"][0],
                            sort_keys=True)), flush=True)
    pt = out["part_t"]
    print("T records %d saving %d d2 cells %d (pos %d)"
          % (pt["records"], pt["saving_total"],
             pt["t3"]["n_d2_cells"],
             pt["t3"]["n_positive_cells"]), flush=True)
    print("T1 menus: %s"
          % json.dumps({k: pt["t1_menus"][k]["total"]
                        for k in pt["t1_menus"]},
                       sort_keys=True), flush=True)
    print("T2 ss ratios: %s"
          % json.dumps({k: pt["t2_feature_ss"][k]["ratio"]
                        for k in pt["t2_feature_ss"]},
                       sort_keys=True), flush=True)
    print("T2 by tt: %s"
          % json.dumps({t: {
              "n": pt["t2_by_merged_tt"][t]["n"],
              "saving": pt["t2_by_merged_tt"][t]["saving_sum"],
              "dd_rec": pt["t2_by_merged_tt"][t]["dm2_d2_recovery"],
              "d2_ratio": pt["t2_by_merged_tt"][t]["ss_ratio_d2"]}
              for t in pt["t2_by_merged_tt"]}, sort_keys=True),
          flush=True)
    print("T3 rules: %s"
          % json.dumps({k: pt["t3"]["rules"][k]["total"]
                        for k in pt["t3"]["rules"]},
                       sort_keys=True), flush=True)
    print("T3 topn curve: %s"
          % json.dumps(pt["t3"]["topn_curve"], sort_keys=True),
          flush=True)
    print("T4 cv menus: %s"
          % json.dumps({k: {
              "cv_menu": pt["t4_cv_menus"][k]["cv_menu"],
              "cv_single": pt["t4_cv_menus"][k]["cv_single"],
              "in_menu": pt["t4_cv_menus"][k]["in_sample_menu"]}
              for k in pt["t4_cv_menus"]}, sort_keys=True),
          flush=True)
    print("T4 cv rules: %s" % json.dumps(pt["t4_cv_rules"],
                                         sort_keys=True),
          flush=True)
    pu = out["part_u"]
    print("U1 refined menus: %s"
          % json.dumps({f: {
              "menu": pu["u1_menus"][f]["total"],
              "cv_menu": pu["u1_menus"][f]["cv_menu"]}
              for f in pu["u1_menus"]}, sort_keys=True),
          flush=True)
    print("U2 switch savings (all13/restricted): %s"
          % json.dumps({f: {
              "all13": pu["u2_switches"][f]["all13"]["saving"],
              "restr":
                  pu["u2_switches"][f]["restricted"]["saving"],
              "cv_all13":
                  pu["u2_switches"][f]["all13"]["cv"]["oos_delta"],
              "cv_restr":
                  pu["u2_switches"][f]["restricted"]["cv"]["oos_delta"]}
              for f in pu["u2_switches"]}, sort_keys=True),
          flush=True)
    print("U3 closed anatomy: %s"
          % json.dumps({
              "h_hist": pu["u3_by_tt"]["closed"]["h_hist"],
              "sdd_hist":
                  pu["u3_by_tt"]["closed"]["sdd_hist"],
              "h_pos_pairs":
                  pu["u3_by_tt"]["closed"]["h_pos_pairs"],
              "winner_hp":
                  pu["u3_by_tt"]["closed"]["winner_among_h_pos"]},
              sort_keys=True), flush=True)
    print("U4 att12 worse hist: %s"
          % json.dumps(
              pu["u4_ties"]["att12"]["worse_variant_hist"],
              sort_keys=True), flush=True)
    pv = out["part_v"]
    print("V1 att12i hist: %s"
          % json.dumps(pv["v1_interleave_ties"]["att12i_hist"],
                       sort_keys=True), flush=True)
    print("V1 not-full ties: %d same_sign %d cross_sign %d n_masks %d"
          % (pv["v1_interleave_ties"]["n_not_full_tie"],
             pv["v1_interleave_ties"]["same_sign_winners"],
             pv["v1_interleave_ties"]["cross_sign_winners"],
             pv["v1_interleave_ties"]["n_masks"]), flush=True)
    print("V2 populations: %s"
          % json.dumps({k: {"n": pv["v2_polarization"][k]["n"],
                            "margin_mean":
                                pv["v2_polarization"][k]["margin_mean"]}
                        for k in pv["v2_polarization"]},
                       sort_keys=True), flush=True)
    print("V3 menu chain: %s"
          % json.dumps(pv["v3_greedy_chains"]["menu_chain"]["steps"],
                       sort_keys=True), flush=True)
    print("V3 floor chain: %s"
          % json.dumps(pv["v3_greedy_chains"]["floor_chain"]["steps"],
                       sort_keys=True), flush=True)
    pw = out["part_w"]
    print("W1 subset menus: %s"
          % json.dumps({k: {"menu": pw["w1_subset_menus"][k]["menu"],
                            "cv_menu":
                                pw["w1_subset_menus"][k]["cv_menu"]}
                        for k in pw["w1_subset_menus"]},
                       sort_keys=True), flush=True)
    print("W2 subset floors: %s"
          % json.dumps({k: pw["w2_subset_floors"][k]["floor"]
                        for k in pw["w2_subset_floors"]},
                       sort_keys=True), flush=True)
    print("W3 oos greedy curve: %s"
          % json.dumps(pw["w3_oos_greedy"]["curve"]), flush=True)
    print("W3 oos greedy fold orders: %s"
          % json.dumps(pw["w3_oos_greedy"]["fold_orders"],
                       sort_keys=True), flush=True)
    print("W4 oos fixed curve: %s"
          % json.dumps(pw["w4_oos_fixed"]["curve"]), flush=True)
    px = out["part_x"]
    print("X1 w4 per-fold rows: %s"
          % json.dumps(px["x1_w4_per_fold"]
                       ["w4_curve_per_fold"], sort_keys=True),
          flush=True)
    print("X1 size5-size13 per fold: %s"
          % json.dumps(px["x1_w4_per_fold"]
                       ["size5_minus_size13_per_fold"]),
          flush=True)
    for K in ("3", "5", "7", "10"):
        print("X2 K=%s curve: %s empty=%d keys=%s"
              % (K,
                 json.dumps(px["x2_kfold_sweep"][K]["curve"]),
                 px["x2_kfold_sweep"][K]["empty_train_cells"],
                 json.dumps(px["x2_kfold_sweep"][K]
                            ["n_fold_keys"])), flush=True)
    print("X3 leave-two-out curves: %s"
          % json.dumps(px["x3_leave_two_out"]["curves"]),
          flush=True)
    print("X3 l2o stats: %s"
          % json.dumps({k: px["x3_leave_two_out"][k]
                        for k in ("argmin_size_per_split",
                                  "n_splits_size5_lt_size13",
                                  "n_splits_size5_lt_size4",
                                  "n_splits_size4_lt_size13",
                                  "n_splits_size2_lt_size13")}),
          flush=True)
    py = out["part_y"]
    for K in ("3", "5", "7", "10"):
        print("Y1 K=%s s5-s9 per fold: %s s5-s13 per fold: %s"
              % (K,
                 json.dumps(py["y1_per_fold"][K]
                            ["size5_minus_size9_per_fold"]),
                 json.dumps(py["y1_per_fold"][K]
                            ["size5_minus_size13_per_fold"])),
              flush=True)
        f59 = py["y2_pick_change_flows"][K]["flow_5_to_9"]
        f513 = py["y2_pick_change_flows"][K]["flow_5_to_13"]
        print("Y2 K=%s flow59: better=%d worse=%d same=%d gain=%d loss=%d hist=%s"
              % (K, f59["n_better"], f59["n_worse"],
                 f59["n_unchanged"], f59["gross_gain"],
                 f59["gross_loss"],
                 json.dumps(f59["new_pick_hist"], sort_keys=True)),
              flush=True)
        print("Y2 K=%s flow5_13: better=%d worse=%d same=%d gain=%d loss=%d hist=%s"
              % (K, f513["n_better"], f513["n_worse"],
                 f513["n_unchanged"], f513["gross_gain"],
                 f513["gross_loss"],
                 json.dumps(f513["new_pick_hist"], sort_keys=True)),
              flush=True)
    pz = out["part_z"]
    print("Z medians: d2=%d wk=%d" % (pz["pins"]["median_d2"],
                                     pz["pins"]["median_wk"]),
          flush=True)
    for sign in ("same", "cross"):
        z2s = pz["z2_sign_contrast"][sign]
        print("Z2 %s: n=%d means=%s quad=%s"
              % (sign, z2s["n"],
                 json.dumps(z2s["feat_means"]),
                 json.dumps(z2s["d2_wk_quadrant"],
                            sort_keys=True)), flush=True)
    print("Z1 top masks: %s"
          % json.dumps([{"w": r["winners"], "n": r["n"],
                         "sign": r["sign"],
                         "means": r["feat_means"]}
                        for r in pz["z1_mask_rows"][:10]]),
          flush=True)
    pa = out["part_aa"]
    for K in ("3", "5", "7", "10"):
        a1 = pa["aa1_isolation"][K]
        a2 = pa["aa2_switch_anatomy"][K]
        print("AA1 K=%s: sub5=%d +pos1=%d +pos8=%d +pos32=%d"
              " +neg32=%d +p1p8=%d pub7=%d deltas=%s"
              % (K, a1["sub5"], a1["sub5_pos1"], a1["sub5_pos8"],
                 a1["sub5_pos32"], a1["sub5_neg32"],
                 a1["sub5_pos1_pos8"], a1["pub_size7"],
                 json.dumps(a1["deltas_vs_sub5"],
                            sort_keys=True)), flush=True)
        print("AA2 K=%s: switch=%d/%d zero_margin=%d"
              " margin_sum=%d delta_sum=%d signs=%s"
              " zm_split=%s st_split=%s disp=%s"
              " pos8_switch=%d delta8=%d pos32_switch=%d"
              " delta32=%d neg32_switch=%d deltan=%d dispn=%s"
              % (K, a2["n_switch_to_pos1"], a2["n_cells"],
                 a2["n_zero_train_margin"], a2["sum_train_margin"],
                 a2["sum_test_delta"],
                 json.dumps(a2["test_delta_signs"],
                            sort_keys=True),
                 json.dumps(a2["test_delta_signs_zero_margin"],
                            sort_keys=True),
                 json.dumps(a2["test_delta_signs_strict_margin"],
                            sort_keys=True),
                 json.dumps(a2["displaced_pick_hist"],
                            sort_keys=True),
                 a2["n_switch_to_pos8"],
                 a2["sum_test_delta_pos8"],
                 a2["n_switch_to_pos32"],
                 a2["sum_test_delta_pos32"],
                 a2["n_switch_to_neg32"],
                 a2["sum_test_delta_neg32"],
                 json.dumps(a2["displaced_pick_hist_neg32"],
                            sort_keys=True)), flush=True)
        a3 = pa["aa3_population_contrast"][K]
        print("AA3 K=%s: switch n=%d means=%s tt=%s | stay n=%d"
              " means=%s tt=%s"
              % (K, a3["switch"]["n"],
                 json.dumps(a3["switch"]["feat_means"]),
                 json.dumps(a3["switch"]["tt"], sort_keys=True),
                 a3["stay"]["n"],
                 json.dumps(a3["stay"]["feat_means"]),
                 json.dumps(a3["stay"]["tt"], sort_keys=True)),
              flush=True)
    print("XCPOS1_OK checks=%d failures=0" % CHECKS)


if __name__ == "__main__":
    main()
