#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""K2381 kit (provisional number): band endpoint walk with BAND-FINAL
early termination (BANDWALK).

Long lane 0445z, 2026-12-15. Closes K2378 next-tasks (b) and (c):
the coordinator-facing band endpoint determination for the level-1
L2 residue, and the reduction of the non-empty-pair full walk cost.

Level-1 (K2370) + level-2 probe scan (K2378) resolve every candidate
pair {q1, q2} over domain D either to an O(1) empty-band certificate
or leave it unresolved.  On the K2370/K2378 measurement (229
synthetic positions, identical generators and LCG constants) the
residue was exactly the 12,209 pairs whose band is truly non-empty;
the published pipeline charged them the full window probe list (mean
82.657... probes = 1,010,154/12,209) plus an O(|D|) brute fallback for
exact endpoints.

This kit replaces the fallback with a FULL-BOARD band walk that
resolves every level-1-UNRESOLVED pair completely:

  * the walk covers the whole board-reachable offset list for the
    displacement d (sorted by (r4, ux, uy), r4 = |2u-d|^2), not just
    the H = 4 window, so every empty band closes at its outer binder
    (L2-GUARANTEE) and no brute fallback is needed at all;

  * a new sound early-termination criterion (THEOREM BAND-FINAL,
    hand proof, machine-checked) certifies the exact band endpoints
    (T_lo, T_hi) of a non-empty pair before the list ends:

    after all probes with r4 <= R are processed (R >= d2), every
    remaining offset has A = (r4-d2)/4 >= (R+4-d2)/4 > 0 (r4 = d2
    mod 4), so with Bmax = max |B| over the remaining list entries
    every remaining f = A/(2B) satisfies |f| >= (R+4-d2)/(8*Bmax),
    hence the running extremes are final once
      4*A_hi*Bmax <= (R+4-d2)*B_hi        (hi final)
      4*A_lo*Bmax <= -(R+4-d2)*B_lo       (lo final)
    (integer cross-mult; Bmax from a per-d-class suffix-max array),
    and a side with no point so far is final when the remaining
    suffix has no offset of that B-sign.  BAND-FINAL can only fire
    on a pair that never closes (final extremes cannot be updated
    later), so it never hides an empty band;

  * the delivered band comes with the achiever points (O(1) membership
    + cross-mult checks) and the midpoint witness lambda* = (T_lo +
    T_hi)/2, verified against every point of D (A_p - 2*lambda*B_p > 0;
    O(|D|) independent verification, disclosed - unlike the empty-side
    O(1) certificates, an exact band endpoint is a global minimum over
    D and cannot be O(1)-verified; the independent brute band is run
    for every measured pair as the verification layer, and a second
    full-board walk without early termination reproduces every
    certified endpoint by exhaust);

  * two walks per unresolved pair: walk R (BAND-FINAL disabled) is
    the published l2p scan extended to the full board and reproduces
    the published accounting exactly (closure certificates, shell
    histogram, probe histogram, K-budget curve, guarded K=16
    pipeline) because the H = 4 window list is a prefix of the
    full-board list in the same order; walk W (BAND-FINAL enabled)
    is the new pipeline.  On closing pairs the two walks agree
    entry-for-entry (machine-checked), and on band pairs the
    certified endpoints of W equal the exhaust endpoints of R
    (machine-checked) and the brute endpoints (machine-checked);

  * GEN-THIGH (K2373) fusion: for every UNRESOLVED pair the lattice
    closed form gives T_hi^lat = [1/d'2 - d2/4 + d'2*delta1^2]/(2g)
    and the binder q1 + w + s1*d' in O(1) from d alone (w from the
    extended Euclidean identity v'.w = 1, s1 = nearest integer to
    g/2 - w.d'/d'2, two binders iff the minimizer is a half-integer);
    the kit verifies T_hi(D) >= T_hi^lat with equality iff binder
    in D (and the reflection law on the T_lo side) on every
    unresolved pair, counts how often the O(1) closed form already
    decides an endpoint of a non-empty band, and re-derives the
    both-binders-in-D O(1) empty certificate on the closed pairs.

Parts:
  A  theory: disk identity, r4 = d2 mod 4 law, cross-mult comparison
     laws, BAND-FINAL bound law (suffix grids, full O(n^2) grids for
     d2 <= 2), suffix-array recomputation, witness law, GEN-THIGH
     census (formula vs box brute, row-1 identity, binder-achieves
     check, tie class, small random-domain equality law).
  B  baseline replication on the 229 positions: fresh level-1 + exact
     brute band, pinned to the published K2370/K2378 aggregates.
  C  band walk measurement on every level-1-UNRESOLVED pair: closure
     replication pins vs published l2p, band endpoint verification vs
     brute and vs the no-early-termination walk, witness verification,
     GEN-THIGH per-pair laws, band statistics, cost measurements
     (window full walk vs early termination vs brute), samples.
  D  pipeline accounting: naive vs level-1+brute (published pipeline1)
     vs published guarded K=16 vs the new full-board band-walk
     pipeline (no fallback at all), plus per-position best and
     dm2<=16 guarded variants.

Exact arithmetic only (int + Fraction).  No floats, no timestamps,
no randomness beyond the disclosed fixed-seed LCG position generators
(verbatim from the published K2370/K2378 kits).  Three runs
byte-identical.  The 11x11 empty board remains UNKNOWN; this kit
measures certificate machinery on synthetic positions only.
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
          # walk replication counters (published l2p semantics:
          # in-window closures only)
          "walk_closed": 0, "walk_closed_in_window": 0,
          "probes_close_sum": 0, "evals_close_sum": 0,
          "bchecks_close_sum": 0,
          "win_probes_sum": 0, "win_evals_sum": 0,
          "shell_found_hist": {}, "probe_hist": {},
          "closed_at_k": [0] * (len(K_GRID) + 1),
          "cost_at_k": [0] * (len(K_GRID) + 1),
          # band walk counters (walk W = BAND-FINAL enabled)
          "band_pairs": 0, "band_certified": 0, "band_exhaust": 0,
          "band_certified_in_window": 0,
          "band_probes_sum": 0, "band_evals_sum": 0,
          "band_bchecks_sum": 0, "band_brute_agree": 0,
          "cert_shell_hist": {}, "band_probe_hist": {},
          "witness_verified": 0,
          "hi_none": 0, "lo_none": 0,
          "lam0_in_band": 0,
          "width_lt_half": 0, "width_lt_1": 0, "width_lt_2": 0,
          "width_lt_4": 0, "width_lt_8": 0, "width_ge_8": 0,
          "hi_in_disk": 0, "lo_in_disk": 0,
          # GEN-THIGH counters (over all unresolved pairs)
          "lat_checked": 0,
          "lat_binder_in_D": 0, "lat_refl_in_D": 0,
          "lat_both_in_D": 0, "lat_both_in_D_empty": 0,
          "lat_both_in_D_nonempty": 0,
          "lat_hi_equal": 0, "lat_lo_equal": 0,
          # GEN-THIGH O(1)-endpoint split over band (non-empty) pairs
          "lat_band_hio1": 0, "lat_band_loo1": 0, "lat_band_noo1": 0}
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
            check(band["killer"] is None, "C unresolved killer-free")
            if band["nonempty"]:
                st["unres_nonempty"] += 1
            else:
                st["unres_empty"] += 1
            # ---- GEN-THIGH O(1) laws on every unresolved pair ----
            info = lat_band(dx, dy)
            st["lat_checked"] += 1
            bind_in = any((q1[0] + bx, q1[1] + by) in Dset
                          for (bx, by) in info["binders"])
            refl_in = any((q1[0] + dx - bx, q1[1] + dy - by) in Dset
                          for (bx, by) in info["binders"])
            if bind_in:
                st["lat_binder_in_D"] += 1
            if refl_in:
                st["lat_refl_in_D"] += 1
            if bind_in and refl_in:
                st["lat_both_in_D"] += 1
                if band["nonempty"]:
                    st["lat_both_in_D_nonempty"] += 1
                    check(False, "C GEN-THIGH both binders -> empty")
                else:
                    st["lat_both_in_D_empty"] += 1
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
            # ---- two full-board walks ----
            wW = band_walk(occ, q1, q2, True)
            wR = band_walk(occ, q1, q2, False)
            check(wW["closed"] == wR["closed"], "C wW/wR closure agreement")
            # ---- K-budget accounting (published formula, every
            # unresolved pair: closed pairs at the closure snapshot,
            # unclosed pairs at the window snapshot) ----
            for ki, K in enumerate(K_GRID + [K_FULL]):
                if wW["closed"]:
                    if (wW["closed_in_window"]
                            and wW["probes_close"] <= K):
                        st["closed_at_k"][ki] += 1
                        st["cost_at_k"][ki] += (wW["probes_close"]
                                                + wW["evals_close"])
                    elif wW["closed_in_window"]:
                        st["cost_at_k"][ki] += (min(wW["probes_close"], K)
                                                + min(wW["evals_close"], K))
                    else:
                        st["cost_at_k"][ki] += (min(wR["win_probes"], K)
                                                + min(wR["win_evals"], K))
                else:
                    st["cost_at_k"][ki] += (min(wR["win_probes"], K)
                                            + min(wR["win_evals"], K))
            if wW["closed"]:
                # ---- closing (empty-band) pair ----
                check(wW["probes_close"] == wR["probes_close"],
                      "C wW/wR probes_close agreement")
                check(wW["cert"] == wR["cert"],
                      "C wW/wR cert agreement")
                check(not band["nonempty"],
                      "C walk closed -> brute empty")
                st["walk_closed"] += 1
                if wW["closed_in_window"]:
                    st["walk_closed_in_window"] += 1
                    st["probes_close_sum"] += wW["probes_close"]
                    st["evals_close_sum"] += wW["evals_close"]
                    st["bchecks_close_sum"] += wW["bchecks"]
                    sh_key = str(wW["shell_found"])
                    st["shell_found_hist"][sh_key] = \
                        st["shell_found_hist"].get(sh_key, 0) + 1
                    pk = str(min(wW["probes_close"], 64))
                    st["probe_hist"][pk] = \
                        st["probe_hist"].get(pk, 0) + 1
                check(verify_cert(Dset, q1, q2,
                                  ("blocker", wW["cert"][0],
                                   wW["cert"][1])),
                      "C walk cert verify")
                if wW["shell_found"] == 0:
                    check(A_of(q1, q2, wW["cert"][0]) <= 0
                          and A_of(q1, q2, wW["cert"][1]) <= 0,
                          "C walk shell0 both in disk")
            else:
                # ---- band (non-empty) pair: exact endpoints ----
                st["band_pairs"] += 1
                check(band["nonempty"],
                      "C walk unclosed -> brute nonempty")
                check(not wR["closed"], "C wR unclosed agrees")
                for side in ("hi", "lo"):
                    if (wW[side] is None) != (wR[side] is None):
                        check(False,
                              "C wW/wR %s None agreement" % side)
                    elif (wW[side] is None) != (band[side] is None):
                        check(False,
                              "C wW/brute %s None agreement" % side)
                    elif wW[side] is not None:
                        check(f_of(wW[side]) == f_of(wR[side]),
                              "C wW/wR %s equal" % side)
                        check(f_of(wW[side]) == f_of(band[side]),
                              "C wW/brute %s equal" % side)
                st["band_brute_agree"] += 1
                st["win_probes_sum"] += wR["win_probes"]
                st["win_evals_sum"] += wR["win_evals"]
                # achiever self-consistency (O(1) checks)
                for ext, sgn in ((wW["hi"], 1), (wW["lo"], -1)):
                    if ext is not None:
                        pt = ext[2]
                        check(pt in Dset and pt != q1 and pt != q2,
                              "C achiever in D")
                        check(A_of(q1, q2, pt) == ext[0]
                              and B_of(q1, v, pt) == ext[1],
                              "C achiever A/B consistent")
                        check(ext[1] * sgn > 0, "C achiever B side")
                if wW["hi"] is None:
                    st["hi_none"] += 1
                if wW["lo"] is None:
                    st["lo_none"] += 1
                if wW["hi"] is not None and \
                        A_of(q1, q2, wW["hi"][2]) <= 0:
                    st["hi_in_disk"] += 1
                if wW["lo"] is not None and \
                        A_of(q1, q2, wW["lo"][2]) <= 0:
                    st["lo_in_disk"] += 1
                # witness lambda* and full O(|D|) verification
                if wW["hi"] is None and wW["lo"] is None:
                    lam = F(0)
                    width = None
                elif wW["lo"] is None:
                    lam = f_of(wW["hi"]) - 1
                    width = None
                elif wW["hi"] is None:
                    lam = f_of(wW["lo"]) + 1
                    width = None
                else:
                    t_hi_d = f_of(wW["hi"])
                    t_lo_d = f_of(wW["lo"])
                    lam = (t_hi_d + t_lo_d) / 2
                    width = t_hi_d - t_lo_d
                ok = True
                for p in D:
                    if p == q1 or p == q2:
                        continue
                    Ap = A_of(q1, q2, p)
                    Bp = B_of(q1, v, p)
                    if Ap - 2 * lam * Bp <= 0:
                        ok = False
                        break
                check(ok, "C witness lambda* positivity")
                st["witness_verified"] += 1
                if wW["certified"]:
                    st["band_certified"] += 1
                    if wW["certified_in_window"]:
                        st["band_certified_in_window"] += 1
                    csh = shell_of(wW["certified_r4"], d2,
                                   ceil_sqrt(d2))
                    ckey = str(csh)
                    st["cert_shell_hist"][ckey] = \
                        st["cert_shell_hist"].get(ckey, 0) + 1
                else:
                    st["band_exhaust"] += 1
                st["band_probes_sum"] += wW["probes"]
                st["band_evals_sum"] += wW["evals"]
                st["band_bchecks_sum"] += wW["bchecks"]
                bpk = str(min(wW["probes"], 64))
                st["band_probe_hist"][bpk] = \
                    st["band_probe_hist"].get(bpk, 0) + 1
                # band statistics
                if wW["lo"] is not None and wW["hi"] is not None:
                    if f_of(wW["lo"]) < 0 < f_of(wW["hi"]):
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
                # GEN-THIGH O(1)-endpoint split for band pairs
                if bind_in and not refl_in:
                    st["lat_band_hio1"] += 1
                elif refl_in and not bind_in:
                    st["lat_band_loo1"] += 1
                elif not bind_in and not refl_in:
                    st["lat_band_noo1"] += 1
                # sample certificates (first 2 per position)
                if len(samples) < 2:
                    samples.append({
                        "family": fam, "n_occ": n_occ, "seed": seed,
                        "q1": list(q1), "q2": list(q2),
                        "d2": d2, "g": g,
                        "T_hi": [f_of(wW["hi"]).numerator,
                                 f_of(wW["hi"]).denominator]
                        if wW["hi"] is not None else None,
                        "T_lo": [f_of(wW["lo"]).numerator,
                                 f_of(wW["lo"]).denominator]
                        if wW["lo"] is not None else None,
                        "hi_pt": list(wW["hi"][2])
                        if wW["hi"] is not None else None,
                        "lo_pt": list(wW["lo"][2])
                        if wW["lo"] is not None else None,
                        "lam_star": [lam.numerator, lam.denominator],
                        "width": [width.numerator, width.denominator]
                        if width is not None else None,
                        "probes": wW["probes"], "evals": wW["evals"],
                        "bchecks": wW["bchecks"],
                        "certified": wW["certified"],
                        "certified_r4": wW["certified_r4"],
                        "win_probes": wR["win_probes"],
                        "binder_in_D": bind_in, "refl_in_D": refl_in,
                        "lat_T_hi": [t_hi.numerator,
                                     t_hi.denominator]})
    st["naive_evals"] = st["pairs"] * dm2
    st["pipeline1_evals"] = st["tests"] + st["unresolved"] * dm2
    return st, samples


AGG_KEYS = ["pairs", "rej_midrow", "rej_blocker", "avail_unit",
            "unresolved", "unres_empty", "unres_nonempty", "tests",
            "brute_evals", "naive_evals", "pipeline1_evals",
            "certs_verified", "false_reject", "false_avail",
            "walk_closed", "walk_closed_in_window",
            "probes_close_sum", "evals_close_sum", "bchecks_close_sum",
            "win_probes_sum", "win_evals_sum",
            "band_pairs", "band_certified", "band_exhaust",
            "band_certified_in_window",
            "band_probes_sum", "band_evals_sum", "band_bchecks_sum",
            "band_brute_agree", "witness_verified",
            "hi_none", "lo_none", "lam0_in_band",
            "width_lt_half", "width_lt_1", "width_lt_2",
            "width_lt_4", "width_lt_8", "width_ge_8",
            "hi_in_disk", "lo_in_disk",
            "lat_checked", "lat_binder_in_D", "lat_refl_in_D",
            "lat_both_in_D", "lat_both_in_D_empty",
            "lat_both_in_D_nonempty", "lat_hi_equal", "lat_lo_equal",
            "lat_band_hio1", "lat_band_loo1", "lat_band_noo1"]

HIST_KEYS = ["shell_found_hist", "probe_hist", "cert_shell_hist",
             "band_probe_hist"]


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
    # ---- pins (part B: published level-1/brute baseline) ----
    ov = aggregate(positions)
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
    check(ov["probe_hist"] == PIN_PROBE_HIST,
          "C pin probe_hist")
    check(ov["closed_at_k"] == PIN_CLOSED_AT_K, "C pin closed_at_k")
    check(ov["cost_at_k"] == PIN_COST_AT_K, "C pin cost_at_k")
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
    tot_bandwalk = 0
    tot_bandwalk_guarded16 = 0
    tot_bandwalk_best = 0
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
        # new pipeline: level-1 + full-board band walk, no fallback;
        # closing pairs pay probes+evals+bchecks at closure, band
        # pairs pay probes+evals+bchecks at certification/exhaust
        walk_cost = (r["probes_close_sum"] + r["evals_close_sum"]
                     + r["bchecks_close_sum"]
                     + r["band_probes_sum"] + r["band_evals_sum"]
                     + r["band_bchecks_sum"])
        bw = r["tests"] + walk_cost
        tot_bandwalk += bw
        tot_bandwalk_best += min(r["pipeline1_evals"], bw)
        if dm2 <= 16:
            tot_bandwalk_guarded16 += r["pipeline1_evals"]
        else:
            tot_bandwalk_guarded16 += bw
    d["naive"] = tot_naive
    d["pipeline1"] = tot_pipe1
    d["pipeline2p_at_k"] = tot_p2p
    d["pipeline2p_K16"] = tot_p2p[2]
    d["pipeline2p_guarded_K16"] = tot_guarded16
    d["bandwalk_pipeline"] = tot_bandwalk
    d["bandwalk_pipeline_guarded16"] = tot_bandwalk_guarded16
    d["bandwalk_pipeline_best"] = tot_bandwalk_best
    # pins
    check(tot_naive == PIN_NAIVE, "D pin naive")
    check(tot_pipe1 == PIN_PIPELINE1, "D pin pipeline1")
    check(tot_p2p[2] == PIN_PIPELINE2P_K16, "D pin pipeline2p K16")
    check(tot_guarded16 == PIN_PIPELINE2P_GUARDED_K16,
          "D pin pipeline2p guarded K16")
    # cost split
    d["walk_cost_split"] = {
        "closed_empty_probes": ov["probes_close_sum"],
        "closed_empty_evals": ov["evals_close_sum"],
        "closed_empty_bchecks": ov["bchecks_close_sum"],
        "band_probes": ov["band_probes_sum"],
        "band_evals": ov["band_evals_sum"],
        "band_bchecks": ov["band_bchecks_sum"],
        "window_snapshot_probes": ov["win_probes_sum"],
        "window_snapshot_evals": ov["win_evals_sum"]}
    if ov["band_pairs"]:
        d["mean_band_probes"] = [ov["band_probes_sum"], ov["band_pairs"]]
        d["mean_window_probes"] = [ov["win_probes_sum"],
                                   ov["band_pairs"]]
        d["mean_band_bchecks"] = [ov["band_bchecks_sum"],
                                  ov["band_pairs"]]
        d["band_certified_fraction"] = [ov["band_certified"],
                                        ov["band_pairs"]]
    # residue brute comparison (what the old pipeline paid per residue
    # pair: dm2 evals each; recomputed from per-position data)
    tot_residue_dm2 = 0
    for r in positions:
        dm2 = max(0, r["dsize"] - 2)
        tot_residue_dm2 += r["band_pairs"] * dm2
    d["residue_brute_cost"] = tot_residue_dm2
    d["residue_walk_cost"] = (ov["band_probes_sum"]
                              + ov["band_evals_sum"]
                              + ov["band_bchecks_sum"])
    return d


# ---------------------------------------------------------------- main
def main():
    os.makedirs("output", exist_ok=True)
    log = {}
    print("part A: theory (identities, laws, BAND-FINAL, witness, "
          "GEN-THIGH)", flush=True)
    log["part_a"] = part_a()
    print("part A done: %s" % json.dumps(log["part_a"], sort_keys=True),
          flush=True)
    print("part B/C: baseline replication + band walk measurement",
          flush=True)
    log["part_bc"] = part_bc()
    ov = log["part_bc"]["overall"]
    print("part B/C done: unres_empty=%d band_pairs=%d certified=%d"
          % (ov["unres_empty"], ov["band_pairs"], ov["band_certified"]),
          flush=True)
    print("part D: pipeline accounting", flush=True)
    log["part_d"] = part_d(log["part_bc"])
    log["checks"] = CHECKS
    log["failures"] = len(FAILS)
    # compact per-position rows
    rows = []
    for r in log["part_bc"]["positions"]:
        rows.append({k: r[k] for k in (
            "family", "n_occ", "seed", "dsize", "pairs", "unresolved",
            "unres_empty", "unres_nonempty", "tests",
            "walk_closed", "band_pairs", "band_certified",
            "band_exhaust", "band_certified_in_window",
            "probes_close_sum", "bchecks_close_sum", "win_probes_sum",
            "band_probes_sum", "band_evals_sum", "band_bchecks_sum",
            "closed_at_k", "cost_at_k",
            "pipeline1_evals", "naive_evals")})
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
    with open("output/bandwalk-log.json", "w", encoding="utf-8") as fh:
        json.dump(log, fh, sort_keys=True, indent=1)
        fh.write("\n")
    pd = log["part_d"]
    if "mean_band_probes" in pd:
        mp = pd["mean_band_probes"]
        mw = pd["mean_window_probes"]
        print("mean band probes %d/%d = %.4f vs window %d/%d = %.4f"
              % (mp[0], mp[1], mp[0] / mp[1],
                 mw[0], mw[1], mw[0] / mw[1]), flush=True)
        print("residue brute %d vs walk %d"
              % (pd["residue_brute_cost"], pd["residue_walk_cost"]),
              flush=True)
    print("bandwalk pipeline %d vs pipeline1 %d vs naive %d"
          % (pd["bandwalk_pipeline"], pd["pipeline1"], pd["naive"]),
          flush=True)
    if FAILS:
        print("BANDWALK_FAIL checks=%d failures=%d" % (CHECKS, len(FAILS)))
        for lab in FAILS[:50]:
            print("  " + lab)
        sys.exit(1)
    print("BANDWALK_OK checks=%d failures=0" % CHECKS)


if __name__ == "__main__":
    main()
