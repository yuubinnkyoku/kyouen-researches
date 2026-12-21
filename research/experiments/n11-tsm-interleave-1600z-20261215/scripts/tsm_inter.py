#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""K2403 kit (provisional number): TSM-INTERLEAVE - the exact
per-side suffix fin bound applied to the interleave-k walk
(TSMI).

Long lane 1600z, 2026-12-15.  Closes K2401 next-task (c).

The published interleave-k walk (K2398) alternates the two
sign-split probe lists k r4 classes per turn and peeks before
consuming, so its boundary fin / try_cert checks are sound; its
fin bound, however, is the published geometric one
(hi <= a4min/(4*sufB)), which K2401's TSM analysis replaced by
the EXACT per-side suffix min/max of A/B in the hybrid walk
(TSM-HYB, blanket 1,093,220/1,081,818).  Because the interleave
walk preserves each list's internal order, the unconsumed entries
of each side are always a contiguous suffix of that side's list,
so the same exact per-side suffix bound applies verbatim at the
peeked index.  This kit measures the combination (TSMI) on the
same 229 synthetic census as K2370..K2402:

  * the published interleave walk is reproduced verbatim and its
    k=1 totals pinned (pos/1 1,328,980, neg/1 1,329,521);
  * the merged walk (band_walk_trace) and TSM-HYB
    (sound_hybrid_walk_trace, bound "tsm") are reproduced
    verbatim and pinned (merged 1,541,607; TSM-HYB 1,093,220 /
    1,081,818 with closed/certified/exhausted cost splits);
  * the new TSMI walk (12 variants: first x k in {1,2,4,8,16,32})
    is measured with the same accounting, machine-checked per
    pair against the merged reference (closed agreement,
    verify_cert on every closure, final-extreme agreement on
    every non-closed pair, term type validity, exhausted-zero);
  * per-pair domination tables (TSMI vs TSM-HYB, TSMI vs the
    published geometric interleave of the same variant), the
    TSMI-12 hindsight best, and the sound-15 walk-family floor
    (merged + 2 TSM-HYB + 12 TSMI, all sound).

Epistemic note: all measurements are proof-accounting on the
same disclosed synthetic census (229 positions, 568,836 pairs,
126,518 level-1-UNRESOLVED, 28,682 NONE pairs); nothing here
consumes verdicts or decides any position's outcome.  The 11x11
empty board remains UNKNOWN; this kit measures certificate
machinery on synthetic positions only.  Exact integer
arithmetic only; no floats, no timestamps, no randomness beyond
the disclosed fixed-seed LCG position generators (verbatim from
the published kits).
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



# =============================================== measurement (K2403)
PIN_PAIRS = 568836
PIN_UNRES = 126518
PIN_NONE = 28682
PIN_MERGED = 1541607
PIN_TSMHYB = {"neg": 1093220, "pos": 1081818}
PIN_INTER_K1 = {"neg": 1329521, "pos": 1328980}
PIN_MERGED_TT_COST = {"closed": 406255, "certified": 733096,
                      "exhausted": 402256}
PIN_MERGED_TT_CNT = {"closed": 22999, "certified": 4944,
                     "exhausted": 739}
PIN_TSMHYB_TT_COST = {
    "neg": {"closed": 633698, "certified": 231194,
            "exhausted": 228328},
    "pos": {"closed": 620602, "certified": 232969,
            "exhausted": 228247},
}

TSMI_VARIANTS = [(f, k) for f in ("neg", "pos") for k in K_GRID_M]
VARS = (["merged", "tsmhyb_neg", "tsmhyb_pos"]
        + ["inter_%s_%d" % (f, k) for (f, k) in TSMI_VARIANTS]
        + ["tsmi_%s_%d" % (f, k) for (f, k) in TSMI_VARIANTS])


def measure():
    """Census driver over the same 229 published positions; NONE
    pairs only (level-1 UNRESOLVED, binder/reflection free), the
    same enumeration as the published K2401/K2402 kits.  Merged
    walk = band_walk_trace (published reference); TSM-HYB =
    sound_hybrid_walk_trace(bound="tsm") (published K2401);
    inter_* = the published interleave walk (geometric bound);
    tsmi_* = the new exact-bound interleave walk.  All sound
    walks are machine-checked per pair against the merged
    reference; all published aggregates are pinned."""
    tot = {v: 0 for v in VARS}
    tt_cost = {v: {"closed": 0, "certified": 0, "exhausted": 0}
               for v in VARS}
    tt_cnt = {"closed": 0, "certified": 0, "exhausted": 0}
    dom_vs_hyb = {(f, k): [0, 0, 0] for (f, k) in TSMI_VARIANTS}
    dom_vs_inter = {(f, k): [0, 0, 0] for (f, k) in TSMI_VARIANTS}
    dom_best = [0, 0, 0]
    hind_tsmi12 = 0
    floor15 = 0
    argmin15 = {v: 0 for v in VARS}
    argmin15_tt = {t: {v: 0 for v in VARS} for t in tt_cnt}
    exh_pairs = 0
    exh_all_cert = 0
    tsmi_exh_occ = 0
    none_cnt = 0
    pair_count = 0
    unres_cnt = 0

    def acc(vname, u, tt_m):
        tot[vname] += u
        tt_cost[vname][tt_m] += u

    def check_walk(vname, w, walk_m, Dset, q1, q2):
        check(w["closed"] == walk_m["closed"],
              "%s closed agreement" % vname)
        if walk_m["closed"]:
            check(w["cert"] is not None
                  and verify_cert(Dset, q1, q2,
                                  ("blocker", w["cert"][0],
                                   w["cert"][1])),
                  "%s cert verify" % vname)
        else:
            check(w["hi"] == walk_m["hi"]
                  and w["lo"] == walk_m["lo"],
                  "%s extremes agreement" % vname)

    def process(D):
        nonlocal none_cnt, pair_count, unres_cnt
        nonlocal hind_tsmi12, floor15
        nonlocal exh_pairs, exh_all_cert, tsmi_exh_occ
        Dset = set(D)
        occ = occ_grid(D)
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
            bind_in = any(p in Dset for p in hi_pts)
            refl_in = any(p in Dset for p in lo_pts)
            if bind_in or refl_in:
                continue
            none_cnt += 1
            trace_m, walk_m = band_walk_trace(occ, q1, q2)
            u_m = trace_m["term_cost"]
            tt_m = trace_m["term_type"]
            check(tt_m in ("closed", "certified", "exhausted"),
                  "merged term type valid")
            tt_cnt[tt_m] += 1
            acc("merged", u_m, tt_m)
            u_hyb = {}
            for f in ("neg", "pos"):
                tr, w = tsmhyb_walk_trace(occ, q1, q2, f)
                u = tr["term_cost"]
                u_hyb[f] = u
                acc("tsmhyb_%s" % f, u, tt_m)
                check_walk("tsmhyb_%s" % f, w, walk_m, Dset,
                           q1, q2)
            u_ti = {}
            tt_ti = {}
            for f in ("neg", "pos"):
                for k in K_GRID_M:
                    tr_i, w_i = inter_walk_trace(occ, q1, q2,
                                                 f, k)
                    u_i = tr_i["term_cost"]
                    acc("inter_%s_%d" % (f, k), u_i, tt_m)
                    check_walk("inter_%s_%d" % (f, k), w_i,
                               walk_m, Dset, q1, q2)
                    tr_t, w_t = tsm_inter_walk_trace(occ, q1,
                                                     q2, f, k)
                    u_t = tr_t["term_cost"]
                    u_ti[(f, k)] = u_t
                    tt_ti[(f, k)] = tr_t["term_type"]
                    acc("tsmi_%s_%d" % (f, k), u_t, tt_m)
                    check_walk("tsmi_%s_%d" % (f, k), w_t,
                               walk_m, Dset, q1, q2)
                    check(tr_t["term_type"]
                          in ("closed", "certified"),
                          "tsmi term type valid")
                    if tr_t["term_type"] == "exhausted":
                        tsmi_exh_occ += 1
                    # exact bound fires no later than the
                    # geometric one within the same interleave
                    # structure (per-side suffix argument);
                    # machine-checked per pair
                    check(u_t <= u_i,
                          "tsmi <= inter same variant")
                    d = dom_vs_hyb[(f, k)]
                    if u_t < u_hyb[f]:
                        d[0] += 1
                    elif u_t == u_hyb[f]:
                        d[1] += 1
                    else:
                        d[2] += 1
                    d2 = dom_vs_inter[(f, k)]
                    if u_t < u_i:
                        d2[0] += 1
                    elif u_t == u_i:
                        d2[1] += 1
                    else:
                        d2[2] += 1
            if tt_m == "exhausted":
                exh_pairs += 1
                if all(tt_ti[fk] == "certified"
                       for fk in TSMI_VARIANTS):
                    exh_all_cert += 1
            cands15 = {"merged": u_m,
                       "tsmhyb_neg": u_hyb["neg"],
                       "tsmhyb_pos": u_hyb["pos"]}
            for (f, k) in TSMI_VARIANTS:
                cands15["tsmi_%s_%d" % (f, k)] = u_ti[(f, k)]
            best15 = min(cands15.values())
            floor15 += best15
            for vn, u in cands15.items():
                if u == best15:
                    argmin15[vn] += 1
                    argmin15_tt[tt_m][vn] += 1
                    break
            hind_tsmi12 += min(u_ti.values())
            bh = min(u_hyb["neg"], u_hyb["pos"])
            bt = min(u_ti.values())
            if bt < bh:
                dom_best[0] += 1
            elif bt == bh:
                dom_best[1] += 1
            else:
                dom_best[2] += 1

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

    # ---- pins (published aggregates)
    check(pair_count == PIN_PAIRS, "pairs pin")
    check(unres_cnt == PIN_UNRES, "unresolved pin")
    check(none_cnt == PIN_NONE, "none pin")
    check(tot["merged"] == PIN_MERGED, "merged total pin")
    check(tot["tsmhyb_neg"] == PIN_TSMHYB["neg"],
          "tsmhyb neg total pin")
    check(tot["tsmhyb_pos"] == PIN_TSMHYB["pos"],
          "tsmhyb pos total pin")
    check(tot["inter_neg_1"] == PIN_INTER_K1["neg"],
          "interleave neg/1 total pin")
    check(tot["inter_pos_1"] == PIN_INTER_K1["pos"],
          "interleave pos/1 total pin")
    for t in tt_cnt:
        check(tt_cnt[t] == PIN_MERGED_TT_CNT[t],
              "merged tt count pin %s" % t)
        check(tt_cost["merged"][t] == PIN_MERGED_TT_COST[t],
              "merged tt cost pin %s" % t)
    for f in ("neg", "pos"):
        for t in tt_cnt:
            check(tt_cost["tsmhyb_%s" % f][t]
                  == PIN_TSMHYB_TT_COST[f][t],
                  "tsmhyb %s tt cost pin %s" % (f, t))
    check(tsmi_exh_occ == 0, "tsmi exhausted zero")
    check(exh_pairs == PIN_MERGED_TT_CNT["exhausted"],
          "exhausted pair count pin")
    check(exh_all_cert == PIN_MERGED_TT_CNT["exhausted"],
          "exhausted all certified by tsmi")

    res = {
        "pairs": pair_count, "unresolved": unres_cnt,
        "none": none_cnt,
        "totals": {v: tot[v] for v in VARS},
        "merged_tt_cnt": tt_cnt,
        "tt_cost": {v: tt_cost[v] for v in VARS},
        "dom_tsmi_vs_tsmhyb": {"%s/%d" % fk: dom_vs_hyb[fk]
                               for fk in TSMI_VARIANTS},
        "dom_tsmi_vs_inter": {"%s/%d" % fk: dom_vs_inter[fk]
                              for fk in TSMI_VARIANTS},
        "dom_best12_vs_hyb_best": dom_best,
        "tsmi12_hindsight": hind_tsmi12,
        "sound15_floor": floor15,
        "argmin15": argmin15,
        "argmin15_by_merged_tt": argmin15_tt,
        "exhausted_pairs": exh_pairs,
        "exhausted_all_certified": exh_all_cert,
    }
    return res


def main():
    os.makedirs("output", exist_ok=True)
    print("TSMI measure start", flush=True)
    res = measure()
    log = {"part_m": res, "checks": CHECKS,
           "failures": len(FAILS)}
    with open("output/tsmi-log.json", "w",
              encoding="utf-8") as fh:
        json.dump(log, fh, sort_keys=True, indent=1)
    print("pairs %d unresolved %d none %d"
          % (res["pairs"], res["unresolved"], res["none"]),
          flush=True)
    print("totals: %s" % json.dumps(res["totals"],
                                     sort_keys=True), flush=True)
    print("merged tt cnt %s" % json.dumps(res["merged_tt_cnt"],
                                          sort_keys=True),
          flush=True)
    print("tsmi tt cost: %s" % json.dumps(
        {v: res["tt_cost"][v] for v in VARS
         if v.startswith("tsmi")},
        sort_keys=True), flush=True)
    print("inter tt cost: %s" % json.dumps(
        {v: res["tt_cost"][v] for v in VARS
         if v.startswith("inter")},
        sort_keys=True), flush=True)
    print("dom tsmi vs tsmhyb: %s" % json.dumps(
        res["dom_tsmi_vs_tsmhyb"], sort_keys=True), flush=True)
    print("dom tsmi vs inter: %s" % json.dumps(
        res["dom_tsmi_vs_inter"], sort_keys=True), flush=True)
    print("dom best12 vs hyb best: %s" % res["dom_best12_vs_hyb_best"],
          flush=True)
    print("tsmi12 hindsight %d sound15 floor %d"
          % (res["tsmi12_hindsight"], res["sound15_floor"]),
          flush=True)
    print("argmin15: %s" % json.dumps(res["argmin15"],
                                      sort_keys=True), flush=True)
    print("argmin15 by merged tt: %s" % json.dumps(
        res["argmin15_by_merged_tt"], sort_keys=True), flush=True)
    print("exhausted pairs %d all certified by tsmi %d"
          % (res["exhausted_pairs"],
             res["exhausted_all_certified"]), flush=True)
    if FAILS:
        print("TSMI_FAIL checks=%d failures=%d"
              % (CHECKS, len(FAILS)), flush=True)
        for lab in FAILS[:20]:
            print("  " + lab, flush=True)
        sys.exit(1)
    print("TSMI_OK checks=%d failures=0" % CHECKS)


if __name__ == "__main__":
    main()
