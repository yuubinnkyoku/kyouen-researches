#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""K2384 kit (provisional number): O(1) binder routing of the band
walk (BINDROUTE).

Long lane 0550z, 2026-12-15. Closes K2381 next-tasks (b) and (c):
the coordinator-facing candidate routing by the GEN-THIGH binders,
and the reduction of the residue walk cost.

K2381 established (machine-verified on all 126,518 level-1-UNRESOLVED
pairs of the K2370/K2378 census) that the lattice closed form
GEN-THIGH (K2373) gives both band-side lattice extremes T_hi^lat,
T_lo^lat = -T_hi^lat and their achievers (binders) in O(1) from the
displacement d alone, with

    T_hi(D) >= T_hi^lat, equality iff a binder is in D
    T_lo(D) <= T_lo^lat, equality iff a reflection binder is in D.

This kit turns that law into a three-way ROUTING of every unresolved
pair, and proves the missing piece as a theorem:

  * LEMMA LAT-NONPOS (hand proof, machine-checked): for every
    displacement with d^2 >= 2, T_hi^lat <= 0.  (g >= 2 is K2373
    BAND-EMPTY-G2; g = 1 with d'^2 = 2 has sigma1 odd hence
    delta1 = 0 and T_hi^lat = 0; g = 1 with d'^2 >= 3 has
    1/d'^2 + delta1^2 <= 1/3 + 1/4 < d'^2/4.)

  * THEOREM BOTH-BINDER-EMPTY (hand proof, machine-checked): if
    d^2 >= 2, a binder is in D and a reflection binder is in D, then
    the band is empty.  Proof: T_hi(D) = T_hi^lat and
    T_lo(D) = -T_hi^lat, and nonempty needs T_lo(D) < T_hi(D),
    i.e. T_hi^lat > 0, contradicting LAT-NONPOS.  This upgrades
    K2381's empirical 34,847/34,847 observation into a sound O(1)
    empty-band certificate (no probe scan at all).

  * ROUTING: every unresolved pair pays 2 btest units (one O(1)
    membership test per side) and is routed to
      - BOTH  (binder and reflection in D): O(1) empty certificate;
      - ONE   (exactly one side's binder in D): the known side's
        endpoint is O(1)-final; the UNKNOWN side is walked on its
        sign-filtered probe sublist only (the known side is final
        at time 0 and its-sign probes can never update the unknown
        extreme, so they are skipped entirely), with per-side
        BAND-FINAL early termination (same theorem, applied to one
        side; the sublist Bmax only strengthens the bound) and
        closure detection against the known extreme at every eval;
      - NONE  (neither binder in D): the K2381 full two-sided walk.

Soundness of the ONE route: the binder in D achieves the
lattice-wide extreme of its side, so the known endpoint is the
exact D-extreme; the running unknown extreme is monotone, so the
first crossing of the known value is a valid closure; and the
unknown achiever is probed before any per-side BAND-FINAL can fire
(a final extreme can no longer be updated), so a closing pair is
always detected - the route never certifies a band on a pair that
brute closes.

Parts:
  A   (verbatim from K2381): disk identity, r4 = d2 mod 4 law,
       cross-mult comparison laws, BAND-FINAL bound law, suffix
       recomputation, witness law, GEN-THIGH census.
  A5  routing theory: LAT-NONPOS census (all board d classes + a
       +/-10 grid), sigma1-odd for d'^2 = 2, reflection identities
       (A(p') = A(p), B(p') = -B(p), binder reflections achieve
       -T_hi^lat), sublist suffix arrays, per-side BAND-FINAL
       sufficiency (direct brute on small classes), closure
       cross-mult laws.
  B/C baseline replication on the 229 positions (pinned to the
       published K2370/K2378 aggregates), then the routing
       measurement on every unresolved pair: route census (pinned
       to the K2381 binder statistics), O(1) certificate
       verification, routed/full walk costs, endpoint agreement
       with brute and with the replication walk R on every pair,
       witness lambda* verification, band statistics, diversion
       accounting (what the published pipelines paid on the pairs
       the BOTH route diverts).
  D   pipeline accounting: published naive / pipeline1 /
       pipeline2p K16 / guarded K16 / bandwalk pins, the new
       binder-routed pipeline, the binder-diverted pipeline2p
       hybrid, guarded and per-position-best variants, and the
       honest crossover statement.

Exact arithmetic only (int + Fraction).  No floats, no timestamps,
no randomness beyond the disclosed fixed-seed LCG position
generators (verbatim from the published K2370/K2378/K2381 kits).
Three runs byte-identical.  The 11x11 empty board remains UNKNOWN;
this kit measures certificate machinery on synthetic positions
only.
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
BOARDSET = frozenset(BOARD)

REJ_MIDROW, REJ_BLOCKER, AVAIL_UNIT, UNRESOLVED = 0, 1, 2, 3
VNAMES = ["REJECT_MIDROW", "REJECT_BLOCKER", "AVAILABLE_UNIT", "UNRESOLVED"]

H_MAX = 4
K_GRID = [4, 8, 16, 32, 64, 128]
K_FULL = 10 ** 9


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


def ceil_sqrt(d2):
    s = isqrt(d2)
    if s * s < d2:
        s += 1
    return s


def shell_of(r4, d2, s):
    """Shell index: 0 = Thales disk (r4 <= d2); k >= 1 smallest with
    r4 <= (s+2k)^2.  Monotone in r4."""
    if r4 <= d2:
        return 0
    k = 1
    while r4 > (s + 2 * k) ** 2:
        k += 1
    return k


def brute_band(q1, q2, dom):
    """Exact band over dom by integer cross-multiplication tracking.

    Returns dict: nonempty, killer, lo = (A, B, p) argmax f over B < 0,
    hi = (A, B, p) argmin f over B > 0, evals.  Comparison laws
    (machine-checked in part A):
      B>0 min:  f_new < f_cur  <=>  A_new*B_cur < A_cur*B_new
      B<0 max:  f_new > f_cur  <=>  A_new*B_cur > A_cur*B_new
      band nonempty (no killer, both sides) <=> A_lo*B_hi > A_hi*B_lo.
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
        A = (p[0] - q1x) * (p[0] - q2x) + (p[1] - q1y) * (p[1] - q2y)
        B = vx * (p[0] - q1x) + vy * (p[1] - q1y)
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
    """Level-1 O(1) pruning interface (K2370, fresh implementation).

    Returns (verdict, certificate, tests).  Certificate formats:
    ('killer', p) | ('blocker', ppos, pneg) | ('unit',) | None.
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


# ------------------------------------------------- full-board probe lists
PROBE_MEMO = {}


def probe_list_full(dx, dy):
    """Full-board ordered probe list + suffix arrays for displacement
    d = (dx, dy), memoized per d-class.

    Entries (r4, ux, uy, A, B) sorted by (r4, ux, uy), depending
    only on d.  The published H = 4 window list (K2378 probe_list,
    verbatim box + r4 <= (s+8)^2 filter, INCLUDING offsets that are
    off-board for every q1, e.g. |u| > 10) is a prefix of this list
    in the same order; beyond the window the list continues with
    every board-reachable offset (-10 <= ux, uy <= 10, r4 > window).
    u != 0, u != d, B = v.u != 0 throughout.

    Suffix arrays (indexed at the first entry of the "remaining"
    suffix): suf_absB[i] = max |B| over entries >= i (0 past the
    end), suf_pos[i] = 1 iff some entry >= i has B > 0, suf_neg
    likewise, suf_arg[i] = smallest index >= i achieving suf_absB[i]
    (len(lst) past the end).
    """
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
    # window entries: published K2378 probe_list verbatim (box +
    # r4 filter; includes offsets off-board for every q1)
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
    # beyond-window board-reachable entries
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


def band_walk(occ, q1, q2, use_final):
    """Full-board band walk for a level-1-UNRESOLVED (killer-free) pair.

    Walks the full-board probe list in (r4, ux, uy) order maintaining
    running hi (argmin f, B>0) and lo (argmax f, B<0):

      - stops at the first contradiction f(hi) <= f(lo)
        (cross-mult hi[0]*lo[1] >= lo[0]*hi[1]) -> closed, O(1)
        certificate (ppos, pneg), same scan order and same
        certificates as the published window l2p scan (the window
        list is a prefix of this list);
      - with use_final=True, at every r4-group boundary checks the
        BAND-FINAL criterion (THEOREM BAND-FINAL) and stops when both
        sides are final, delivering the exact band endpoints with
        achiever points; with use_final=False the walk never stops
        early (published replication mode; bchecks stay 0);
      - records the window snapshot (probes, evals at the last window
        entry) for the published accounting replication.

    occ: occupancy grid, occ[x][y] = 1 iff (x, y) in D.
    Cost units (disclosed): each walked list entry costs one probe;
    each on-board occupied entry costs one eval (extreme update);
    each BAND-FINAL group-boundary check costs one bcheck
    (use_final=True only).

    Returns dict with keys:
      closed, cert, shell_found, probes_close, evals_close,
      closed_in_window, win_probes, win_evals (window snapshot),
      probes, evals, bchecks, and for unclosed pairs additionally:
      hi, lo (final extremes as (A, B, pt) or None), certified (True
      iff BAND-FINAL fired; False = list exhausted), certified_r4
      (None if exhausted), certified_in_window.
    """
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
    shell_found = -1
    probes_close = 0
    evals_close = 0
    closed_in_window = False
    win_probes = 0
    win_evals = 0
    win_done = False
    certified = False
    certified_r4 = None
    certified_in_window = False
    prev_r4 = None
    n = len(lst)
    for i in range(n):
        (r4, ux, uy, A, B) = lst[i]
        if prev_r4 is not None and r4 != prev_r4:
            # ---- r4-group boundary: remaining suffix starts at i ----
            if use_final:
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
                        break
        prev_r4 = r4
        probes += 1
        if not win_done and r4 > win_lim:
            win_probes = probes - 1
            win_evals = evals
            win_done = True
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
        if hi is not None and lo is not None and hi[0] * lo[1] >= lo[0] * hi[1]:
            shell_found = 0 if r4 <= d2 else shell_of(r4, d2, s)
            closed = True
            cert = (hi[2], lo[2])
            probes_close = probes
            evals_close = evals
            closed_in_window = r4 <= win_lim
            break
    if not win_done:
        win_probes = probes
        win_evals = evals
    out = {"closed": closed, "cert": cert, "shell_found": shell_found,
           "probes_close": probes_close, "evals_close": evals_close,
           "closed_in_window": closed_in_window,
           "win_probes": win_probes, "win_evals": win_evals,
           "probes": probes, "evals": evals, "bchecks": bchecks}
    if not closed:
        out["hi"] = hi
        out["lo"] = lo
        out["certified"] = certified
        out["certified_r4"] = certified_r4
        out["certified_in_window"] = certified_in_window
    return out


# ------------------------------------------------------- GEN-THIGH (K2373)
LAT_MEMO = {}


def ext_gcd_solve(a, b):
    """Return (x, y) with a*x + b*y = 1 (a, b coprime, not both 0).

    Sign-normalized: the raw iterative extended Euclid can end at
    gcd -1 for negative inputs; the result is flipped then, and the
    identity is re-asserted by the caller.
    """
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
    """Deterministic 64-bit LCG (constants disclosed; not cryptographic).

    Verbatim from the published K2370/K2378 kits."""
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

# published K2370/K2378 aggregates (igprune-log.json sha256
# d9fc015f351965f20b973d15d52ffc00e583fb1f6bd714d71a0f28c3bddf0b39;
# l2prune-log.json part_bc.overall)
PIN_OVERALL = {"pairs": 568836, "rej_midrow": 189826,
               "rej_blocker": 235034, "avail_unit": 17458,
               "unresolved": 126518, "unres_empty": 114309,
               "unres_nonempty": 12209, "tests": 1021162,
               "brute_evals": 51612288, "naive_evals": 51612288,
               "certs_verified": 424860,
               "false_reject": 0, "false_avail": 0}
PIN_PIPELINE1 = 10139519
PIN_UNRES_EMPTY_BY_FILL = {"6": 5774, "12": 9738, "24": 16419,
                           "36": 19116, "48": 18587, "61": 15983,
                           "73": 12001, "85": 7415, "97": 3415,
                           "109": 696, "115": 85}
PIN_UNRES_EMPTY_BY_FAMILY = {"checker": 1342, "cluster": 3723, "rows": 15}
# published l2p probe-scan accounting (l2prune-log.json)
PIN_L2P_PROBES_CLOSED = 770066
PIN_L2P_EVALS_CLOSED = 333103
PIN_L2P_PROBES_FULL = 1010154
PIN_L2P_EVALS_FULL = 322000
PIN_SHELL_HIST = {"0": 109530, "1": 4522, "2": 216, "3": 33, "4": 8}
PIN_PROBE_HIST = {"2": 6129, "3": 26466, "4": 19957, "5": 20303,
                   "6": 10939, "7": 5691, "8": 5503, "9": 3477,
                   "10": 2845, "11": 2049, "12": 1532, "13": 1041,
                   "14": 891, "15": 765, "16": 648, "17": 468,
                   "18": 451, "19": 456, "20": 381, "21": 275,
                   "22": 249, "23": 198, "24": 216, "25": 193,
                   "26": 203, "27": 256, "28": 214, "29": 124,
                   "30": 96, "31": 101, "32": 88, "33": 74, "34": 95,
                   "35": 72, "36": 71, "37": 79, "38": 70, "39": 83,
                   "40": 66, "41": 46, "42": 54, "43": 56, "44": 67,
                   "45": 67, "46": 65, "47": 72, "48": 64, "49": 73,
                   "50": 43, "51": 48, "52": 46, "53": 45, "54": 52,
                   "55": 42, "56": 29, "57": 23, "58": 26, "59": 28,
                   "60": 15, "61": 19, "62": 26, "63": 21, "64": 467}
PIN_CLOSED_AT_K = [52552, 94988, 108236, 112205, 113860, 114299, 114309]
PIN_COST_AT_K = [823152, 1095747, 1375551, 1735282, 2199319, 2414372,
                 2435323]
PIN_PIPELINE2P_K16 = 3466648
PIN_PIPELINE2P_GUARDED_K16 = 3441683
PIN_NAIVE = 51612288




# ------------------------------------------------- K2381 published pins
# (bandwalk-log.json, commit d50381c3; the binder statistics and the
#  band-walk cost accounting this kit routes around)
PIN_K2381_LAT = {"lat_checked": 126518, "lat_binder_in_D": 66516,
                 "lat_refl_in_D": 66167, "lat_both_in_D": 34847,
                 "lat_both_in_D_empty": 34847,
                 "lat_hi_equal": 66516, "lat_lo_equal": 66167}
PIN_ROUTE = {"both": 34847, "hionly": 31669, "loonly": 31320,
             "none": 28682}
PIN_ROUTE_EMPTY = {"both": 34847, "hionly": 28298, "loonly": 28165,
                   "none": 22999}
PIN_ROUTE_BAND = {"hionly": 3371, "loonly": 3155, "none": 5683}
PIN_BANDWALK_PIPELINE = 4498263
PIN_BAND_COST = {"band_probes_sum": 1583308, "band_evals_sum": 334506,
                 "band_bchecks_sum": 294245}
PIN_RESIDUE_WALK = 2212059
PIN_RESIDUE_BRUTE = 761075
PIN_BAND_PAIRS = 12209
PIN_LAM0_IN_BAND = 3144

# ---------------------------------------------------------------- part A
def part_a():
    n = {"disk_id": 0, "mod4": 0, "cmp_law": 0, "bfinal_bound": 0,
         "bfinal_full": 0, "suffix_recompute": 0, "witness": 0,
         "lat_row": 0, "lat_census": 0, "lat_small_pairs": 0,
         "lat_small_domains": 0}
    # A1: disk identity 4A = r4 - d2 and r4 = d2 mod 4 (grids)
    for ox, oy in ((0, 0), (2, -1)):
        for dx in range(-3, 4):
            for dy in range(-3, 4):
                if dx == 0 and dy == 0:
                    continue
                q1 = (ox, oy)
                q2 = (ox + dx, oy + dy)
                d2 = dx * dx + dy * dy
                for ux in range(-3, 4):
                    for uy in range(-3, 4):
                        u = (ux, uy)
                        if u == (0, 0) or u == (dx, dy):
                            continue
                        A = A_of(q1, q2, (ox + ux, oy + uy))
                        r4 = (2 * ux - dx) ** 2 + (2 * uy - dy) ** 2
                        check(4 * A == r4 - d2, "A1 disk identity 4A=r4-d2")
                        check(r4 % 4 == d2 % 4, "A1 r4=d2 mod 4")
                        n["disk_id"] += 1
                        n["mod4"] += 1
    # A2: cross-mult comparison laws (f ordering) on integer grids
    for A1 in range(-4, 5):
        for B1 in list(range(-4, 0)) + list(range(1, 5)):
            for A2 in range(-4, 5):
                for B2 in list(range(-4, 0)) + list(range(1, 5)):
                    f1 = F(A1, 2 * B1)
                    f2 = F(A2, 2 * B2)
                    if B1 > 0 and B2 > 0:
                        check((f1 < f2) == (A1 * B2 < A2 * B1),
                              "A2 min law")
                    if B1 < 0 and B2 < 0:
                        check((f1 > f2) == (A1 * B2 > A2 * B1),
                              "A2 max law")
                    n["cmp_law"] += 1
    # A3: BAND-FINAL bound law on suffix grids over full-board lists:
    # for every group boundary j (r4n = lst[j][0] > d2) and every
    # remaining entry e >= j:
    #   4*A_e*suf_absB[j] >= (r4n-d2)*|B_e|
    # (|f_e| >= (r4n-d2)/(8*suf_absB[j]) when A_e > 0).  Checked at
    # e in {j, suffix argmax |B|, last} for all boundaries of all
    # classes, and for ALL e >= j on the d2 <= 2 classes.
    for dx in range(-6, 7):
        for dy in range(-6, 7):
            if dx == 0 and dy == 0:
                continue
            d2 = dx * dx + dy * dy
            lst, suf_absB, suf_pos, suf_neg, suf_arg = probe_list_full(dx, dy)
            check(lst == sorted(lst), "A3 list sorted")
            m = len(lst)
            # independent suffix-array recomputation
            b2 = [0] * (m + 1)
            p2 = [0] * (m + 1)
            g2 = [0] * (m + 1)
            a2 = [m] * (m + 1)
            for i in range(m - 1, -1, -1):
                B = lst[i][4]
                b2[i] = max(b2[i + 1], abs(B))
                p2[i] = 1 if (B > 0 or p2[i + 1]) else 0
                g2[i] = 1 if (B < 0 or g2[i + 1]) else 0
                if abs(B) >= b2[i + 1]:
                    a2[i] = i
                else:
                    a2[i] = a2[i + 1]
            check(b2 == suf_absB, "A3 suffix absB recompute")
            check(p2 == suf_pos, "A3 suffix pos recompute")
            check(g2 == suf_neg, "A3 suffix neg recompute")
            check(a2 == suf_arg, "A3 suffix arg recompute")
            n["suffix_recompute"] += m
            mono = all(lst[i][0] >= lst[i - 1][0] for i in range(1, m))
            check(mono, "A3 r4 monotone")
            full = d2 <= 2
            for j in range(m):
                r4n = lst[j][0]
                if r4n <= d2:
                    continue
                bmax = suf_absB[j]
                if bmax == 0:
                    check(not suf_pos[j] and not suf_neg[j],
                          "A3 suffix bmax0 sides")
                    continue
                if full:
                    for e in range(j, m):
                        (r4e, _, _, Ae, Be) = lst[e]
                        check(r4e >= r4n, "A3 r4 monotone suffix")
                        check(4 * Ae * bmax >= (r4n - d2) * abs(Be),
                              "A3 BAND-FINAL bound law")
                        n["bfinal_full"] += 1
                else:
                    for e in (j, suf_arg[j], m - 1):
                        (r4e, _, _, Ae, Be) = lst[e]
                        check(r4e >= r4n, "A3 r4 monotone suffix")
                        check(4 * Ae * bmax >= (r4n - d2) * abs(Be),
                              "A3 BAND-FINAL bound law")
                    n["bfinal_bound"] += 3
    # A4: witness law on small boards: for pairs with a brute-nonempty
    # band, lambda* = midpoint gives A_p - 2*lambda*B_p > 0 for all
    # p in D \ {q1, q2} and A = 0 on the pair; one-sided bands use
    # lambda* = T_hi - 1 / T_lo + 1 / 0.
    small_board = [(x, y) for x in range(6) for y in range(6)]
    for seed in range(1, 13):
        D = uniform_position(small_board, 12, seed)
        for q1, q2 in combinations(D, 2):
            dx, dy, v, d2, g = pair_geom(q1, q2)
            band = brute_band(q1, q2, D)
            if band["killer"] is not None:
                continue
            hi, lo = band["hi"], band["lo"]
            if hi is None and lo is None:
                lam = F(0)
            elif lo is None:
                lam = F(hi[0], 2 * hi[1]) - 1
            elif hi is None:
                lam = F(lo[0], 2 * lo[1]) + 1
            else:
                if not band["nonempty"]:
                    continue
                lam = (F(hi[0], 2 * hi[1]) + F(lo[0], 2 * lo[1])) / 2
            ok = True
            for p in D:
                if p == q1 or p == q2:
                    continue
                Ap = A_of(q1, q2, p)
                Bp = v[0] * (p[0] - q1[0]) + v[1] * (p[1] - q1[1])
                if Ap - 2 * lam * Bp <= 0:
                    ok = False
                    break
            check(ok, "A4 witness positivity")
            check(A_of(q1, q2, q1) == 0 and A_of(q1, q2, q2) == 0,
                  "A4 pair anchors")
            n["witness"] += 1
    # A5: GEN-THIGH census: formula vs box brute, row-1 identity,
    # tie class
    for dx in range(-5, 6):
        for dy in range(-5, 6):
            if dx == 0 and dy == 0:
                continue
            d2 = dx * dx + dy * dy
            g = gcd(abs(dx), abs(dy))
            info = lat_band(dx, dy)
            t_hi = info["t_hi"]
            dp2 = info["dp2"]
            wx, wy = info["w"]
            dpx, dpy = info["dp"]
            s_star = info["s_star"]
            # row-1 identity: A(w + s*d') = d'^2 (s - s*)^2
            #                            + 1/d'^2 - d^2/4
            for s in range(-3, 4):
                u = (wx + s * dpx, wy + s * dpy)
                A = u[0] * (u[0] - dx) + u[1] * (u[1] - dy)
                rhs = dp2 * (F(s) - s_star) ** 2 + F(1, dp2) - F(d2, 4)
                check(A == rhs, "A5 row-1 identity")
                B = (-dy) * u[0] + dx * u[1]
                check(B == g, "A5 row-1 B=g")
                n["lat_row"] += 1
            # box brute over u in [-12,12]^2 (contains every binder:
            # |s1*d'| ~ |d|/2 <= 3.54 and |w| <= 5 for |dx|,|dy| <= 5)
            best = None
            best_pts = []
            worst = None
            worst_pts = []
            for ux in range(-12, 13):
                for uy in range(-12, 13):
                    if (ux, uy) == (0, 0) or (ux, uy) == (dx, dy):
                        continue
                    B = (-dy) * ux + dx * uy
                    if B == 0:
                        continue
                    A = ux * (ux - dx) + uy * (uy - dy)
                    f = F(A, 2 * B)
                    if B > 0:
                        if best is None or f < best:
                            best = f
                            best_pts = [(ux, uy)]
                        elif f == best:
                            best_pts.append((ux, uy))
                    else:
                        if worst is None or f > worst:
                            worst = f
                            worst_pts = [(ux, uy)]
                        elif f == worst:
                            worst_pts.append((ux, uy))
            check(best == t_hi, "A5 census box min == T_hi^lat")
            check(worst == -t_hi, "A5 census box max == -T_hi^lat")
            check(sorted(best_pts) == sorted(info["binders"]),
                  "A5 census argmin == binder set")
            refl = sorted((dx - bx, dy - by) for (bx, by) in info["binders"])
            check(sorted(worst_pts) == refl,
                  "A5 census argmax == reflection binder set")
            # tie class law (TIE-CLASS-ALLG)
            is_tie = (info["delta1"] == F(1, 2))
            pred = (g % 2 == 1 and dp2 == 1) or (g % 2 == 0 and dp2 == 2)
            check(is_tie == pred, "A5 tie class")
            n["lat_census"] += 1
    # A6: GEN-THIGH small-domain equality law: T_hi(D) >= T_hi^lat with
    # equality iff binder in D (and reflection side), random 8x8 domains
    small8 = [(x, y) for x in range(8) for y in range(8)]
    for seed in range(1, 21):
        D = uniform_position(small8, 20, seed)
        Dset = set(D)
        for q1, q2 in combinations(D, 2):
            dx, dy, v, d2, g = pair_geom(q1, q2)
            if d2 == 1:
                continue
            info = lat_band(dx, dy)
            band = brute_band(q1, q2, D)
            if band["killer"] is not None:
                continue
            hi, lo = band["hi"], band["lo"]
            t_hi = info["t_hi"]
            bind_in = any((q1[0] + bx, q1[1] + by) in Dset
                          for (bx, by) in info["binders"])
            if hi is None:
                check(not bind_in, "A6 hi None -> binder not in D")
            else:
                f_hi = F(hi[0], 2 * hi[1])
                check(f_hi >= t_hi, "A6 T_hi(D) >= T_hi^lat")
                check((f_hi == t_hi) == bind_in,
                      "A6 T_hi equality iff binder in D")
            refl_in = any((q1[0] + dx - bx, q1[1] + dy - by) in Dset
                          for (bx, by) in info["binders"])
            if lo is None:
                check(not refl_in, "A6 lo None -> refl not in D")
            else:
                f_lo = F(lo[0], 2 * lo[1])
                check(f_lo <= -t_hi, "A6 T_lo(D) <= T_lo^lat")
                check((f_lo == -t_hi) == refl_in,
                      "A6 T_lo equality iff refl in D")
            n["lat_small_pairs"] += 1
        n["lat_small_domains"] += 1
    return n




# ------------------------------------------------- side-split probe lists
SIDE_MEMO = {}


def side_list(dx, dy, sgn):
    """Sign-filtered full-board probe sublist for one band side,
    memoized per (d-class, side).

    sgn = +1: entries with B > 0 (hi side); sgn = -1: entries with
    B < 0 (lo side).  Same (r4, ux, uy) order as the full list;
    suf_absB is the suffix max of |B| over the sublist.

    Per-side BAND-FINAL on the sublist is sound by the same theorem
    as the two-sided version: at the first sublist entry of a new
    r4 group, every remaining sublist entry has r4 >= that value,
    hence A = (r4-d2)/4 >= a4min/4 with a4min = r4-d2 > 0
    (r4 = d2 mod 4), and |f| = A/(2|B|) >= a4min/(8*suf_absB) - the
    sublist Bmax is <= the full-list Bmax, which only strengthens
    the bound.
    """
    key = (dx, dy, sgn)
    cached = SIDE_MEMO.get(key)
    if cached is not None:
        return cached
    lst, _, _, _, _ = probe_list_full(dx, dy)
    sub = [e for e in lst if (1 if e[4] > 0 else -1) == sgn]
    n = len(sub)
    suf_absB = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        suf_absB[i] = max(suf_absB[i + 1], abs(sub[i][4]))
    cached = (sub, suf_absB)
    SIDE_MEMO[key] = cached
    return cached


def routed_walk(occ, q1, q2, known, known_ext):
    """One-sided full-board band walk for a pair whose known-side
    extreme is O(1) from the GEN-THIGH binder (in D).

    known: 'hi' (a binder in D, B > 0) or 'lo' (a reflection binder
    in D, B < 0).  known_ext: (A, B, pt) with f(known_ext) equal to
    T_hi^lat resp. T_lo^lat - the exact D-extreme of the known side,
    because the binder achieves the lattice-wide extreme and is in D.

    Walks ONLY the unknown side's sign-filtered sublist: probes of
    the known side's sign can never update the unknown extreme and
    the known extreme is final at time 0, so they are skipped
    entirely.  Per-side BAND-FINAL certifies the unknown extreme at
    a sublist r4-group boundary; closure against the known extreme
    is checked at every eval (running extremes are monotone, so the
    first crossing is a valid closure; the unknown achiever is
    probed before any per-side final can fire, so a closing pair is
    always detected).

    Cost units (disclosed): probe/eval/bcheck as in K2381; the
    known side costs 0 probes (O(1) binder); the caller charges 2
    btest units for the two membership tests.

    Returns dict with keys: closed, cert (blocker pair, closure
    only), shell_found, probes_close, evals_close, closed_in_window,
    probes, evals, bchecks, and for unclosed pairs additionally:
    ext (final unknown extreme (A, B, pt) or None), certified,
    certified_r4, certified_in_window.
    """
    q1x, q1y = q1
    dx = q2[0] - q1x
    dy = q2[1] - q1y
    d2 = dx * dx + dy * dy
    s = ceil_sqrt(d2)
    win_lim = (s + 2 * H_MAX) ** 2
    if known == "hi":
        sgn = -1                     # unknown side is lo
    else:
        sgn = 1                      # unknown side is hi
    sub, suf_absB = side_list(dx, dy, sgn)
    kA, kB, kpt = known_ext
    ext = None
    probes = 0
    evals = 0
    bchecks = 0
    closed = False
    cert = None
    certified = False
    certified_r4 = None
    certified_in_window = False
    prev_r4 = None
    n = len(sub)
    r4 = None
    for i in range(n):
        (r4, ux, uy, A, B) = sub[i]
        if prev_r4 is not None and r4 != prev_r4:
            bchecks += 1
            a4min = r4 - d2
            if a4min > 0 and ext is not None:
                bmax = suf_absB[i]
                if sgn < 0:
                    fin = 4 * ext[0] * bmax <= -a4min * ext[1]
                else:
                    fin = 4 * ext[0] * bmax <= a4min * ext[1]
                if fin:
                    certified = True
                    certified_r4 = r4
                    certified_in_window = r4 <= win_lim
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
        if sgn < 0:
            if ext is None or A * ext[1] > ext[0] * B:
                ext = (A, B, (px, py))
        else:
            if ext is None or A * ext[1] < ext[0] * B:
                ext = (A, B, (px, py))
        # closure against the known side (cross-mult, machine-checked
        # law: closed iff f(hi) <= f(lo) iff A_hi*B_lo >= A_lo*B_hi)
        if sgn < 0:
            # ext is lo (B < 0), known is hi (kB > 0)
            if kA * ext[1] >= ext[0] * kB:
                closed = True
                cert = (kpt, ext[2])
                break
        else:
            # ext is hi (B > 0), known is lo (kB < 0)
            if ext[0] * kB >= kA * ext[1]:
                closed = True
                cert = (ext[2], kpt)
                break
    out = {"probes": probes, "evals": evals, "bchecks": bchecks}
    if closed:
        out["closed"] = True
        out["cert"] = cert
        out["shell_found"] = 0 if r4 <= d2 else shell_of(r4, d2, s)
        out["probes_close"] = probes
        out["evals_close"] = evals
        out["closed_in_window"] = r4 <= win_lim
    else:
        out["closed"] = False
        out["cert"] = None
        out["ext"] = ext
        out["certified"] = certified
        out["certified_r4"] = certified_r4
        out["certified_in_window"] = certified_in_window
    return out


# ------------------------------------------------- part A5: routing theory
def part_a5():
    n = {"lat_nonpos": 0, "d2eq2_odd": 0, "dpeq3_bound": 0,
         "refl_id": 0, "refl_binder": 0, "sublist_suffix": 0,
         "sublist_slice": 0, "disk_mono": 0,
         "perside_final": 0, "closure_law": 0}
    # A5.1 LAT-NONPOS: T_hi^lat <= 0 for every d with d^2 >= 2.
    #     g >= 2: K2373 BAND-EMPTY-G2.  g = 1 (d'^2 = d^2 >= 2):
    #     d'^2 = 2 -> sigma1 odd -> delta1 = 0 -> T = 0;
    #     d'^2 >= 3 -> 1/d'^2 + delta1^2 <= 1/3 + 1/4 < d'^2/4.
    for dx in range(-N, N + 1):
        for dy in range(-N, N + 1):
            if dx == 0 and dy == 0:
                continue
            d2 = dx * dx + dy * dy
            if d2 < 2:
                continue
            info = lat_band(dx, dy)
            check(info["t_hi"] <= 0, "A5 lat t_hi <= 0 (LAT-NONPOS)")
            n["lat_nonpos"] += 1
            if info["g"] == 1:
                if info["dp2"] == 2:
                    # sigma1 = w.d' mod d'^2 is odd -> rho' = 1/2 ->
                    # delta1 = dist(rho' - 1/2, Z) = 0 -> T = 0
                    wx, wy = info["w"]
                    dpx, dpy = info["dp"]
                    check((wx * dpx + wy * dpy) % 2 == 1,
                          "A5 d'^2=2 sigma1 odd")
                    check(info["delta1"] == 0, "A5 d'^2=2 delta1 = 0")
                    check(info["t_hi"] == 0, "A5 d'^2=2 t_hi = 0")
                    n["d2eq2_odd"] += 1
                elif info["dp2"] >= 3:
                    check(F(1, info["dp2"]) + info["delta1"] ** 2
                          <= F(info["dp2"], 4),
                          "A5 d'^2>=3 nonpos inequality")
                    n["dpeq3_bound"] += 1
    # A5.2 reflection identities: p' = q1+q2-p has A(p') = A(p) and
    #     B(p') = -B(p); the reflection of a binder achieves -T_hi^lat.
    for ox, oy in ((0, 0), (3, -2)):
        for dx in range(-4, 5):
            for dy in range(-4, 5):
                if dx == 0 and dy == 0:
                    continue
                q1 = (ox, oy)
                q2 = (ox + dx, oy + dy)
                _, _, v, d2, g = pair_geom(q1, q2)
                info = lat_band(dx, dy)
                for (bx, by) in info["binders"]:
                    p = (q1[0] + bx, q1[1] + by)
                    pr = (q1[0] + dx - bx, q1[1] + dy - by)
                    check(A_of(q1, q2, pr) == A_of(q1, q2, p),
                          "A5 reflection A identity")
                    check(B_of(q1, v, pr) == -B_of(q1, v, p),
                          "A5 reflection B flip")
                    check(f_of((A_of(q1, q2, pr), B_of(q1, v, pr), pr))
                          == -info["t_hi"],
                          "A5 reflection binder achieves -t_hi")
                    n["refl_id"] += 1
                n["refl_binder"] += 1
    # A5.3 sublist integrity for every board d class (one sign of d
    #     suffices: the mirrored class swaps the two sides), both
    #     sides: disk identity 4A = r4 - d2 on every entry, A
    #     non-decreasing along the (r4, ux, uy) order (so at a group
    #     boundary every remaining entry has A >= a4min/4 - the
    #     per-side BAND-FINAL premise), B sign pure, suffix max of
    #     |B| recomputed by an independent backward pass; classes
    #     with d^2 <= 8 additionally get a slice-max() check at 8
    #     sampled indices per side.
    for dx in range(0, N + 1):
        for dy in range(-N, N + 1):
            if dx == 0 and dy <= 0:
                continue
            d2 = dx * dx + dy * dy
            if d2 < 2:
                continue
            for sgn in (1, -1):
                sub, suf_absB = side_list(dx, dy, sgn)
                m = len(sub)
                ok = True
                prev_r4 = None
                prev_A = None
                for (r4, ux, uy, A, B) in sub:
                    if 4 * A != r4 - d2:
                        ok = False
                        break
                    if (1 if B > 0 else -1) != sgn:
                        ok = False
                        break
                    if prev_r4 is not None and r4 < prev_r4:
                        ok = False
                        break
                    if prev_A is not None and A < prev_A:
                        ok = False
                        break
                    prev_r4 = r4
                    prev_A = A
                check(ok, "A5 sublist disk identity + order + sign")
                n["disk_mono"] += 1
                # independent backward recomputation of the suffix max
                back = [0] * (m + 1)
                for i in range(m - 1, -1, -1):
                    back[i] = max(back[i + 1], abs(sub[i][4]))
                check(back == suf_absB, "A5 sublist suffix recompute")
                n["sublist_suffix"] += 1
                if d2 <= 8:
                    step = max(1, m // 8)
                    for i in list(range(0, m, step)) + [m]:
                        bmax = max((abs(e[4]) for e in sub[i:]),
                                   default=0)
                        check(suf_absB[i] == bmax,
                              "A5 sublist suffix slice max")
                        n["sublist_slice"] += 1
    # A5.4 per-side BAND-FINAL sufficiency, direct brute on the small
    #     classes (d^2 <= 8, both signs of d, both sides): at every
    #     sublist group boundary with a4min > 0, for every candidate
    #     extreme (A_e, B_e) drawn from the sublist entries, if the
    #     criterion fires then no remaining entry beats f_e (checked
    #     against the exact suffix argmin/argmax of f, itself built by
    #     cross-mult running comparison).
    for dx in range(-3, 4):
        for dy in range(-3, 4):
            if dx == 0 and dy == 0:
                continue
            d2 = dx * dx + dy * dy
            if d2 > 8 or d2 < 2:
                continue
            for sgn in (1, -1):
                sub, suf_absB = side_list(dx, dy, sgn)
                m = len(sub)
                # suffix argmin (sgn=+1) resp. argmax (sgn=-1) of f,
                # as (A, B) of the achieving entry; cross-mult compare
                suf_ext = [None] * (m + 1)
                for i in range(m - 1, -1, -1):
                    A, B = sub[i][3], sub[i][4]
                    cur = suf_ext[i + 1]
                    if cur is None:
                        suf_ext[i] = (A, B)
                    else:
                        if sgn > 0:
                            if A * cur[1] < cur[0] * B:
                                suf_ext[i] = (A, B)
                            else:
                                suf_ext[i] = cur
                        else:
                            if A * cur[1] > cur[0] * B:
                                suf_ext[i] = (A, B)
                            else:
                                suf_ext[i] = cur
                exts = [(e[3], e[4]) for e in sub]
                for i in range(m):
                    a4min = sub[i][0] - d2
                    if a4min <= 0:
                        continue
                    bmax = suf_absB[i]
                    for (A_e, B_e) in exts:
                        if sgn < 0:
                            fin = 4 * A_e * bmax <= -a4min * B_e
                        else:
                            fin = 4 * A_e * bmax <= a4min * B_e
                        if not fin:
                            continue
                        cur = suf_ext[i]
                        if sgn > 0:
                            beats = A_e * cur[1] > cur[0] * B_e
                        else:
                            beats = A_e * cur[1] < cur[0] * B_e
                        check(not beats,
                              "A5 per-side final sufficiency")
                        n["perside_final"] += 1
    # A5.5 closure cross-mult law: closed iff f(hi) <= f(lo) iff
    #     A_hi*B_lo >= A_lo*B_hi (B_hi > 0 > B_lo), Fraction grid.
    for hiA in range(-3, 4):
        for hiB in (1, 2, 3):
            for loA in range(-3, 4):
                for loB in (-3, -2, -1):
                    fhi = F(hiA, 2 * hiB)
                    flo = F(loA, 2 * loB)
                    check((fhi <= flo) == (hiA * loB >= loA * hiB),
                          "A5 closure cross-mult law")
                    n["closure_law"] += 1
    return n

# ---------------------------------------------------------------- parts B/C
def f_of(ext):
    """f value of an extreme (A, B, pt) as a Fraction."""
    return F(ext[0], 2 * ext[1])




def measure_position(fam, n_occ, seed, D):
    Dset = set(D)
    occ = occ_grid(D)
    dm2 = max(0, len(D) - 2)
    st = {"family": fam, "n_occ": n_occ, "seed": seed, "dsize": len(D),
          "pairs": 0, "rej_midrow": 0, "rej_blocker": 0, "avail_unit": 0,
          "unresolved": 0, "unres_empty": 0, "unres_nonempty": 0,
          "tests": 0, "brute_evals": 0, "certs_verified": 0,
          "false_reject": 0, "false_avail": 0,
          # walk R replication counters (published l2p semantics:
          # in-window closures only; band pairs at the window snapshot)
          "walk_closed": 0, "walk_closed_in_window": 0,
          "probes_close_sum": 0, "evals_close_sum": 0,
          "win_probes_sum": 0, "win_evals_sum": 0,
          "shell_found_hist": {}, "probe_hist": {},
          "closed_at_k": [0] * (len(K_GRID) + 1),
          "cost_at_k": [0] * (len(K_GRID) + 1),
          # GEN-THIGH law counters (pins from K2381)
          "lat_checked": 0, "lat_binder_in_D": 0, "lat_refl_in_D": 0,
          "lat_both_in_D": 0, "lat_both_in_D_empty": 0,
          "lat_hi_equal": 0, "lat_lo_equal": 0,
          # routing census
          "btests": 0,
          "route_both": 0, "route_hionly": 0, "route_loonly": 0,
          "route_none": 0,
          "route_both_empty": 0,
          "route_hionly_empty": 0, "route_hionly_band": 0,
          "route_loonly_empty": 0, "route_loonly_band": 0,
          "route_none_empty": 0, "route_none_band": 0,
          # diversion accounting (what the published K16 scan paid on
          # the pairs each route now handles)
          "div_probes_close_sum": 0, "div_evals_close_sum": 0,
          "div_cost_at_k16": 0,
          "one_cost_at_k16": 0, "none_cost_at_k16": 0,
          # routed walk (ONE route)
          "routed_probes_sum": 0, "routed_evals_sum": 0,
          "routed_bchecks_sum": 0,
          "routed_band_probes_sum": 0, "routed_band_evals_sum": 0,
          "routed_band_bchecks_sum": 0,
          "routed_closed_probes_sum": 0, "routed_closed_evals_sum": 0,
          "routed_closed_bchecks_sum": 0,
          "routed_closed": 0, "routed_band": 0,
          "routed_certified": 0, "routed_exhaust": 0,
          "routed_certified_in_window": 0,
          "routed_cert_shell_hist": {},
          "routed_close_shell_hist": {},
          # full walk (NONE route)
          "fw_probes_sum": 0, "fw_evals_sum": 0, "fw_bchecks_sum": 0,
          "fw_band_probes_sum": 0, "fw_band_evals_sum": 0,
          "fw_band_bchecks_sum": 0,
          "fw_closed_probes_sum": 0, "fw_closed_evals_sum": 0,
          "fw_closed_bchecks_sum": 0,
          "fw_closed": 0, "fw_band": 0,
          "fw_certified": 0, "fw_exhaust": 0,
          "fw_certified_in_window": 0,
          "fw_cert_shell_hist": {},
          # band statistics over ALL band pairs (f-based, pinned)
          "band_pairs": 0, "witness_verified": 0,
          "hi_none": 0, "lo_none": 0,
          "lam0_in_band": 0,
          "width_lt_half": 0, "width_lt_1": 0, "width_lt_2": 0,
          "width_lt_4": 0, "width_lt_8": 0, "width_ge_8": 0,
          "hi_in_disk": 0, "lo_in_disk": 0,
          # band candidate classes for the coordinator
          "cand_hio1_lam0": 0, "cand_hio1_nolam0": 0,
          "cand_loo1_lam0": 0, "cand_loo1_nolam0": 0,
          "cand_noo1_lam0": 0, "cand_noo1_nolam0": 0,
          "cand_hio1": 0, "cand_loo1": 0, "cand_noo1": 0}
    samples = []
    for q1, q2 in combinations(D, 2):
        st["pairs"] += 1
        verdict, cert, tests = prune1(Dset, q1, q2)
        st["tests"] += tests
        band = brute_band(q1, q2, D)
        st["brute_evals"] += band["evals"]
        dx, dy, v, d2, g = pair_geom(q1, q2)
        if verdict == REJ_MIDROW or verdict == REJ_BLOCKER:
            if verdict == REJ_MIDROW:
                st["rej_midrow"] += 1
            else:
                st["rej_blocker"] += 1
            check(verify_cert(Dset, q1, q2, cert), "C l1 cert verify")
            st["certs_verified"] += 1
            if band["nonempty"]:
                st["false_reject"] += 1
                check(False, "C l1 no false reject")
        elif verdict == AVAIL_UNIT:
            st["avail_unit"] += 1
            if not band["nonempty"]:
                st["false_avail"] += 1
                check(False, "C l1 no false available")
        else:
            st["unresolved"] += 1
            nonempty = band["nonempty"]
            check(band["killer"] is None, "C unresolved killer-free")
            if nonempty:
                st["unres_nonempty"] += 1
            else:
                st["unres_empty"] += 1
            # ---- GEN-THIGH binder routing (2 btest units) ----
            info = lat_band(dx, dy)
            st["lat_checked"] += 1
            st["btests"] += 2
            hi_pts = [(q1[0] + bx, q1[1] + by)
                      for (bx, by) in info["binders"]]
            lo_pts = [(q1[0] + dx - bx, q1[1] + dy - by)
                      for (bx, by) in info["binders"]]
            bind_in = any(p in Dset for p in hi_pts)
            refl_in = any(p in Dset for p in lo_pts)
            if bind_in:
                st["lat_binder_in_D"] += 1
            if refl_in:
                st["lat_refl_in_D"] += 1
            # GEN-THIGH equality laws (pins)
            t_hi = info["t_hi"]
            if band["hi"] is None:
                check(not bind_in, "C hi None -> binder not in D")
            else:
                f_hi = f_of(band["hi"])
                check(f_hi >= t_hi, "C T_hi(D) >= T_hi^lat")
                check((f_hi == t_hi) == bind_in,
                      "C T_hi equality iff binder in D")
                if f_hi == t_hi:
                    st["lat_hi_equal"] += 1
            if band["lo"] is None:
                check(not refl_in, "C lo None -> refl not in D")
            else:
                f_lo = f_of(band["lo"])
                check(f_lo <= -t_hi, "C T_lo(D) <= T_lo^lat")
                check((f_lo == -t_hi) == refl_in,
                      "C T_lo equality iff refl in D")
                if f_lo == -t_hi:
                    st["lat_lo_equal"] += 1
            # ---- walk R (replication of the published l2p scan,
            #      full-board, no early termination) ----
            wR = band_walk(occ, q1, q2, False)
            # K-budget accounting from wR (published formula; W and R
            # agree on closures - machine-checked wherever W runs)
            for ki, K in enumerate(K_GRID + [K_FULL]):
                if wR["closed"]:
                    if (wR["closed_in_window"]
                            and wR["probes_close"] <= K):
                        st["closed_at_k"][ki] += 1
                        st["cost_at_k"][ki] += (wR["probes_close"]
                                                + wR["evals_close"])
                    elif wR["closed_in_window"]:
                        st["cost_at_k"][ki] += (min(wR["probes_close"], K)
                                                + min(wR["evals_close"], K))
                    else:
                        st["cost_at_k"][ki] += (min(wR["win_probes"], K)
                                                + min(wR["win_evals"], K))
                else:
                    st["cost_at_k"][ki] += (min(wR["win_probes"], K)
                                            + min(wR["win_evals"], K))
            # published l2p replication counters
            if wR["closed"]:
                st["walk_closed"] += 1
                check(not nonempty, "C wR closed -> brute empty")
                check(verify_cert(Dset, q1, q2,
                                  ("blocker", wR["cert"][0],
                                   wR["cert"][1])),
                      "C wR cert verify")
                if wR["closed_in_window"]:
                    st["walk_closed_in_window"] += 1
                    st["probes_close_sum"] += wR["probes_close"]
                    st["evals_close_sum"] += wR["evals_close"]
                    sh_key = str(wR["shell_found"])
                    st["shell_found_hist"][sh_key] = \
                        st["shell_found_hist"].get(sh_key, 0) + 1
                    pk = str(min(wR["probes_close"], 64))
                    st["probe_hist"][pk] = \
                        st["probe_hist"].get(pk, 0) + 1
            else:
                st["win_probes_sum"] += wR["win_probes"]
                st["win_evals_sum"] += wR["win_evals"]
            # per-route K16 scan-cost attribution (diversion accounting)
            k16 = 2
            if wR["closed"]:
                if (wR["closed_in_window"]
                        and wR["probes_close"] <= K_GRID[k16]):
                    ck = wR["probes_close"] + wR["evals_close"]
                elif wR["closed_in_window"]:
                    ck = (min(wR["probes_close"], K_GRID[k16])
                          + min(wR["evals_close"], K_GRID[k16]))
                else:
                    ck = (min(wR["win_probes"], K_GRID[k16])
                          + min(wR["win_evals"], K_GRID[k16]))
            else:
                ck = (min(wR["win_probes"], K_GRID[k16])
                      + min(wR["win_evals"], K_GRID[k16]))
            # ---- route dispatch ----
            if bind_in and refl_in:
                route = "both"
            elif bind_in:
                route = "hionly"
            elif refl_in:
                route = "loonly"
            else:
                route = "none"
            st["route_" + route] += 1
            if route == "both":
                st["route_both_empty"] += 1
                st["div_cost_at_k16"] += ck
                if wR["closed_in_window"]:
                    st["div_probes_close_sum"] += wR["probes_close"]
                    st["div_evals_close_sum"] += wR["evals_close"]
                # ---- O(1) BOTH-BINDER-EMPTY certificate ----
                check(not nonempty,
                      "C both-binder -> brute empty (BOTH-BINDER-EMPTY)")
                check(wR["closed"], "C both-route wR closed")
                check(t_hi <= 0, "C both-route t_hi <= 0 (LAT-NONPOS)")
                hb = next(p for p in hi_pts if p in Dset)
                lb = next(p for p in lo_pts if p in Dset)
                check(hb != q1 and hb != q2 and lb != q1 and lb != q2,
                      "C both-route binders off pair")
                Ah = A_of(q1, q2, hb)
                Bh = B_of(q1, v, hb)
                Al = A_of(q1, q2, lb)
                Bl = B_of(q1, v, lb)
                check(Bh == g and Bl == -g, "C both-route binder B=+-g")
                check(F(Ah, 2 * g) == t_hi,
                      "C both-route hi binder achieves t_hi")
                check(F(Al, 2 * Bl) == -t_hi,
                      "C both-route lo binder achieves -t_hi")
                st["lat_both_in_D"] += 1
                st["lat_both_in_D_empty"] += 1
            elif route in ("hionly", "loonly"):
                if route == "hionly":
                    st["one_cost_at_k16"] += ck
                else:
                    st["one_cost_at_k16"] += ck
                # ---- ONE route: O(1) known side + sublist walk ----
                if route == "hionly":
                    known = "hi"
                    kp = next(p for p in hi_pts if p in Dset)
                else:
                    known = "lo"
                    kp = next(p for p in lo_pts if p in Dset)
                kA = A_of(q1, q2, kp)
                kB = B_of(q1, v, kp)
                known_ext = (kA, kB, kp)
                check(kp != q1 and kp != q2, "C one-route binder off pair")
                if known == "hi":
                    check(kB == g, "C one-route hi binder B=g")
                    check(F(kA, 2 * kB) == t_hi,
                          "C one-route hi binder achieves t_hi")
                else:
                    check(kB == -g, "C one-route lo binder B=-g")
                    check(F(kA, 2 * kB) == -t_hi,
                          "C one-route lo binder achieves -t_hi")
                rw = routed_walk(occ, q1, q2, known, known_ext)
                st["routed_probes_sum"] += rw["probes"]
                st["routed_evals_sum"] += rw["evals"]
                st["routed_bchecks_sum"] += rw["bchecks"]
                check(rw["closed"] == wR["closed"],
                      "C routed/wR closure agreement")
                check(rw["closed"] == (not nonempty),
                      "C routed closure == brute empty")
                if rw["closed"]:
                    st["routed_closed"] += 1
                    st["routed_closed_probes_sum"] += rw["probes"]
                    st["routed_closed_evals_sum"] += rw["evals"]
                    st["routed_closed_bchecks_sum"] += rw["bchecks"]
                    st["route_" + route + "_empty"] += 1
                    check(verify_cert(Dset, q1, q2,
                                      ("blocker", rw["cert"][0],
                                       rw["cert"][1])),
                          "C routed closure cert verify")
                    check(rw["probes_close"] <= wR["probes_close"],
                          "C routed closure probes <= wR")
                    csh = rw["shell_found"]
                    key = str(csh)
                    st["routed_close_shell_hist"][key] = \
                        st["routed_close_shell_hist"].get(key, 0) + 1
                else:
                    st["routed_band"] += 1
                    st["routed_band_probes_sum"] += rw["probes"]
                    st["routed_band_evals_sum"] += rw["evals"]
                    st["routed_band_bchecks_sum"] += rw["bchecks"]
                    st["route_" + route + "_band"] += 1
                    # endpoint agreement with brute
                    if known == "hi":
                        kext_f = f_of(known_ext)
                        check(band["hi"] is not None,
                              "C one-route hi known -> brute hi")
                        check(kext_f == f_of(band["hi"]),
                              "C one-route known hi == brute hi")
                        uext = rw["ext"]
                        u_side = "lo"
                    else:
                        kext_f = f_of(known_ext)
                        check(band["lo"] is not None,
                              "C one-route lo known -> brute lo")
                        check(kext_f == f_of(band["lo"]),
                              "C one-route known lo == brute lo")
                        uext = rw["ext"]
                        u_side = "hi"
                    if (uext is None) != (band[u_side] is None):
                        check(False,
                              "C one-route unknown %s None agreement"
                              % u_side)
                    elif uext is not None:
                        check(f_of(uext) == f_of(band[u_side]),
                              "C one-route unknown %s == brute" % u_side)
                        check(f_of(uext) == f_of(wR[u_side]),
                              "C one-route unknown %s == wR" % u_side)
                        pt = uext[2]
                        check(pt in Dset and pt != q1 and pt != q2,
                              "C one-route achiever in D")
                        check(A_of(q1, q2, pt) == uext[0]
                              and B_of(q1, v, pt) == uext[1],
                              "C one-route achiever A/B consistent")
                        check(uext[1] * (1 if u_side == "hi" else -1) > 0,
                              "C one-route achiever B side")
                    # witness lambda* (O(|D|) verification layer)
                    if uext is None:
                        if known == "hi":
                            lam = kext_f - 1
                            width = None
                        else:
                            lam = kext_f + 1
                            width = None
                    else:
                        lam = (kext_f + f_of(uext)) / 2
                        width = abs(kext_f - f_of(uext))
                    ok = True
                    for p in D:
                        if p == q1 or p == q2:
                            continue
                        Ap = A_of(q1, q2, p)
                        Bp = B_of(q1, v, p)
                        if Ap - 2 * lam * Bp <= 0:
                            ok = False
                            break
                    check(ok, "C one-route witness lambda* positivity")
                    st["witness_verified"] += 1
                    if rw["certified"]:
                        st["routed_certified"] += 1
                        if rw["certified_in_window"]:
                            st["routed_certified_in_window"] += 1
                        csh = shell_of(rw["certified_r4"], d2,
                                       ceil_sqrt(d2))
                        key = str(csh)
                        st["routed_cert_shell_hist"][key] = \
                            st["routed_cert_shell_hist"].get(key, 0) + 1
                    else:
                        st["routed_exhaust"] += 1
                    # band statistics (f-based, over all band pairs)
                    st["band_pairs"] += 1
                    hi_f = kext_f if known == "hi" else (
                        f_of(uext) if uext is not None else None)
                    lo_f = f_of(uext) if (known == "hi"
                                          and uext is not None) else (
                        kext_f if known == "lo" else None)
                    if known == "lo" and uext is not None:
                        hi_f = f_of(uext)
                    _band_stats(st, band, hi_f, lo_f, width)
                    # candidate class
                    lam0 = (hi_f is not None and lo_f is not None
                            and lo_f < 0 < hi_f)
                    if route == "hionly":
                        st["cand_hio1"] += 1
                        if lam0:
                            st["cand_hio1_lam0"] += 1
                        else:
                            st["cand_hio1_nolam0"] += 1
                    else:
                        st["cand_loo1"] += 1
                        if lam0:
                            st["cand_loo1_lam0"] += 1
                        else:
                            st["cand_loo1_nolam0"] += 1
                    if len(samples) < 2:
                        samples.append({
                            "family": fam, "n_occ": n_occ, "seed": seed,
                            "route": route, "q1": list(q1),
                            "q2": list(q2), "d2": d2, "g": g,
                            "T_hi": [hi_f.numerator, hi_f.denominator]
                            if hi_f is not None else None,
                            "T_lo": [lo_f.numerator, lo_f.denominator]
                            if lo_f is not None else None,
                            "lam_star": [lam.numerator, lam.denominator],
                            "width": [width.numerator, width.denominator]
                            if width is not None else None,
                            "probes": rw["probes"],
                            "evals": rw["evals"],
                            "bchecks": rw["bchecks"],
                            "certified": rw["certified"],
                            "win_probes": wR["win_probes"]})
            else:
                st["none_cost_at_k16"] += ck
                # ---- NONE route: K2381 full two-sided walk ----
                wW = band_walk(occ, q1, q2, True)
                st["fw_probes_sum"] += wW["probes"]
                st["fw_evals_sum"] += wW["evals"]
                st["fw_bchecks_sum"] += wW["bchecks"]
                check(wW["closed"] == wR["closed"],
                      "C wW/wR closure agreement")
                if wW["closed"]:
                    st["fw_closed"] += 1
                    st["fw_closed_probes_sum"] += wW["probes"]
                    st["fw_closed_evals_sum"] += wW["evals"]
                    st["fw_closed_bchecks_sum"] += wW["bchecks"]
                    st["route_none_empty"] += 1
                    check(not nonempty, "C none-route closed -> empty")
                    check(wW["probes_close"] == wR["probes_close"],
                          "C none-route wW/wR probes_close agreement")
                    check(wW["cert"] == wR["cert"],
                          "C none-route wW/wR cert agreement")
                    check(verify_cert(Dset, q1, q2,
                                      ("blocker", wW["cert"][0],
                                       wW["cert"][1])),
                          "C none-route walk cert verify")
                else:
                    st["fw_band"] += 1
                    st["fw_band_probes_sum"] += wW["probes"]
                    st["fw_band_evals_sum"] += wW["evals"]
                    st["fw_band_bchecks_sum"] += wW["bchecks"]
                    st["route_none_band"] += 1
                    check(nonempty, "C none-route unclosed -> nonempty")
                    for side in ("hi", "lo"):
                        if (wW[side] is None) != (wR[side] is None):
                            check(False,
                                  "C none-route wW/wR %s None" % side)
                        elif (wW[side] is None) != (band[side] is None):
                            check(False,
                                  "C none-route wW/brute %s None" % side)
                        elif wW[side] is not None:
                            check(f_of(wW[side]) == f_of(wR[side]),
                                  "C none-route wW/wR %s equal" % side)
                            check(f_of(wW[side]) == f_of(band[side]),
                                  "C none-route wW/brute %s equal" % side)
                    hi_f = f_of(wW["hi"]) if wW["hi"] is not None else None
                    lo_f = f_of(wW["lo"]) if wW["lo"] is not None else None
                    if hi_f is not None and lo_f is not None:
                        lam = (hi_f + lo_f) / 2
                        width = hi_f - lo_f
                    elif hi_f is not None:
                        lam = hi_f - 1
                        width = None
                    elif lo_f is not None:
                        lam = lo_f + 1
                        width = None
                    else:
                        lam = F(0)
                        width = None
                    ok = True
                    for p in D:
                        if p == q1 or p == q2:
                            continue
                        Ap = A_of(q1, q2, p)
                        Bp = B_of(q1, v, p)
                        if Ap - 2 * lam * Bp <= 0:
                            ok = False
                            break
                    check(ok, "C none-route witness lambda* positivity")
                    st["witness_verified"] += 1
                    st["band_pairs"] += 1
                    _band_stats(st, band, hi_f, lo_f, width)
                    if wW["certified"]:
                        st["fw_certified"] += 1
                        if wW["certified_in_window"]:
                            st["fw_certified_in_window"] += 1
                        csh = shell_of(wW["certified_r4"], d2,
                                       ceil_sqrt(d2))
                        key = str(csh)
                        st["fw_cert_shell_hist"][key] = \
                            st["fw_cert_shell_hist"].get(key, 0) + 1
                    else:
                        st["fw_exhaust"] += 1
                    lam0 = (hi_f is not None and lo_f is not None
                            and lo_f < 0 < hi_f)
                    st["cand_noo1"] += 1
                    if lam0:
                        st["cand_noo1_lam0"] += 1
                    else:
                        st["cand_noo1_nolam0"] += 1
                    if len(samples) < 2:
                        samples.append({
                            "family": fam, "n_occ": n_occ, "seed": seed,
                            "route": route, "q1": list(q1),
                            "q2": list(q2), "d2": d2, "g": g,
                            "T_hi": [hi_f.numerator, hi_f.denominator]
                            if hi_f is not None else None,
                            "T_lo": [lo_f.numerator, lo_f.denominator]
                            if lo_f is not None else None,
                            "lam_star": [lam.numerator, lam.denominator],
                            "width": [width.numerator, width.denominator]
                            if width is not None else None,
                            "probes": wW["probes"],
                            "evals": wW["evals"],
                            "bchecks": wW["bchecks"],
                            "certified": wW["certified"],
                            "win_probes": wR["win_probes"]})
    st["naive_evals"] = st["pairs"] * dm2
    st["pipeline1_evals"] = st["tests"] + st["unresolved"] * dm2
    return st, samples


def _band_stats(st, band, hi_f, lo_f, width):
    """f-based band statistics over all band pairs (pins: K2381)."""
    if band["hi"] is None:
        st["hi_none"] += 1
    if band["lo"] is None:
        st["lo_none"] += 1
    # in-disk flags from the BRUTE achievers (ground truth; K2381
    # used the walk achievers - tie cases may pick different points
    # with equal f, so these two counters are NOT pinned)
    if band["hi"] is not None and band["hi"][0] <= 0:
        st["hi_in_disk"] += 1
    if band["lo"] is not None and band["lo"][0] <= 0:
        st["lo_in_disk"] += 1
    if hi_f is not None and lo_f is not None:
        if lo_f < 0 < hi_f:
            st["lam0_in_band"] += 1
        if width < F(1, 2):
            st["width_lt_half"] += 1
        elif width < 1:
            st["width_lt_1"] += 1
        elif width < 2:
            st["width_lt_2"] += 1
        elif width < 4:
            st["width_lt_4"] += 1
        elif width < 8:
            st["width_lt_8"] += 1
        else:
            st["width_ge_8"] += 1


AGG_KEYS = ["pairs", "rej_midrow", "rej_blocker", "avail_unit",
            "unresolved", "unres_empty", "unres_nonempty", "tests",
            "brute_evals", "naive_evals", "pipeline1_evals",
            "certs_verified", "false_reject", "false_avail",
            "walk_closed", "walk_closed_in_window",
            "probes_close_sum", "evals_close_sum",
            "win_probes_sum", "win_evals_sum",
            "lat_checked", "lat_binder_in_D", "lat_refl_in_D",
            "lat_both_in_D", "lat_both_in_D_empty",
            "lat_hi_equal", "lat_lo_equal",
            "btests",
            "route_both", "route_hionly", "route_loonly", "route_none",
            "route_both_empty", "route_hionly_empty", "route_hionly_band",
            "route_loonly_empty", "route_loonly_band",
            "route_none_empty", "route_none_band",
            "div_probes_close_sum", "div_evals_close_sum",
            "div_cost_at_k16", "one_cost_at_k16", "none_cost_at_k16",
            "routed_probes_sum", "routed_evals_sum", "routed_bchecks_sum",
            "routed_band_probes_sum", "routed_band_evals_sum",
            "routed_band_bchecks_sum",
            "routed_closed_probes_sum", "routed_closed_evals_sum",
            "routed_closed_bchecks_sum",
            "routed_closed", "routed_band",
            "routed_certified", "routed_exhaust",
            "routed_certified_in_window",
            "fw_probes_sum", "fw_evals_sum", "fw_bchecks_sum",
            "fw_band_probes_sum", "fw_band_evals_sum",
            "fw_band_bchecks_sum",
            "fw_closed_probes_sum", "fw_closed_evals_sum",
            "fw_closed_bchecks_sum",
            "fw_closed", "fw_band",
            "fw_certified", "fw_exhaust", "fw_certified_in_window",
            "band_pairs", "witness_verified",
            "hi_none", "lo_none", "lam0_in_band",
            "width_lt_half", "width_lt_1", "width_lt_2",
            "width_lt_4", "width_lt_8", "width_ge_8",
            "hi_in_disk", "lo_in_disk",
            "cand_hio1_lam0", "cand_hio1_nolam0",
            "cand_loo1_lam0", "cand_loo1_nolam0",
            "cand_noo1_lam0", "cand_noo1_nolam0",
            "cand_hio1", "cand_loo1", "cand_noo1"]

HIST_KEYS = ["shell_found_hist", "probe_hist", "routed_cert_shell_hist",
             "routed_close_shell_hist", "fw_cert_shell_hist"]

PIN_WIDTH = {"width_lt_half": 2612, "width_lt_1": 5272,
             "width_lt_2": 2283, "width_lt_4": 289,
             "width_lt_8": 61, "width_ge_8": 30}


def aggregate(rows):
    agg = {"positions": len(rows)}
    dsizes = set(r["dsize"] for r in rows)
    agg["dsizes"] = sorted(dsizes)
    for key in AGG_KEYS:
        agg[key] = sum(r[key] for r in rows)
    for key in HIST_KEYS:
        h = {}
        for r in rows:
            for k, v in r[key].items():
                h[k] = h.get(k, 0) + v
        agg[key] = h
    agg["closed_at_k"] = [sum(r["closed_at_k"][i] for r in rows)
                         for i in range(len(K_GRID) + 1)]
    agg["cost_at_k"] = [sum(r["cost_at_k"][i] for r in rows)
                        for i in range(len(K_GRID) + 1)]
    return agg


def part_bc():
    positions = []
    samples = []
    for n_occ in FILLS:
        for seed in range(1, 21):
            D = uniform_position(BOARD, n_occ, seed)
            st, smp = measure_position("uniform", n_occ, seed, D)
            positions.append(st)
            samples.extend(smp)
        print("part B/C fill %d done" % n_occ, flush=True)
    for name, order in (("cluster", CLUSTER_ORDER), ("rows", ROW_ORDER),
                        ("checker", CHECKER_ORDER)):
        for n_occ in (24, 48, 73):
            D = ordered_position(order, n_occ)
            st, smp = measure_position(name, n_occ, 0, D)
            positions.append(st)
            samples.extend(smp)
        print("part B/C family %s done" % name, flush=True)
    ov = aggregate(positions)
    # ---- pins (part B: published level-1/brute baseline) ----
    for key, val in PIN_OVERALL.items():
        check(ov[key] == val, "B pin overall %s" % key)
    by_fill = {}
    for r in positions:
        if r["family"] == "uniform":
            by_fill.setdefault(str(r["n_occ"]), []).append(r)
    for f, val in PIN_UNRES_EMPTY_BY_FILL.items():
        got = sum(r["unres_empty"] for r in by_fill[f])
        check(got == val, "B pin unres_empty fill %s" % f)
    by_fam = {}
    for r in positions:
        if r["family"] != "uniform":
            by_fam.setdefault(r["family"], []).append(r)
    for fam, val in PIN_UNRES_EMPTY_BY_FAMILY.items():
        got = sum(r["unres_empty"] for r in by_fam[fam])
        check(got == val, "B pin unres_empty family %s" % fam)
    check(ov["pipeline1_evals"] == PIN_PIPELINE1, "B pin pipeline1")
    # ---- pins (part C: published l2p walk replication) ----
    check(ov["walk_closed"] == PIN_OVERALL["unres_empty"],
          "C pin walk closed == unres_empty")
    check(ov["walk_closed_in_window"] == PIN_OVERALL["unres_empty"],
          "C pin all closures within window")
    check(ov["probes_close_sum"] == PIN_L2P_PROBES_CLOSED,
          "C pin l2p probes_closed")
    check(ov["evals_close_sum"] == PIN_L2P_EVALS_CLOSED,
          "C pin l2p evals_closed")
    check(ov["win_probes_sum"] == PIN_L2P_PROBES_FULL,
          "C pin l2p probes_full (window)")
    check(ov["win_evals_sum"] == PIN_L2P_EVALS_FULL,
          "C pin l2p evals_full (window)")
    check(ov["shell_found_hist"] == PIN_SHELL_HIST,
          "C pin shell_found_hist")
    check(ov["probe_hist"] == PIN_PROBE_HIST, "C pin probe_hist")
    check(ov["closed_at_k"] == PIN_CLOSED_AT_K, "C pin closed_at_k")
    check(ov["cost_at_k"] == PIN_COST_AT_K, "C pin cost_at_k")
    # ---- pins (part C: K2381 GEN-THIGH binder statistics) ----
    for key, val in PIN_K2381_LAT.items():
        check(ov[key] == val, "C pin K2381 %s" % key)
    for key, val in PIN_ROUTE.items():
        check(ov["route_" + key] == val, "C pin route %s" % key)
    for key, val in PIN_ROUTE_EMPTY.items():
        check(ov["route_" + key + "_empty"] == val,
              "C pin route %s empty" % key)
    for key, val in PIN_ROUTE_BAND.items():
        check(ov["route_" + key + "_band"] == val,
              "C pin route %s band" % key)
    check(ov["band_pairs"] == PIN_BAND_PAIRS, "C pin band pairs")
    check(ov["witness_verified"] == PIN_BAND_PAIRS,
          "C pin witness verified")
    check(ov["hi_none"] == 770, "C pin hi_none")
    check(ov["lo_none"] == 892, "C pin lo_none")
    check(ov["lam0_in_band"] == PIN_LAM0_IN_BAND, "C pin lam0 in band")
    for key, val in PIN_WIDTH.items():
        check(ov[key] == val, "C pin %s" % key)
    # route split consistency
    check(ov["route_both"] + ov["route_hionly"] + ov["route_loonly"]
          + ov["route_none"] == ov["unresolved"],
          "C route census sums to unresolved")
    check(ov["routed_closed"] + ov["routed_band"]
          == ov["route_hionly"] + ov["route_loonly"],
          "C one-route walk covers its pairs")
    check(ov["fw_closed"] + ov["fw_band"] == ov["route_none"],
          "C none-route walk covers its pairs")
    check(ov["routed_band"] + ov["fw_band"] == ov["band_pairs"],
          "C band pairs all routed")
    return {"positions": positions, "overall": ov, "samples": samples}


# ---------------------------------------------------------------- part D
def part_d(bc):
    ov = bc["overall"]
    positions = bc["positions"]
    d = {}
    tot_naive = 0
    tot_pipe1 = 0
    tot_p2p = [0] * (len(K_GRID) + 1)
    tot_guarded16 = 0
    tot_btests = 0
    tot_routed = 0
    tot_fw = 0
    tot_hybrid2p = 0
    tot_routed_guarded16 = 0
    tot_best = 0
    for r in positions:
        dm2 = max(0, r["dsize"] - 2)
        tot_naive += r["naive_evals"]
        tot_pipe1 += r["pipeline1_evals"]
        for ki in range(len(K_GRID) + 1):
            unclosed_k = r["unresolved"] - r["closed_at_k"][ki]
            tot_p2p[ki] += (r["tests"] + r["cost_at_k"][ki]
                            + unclosed_k * dm2)
        if dm2 <= 16:
            tot_guarded16 += r["pipeline1_evals"]
        else:
            tot_guarded16 += (r["tests"] + r["cost_at_k"][2]
                              + (r["unresolved"]
                                 - r["closed_at_k"][2]) * dm2)
        # ---- new binder-routed pipeline: level-1 tests + 2 btest per
        #      unresolved pair + routed walks (ONE) + full walks (NONE);
        #      BOTH pairs pay btest only (O(1) certificate) ----
        tot_btests += r["btests"]
        routed_cost = (r["routed_probes_sum"] + r["routed_evals_sum"]
                       + r["routed_bchecks_sum"])
        fw_cost = (r["fw_probes_sum"] + r["fw_evals_sum"]
                   + r["fw_bchecks_sum"])
        tot_routed += routed_cost
        tot_fw += fw_cost
        rp = r["tests"] + r["btests"] + routed_cost + fw_cost
        # binder-diverted pipeline2p hybrid: the published K16 scan
        # minus the diverted BOTH pairs' scan cost, plus btest on all
        # unresolved pairs, plus the residue brute
        tot_hybrid2p += (r["tests"] + r["btests"]
                         + (r["cost_at_k"][2] - r["div_cost_at_k16"])
                         + r["unres_nonempty"] * dm2)
        tot_best += min(r["pipeline1_evals"], rp)
        if dm2 <= 16:
            tot_routed_guarded16 += r["pipeline1_evals"]
        else:
            tot_routed_guarded16 += rp
    d["naive"] = tot_naive
    d["pipeline1"] = tot_pipe1
    d["pipeline2p_at_k"] = tot_p2p
    d["pipeline2p_K16"] = tot_p2p[2]
    d["pipeline2p_guarded_K16"] = tot_guarded16
    # published K2381 band-walk pipeline (NOT re-derived here: the
    # ONE-route pairs are not re-walked full; pinned to the published
    # bandwalk-log.json value)
    d["bandwalk_pipeline_published"] = PIN_BANDWALK_PIPELINE
    # new pipeline
    d["btests"] = tot_btests
    d["routed_walk_cost"] = tot_routed
    d["fw_walk_cost"] = tot_fw
    d["routed_pipeline"] = ov["tests"] + tot_btests + tot_routed + tot_fw
    d["routed_pipeline_guarded16"] = tot_routed_guarded16
    d["routed_pipeline_best"] = tot_best
    d["hybrid2p_diverted_K16"] = tot_hybrid2p
    # diversion accounting
    d["diverted_pairs"] = ov["route_both"]
    d["diverted_k16_scan_cost"] = ov["div_cost_at_k16"]
    d["diverted_close_probes"] = ov["div_probes_close_sum"]
    d["diverted_close_evals"] = ov["div_evals_close_sum"]
    d["one_route_k16_scan_cost"] = ov["one_cost_at_k16"]
    d["none_route_k16_scan_cost"] = ov["none_cost_at_k16"]
    # pins
    check(tot_naive == PIN_NAIVE, "D pin naive")
    check(tot_pipe1 == PIN_PIPELINE1, "D pin pipeline1")
    check(tot_p2p[2] == PIN_PIPELINE2P_K16, "D pin pipeline2p K16")
    check(tot_guarded16 == PIN_PIPELINE2P_GUARDED_K16,
          "D pin pipeline2p guarded K16")
    check(tot_btests == 2 * ov["unresolved"], "D btest == 2*unresolved")
    # residue accounting (band pairs only: the 12,209 non-empty pairs)
    routed_band_cost = (ov["routed_band_probes_sum"]
                        + ov["routed_band_evals_sum"]
                        + ov["routed_band_bchecks_sum"])
    d["residue_routed_band_cost"] = routed_band_cost
    d["residue_fw_band_cost"] = (ov["fw_band_probes_sum"]
                                 + ov["fw_band_evals_sum"]
                                 + ov["fw_band_bchecks_sum"])
    new_residue = routed_band_cost + d["residue_fw_band_cost"]
    d["residue_new_walk_cost"] = new_residue
    d["residue_walk_cost_published"] = PIN_RESIDUE_WALK
    d["residue_brute_cost_published"] = PIN_RESIDUE_BRUTE
    if ov["band_pairs"]:
        d["mean_new_residue_per_pair"] = [new_residue,
                                          ov["band_pairs"]]
        d["mean_routed_band_per_pair"] = [routed_band_cost,
                                          ov["routed_band"]]
        d["mean_fw_band_per_pair"] = [d["residue_fw_band_cost"],
                                      ov["fw_band"]]
    # routed closing-pair accounting (ONE-route empties)
    d["one_route_closed"] = ov["routed_closed"]
    d["routed_closed_cost"] = (ov["routed_closed_probes_sum"]
                               + ov["routed_closed_evals_sum"]
                               + ov["routed_closed_bchecks_sum"])
    d["fw_closed_cost"] = (ov["fw_closed_probes_sum"]
                           + ov["fw_closed_evals_sum"]
                           + ov["fw_closed_bchecks_sum"])
    return d


# ---------------------------------------------------------------- main
def main():
    os.makedirs("output", exist_ok=True)
    log = {}
    print("part A: theory (verbatim K2381: identities, laws, "
          "BAND-FINAL, witness, GEN-THIGH)", flush=True)
    log["part_a"] = part_a()
    print("part A done: %s" % json.dumps(log["part_a"], sort_keys=True),
          flush=True)
    print("part A5: routing theory (LAT-NONPOS, BOTH-BINDER-EMPTY "
          "laws, sublist integrity, per-side final)", flush=True)
    log["part_a5"] = part_a5()
    print("part A5 done: %s" % json.dumps(log["part_a5"], sort_keys=True),
          flush=True)
    print("part B/C: baseline replication + binder routing measurement",
          flush=True)
    log["part_bc"] = part_bc()
    ov = log["part_bc"]["overall"]
    print("part B/C done: both=%d one=%d none=%d band=%d "
          "routed_band=%d fw_band=%d"
          % (ov["route_both"], ov["route_hionly"] + ov["route_loonly"],
             ov["route_none"], ov["band_pairs"], ov["routed_band"],
             ov["fw_band"]), flush=True)
    print("part D: pipeline accounting", flush=True)
    log["part_d"] = part_d(log["part_bc"])
    log["checks"] = CHECKS
    log["failures"] = len(FAILS)
    rows = []
    for r in log["part_bc"]["positions"]:
        rows.append({k: r[k] for k in (
            "family", "n_occ", "seed", "dsize", "pairs", "unresolved",
            "unres_empty", "unres_nonempty", "tests", "btests",
            "route_both", "route_hionly", "route_loonly", "route_none",
            "routed_closed", "routed_band", "fw_closed", "fw_band",
            "routed_probes_sum", "routed_evals_sum",
            "routed_bchecks_sum", "fw_probes_sum", "fw_evals_sum",
            "fw_bchecks_sum", "div_cost_at_k16", "one_cost_at_k16",
            "none_cost_at_k16", "closed_at_k", "cost_at_k",
            "pipeline1_evals", "naive_evals", "band_pairs")})
    log["positions"] = rows
    log["samples"] = log["part_bc"]["samples"][:40]
    ov_out = {k: ov[k] for k in AGG_KEYS}
    for key in HIST_KEYS:
        ov_out[key] = ov[key]
    ov_out["closed_at_k"] = ov["closed_at_k"]
    ov_out["cost_at_k"] = ov["cost_at_k"]
    ov_out["positions"] = ov["positions"]
    ov_out["dsizes"] = ov["dsizes"]
    log["overall"] = ov_out
    del log["part_bc"]["positions"]
    del log["part_bc"]["samples"]
    with open("output/bindroute-log.json", "w", encoding="utf-8") as fh:
        json.dump(log, fh, sort_keys=True, indent=1)
        fh.write("\n")
    pd = log["part_d"]
    print("routed pipeline %d (btest %d + routed %d + fw %d + tests %d)"
          % (pd["routed_pipeline"], pd["btests"], pd["routed_walk_cost"],
             pd["fw_walk_cost"], ov["tests"]), flush=True)
    print("vs pipeline2p K16 %d guarded %d bandwalk %d naive %d"
          % (pd["pipeline2p_K16"], pd["pipeline2p_guarded_K16"],
             pd["bandwalk_pipeline_published"], pd["naive"]), flush=True)
    print("hybrid2p diverted K16 %d" % pd["hybrid2p_diverted_K16"],
          flush=True)
    if "mean_new_residue_per_pair" in pd:
        mn = pd["mean_new_residue_per_pair"]
        print("new residue walk %d = %.2f/pair vs published walk %d "
              "brute %d" % (mn[0], mn[0] / mn[1],
                            pd["residue_walk_cost_published"],
                            pd["residue_brute_cost_published"]),
              flush=True)
    if FAILS:
        print("BINDROUTE_FAIL checks=%d failures=%d" % (CHECKS,
                                                        len(FAILS)))
        for lab in FAILS[:50]:
            print("  " + lab)
        sys.exit(1)
    print("BINDROUTE_OK checks=%d failures=0" % CHECKS)


if __name__ == "__main__":
    main()
