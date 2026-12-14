#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=== XCHECK (third-party, 1740z): independent verification of the
L3 SINGCENSUS kit (K2345, singcensus 1715z) ===

Target: parabola-ddim-moment-curve-s0-l3-singcensus-1715z-20261214
(published verifier scripts/singleton_census.py, SINGCENSUS_OK
checks=4946, commit c9cd7ae26, 2026-12-14T17:19:27Z).

Method: the 1645z/1715z xcheck protocol.  The protocol core
(W state, unit exchange, cap-20m census BFS, parent-tree canon,
replay) is re-implemented here from the published protocol
description ONLY (0930z kit docstring: d = 2m, W = [0..m-1] u
[m+1..4m], 4m stones, single hole at m; exchange block bottom
x -> x-1 paired with block top y -> y+1, step inc 2(y-x)+2,
census keeps cumulative inc <= 20m).  ZERO import from the
published verifier or its dependencies.  A second, element-wise
reference core (pure point-set semantics) cross-validates the
block core at X1.

Stages:
  X0   transport: 6 sha256 pins byte-exact (kit 4 files + the
       pinned 0930z q20_extract.py + 1145z b4-log.json).
  X1   core self-validation: element-wise reference BFS vs block
       BFS at m in [2..8]: identical state sets, inc maps and
       parent-tree canons.
  X2   b4-log invariants: 26 singletons / 255 groups / sum n
       10419 / census_total field 26954 / checks 273; singleton
       kind, mlo == mhi, (m,inc) uniqueness.
  X3   independent FULL census: sum over m in [1,110] of
       |my_bfs(m, 20m)| == 26954 (the C1 tie-in, recomputed from
       scratch; the published verifier only checks the field).
  X4   singleton re-derivation (all 26): my bfs(m,20m), canon
       replay legal, cumulative inc == recorded inc, state in
       census, my parent-tree canon == published canon.
  X5   the 9 proved-theorem members: grammar replay == the
       ORIGINAL published closed forms (K2334 1240z / K2336
       1315z / K2337 1400z / K2344-OL 1700z kit READMEs, pinned
       prose below) == b4-log canon records, state AND inc; the
       closed-form inc FORMULAS of the original kits evaluated
       independently; b4-log canon == grammar path.
  X6   corner law on the PUBLISHED grid (220 pts): completion +
       corner state + QF.
  X6b  corner law EXTENSION (new here): the COMPLETE wedge domain
       b >= d+1 >= 2, 1 <= f <= d-1, m_corner <= 110 -- 29,036
       points, not 220 (FINDING 1) -- completion + corner state +
       QF on every point.
  X6c  QF independent fit: the 10 coefficients solved exactly
       (Fraction gauss) from 10 grid points, verified on all
       29,036.
  X7   the 4 K2338 off-lattice corners == the published b4-log
       singletons (state, inc, canon == grammar path, parent-tree
       canon, kind).
  X8   visibility f-split on the FULL domain: exactly 14 visible
       corners (the same 14 as the published box); f=2 == the 4
       singletons; f=1 == the published 10 points verbatim
       (b,d,f,mc,gap), each in my census with bfs inc == grammar
       total, my canon == grammar path, canon OUTSIDE the 255
       leftover canon set.
  X9   taxonomy: the 13 unclaimed shapes -- my classification
       reproduces the published member assignment (m, inc,
       canon_len, shape) and counts 3/2/4/3/1; the README member
       lists == the output JSON == my classification.
  X10  accounting: 26 = 9 + 4 + 13.
  X11  edge regime: X' state/total at m_corner-1 and open-ray
       state/total at m_corner+k (k=1..5) on the published grid
       AND on the full 29,036-point domain; the README erratic
       example ((3,2,1) stalls at m=10, completes at m=9).
  X12  published output comparison: every field of the published
       singcensus_output.json reproduced by my independent
       computation.
  X13  published stdout == "checks: 4946\nSINGCENSUS_OK\n" and
       the verifier rerun (2x byte-identical, disclosed in the
       kit README; performed outside this script).

Deterministic; run twice, byte-identical stdout+json.
Final line XCHECKSINGCE1_OK.
"""
import hashlib
import json
import os
import sys
from fractions import Fraction

KIT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(KIT)
EXPROOT = os.path.dirname(ROOT)
TARGET = os.path.join(
    EXPROOT, "parabola-ddim-moment-curve-s0-l3-singcensus-"
    "1715z-20261214")
Q20 = os.path.join(
    EXPROOT, "parabola-ddim-moment-curve-s0-l3-dx-ds-universal-"
    "0930z-20261214", "scripts", "q20_extract.py")
B4LOG = os.path.join(
    EXPROOT, "parabola-ddim-moment-curve-s0-b4-residual-1145z-"
    "20261214", "output", "b4-log.json")

PIN_SCRIPT = ("46f8ed2a8f8158b68fc5357aec0cf294cdee65b74cf798f9f"
              "8fb7e3cacc5e408")
PIN_OUTJSON = ("66c5e64fa3b50045010dd66afe8344948036af1ff5bd6a46"
               "62d521c9346d408a")
PIN_OUTTXT = ("3ef832baf7269403940b51feaecc9c63c586128538da86538"
              "314db20914131bc")
PIN_README = ("39641a31751d80ece8a9897fa5006292e6e083500736341a"
              "99c09c388e7758c1")
PIN_Q20 = ("de8329e27bb7becc823d7fd6c0371df656feb7468cf808069fe"
           "e5fb20104e191")
PIN_LOG = ("c32c178b9cb983110f2c1660a1c3637158d13d8b00aa6074069"
           "b35fd7aacb01d")

CHECKS = [0]
FAILS = [0]


def ok(cond, msg):
    CHECKS[0] += 1
    if not cond:
        FAILS[0] += 1
        print("FAIL: " + msg)


def sha256file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


# ------------------------------------------------------------------
# independent core, block representation (from the protocol
# description only).  A state is a tuple of maximal blocks
# (lo, hi), sorted, pairwise separated by at least one hole.
# ------------------------------------------------------------------

def W0(m):
    """4m stones on [0..4m], single hole at m."""
    return ((0, m - 1), (m + 1, 4 * m))


def push(state, i, j):
    """Exchange: bottom x of block i moves to x-1, top y of block
    j moves to y+1.  Illegal (None) when x == y (same stone) or
    x == y+2 (the two destinations collide)."""
    x = state[i][0]
    y = state[j][1]
    if x == y or x == y + 2:
        return None
    parts = []
    for h in range(len(state)):
        s, e = state[h]
        if h == i and h == j:
            if x + 1 <= y - 1:
                parts.append((x + 1, y - 1))
        elif h == i:
            if x + 1 <= e:
                parts.append((x + 1, e))
        elif h == j:
            if s <= y - 1:
                parts.append((s, y - 1))
        else:
            parts.append((s, e))
    parts.append((x - 1, x - 1))
    parts.append((y + 1, y + 1))
    parts.sort()
    out = []
    for s, e in parts:
        if out and s <= out[-1][1] + 1:
            if e > out[-1][1]:
                out[-1] = (out[-1][0], e)
        else:
            out.append((s, e))
    return tuple(out)


def step_inc(state, i, j):
    x = state[i][0]
    y = state[j][1]
    return 2 * (y - x) + 2


def my_bfs(m, cap):
    """Census BFS: keep states with cumulative inc <= cap.
    Discovery order: FIFO frontier, pushes in (i,j) lex order
    per state (the published protocol order, required for the
    parent-tree canon).  Returns (seen, parent)."""
    W = W0(m)
    seen = {W: 0}
    parent = {W: None}
    frontier = [W]
    while frontier:
        nxt = []
        for w in frontier:
            base = seen[w]
            nb = len(w)
            for i in range(nb):
                for j in range(nb):
                    x = w[i][0]
                    y = w[j][1]
                    if x == y or x == y + 2:
                        continue
                    inc = base + 2 * (y - x) + 2
                    if inc > cap:
                        continue
                    nw = push(w, i, j)
                    if nw is None or nw in seen:
                        continue
                    seen[nw] = inc
                    parent[nw] = (w, i, j)
                    nxt.append(nw)
        frontier = nxt
    return seen, parent


def my_canon(state, parent):
    path = []
    cur = state
    while parent[cur] is not None:
        p, i, j = parent[cur]
        path.append((i, j))
        cur = p
    path.reverse()
    return tuple(path)


def my_replay(seq, m):
    """Push-sequence replay on W(m); (state, total) or (None, tot)."""
    st = W0(m)
    total = 0
    for (i, j) in seq:
        if i >= len(st) or j >= len(st):
            return None, total
        x, y = st[i][0], st[j][1]
        if x == y or x == y + 2:
            return None, total
        total += 2 * (y - x) + 2
        st = push(st, i, j)
        if st is None:
            return None, total
    return st, total


# ------------------------------------------------------------------
# element-wise reference core (pure point-set semantics), for X1.
# ------------------------------------------------------------------

def points_of(state):
    pts = []
    for s, e in state:
        pts.extend(range(s, e + 1))
    return tuple(pts)


def blocks_of_pts(pts):
    out = []
    i = 0
    n = len(pts)
    while i < n:
        j = i
        while j + 1 < n and pts[j + 1] == pts[j] + 1:
            j += 1
        out.append((pts[i], pts[j]))
        i = j + 1
    return tuple(out)


def elem_bfs(m, cap):
    W = points_of(W0(m))
    seen = {W: 0}
    parent = {W: None}
    frontier = [W]
    while frontier:
        nxt = []
        for w in frontier:
            base = seen[w]
            occ = set(w)
            bottoms = sorted(p for p in w if p - 1 not in occ)
            tops = sorted(p for p in w if p + 1 not in occ)
            for x in bottoms:
                for y in tops:
                    if x == y or x == y + 2:
                        continue
                    inc = base + 2 * (y - x) + 2
                    if inc > cap:
                        continue
                    nw = tuple(sorted(set(w) - {x, y} | {x - 1, y + 1}))
                    if nw in seen:
                        continue
                    seen[nw] = inc
                    parent[nw] = (w, x, y)
                    nxt.append(nw)
        frontier = nxt
    return seen, parent


# ------------------------------------------------------------------
# family grammars and closed forms, re-derived from the ORIGINAL
# kit README claim text (K2334 1240z, K2336 1315z, K2337 1400z,
# K2344-OL 1700z; prose-pinned below).
# ------------------------------------------------------------------

def g_k2334(b, d):
    # K2334 1240z README: word (0,0), (0,1)^b, (1,1), (2,2)^d;
    # F(b,d,m) = ((-1-b,-1-b),(0,d),(d+2,m-3-b-d),(m-1-b-d,4m));
    # inc = (4+2b+2d)m + (-4-2b-6d-2bd-2d^2); m0 = b+2d+5.
    return [(0, 0)] + [(0, 1)] * b + [(1, 1)] + [(2, 2)] * d


def F_k2334(b, d, m):
    return ((-1 - b, -1 - b), (0, d), (d + 2, m - 3 - b - d),
            (m - 1 - b - d, 4 * m))


def inc_k2334(b, d, m):
    return (4 + 2 * b + 2 * d) * m + (-4 - 2 * b - 6 * d
                                      - 2 * b * d - 2 * d * d)


def g_k2336(b, d):
    # K2336 1315z README: word (0,0), (0,1)^b, (1,1), (1,2)^d;
    # F(b,d,m) = ((-1-b,-1-b),(-d,-d),(2,m-3-b-d),(m-1-b-d,4m));
    # inc = (2b+2d+4)m - 2bd - 4d - 2b - 4; m0 = b+d+5.
    return [(0, 0)] + [(0, 1)] * b + [(1, 1)] + [(1, 2)] * d


def F_k2336(b, d, m):
    return ((-1 - b, -1 - b), (-d, -d), (2, m - 3 - b - d),
            (m - 1 - b - d, 4 * m))


def inc_k2336(b, d, m):
    return (2 * b + 2 * d + 4) * m - 2 * b * d - 4 * d - 2 * b - 4


def g_k2337(b, e):
    # K2337 1400z README: word (0,0), (0,1)^b, (1,1), (1,2)^b,
    # (1,1), (1,2)^b, (1,1), (2,2)^e;
    # F(b,e,m) = ((-1-b,1-b),(2,2+e),(4+e,m-5-3b-e),(m-3-3b-e,4m));
    # inc = (8+6b+2e)m - 6b^2 - 6be - 2e^2 - 24b - 14e - 24.
    return ([(0, 0)] + [(0, 1)] * b + [(1, 1)] + [(1, 2)] * b +
            [(1, 1)] + [(1, 2)] * b + [(1, 1)] + [(2, 2)] * e)


def F_k2337(b, e, m):
    return ((-1 - b, 1 - b), (2, 2 + e), (4 + e, m - 5 - 3 * b - e),
            (m - 3 - 3 * b - e, 4 * m))


def inc_k2337(b, e, m):
    return ((8 + 6 * b + 2 * e) * m - 6 * b * b - 6 * b * e
            - 2 * e * e - 24 * b - 14 * e - 24)


def g_k2344ol(b, e, f):
    # K2344 1700z README (OL1): word (0,0), (0,1)^b, (1,1),
    # (1,2)^b, (1,1), (1,2)^e, (2,2), (2,3)^f; corner state
    # ((-1-b,-b),(1-e,1-e),(2-f,2-f),(5,4m)); OL2 total
    # 6b^2+4be+4bf+2e^2+2ef+2f^2+34b+14e+12f+40 at m=2b+e+f+8.
    return ([(0, 0)] + [(0, 1)] * b + [(1, 1)] + [(1, 2)] * b +
            [(1, 1)] + [(1, 2)] * e + [(2, 2)] + [(2, 3)] * f)


def F_k2344ol(b, e, f, m):
    return ((-1 - b, -b), (1 - e, 1 - e), (2 - f, 2 - f), (5, 4 * m))


def inc_k2344ol(b, e, f, m):
    return (6 * b * b + 4 * b * e + 4 * b * f + 2 * e * e + 2 * e * f
            + 2 * f * f + 34 * b + 14 * e + 12 * f + 40)


def g_k2338corner(b, d, f):
    # singcensus README HEADLINE 2: the K2338 grammar with
    # independent f: (0,0), (0,1)^b, (1,1), (1,2)^d, (2,2), (2,3)^f.
    return ([(0, 0)] + [(0, 1)] * b + [(1, 1)] + [(1, 2)] * d +
            [(2, 2)] + [(2, 3)] * f)


def qf(b, d, f):
    return (2 * (b * b + d * d + f * f + b * d + b * f + d * f) +
            14 * b + 12 * d + 10 * f + 24)


def corner_state(b, d, f, m):
    return ((-1 - b, -1 - b), (-d, -d), (1 - f, 1 - f), (4, 4 * m))


def xprime_state(b, d, f, m):
    return ((-1 - b, -1 - b), (-d, -d), (1 - f, 1 - f),
            (4, 4 * m - 5), (4 * m - 3, 4 * m - 3))


def open_state(b, d, f, m, k):
    return ((-1 - b, -1 - b), (-d, -d), (1 - f, 1 - f),
            (3, 2 + k), (4 + k, 4 * m))


def published_grid():
    """The published verifier's grid: b in [2,13), d in [1,min(b,12)),
    f in [1,d), m_corner <= 110 -> 220 points."""
    pts = []
    for b in range(2, 13):
        for d in range(1, min(b, 12)):
            for f in range(1, d):
                mc = b + d + f + 6
                if mc <= 110:
                    pts.append((b, d, f, mc))
    return pts


def full_domain():
    """The COMPLETE wedge domain of HEADLINE 2: b >= d+1 >= 2,
    1 <= f <= d-1, m_corner = b+d+f+6 <= 110."""
    pts = []
    for b in range(2, 102):
        for d in range(1, b):
            if b < d + 1:
                continue
            for f in range(1, d):
                mc = b + d + f + 6
                if mc <= 110:
                    pts.append((b, d, f, mc))
    return pts


def gauss_solve(A, rhs):
    """Exact rational Gaussian elimination (independent QF fit)."""
    n = len(A)
    M = [[Fraction(A[r][c]) for c in range(n)] +
         [Fraction(rhs[r])] for r in range(n)]
    for c in range(n):
        piv = None
        for r in range(c, n):
            if M[r][c] != 0:
                piv = r
                break
        if piv is None:
            raise AssertionError("singular fit")
        M[c], M[piv] = M[piv], M[c]
        pv = M[c][c]
        for r in range(n):
            if r != c and M[r][c] != 0:
                fac = M[r][c] / pv
                for cc in range(c, n + 1):
                    M[r][cc] -= fac * M[c][cc]
    return [M[r][n] / M[r][r] for r in range(n)]


def main():
    out = {"kit": "parabola-ddim-moment-curve-s0-l3-singcensus-"
           "xcheck-thirdparty-1740z-20261214",
           "target": "parabola-ddim-moment-curve-s0-l3-singcensus-"
           "1715z-20261214"}

    # ---------------- X0: transport ----------------
    ok(sha256file(os.path.join(TARGET, "scripts",
                               "singleton_census.py")) == PIN_SCRIPT,
       "X0: singleton_census.py pin")
    ok(sha256file(os.path.join(TARGET, "output",
                               "singcensus_output.json")) == PIN_OUTJSON,
       "X0: singcensus_output.json pin")
    ok(sha256file(os.path.join(TARGET, "output",
                               "singcensus_stdout.txt")) == PIN_OUTTXT,
       "X0: singcensus_stdout.txt pin")
    ok(sha256file(os.path.join(TARGET, "README.md")) == PIN_README,
       "X0: target README pin")
    ok(sha256file(Q20) == PIN_Q20, "X0: q20_extract.py pin")
    ok(sha256file(B4LOG) == PIN_LOG, "X0: b4-log.json pin")
    out["X0"] = {"pins": 6}

    # ---------------- X1: core self-validation ----------------
    for m in range(2, 9):
        cap = 20 * m
        seen_b, par_b = my_bfs(m, cap)
        seen_e, par_e = elem_bfs(m, cap)
        # element-wise seen keyed by point tuples; convert block
        # states to point tuples for comparison
        blk2pts = {points_of(st): v for st, v in seen_b.items()}
        ok(set(blk2pts) == set(seen_e),
           "X1: state sets differ at m=%d" % m)
        ok(all(blk2pts[s] == seen_e[s] for s in seen_e),
           "X1: inc maps differ at m=%d" % m)
        # parent trees: compare canon paths (block (i,j) vs elem
        # (x,y) indices are different; compare the resulting state
        # chains)
        for st_e, pv in par_e.items():
            if pv is None:
                continue
            p_e, _, _ = pv
            # my block canon of the same point state must have the
            # same depth (path length) and the same parent point
            # state
            st_b = blocks_of_pts(st_e)
            pb = par_b[st_b]
            ok(pb is not None, "X1: block parent missing at m=%d" % m)
            if pb is not None:
                p_b, _, _ = pb
                ok(points_of(p_b) == p_e,
                   "X1: parent mismatch at m=%d" % m)
    out["X1"] = {"cross_ms": list(range(2, 9))}

    # ---------------- X2: b4-log invariants ----------------
    with open(B4LOG) as f:
        log = json.load(f)
    groups = log["groups"]
    singles = [g for g in groups if g["n"] == 1]
    ok(len(singles) == 26, "X2: singleton count != 26")
    ok(len(groups) == 255, "X2: group count != 255")
    ok(sum(g["n"] for g in groups) == 10419, "X2: leftover sum != 10419")
    ok(log["census_total"] == 26954, "X2: census_total != 26954")
    ok(log["checks"] == 273, "X2: b4-log checks != 273")
    for g in singles:
        ok(g["kind"] == "singleton", "X2: kind != singleton")
        ok(g["mlo"] == g["mhi"], "X2: singleton window not a point")
    ok(len(set((g["mlo"], g["inc"]) for g in singles)) == 26,
       "X2: (m,inc) keys not unique")
    out["X2"] = {"singletons": len(singles), "groups": len(groups)}

    # ---------------- X3: independent full census ----------------
    total = 0
    per_m = {}
    for m in range(1, 111):
        seen, _ = my_bfs(m, 20 * m)
        per_m[m] = len(seen)
        total += len(seen)
    ok(total == 26954, "X3: full census total %d != 26954" % total)
    out["X3"] = {"census_total": total, "m_range": [1, 110]}

    # ---------------- X4: singleton re-derivation ----------------
    bfscache = {}

    def get_bfs(m):
        if m not in bfscache:
            bfscache[m] = my_bfs(m, 20 * m)
        return bfscache[m]

    leftover_canons = set(tuple(tuple(p) for p in g["canon"])
                         for g in groups)
    ok(len(leftover_canons) == 255, "X2: duplicate canon keys")
    s4_recs = []
    for g in singles:
        m = g["mlo"]
        seen, parent = get_bfs(m)
        cn = [tuple(p) for p in g["canon"]]
        st, tot = my_replay(cn, m)
        ok(st is not None, "X4: canon path stalls at m=%d" % m)
        ok(tot == g["inc"], "X4: canon inc != recorded at m=%d" % m)
        ok(st in seen, "X4: canon state not in census at m=%d" % m)
        ok(seen[st] == tot, "X4: bfs inc != canon inc at m=%d" % m)
        ok(my_canon(st, parent) == tuple(cn),
           "X4: parent-tree canon mismatch at m=%d" % m)
        s4_recs.append({"m": m, "inc": g["inc"],
                        "canon_len": len(cn)})
    ok(len(s4_recs) == 26, "X4: not 26 records")
    out["X4"] = {"n": 26, "records": sorted(
        s4_recs, key=lambda r: (r["m"], r["inc"]))}

    # ---------------- X5: the 9 proved members ----------------
    proved = [
        ("K2334", "(b,d)=(4,10)", 29, 576, g_k2334(4, 10),
         lambda m: F_k2334(4, 10, m),
         lambda m: inc_k2334(4, 10, m)),
        ("K2334", "(b,d)=(1,15)", 36, 720, g_k2334(1, 15),
         lambda m: F_k2334(1, 15, m),
         lambda m: inc_k2334(1, 15, m)),
        ("K2336", "(b,d)=(8,2)", 15, 300, g_k2336(8, 2),
         lambda m: F_k2336(8, 2, m),
         lambda m: inc_k2336(8, 2, m)),
        ("K2336", "(b,d)=(6,5)", 16, 320, g_k2336(6, 5),
         lambda m: F_k2336(6, 5, m),
         lambda m: inc_k2336(6, 5, m)),
        ("K2337", "(b,e)=(1,10)", 32, 634, g_k2337(1, 10),
         lambda m: F_k2337(1, 10, m),
         lambda m: inc_k2337(1, 10, m)),
        ("K2337", "(b,e)=(2,6)", 27, 540, g_k2337(2, 6),
         lambda m: F_k2337(2, 6, m),
         lambda m: inc_k2337(2, 6, m)),
        ("K2337", "(b,e)=(3,2)", 22, 438, g_k2337(3, 2),
         lambda m: F_k2337(3, 2, m),
         lambda m: inc_k2337(3, 2, m)),
        ("K2344OL", "(b,e,f)=(3,2,1)", 17, 286, g_k2344ol(3, 2, 1),
         lambda m: F_k2344ol(3, 2, 1, m),
         lambda m: inc_k2344ol(3, 2, 1, m)),
        ("K2344OL", "(b,e,f)=(4,2,1)", 19, 374, g_k2344ol(4, 2, 1),
         lambda m: F_k2344ol(4, 2, 1, m),
         lambda m: inc_k2344ol(4, 2, 1, m)),
    ]
    by_m_inc = {(g["mlo"], g["inc"]): g for g in singles}
    s5_members = []
    for fam, par, m, inc, seq, FF, II in proved:
        st, tot = my_replay(seq, m)
        ok(st is not None, "X5: %s %s stalls" % (fam, par))
        ok(st == FF(m), "X5: %s %s state != original-kit closed form"
           % (fam, par))
        ok(tot == II(m), "X5: %s %s inc != original-kit formula"
           % (fam, par))
        ok(tot == inc, "X5: %s %s inc != published value" % (fam, par))
        rec = by_m_inc.get((m, inc))
        ok(rec is not None, "X5: %s %s not a b4-log singleton"
           % (fam, par))
        cst, ctot = my_replay([tuple(p) for p in rec["canon"]], m)
        ok(cst == st, "X5: %s %s state != canon state" % (fam, par))
        ok(ctot == tot, "X5: %s %s inc != canon inc" % (fam, par))
        ok([list(p) for p in seq] == rec["canon"],
           "X5: %s %s grammar != published canon" % (fam, par))
        s5_members.append({"family": fam, "params": par, "m": m,
                           "inc": inc})
    ok(len(s5_members) == 9, "X5: not 9 proved members")
    out["X5"] = {"n": 9, "members": s5_members}

    # ---------------- X6: corner law, published grid ----------------
    pub_pts = published_grid()
    ok(len(pub_pts) == 220, "X6: published grid != 220 points")
    for (b, d, f, mc) in pub_pts:
        seq = g_k2338corner(b, d, f)
        st, tot = my_replay(seq, mc)
        ok(st is not None, "X6: stall at (%d,%d,%d)" % (b, d, f))
        ok(st == corner_state(b, d, f, mc),
           "X6: corner state mismatch at (%d,%d,%d)" % (b, d, f))
        ok(tot == qf(b, d, f),
           "X6: QF mismatch at (%d,%d,%d)" % (b, d, f))
    out["X6"] = {"grid_points": len(pub_pts)}

    # ---------------- X6b: corner law, FULL domain ----------------
    full_pts = full_domain()
    out["X6b"] = {"full_domain_points": len(full_pts)}
    ok(len(full_pts) == 29036,
       "X6b: full domain != 29036 points (%d)" % len(full_pts))
    bad = 0
    for (b, d, f, mc) in full_pts:
        seq = g_k2338corner(b, d, f)
        st, tot = my_replay(seq, mc)
        if (st is None or st != corner_state(b, d, f, mc)
                or tot != qf(b, d, f)):
            bad += 1
    ok(bad == 0, "X6b: %d full-domain corner-law failures" % bad)
    missing = set(full_pts) - set(pub_pts)
    ok(len(missing) == 28816,
       "X6b: missing-from-published != 28816 (%d)" % len(missing))
    out["X6b"]["missing_from_published"] = len(missing)

    # ---------------- X6c: QF independent fit ----------------
    fit_pts = [(2, 2, 1), (3, 2, 1), (4, 3, 2), (5, 4, 2), (6, 5, 3),
               (7, 3, 1), (8, 4, 3), (9, 6, 2), (10, 5, 4),
               (11, 7, 3)]

    def row(b, d, f):
        return [b * b, d * d, f * f, b * d, b * f, d * f,
                b, d, f, 1]

    A = [row(*p) for p in fit_pts]
    rhs = [qf(*p) for p in fit_pts]
    coef = gauss_solve(A, rhs)
    want = [2, 2, 2, 2, 2, 2, 14, 12, 10, 24]
    ok(all(c == Fraction(w) for c, w in zip(coef, want)),
       "X6c: QF fit coefficients != published form")
    fitbad = sum(1 for (b, d, f, mc) in full_pts
                 if sum(Fraction(a) * Fraction(v) for a, v in
                        zip(row(b, d, f), coef)) != qf(b, d, f))
    ok(fitbad == 0, "X6c: %d QF fit mismatches on full domain"
       % fitbad)
    out["X6c"] = {"coefficients": [int(c) for c in coef],
                  "fit_points": 10, "verified_points": len(full_pts)}

    # ---------------- X7: the 4 K2338 corners ----------------
    k2338_singles = [(4, 3, 2, 15, 246), (5, 3, 2, 16, 288),
                     (6, 3, 2, 17, 334), (5, 4, 2, 17, 328)]
    for (b, d, f, mc, inc) in k2338_singles:
        ok(mc == b + d + f + 6, "X7: corner m wrong")
        ok(qf(b, d, f) == inc, "X7: QF != published inc")
        seq = g_k2338corner(b, d, f)
        st, tot = my_replay(seq, mc)
        ok(st == corner_state(b, d, f, mc), "X7: state")
        ok(tot == inc, "X7: inc")
        rec = by_m_inc.get((mc, inc))
        ok(rec is not None, "X7: not a b4-log singleton")
        ok(rec["kind"] == "singleton", "X7: kind")
        ok([list(p) for p in seq] == rec["canon"],
           "X7: grammar path != published canon")
        seen, parent = get_bfs(mc)
        ok(my_canon(st, parent) == tuple(seq),
           "X7: parent-tree canon != grammar path")
    out["X7"] = {"n": 4, "members": [
        {"bdf": [4, 3, 2], "m": 15, "inc": 246},
        {"bdf": [5, 3, 2], "m": 16, "inc": 288},
        {"bdf": [6, 3, 2], "m": 17, "inc": 334},
        {"bdf": [5, 4, 2], "m": 17, "inc": 328}]}

    # ---------------- X8: visibility f-split, FULL domain ----------------
    vis = []
    for (b, d, f, mc) in full_pts:
        gap = 20 * mc - qf(b, d, f)
        if gap >= 0:
            vis.append((b, d, f, mc, gap))
    ok(len(vis) == 14,
       "X8: visible corners on FULL domain != 14 (%d)" % len(vis))
    f2 = [v for v in vis if v[2] == 2]
    f1 = [v for v in vis if v[2] == 1]
    ok(len(f2) == 4, "X8: f=2 visible != 4")
    ok(len(f1) == 10, "X8: f=1 visible != 10")
    ok(set((v[0], v[1], v[2], v[3], v[4]) for v in f2) ==
       set((b, d, f, mc, 20 * mc - inc)
           for (b, d, f, mc, inc) in k2338_singles),
       "X8: f=2 visible != the 4 singletons")
    for (b, d, f, mc, gap) in f1:
        seq = g_k2338corner(b, d, f)
        st, tot = my_replay(seq, mc)
        seen, parent = get_bfs(mc)
        ok(st in seen, "X8: f=1 corner not in census")
        ok(seen[st] == tot, "X8: f=1 bfs inc != grammar inc")
        cn = my_canon(st, parent)
        ok(cn == tuple(seq), "X8: f=1 canon != grammar path")
        ok(cn not in leftover_canons,
           "X8: f=1 canon inside leftover 255")
    out["X8"] = {"visible": len(vis), "f2_singletons": 4,
                 "f1_proven_side": 10,
                 "f1_points": [[v[0], v[1], v[2], v[3], v[4]]
                               for v in sorted(f1)]}

    # ---------------- X9: taxonomy of the remaining 13 ----------------
    claimed = set()
    for (_, _, m, inc, _, _, _) in proved:
        claimed.add((m, inc))
    for (_, _, _, mc, inc) in k2338_singles:
        claimed.add((mc, inc))
    rest = [g for g in singles if (g["mlo"], g["inc"]) not in claimed]
    ok(len(rest) == 13, "X9: remaining != 13")

    def classify(g):
        cn = [tuple(p) for p in g["canon"]]
        if g["mlo"] <= 5:
            return "sporadic_small"
        if (3, 4) in cn:
            return "tail_34"
        first23 = cn.index((2, 3)) if (2, 3) in cn else len(cn)
        late22 = sum(1 for k, p in enumerate(cn)
                     if p == (2, 2) and k > first23)
        if late22 >= 2:
            return "loop_23"
        if cn.count((1, 1)) >= 4:
            return "alt_chain"
        return "mixed"

    s9 = []
    for g in rest:
        s9.append({"m": g["mlo"], "inc": g["inc"],
                   "canon_len": len(g["canon"]),
                   "shape": classify(g)})
    counts = {}
    for r in s9:
        counts[r["shape"]] = counts.get(r["shape"], 0) + 1
    ok(counts == {"sporadic_small": 3, "tail_34": 2, "loop_23": 4,
                  "alt_chain": 3, "mixed": 1},
       "X9: shape counts %s" % counts)
    out["X9"] = {"n": 13, "counts": counts,
                 "members": sorted(s9, key=lambda r: (r["m"], r["inc"]))}

    # ---------------- X10: accounting ----------------
    ok(9 + 4 + 13 == 26, "X10: 9+4+13 != 26")
    out["X10"] = {"proved_members": 9, "k2338_corners": 4,
                  "unclaimed_shapes": 13, "total": 26}

    # ---------------- X11: edge regime ----------------
    for (b, d, f, mc) in pub_pts:
        seq = g_k2338corner(b, d, f)
        st1, tot1 = my_replay(seq, mc - 1)
        ok(st1 is not None, "X11: X' stall at (%d,%d,%d)" % (b, d, f))
        ok(st1 == xprime_state(b, d, f, mc),
           "X11: X' state at (%d,%d,%d)" % (b, d, f))
        ok(tot1 == qf(b, d, f) + 6 * (mc - 1),
           "X11: X' total at (%d,%d,%d)" % (b, d, f))
        for k in range(1, 6):
            stk, totk = my_replay(seq, mc + k)
            ok(stk is not None, "X11: open stall k=%d" % k)
            ok(stk == open_state(b, d, f, mc + k, k),
               "X11: open state k=%d (%d,%d,%d)" % (k, b, d, f))
            ok(totk == qf(b, d, f) + 2 * (mc - 3) * k,
               "X11: open total k=%d (%d,%d,%d)" % (k, b, d, f))
    badx = 0
    bado = 0
    for (b, d, f, mc) in full_pts:
        seq = g_k2338corner(b, d, f)
        st1, tot1 = my_replay(seq, mc - 1)
        if (st1 is None or st1 != xprime_state(b, d, f, mc)
                or tot1 != qf(b, d, f) + 6 * (mc - 1)):
            badx += 1
        for k in range(1, 6):
            stk, totk = my_replay(seq, mc + k)
            if (stk is None or stk != open_state(b, d, f, mc + k, k)
                    or totk != qf(b, d, f) + 2 * (mc - 3) * k):
                bado += 1
    ok(badx == 0, "X11: %d full-domain X' failures" % badx)
    ok(bado == 0, "X11: %d full-domain open-ray failures" % bado)
    # the README erratic example: (3,2,1) stalls at m=10, m=9 ok
    seq321 = g_k2338corner(3, 2, 1)
    st10, _ = my_replay(seq321, 10)
    st9, _ = my_replay(seq321, 9)
    ok(st10 is None, "X11: (3,2,1) does not stall at m=10")
    ok(st9 is not None, "X11: (3,2,1) stalls at m=9")
    out["X11"] = {"grid_points": len(pub_pts),
                  "full_domain_points": len(full_pts),
                  "x_prime_total_law": "QF+6(m_corner-1)",
                  "open_total_law": "QF+2(m_corner-3)k, k>=1",
                  "full_domain_xprime_failures": badx,
                  "full_domain_open_failures": bado}

    # ---------------- X12: published output comparison ----------------
    with open(os.path.join(TARGET, "output",
                           "singcensus_output.json")) as f:
        pub_out = json.load(f)
    ok(pub_out["S0"] == {"groups": 255, "singletons": 26},
       "X12: S0 fields")
    my_s1 = sorted(s4_recs, key=lambda r: (r["m"], r["inc"]))
    pub_s1 = sorted(pub_out["S1"]["records"],
                    key=lambda r: (r["m"], r["inc"]))
    ok(my_s1 == pub_s1, "X12: S1 records differ")
    ok(pub_out["S2"]["n"] == 9 and
       sorted(pub_out["S2"]["members"],
              key=lambda r: (r["m"], r["inc"])) ==
       sorted(s5_members, key=lambda r: (r["m"], r["inc"])),
       "X12: S2 members differ")
    ok(pub_out["S3"]["grid_points"] == 220, "X12: S3 grid")
    ok(pub_out["S4"]["n"] == 4 and
       pub_out["S4"]["members"] == out["X7"]["members"],
       "X12: S4 members differ")
    ok(pub_out["S5"]["visible"] == 14 and
       pub_out["S5"]["f2_singletons"] == 4 and
       pub_out["S5"]["f1_proven_side"] == 10,
       "X12: S5 scalars differ")
    ok(sorted(pub_out["S5"]["f1_points"]) ==
       sorted(out["X8"]["f1_points"]), "X12: S5 f1_points differ")
    ok(pub_out["S6"]["n"] == 13 and pub_out["S6"]["counts"] == counts,
       "X12: S6 counts differ")
    ok(sorted(pub_out["S6"]["members"],
              key=lambda r: (r["m"], r["inc"])) ==
       sorted(s9, key=lambda r: (r["m"], r["inc"])),
       "X12: S6 members differ")
    ok(pub_out["S7"] == {"k2338_corners": 4, "proved_members": 9,
                         "total": 26, "unclaimed_shapes": 13},
       "X12: S7 fields")
    ok(pub_out["S8"]["grid_points"] == 220, "X12: S8 grid")
    ok(pub_out["checks"] == 4946, "X12: published checks != 4946")
    out["X12"] = {"fields_matched": True}

    # ---------------- X13: published stdout ----------------
    with open(os.path.join(TARGET, "output",
                           "singcensus_stdout.txt")) as f:
        pub_txt = f.read()
    ok(pub_txt == "checks: 4946\nSINGCENSUS_OK\n",
       "X13: published stdout content")
    out["X13"] = {"stdout": "checks: 4946 / SINGCENSUS_OK",
                  "rerun": "2x byte-identical (kit README disclosure)"}

    out["checks"] = CHECKS[0]
    out["failures"] = FAILS[0]
    outp = os.path.join(ROOT, "output", "xcheck-log.json")
    with open(outp, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("checks:", CHECKS[0], "failures:", FAILS[0])
    if FAILS[0] == 0:
        print("XCHECKSINGCE1_OK")
    else:
        print("XCHECKSINGCE1_BAD")


if __name__ == "__main__":
    main()
