#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""K2378 kit: level-2 generalized blocker pair pruning (L2PRUNE).

Long lane 0330z, 2026-12-15. Closes K2370 next-task (a): the level-2
fallback for the missed-prune residue of the in-game O(1) two-tie
candidate pruner (IGPRUNE, K2370): 114,309 level-1-UNRESOLVED pairs
whose band is actually empty over the measured synthetic in-game
positions (229 positions: uniform fill 11 levels x 20 seeds +
structured 3 families, identical generators and LCG constants).

Level-1 (K2370) decides a candidate pair {q1, q2} over domain D:
  REJECT_MIDROW   an intermediate segment point lies in D (killer),
  REJECT_BLOCKER  the 2-4 closed-form bbox blockers near the midpoint
                  lie in D on both B-sides,
  AVAILABLE_UNIT  d2 = 1 (lambda = 0 Thales witness),
  UNRESOLVED      fall back to the exact O(|D|) band computation.
On the K2370 measurement 90.4% of the UNRESOLVED pairs were actually
empty (missed prunes): the closed-form certificate points happened to
be occupied while the band was still empty.

Level-2 generalizes the blocker search from the 2-4 closed-form
points to ALL points near the segment, with two implementations of the
SAME scan (cross-checked pair by pair):

  l2_scan (reference): iterate D once, filter the window
      4|p-m|^2 <= (s+2H)^2 (s = ceil(sqrt(d2))), scan by increasing
      4|p-m|^2 with running cross-mult extremes.
      Cost ~ 2|D| per pair (dominated by the D pass).

  l2p_scan (pipeline): precomputed PROBE LISTS.  For a probe offset
      u = p - q1 the quantities r4 = |2u-d|^2, A = u.(u-d),
      B = v.u depend ONLY on the displacement d = q2-q1, so the
      ordered probe list (r4, ux, uy, A, B) is a function of d alone
      and is memoized per d-class.  Per pair the scan walks the list,
      checks board bounds + occupancy, and stops at the first
      contradiction.  Cost ~ (probes walked) per pair, O(1) for
      shallow certificates.

  Both scan shell 0 = the Thales disk (A(p) <= 0) first, then shells
  k = 1..H (4|p-m|^2 <= (s+2k)^2), maintain running extremes
    hi = argmin f = A/(2B) over B>0 scanned free points,
    lo = argmax f over B<0 scanned free points,
  and stop at the first contradiction f(hi) <= f(lo)
  -> REJECT_BLOCKER_L2 with the O(1) certificate (ppos=hi, pneg=lo).

Theory (hand proofs; machine-checked in part A and on every measured
pair in part C):

  LEMMA DISK-PAIR.  A(p) = |p-m|^2 - d^2/4 (closed Thales disk).
  If D contains p+, p- with A(p+) <= 0, B(p+) > 0, A(p-) <= 0,
  B(p-) < 0, then f(p+) <= 0 <= f(p-), and the cross-mult certificate
  A(p+)*B(p-) >= A(p-)*B(p+) holds.  Any two Thales-disk points of D
  on opposite B-sides empty the band.

  LEMMA BINDER-IN-DISK.  If the band over D is empty and D has no
  killer, both binders lo (argmax f, B<0) and hi (argmin f, B>0)
  exist, and at least one has A <= 0 (lies in the closed Thales
  disk).  [If both had A > 0 then f(hi) > 0 > f(lo) and the band
  would be nonempty.]

  LEMMA DISK-BINDER-MAX.  If the disk meets the B<0 side of D, the
  low binder is the max-f disk point of that side (outside-disk B<0
  points have f < 0 <= disk f); symmetrically for the B>0 side.

  THEOREM L2-GUARANTEE.  Killer-free D (level-1 UNRESOLVED guarantees
  killer-freeness: B=0 & A<=0 points are exactly the closed-segment
  lattice points, all tested by the midrow check), empty band:
   (i) the disk meets both B-sides  => the scan closes at shell 0
       (the disk-side running extremes satisfy f(hi) <= 0 <= f(lo));
   (ii) the disk meets exactly one side and the binder of the other
        side lies inside the window => the scan closes with
        shell_found <= shell(outer binder) (by DISK-BINDER-MAX the
        disk-side running extreme is already the true binder after
        shell 0, and scanning the outer binder triggers the
        contradiction).
  Consequently every unclosed empty pair has its outer binder
  strictly outside the window, and every empty band leaves at least
  one disk point of D on some B-side: the missed-prune residue is
  exactly "the domain carved the Thales disk down to (at most) one
  B-side, or pushed the outer binder out of the window".

  COROLLARY CERT-DISK-ANCHOR.  Every L2 certificate contains at least
  one Thales-disk point (the disk-side running extreme is never
  replaced by an outside-disk point: outside f has the wrong sign).

Parts:
  A  theory: disk identity, f-sign laws, DISK-PAIR cross-mult law,
     killer characterization, shell decomposition/nesting, probe-list
     laws (d-only parametrization), and the lemmas + L2-GUARANTEE +
     l2/l2p agreement on random small domains (8x8, LCG fills, H=2).
  B  baseline replication: fresh level-1 + exact band on the same 229
     positions, pinned to the published igprune-log.json aggregates
     (sha256
     d9fc015f351965f20b973d15d52ffc00e583fb1f6bd714d71a0f28c3bddf0b39;
     byte-identical local rerun verified).
  C  level-2 measurement on every level-1-UNRESOLVED pair with BOTH
     scans: closed fraction, shell distribution, cost (reference and
     probe), certificate verification, no-false-reject, per-pair
     L2-GUARANTEE checks, l2/l2p per-pair agreement, probe-position
     distribution.
  D  pipeline accounting: level-1 vs level-1+L2(reference) vs
     level-1+L2P(budget K) vs naive, horizon curve H = 0..4 and
     probe-budget curve K in {4,8,16,32,64,128,FULL}.

Exact arithmetic only (int + Fraction).  No floats, no timestamps.
LCG constants as published in K2370.  Three runs byte-identical.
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
    """Shell index: 0 = Thales disk (4|p-m|^2 <= d^2); k >= 1 smallest
    with r4 <= (s+2k)^2.  Monotone in r4."""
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
    """Closed-form bbox blockers for g = 1, d2 >= 2 (K2368 BBOX-EMPTY).

    ('near2', pts): mixed parity, the two lattice points at distance
    1/2 from the midpoint; ('near4', pts): both odd, the 2 (d2 = 2) or
    4 corner-adjacent points around the midpoint minus the pair.
    """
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


# ---------------------------------------------------------------- level-2
def l2_scan(D, q1, q2, H):
    """Level-2 reference scan (D pass) with horizon H.

    Iterates D once (reads), filters the window, scans by increasing
    4|p-m|^2 with running cross-mult extremes, stops at the first
    contradiction.  Deterministic (sort key (r4, x, y)).

    Returns dict:
      closed, cert = (ppos, pneg) | None, shell_found (-1 if unclosed),
      disk_pos / disk_neg (complete only when the scan covered all of
      shell 0: unclosed, or closed with shell_found >= 1),
      tests (D reads), evals (B computes + r4 computes + A computes),
      cost_close (tests+evals at closing, 0 if unclosed),
      snap[k] = tests+evals after scanning all points of shells <= k
      with horizon k (for k < shell_found: partial cost; for
      k >= shell_found: cost_close; unclosed: full window(k) cost).
    """
    dx, dy, v, d2, g = pair_geom(q1, q2)
    vx, vy = v
    q1x, q1y = q1
    q2x, q2y = q2
    mx2 = q1[0] + q2[0]
    my2 = q1[1] + q2[1]
    s = ceil_sqrt(d2)
    lim = (s + 2 * H) ** 2
    cand = []
    tests = 0
    evals = 0
    for p in D:
        tests += 1
        if p == q1 or p == q2:
            continue
        B = vx * (p[0] - q1x) + vy * (p[1] - q1y)
        evals += 1
        if B == 0:
            continue
        r4 = (2 * p[0] - mx2) ** 2 + (2 * p[1] - my2) ** 2
        evals += 1
        if r4 > lim:
            continue
        cand.append((r4, p[0], p[1], B))
    cand.sort()
    hi = None
    lo = None
    closed = False
    cert = None
    shell_found = -1
    cost_close = 0
    disk_pos = False
    disk_neg = False
    snap = [None] * (H + 1)
    prev_shell = 0
    for (r4, px, py, B) in cand:
        sh = 0 if r4 <= d2 else shell_of(r4, d2, s)
        if sh > prev_shell:
            for k in range(prev_shell, sh):
                snap[k] = tests + evals
            prev_shell = sh
        A = (px - q1x) * (px - q2x) + (py - q1y) * (py - q2y)
        evals += 1
        if r4 <= d2:
            if B > 0:
                disk_pos = True
            else:
                disk_neg = True
        if B > 0:
            if hi is None or A * hi[1] < hi[0] * B:
                hi = (A, B, (px, py))
        else:
            if lo is None or A * lo[1] > lo[0] * B:
                lo = (A, B, (px, py))
        if hi is not None and lo is not None and hi[0] * lo[1] >= lo[0] * hi[1]:
            closed = True
            cert = (hi[2], lo[2])
            shell_found = sh
            cost_close = tests + evals
            break
    if closed:
        for k in range(shell_found):
            if snap[k] is None:
                snap[k] = cost_close
        for k in range(shell_found, H + 1):
            snap[k] = cost_close
    else:
        c = tests + evals
        for k in range(H + 1):
            if snap[k] is None:
                snap[k] = c
    return {"closed": closed, "cert": cert, "shell_found": shell_found,
            "disk_pos": disk_pos, "disk_neg": disk_neg,
            "tests": tests, "evals": evals, "cost_close": cost_close,
            "snap": snap}


def cost_at_h(l2, Hk):
    """Pipeline cost of the L2 reference stage at horizon Hk <= H_MAX."""
    if l2["closed"] and l2["shell_found"] <= Hk:
        return l2["cost_close"]
    return l2["snap"][Hk]


# ---------------------------------------------------------------- probes
PROBE_MEMO = {}


def probe_list(dx, dy):
    """Ordered probe list for displacement d = (dx, dy), memoized.

    Entries (r4, ux, uy, A, B) for offsets u = p - q1 with
    r4 = |2u-d|^2 <= (s+2*H_MAX)^2, u != 0, u != d, B = v.u != 0,
    A = u.(u-d), sorted by (r4, ux, uy).  Depends only on d.
    """
    key = (dx, dy)
    lst = PROBE_MEMO.get(key)
    if lst is not None:
        return lst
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
    lst.sort()
    PROBE_MEMO[key] = lst
    return lst


def l2p_scan(occ, q1, q2, K=K_FULL):
    """Level-2 probe scan with budget K (None = full list).

    occ: occupancy grid, occ[x][y] = 1 iff (x, y) in D.
    Walks the memoized probe list for d = q2-q1; each walked entry
    costs one probe (board-bounds + occupancy check); free on-board
    probes additionally cost one eval (extreme update with the
    precomputed A, B).  Stops at the first contradiction or after K
    probes.  Same scan order and same certificates as l2_scan.

    Returns dict: closed, cert, shell_found, probes, evals.
    """
    q1x, q1y = q1
    dx = q2[0] - q1x
    dy = q2[1] - q1y
    d2 = dx * dx + dy * dy
    s = ceil_sqrt(d2)
    lst = probe_list(dx, dy)
    hi = None
    lo = None
    probes = 0
    evals = 0
    for (r4, ux, uy, A, B) in lst:
        probes += 1
        if probes > K:
            probes = K
            break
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
            sh = 0 if r4 <= d2 else shell_of(r4, d2, s)
            return {"closed": True, "cert": (hi[2], lo[2]),
                    "shell_found": sh, "probes": probes, "evals": evals}
    return {"closed": False, "cert": None, "shell_found": -1,
            "probes": probes, "evals": evals}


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


# ---------------------------------------------------------------- part A
def part_a():
    n = {"disk_id": 0, "fsign": 0, "diskpair": 0, "killer": 0, "shell": 0,
         "probe": 0, "probe_classes": 0,
         "small_domains": 0, "small_pairs": 0, "small_empty": 0,
         "small_diskpair_closed": 0, "small_guarantee": 0,
         "small_agree": 0}
    # A1: disk identity A = |p-m|^2 - d^2/4 (Fractions, grid)
    for (ox, oy) in ((0, 0), (2, -1)):
        for dx in range(-3, 4):
            for dy in range(-3, 4):
                if dx == 0 and dy == 0:
                    continue
                q1 = (ox, oy)
                q2 = (ox + dx, oy + dy)
                d2 = dx * dx + dy * dy
                m = (F(q1[0] + q2[0], 2), F(q1[1] + q2[1], 2))
                for px in range(-2, 3):
                    for py in range(-2, 3):
                        p = (px, py)
                        lhs = A_of(q1, q2, p)
                        rhs = ((p[0] - m[0]) ** 2 + (p[1] - m[1]) ** 2
                               - F(d2, 4))
                        check(lhs == rhs, "A disk identity")
                        n["disk_id"] += 1
    # A2: f-sign laws (A <= 0 -> f sign = -sign(B); A > 0 -> sign(B))
    for A in list(range(-8, 9)):
        for B in list(range(-8, 0)) + list(range(1, 9)):
            f = F(A, 2 * B)
            if A <= 0:
                ok = (f <= 0) if B > 0 else (f >= 0)
            else:
                ok = (f > 0) if B > 0 else (f < 0)
            check(ok, "A f-sign law")
            n["fsign"] += 1
    # A3: DISK-PAIR cross-mult law (A1 <= 0, B1 > 0, A2 <= 0, B2 < 0)
    for A1 in range(-4, 1):
        for B1 in range(1, 6):
            for A2 in range(-4, 1):
                for B2 in range(-5, 0):
                    check(A1 * B2 >= A2 * B1, "A disk-pair cross-mult")
                    f1 = F(A1, 2 * B1)
                    f2 = F(A2, 2 * B2)
                    check(f1 <= 0 <= f2, "A disk-pair f sandwich")
                    n["diskpair"] += 2
    # A4: killer characterization: B=0 & A<=0 <=> closed-segment point
    for (ox, oy) in ((0, 0), (3, 7)):
        for dx in range(-6, 7):
            for dy in range(-6, 7):
                if dx == 0 and dy == 0:
                    continue
                g = gcd(abs(dx), abs(dy))
                q1 = (ox, oy)
                q2 = (ox + dx, oy + dy)
                v = (-dy, dx)
                seg = set()
                for k in range(g + 1):
                    seg.add((q1[0] + k * dx // g, q1[1] + k * dy // g))
                xlo, xhi = min(ox, ox + dx), max(ox, ox + dx)
                ylo, yhi = min(oy, oy + dy), max(oy, oy + dy)
                for px in range(xlo - 3, xhi + 4):
                    for py in range(ylo - 3, yhi + 4):
                        p = (px, py)
                        is_seg = p in seg
                        is_killer = (B_of(q1, v, p) == 0
                                     and A_of(q1, q2, p) <= 0)
                        check(is_seg == is_killer, "A killer characterization")
                        n["killer"] += 1
    # A5: shell decomposition: shell 0 <=> A <= 0; nesting; partition
    for q1 in ((0, 0), (3, 4), (10, 5)):
        for q2 in ((10, 10), (7, 2), (10, 0), (0, 10), (5, 10)):
            if q1 == q2:
                continue
            dx, dy, v, d2, g = pair_geom(q1, q2)
            s = ceil_sqrt(d2)
            mx2 = q1[0] + q2[0]
            my2 = q1[1] + q2[1]
            seen = {}
            for p in BOARD:
                if p == q1 or p == q2:
                    continue
                r4 = (2 * p[0] - mx2) ** 2 + (2 * p[1] - my2) ** 2
                sh = shell_of(r4, d2, s)
                A = A_of(q1, q2, p)
                check((sh == 0) == (A <= 0), "A shell0 is disk")
                n["shell"] += 1
                if r4 <= (s + 2 * H_MAX) ** 2:
                    check(sh <= H_MAX, "A shell within horizon")
                    n["shell"] += 1
                    key = (p[0], p[1])
                    check(key not in seen, "A shell partition unique")
                    seen[key] = sh
            # nesting: window(H) subset window(H+1) via shell monotonicity
            for p in BOARD:
                if p == q1 or p == q2:
                    continue
                r4 = (2 * p[0] - mx2) ** 2 + (2 * p[1] - my2) ** 2
                sh = shell_of(r4, d2, s)
                for k in range(H_MAX):
                    inside_k = sh <= k
                    inside_k1 = sh <= k + 1
                    check((not inside_k) or inside_k1, "A window nesting")
                    n["shell"] += 1
    # A6: probe-list laws: d-only parametrization, order, completeness
    for dx in range(0, 11):
        for dy in range(0, 11):
            if dx == 0 and dy == 0:
                continue
            q1 = (0, 0)
            q2 = (dx, dy)
            d2 = dx * dx + dy * dy
            v = (-dy, dx)
            s = ceil_sqrt(d2)
            lim = (s + 2 * H_MAX) ** 2
            lst = probe_list(dx, dy)
            n["probe_classes"] += 1
            prev = None
            for (r4, ux, uy, A, B) in lst:
                p = (ux, uy)
                check(r4 == (2 * ux - dx) ** 2 + (2 * uy - dy) ** 2,
                      "A probe r4 formula")
                check(A == A_of(q1, q2, p), "A probe A formula")
                check(B == B_of(q1, v, p), "A probe B formula")
                check(B != 0, "A probe B nonzero")
                check(p != q1 and p != q2, "A probe not pair")
                check(r4 <= lim, "A probe within window")
                check(prev is None or prev <= (r4, ux, uy),
                      "A probe sorted")
                prev = (r4, ux, uy)
                n["probe"] += 7
            # completeness: every lattice point of the window with B!=0
            # (minus the pair) is in the list exactly once
            expect = set()
            r = s + 2 * H_MAX
            for ux in range((dx - r + 1) // 2, (dx + r) // 2 + 1):
                for uy in range((dy - r + 1) // 2, (dy + r) // 2 + 1):
                    if (ux, uy) == (0, 0) or (ux, uy) == (dx, dy):
                        continue
                    if v[0] * ux + v[1] * uy == 0:
                        continue
                    r4 = (2 * ux - dx) ** 2 + (2 * uy - dy) ** 2
                    if r4 <= lim:
                        expect.add((ux, uy))
            got = set((ux, uy) for (r4, ux, uy, A, B) in lst)
            check(got == expect, "A probe completeness")
            check(len(lst) == len(expect), "A probe no duplicates")
            n["probe"] += 2
    # A7: lemmas + L2-GUARANTEE + l2/l2p agreement on small domains
    small_board = [(x, y) for x in range(8) for y in range(8)]
    Hs = 2
    for n_occ in (6, 12, 20, 28, 36, 44):
        for seed in range(1, 5):
            D = uniform_position(small_board, n_occ, seed)
            Dset = set(D)
            occ = [[0] * (N + 1) for _ in range(N + 1)]
            for (x, y) in D:
                occ[x][y] = 1
            n["small_domains"] += 1
            for q1, q2 in combinations(D, 2):
                n["small_pairs"] += 1
                band = brute_band(q1, q2, D)
                dx, dy, v, d2, g = pair_geom(q1, q2)
                l2 = l2_scan(D, q1, q2, Hs)
                l2p = l2p_scan(occ, q1, q2)
                # l2 window is Hs=2; l2p list is H_MAX=4: restrict
                # comparison to closed status within horizon Hs via
                # shell_found <= Hs (l2p may close beyond Hs)
                if l2["closed"]:
                    check(l2p["closed"], "A7 l2p closes when l2 does")
                    check(l2["cert"] == l2p["cert"], "A7 cert agreement")
                    check(l2["shell_found"] == l2p["shell_found"],
                          "A7 shell agreement")
                    n["small_agree"] += 3
                # disk occupancy computed directly from D (independent)
                dpos = any(A_of(q1, q2, p) <= 0 and B_of(q1, v, p) > 0
                           for p in D if p != q1 and p != q2)
                dneg = any(A_of(q1, q2, p) <= 0 and B_of(q1, v, p) < 0
                           for p in D if p != q1 and p != q2)
                if band["nonempty"]:
                    check(not (dpos and dneg), "A7 nonempty disk one side")
                    check(not l2["closed"], "A7 nonempty not closed")
                    n["shell"] += 2
                    continue
                n["small_empty"] += 1
                lo, hi = band["lo"], band["hi"]
                if band["killer"] is not None:
                    continue
                check(lo is not None and hi is not None,
                      "A7 empty no killer both binders")
                n["shell"] += 1
                check(lo[0] <= 0 or hi[0] <= 0, "A7 binder in disk")
                n["shell"] += 1
                if dpos and dneg:
                    # disk meets both sides -> must close at shell 0
                    check(l2["closed"] and l2["shell_found"] == 0,
                          "A7 disk-both closes at shell 0")
                    n["small_diskpair_closed"] += 1
                    continue
                # disk meets exactly one side (BINDER-IN-DISK: >= 1)
                check(dpos or dneg, "A7 empty disk at least one side")
                n["shell"] += 1
                # outer binder = the one with A > 0
                s = ceil_sqrt(d2)
                mx2 = q1[0] + q2[0]
                my2 = q1[1] + q2[1]
                outer = None
                if lo is not None and lo[0] > 0:
                    outer = lo[2]
                if hi is not None and hi[0] > 0:
                    check(outer is None, "A7 exactly one outer binder")
                    outer = hi[2]
                check(outer is not None, "A7 outer binder exists")
                n["shell"] += 1
                r4o = ((2 * outer[0] - mx2) ** 2 + (2 * outer[1] - my2) ** 2)
                sh_o = shell_of(r4o, d2, s)
                if sh_o <= Hs:
                    check(l2["closed"], "A7 guarantee closes")
                    check(l2["shell_found"] <= sh_o,
                          "A7 guarantee shell bound")
                    n["small_guarantee"] += 1
                else:
                    check(not l2["closed"], "A7 outer beyond horizon")
                    n["small_guarantee"] += 1
                if l2["closed"]:
                    ppos, pneg = l2["cert"]
                    check(verify_cert(Dset, q1, q2, ("blocker", ppos, pneg)),
                          "A7 cert verify")
                    check(A_of(q1, q2, ppos) <= 0 or A_of(q1, q2, pneg) <= 0,
                          "A7 cert disk anchor")
                    n["shell"] += 2
    return n


# ---------------------------------------------------------------- measure
def measure_position(fam, n_occ, seed, D):
    Dset = set(D)
    occ = occ_grid(D)
    st = {"family": fam, "n_occ": n_occ, "seed": seed, "dsize": len(D),
          "pairs": 0, "rej_midrow": 0, "rej_blocker": 0, "avail_unit": 0,
          "unresolved": 0, "unres_empty": 0, "unres_nonempty": 0,
          "tests": 0, "brute_evals": 0, "certs_verified": 0,
          "false_reject": 0, "false_avail": 0,
          "l2_closed_empty": 0, "l2_unclosed_empty": 0, "l2_nonempty": 0,
          "l2_tests": 0, "l2_evals": 0, "l2_certs_verified": 0,
          "l2_agree": 0,
          "shell_found_hist": {}, "outer_shell_hist": {},
          "probe_hist": {},
          "l2_cost_at_h": [0] * (H_MAX + 1),
          "closed_at_h": [0] * (H_MAX + 1),
          "l2_cost_closed": 0, "l2_cost_unclosed_empty": 0,
          "l2_cost_nonempty": 0,
          "l2p_cost_at_k": [0] * len(K_GRID) + [0],
          "l2p_closed_at_k": [0] * len(K_GRID) + [0],
          "l2p_probes_closed": 0, "l2p_evals_closed": 0,
          "l2p_probes_full": 0, "l2p_evals_full": 0}
    dm2 = max(0, len(D) - 2)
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
            # ---- level-2 reference scan ----
            l2 = l2_scan(D, q1, q2, H_MAX)
            st["l2_tests"] += l2["tests"]
            st["l2_evals"] += l2["evals"]
            for k in range(H_MAX + 1):
                st["l2_cost_at_h"][k] += cost_at_h(l2, k)
                if l2["closed"] and l2["shell_found"] <= k:
                    st["closed_at_h"][k] += 1
            # ---- level-2 probe scan (pipeline implementation) ----
            l2p = l2p_scan(occ, q1, q2)
            check(l2["closed"] == l2p["closed"], "C l2/l2p closed agree")
            st["l2_agree"] += 1
            if l2["closed"]:
                check(l2["cert"] == l2p["cert"], "C l2/l2p cert agree")
                check(l2["shell_found"] == l2p["shell_found"],
                      "C l2/l2p shell agree")
                st["l2_agree"] += 2
            # probe-budget accounting
            for ki, K in enumerate(K_GRID + [K_FULL]):
                if l2p["closed"] and l2p["probes"] <= K:
                    st["l2p_cost_at_k"][ki] += (l2p["probes"]
                                                + l2p["evals"])
                    st["l2p_closed_at_k"][ki] += 1
                else:
                    pr = min(l2p["probes"], K)
                    ev = min(l2p["evals"], K)
                    st["l2p_cost_at_k"][ki] += pr + ev
            if l2p["closed"]:
                st["l2p_probes_closed"] += l2p["probes"]
                st["l2p_evals_closed"] += l2p["evals"]
                pk = str(min(l2p["probes"], 64))
                st["probe_hist"][pk] = st["probe_hist"].get(pk, 0) + 1
            else:
                st["l2p_probes_full"] += l2p["probes"]
                st["l2p_evals_full"] += l2p["evals"]
            if l2["closed"]:
                ppos, pneg = l2["cert"]
                check(verify_cert(Dset, q1, q2, ("blocker", ppos, pneg)),
                      "C l2 cert verify")
                st["l2_certs_verified"] += 1
                check(not band["nonempty"], "C l2 no false reject")
                check(A_of(q1, q2, ppos) <= 0 or A_of(q1, q2, pneg) <= 0,
                      "C l2 cert disk anchor")
                if l2["shell_found"] == 0:
                    check(A_of(q1, q2, ppos) <= 0
                          and A_of(q1, q2, pneg) <= 0,
                          "C l2 shell0 cert both in disk")
                sh_key = str(l2["shell_found"])
                st["shell_found_hist"][sh_key] = \
                    st["shell_found_hist"].get(sh_key, 0) + 1
                if band["nonempty"]:
                    st["l2_nonempty"] += 1
                    st["l2_cost_nonempty"] += l2["cost_close"]
                else:
                    st["l2_closed_empty"] += 1
                    st["l2_cost_closed"] += l2["cost_close"]
            else:
                # unclosed: full window scanned, disk flags complete
                if band["nonempty"]:
                    st["l2_nonempty"] += 1
                    st["l2_cost_nonempty"] += l2["tests"] + l2["evals"]
                    check(not (l2["disk_pos"] and l2["disk_neg"]),
                          "C nonempty disk one side")
                else:
                    st["l2_unclosed_empty"] += 1
                    st["l2_cost_unclosed_empty"] += (l2["tests"]
                                                     + l2["evals"])
                    lo, hi = band["lo"], band["hi"]
                    check(lo is not None and hi is not None,
                          "C empty unclosed both binders")
                    check((lo[0] <= 0) or (hi[0] <= 0),
                          "C binder in disk")
                    check((l2["disk_pos"] or l2["disk_neg"])
                          and not (l2["disk_pos"] and l2["disk_neg"]),
                          "C empty unclosed disk exactly one side")
                    outer = None
                    if lo is not None and lo[0] > 0:
                        outer = lo[2]
                    if hi is not None and hi[0] > 0:
                        check(outer is None, "C exactly one outer binder")
                        outer = hi[2]
                    check(outer is not None, "C outer binder exists")
                    if outer is not None:
                        s = ceil_sqrt(d2)
                        mx2 = q1[0] + q2[0]
                        my2 = q1[1] + q2[1]
                        r4o = ((2 * outer[0] - mx2) ** 2
                               + (2 * outer[1] - my2) ** 2)
                        sh_o = shell_of(r4o, d2, s)
                        check(sh_o > H_MAX, "C outer binder beyond horizon")
                        ok_key = str(sh_o)
                        st["outer_shell_hist"][ok_key] = \
                            st["outer_shell_hist"].get(ok_key, 0) + 1
                    # side correspondence (DISK-BINDER-MAX)
                    if l2["disk_neg"]:
                        check(lo is not None and lo[0] <= 0
                              and hi is not None and hi[0] > 0,
                              "C disk-neg side correspondence")
                    if l2["disk_pos"]:
                        check(hi is not None and hi[0] <= 0
                              and lo is not None and lo[0] > 0,
                              "C disk-pos side correspondence")
    st["naive_evals"] = st["pairs"] * dm2
    st["pipeline1_evals"] = st["tests"] + st["unresolved"] * dm2
    st["pipeline2_evals"] = []
    for k in range(H_MAX + 1):
        unclosed_k = st["unresolved"] - st["closed_at_h"][k]
        st["pipeline2_evals"].append(st["tests"] + st["l2_cost_at_h"][k]
                                     + unclosed_k * dm2)
    st["pipeline2p_evals"] = []
    for ki in range(len(K_GRID) + 1):
        unclosed_k = st["unresolved"] - st["l2p_closed_at_k"][ki]
        st["pipeline2p_evals"].append(st["tests"]
                                      + st["l2p_cost_at_k"][ki]
                                      + unclosed_k * dm2)
    return st


AGG_KEYS = ["pairs", "rej_midrow", "rej_blocker", "avail_unit",
            "unresolved", "unres_empty", "unres_nonempty", "tests",
            "brute_evals", "naive_evals", "pipeline1_evals",
            "certs_verified",
            "false_reject", "false_avail",
            "l2_closed_empty", "l2_unclosed_empty", "l2_nonempty",
            "l2_tests", "l2_evals", "l2_certs_verified", "l2_agree",
            "l2_cost_closed", "l2_cost_unclosed_empty", "l2_cost_nonempty",
            "l2p_probes_closed", "l2p_evals_closed",
            "l2p_probes_full", "l2p_evals_full"]


def aggregate(rows):
    agg = {"positions": len(rows)}
    dsizes = set(r["dsize"] for r in rows)
    agg["dsize"] = dsizes.pop() if len(dsizes) == 1 else None
    for k in AGG_KEYS:
        agg[k] = sum(r[k] for r in rows)
    for k in ("l2_cost_at_h", "closed_at_h", "pipeline2_evals",
              "l2p_cost_at_k", "l2p_closed_at_k", "pipeline2p_evals"):
        agg[k] = [sum(r[k][i] for r in rows) for i in
                  range(len(rows[0][k]))]
    shell_hist = {}
    outer_hist = {}
    probe_hist = {}
    for r in rows:
        for k, c in r["shell_found_hist"].items():
            shell_hist[k] = shell_hist.get(k, 0) + c
        for k, c in r["outer_shell_hist"].items():
            outer_hist[k] = outer_hist.get(k, 0) + c
        for k, c in r["probe_hist"].items():
            probe_hist[k] = probe_hist.get(k, 0) + c
    agg["shell_found_hist"] = shell_hist
    agg["outer_shell_hist"] = outer_hist
    agg["probe_hist"] = probe_hist
    p = agg["pairs"]
    rej = agg["rej_midrow"] + agg["rej_blocker"]
    agg["reject_rate"] = [rej, p]
    agg["unresolved_rate"] = [agg["unresolved"], p]
    agg["missed_prune_rate"] = [agg["unres_empty"], p]
    ue = agg["unres_empty"]
    agg["l2_closed_fraction"] = [agg["l2_closed_empty"], ue]
    agg["pipeline1_over_naive"] = [agg["pipeline1_evals"], agg["naive_evals"]]
    agg["pipeline2_over_naive"] = [[agg["pipeline2_evals"][k],
                                    agg["naive_evals"]]
                                   for k in range(H_MAX + 1)]
    agg["pipeline2p_over_naive"] = [[agg["pipeline2p_evals"][k],
                                     agg["naive_evals"]]
                                    for k in range(len(K_GRID) + 1)]
    return agg


# ---------------------------------------------------------------- part B/C
FILLS = [6, 12, 24, 36, 48, 61, 73, 85, 97, 109, 115]

# published K2370 (igprune-log.json, sha256
# d9fc015f351965f20b973d15d52ffc00e583fb1f6bd714d71a0f28c3bddf0b39)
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


def part_bc():
    positions = []
    for n_occ in FILLS:
        for seed in range(1, 21):
            D = uniform_position(BOARD, n_occ, seed)
            positions.append(measure_position("uniform", n_occ, seed, D))
        print("part B/C fill %d done" % n_occ)
    for name, order in (("cluster", CLUSTER_ORDER), ("rows", ROW_ORDER),
                        ("checker", CHECKER_ORDER)):
        for n_occ in (24, 48, 73):
            D = ordered_position(order, n_occ)
            positions.append(measure_position(name, n_occ, 0, D))
        print("part B/C family %s done" % name)
    # ---- pins (part B) ----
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
    # level-1 pipeline replication pin
    check(ov["pipeline1_evals"] == PIN_PIPELINE1, "B pin pipeline1")
    summary_fill = {f: aggregate(by_fill[f]) for f in sorted(by_fill)}
    summary_fam = {fam: aggregate(by_fam[fam]) for fam in by_fam}
    return {"positions": positions, "overall": ov,
            "summary_by_fill": summary_fill,
            "summary_by_family": summary_fam}


# ---------------------------------------------------------------- part D
def part_d(bc):
    ov = bc["overall"]
    d = {"overall": ov}
    # horizon curve (reference scan)
    curve = []
    for k in range(H_MAX + 1):
        curve.append({
            "H": k,
            "closed": ov["closed_at_h"][k],
            "unres_empty": ov["unres_empty"],
            "closed_fraction": [ov["closed_at_h"][k], ov["unres_empty"]],
            "pipeline2": ov["pipeline2_evals"][k],
            "pipeline2_over_naive": [ov["pipeline2_evals"][k],
                                     ov["naive_evals"]],
        })
    d["horizon_curve"] = curve
    # probe-budget curve (pipeline scan)
    pcurve = []
    for ki, K in enumerate(K_GRID + ["FULL"]):
        pcurve.append({
            "K": K,
            "closed": ov["l2p_closed_at_k"][ki],
            "unres_empty": ov["unres_empty"],
            "closed_fraction": [ov["l2p_closed_at_k"][ki],
                                ov["unres_empty"]],
            "pipeline2p": ov["pipeline2p_evals"][ki],
            "pipeline2p_over_naive": [ov["pipeline2p_evals"][ki],
                                      ov["naive_evals"]],
        })
    d["probe_budget_curve"] = pcurve
    # guarded variant: skip L2P when the brute fallback for one pair
    # (|D|-2 evals) is at most the probe budget K (per position: if
    # |D|-2 <= K use the level-1-only pipeline, else L2P(K))
    guarded = []
    for ki, K in enumerate(K_GRID + [K_FULL]):
        tot = 0
        for r in bc["positions"]:
            dm2 = max(0, r["dsize"] - 2)
            if dm2 <= K:
                tot += r["pipeline1_evals"]
            else:
                tot += r["pipeline2p_evals"][ki]
        guarded.append({"K": K, "pipeline2p_guarded": tot,
                        "over_naive": [tot, ov["naive_evals"]]})
    d["pipeline2p_guarded"] = guarded
    # cost split (reference scan)
    d["l2_cost_split"] = {
        "closed_empty": ov["l2_cost_closed"],
        "unclosed_empty": ov["l2_cost_unclosed_empty"],
        "nonempty": ov["l2_cost_nonempty"],
        "tests": ov["l2_tests"],
        "evals": ov["l2_evals"]}
    # probe split
    if ov["l2_closed_empty"]:
        mp_c = [ov["l2p_probes_closed"], ov["l2_closed_empty"]]
    else:
        mp_c = None
    if ov["l2_nonempty"]:
        mp_f = [ov["l2p_probes_full"], ov["l2_nonempty"]]
    else:
        mp_f = None
    d["l2p_cost_split"] = {
        "probes_closed": ov["l2p_probes_closed"],
        "evals_closed": ov["l2p_evals_closed"],
        "probes_full": ov["l2p_probes_full"],
        "evals_full": ov["l2p_evals_full"],
        "mean_probes_closed_num_den": mp_c,
        "mean_probes_full_num_den": mp_f}
    # per-fill table
    tab = {}
    for f, s in bc["summary_by_fill"].items():
        tab[f] = {"unres_empty": s["unres_empty"],
                  "l2_closed_empty": s["l2_closed_empty"],
                  "l2_closed_fraction": s["l2_closed_fraction"],
                  "pipeline1": s["pipeline1_evals"],
                  "pipeline2_H4": s["pipeline2_evals"][H_MAX],
                  "pipeline2p_K16": s["pipeline2p_evals"][2],
                  "pipeline2p_FULL": s["pipeline2p_evals"][-1],
                  "naive": s["naive_evals"]}
    d["by_fill"] = tab
    tabf = {}
    for fam, s in bc["summary_by_family"].items():
        tabf[fam] = {"unres_empty": s["unres_empty"],
                     "l2_closed_empty": s["l2_closed_empty"],
                     "l2_closed_fraction": s["l2_closed_fraction"],
                     "pipeline1": s["pipeline1_evals"],
                     "pipeline2_H4": s["pipeline2_evals"][H_MAX],
                     "pipeline2p_K16": s["pipeline2p_evals"][2],
                     "pipeline2p_FULL": s["pipeline2p_evals"][-1],
                     "naive": s["naive_evals"]}
    d["by_family"] = tabf
    return d


# ---------------------------------------------------------------- main
def main():
    os.makedirs("output", exist_ok=True)
    log = {}
    print("part A: theory (identities, laws, probes, small domains)")
    log["part_a"] = part_a()
    print("part A done: %s" % json.dumps(log["part_a"], sort_keys=True))
    print("part B/C: baseline replication + level-2 measurement")
    log["part_bc"] = part_bc()
    ov = log["part_bc"]["overall"]
    print("part B/C done: unres_empty=%d l2_closed=%d l2p_closed=%d"
          % (ov["unres_empty"], ov["l2_closed_empty"],
             ov["l2p_closed_at_k"][-1]))
    print("part D: pipeline accounting")
    log["part_d"] = part_d(log["part_bc"])
    log["checks"] = CHECKS
    log["failures"] = len(FAILS)
    # compact per-position rows for the log
    rows = []
    for r in log["part_bc"]["positions"]:
        rows.append({k: r[k] for k in (
            "family", "n_occ", "seed", "dsize", "pairs", "unresolved",
            "unres_empty", "unres_nonempty", "tests",
            "l2_closed_empty", "l2_unclosed_empty", "l2_nonempty",
            "l2_tests", "l2_evals", "shell_found_hist", "probe_hist",
            "outer_shell_hist", "pipeline1_evals", "pipeline2_evals",
            "pipeline2p_evals", "naive_evals")})
    log["positions"] = rows
    del log["part_bc"]["positions"]
    with open("output/l2prune-log.json", "w", encoding="utf-8") as fh:
        json.dump(log, fh, sort_keys=True, indent=1)
        fh.write("\n")
    if FAILS:
        print("L2PRUNE_FAIL checks=%d failures=%d" % (CHECKS, len(FAILS)))
        for lab in FAILS[:50]:
            print("  " + lab)
        sys.exit(1)
    print("L2PRUNE_OK checks=%d failures=0" % CHECKS)


if __name__ == "__main__":
    main()
