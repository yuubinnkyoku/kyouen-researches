#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""L3 step 4: family coverage of the 173 leftover states.

Families identified from the skeleton analysis (state forms + inc
closed forms, all derived from explicit monotone grammars; the
grammar-replay and symbolic proofs are the next step):
"""
import json
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from q20_extract import sym_apply, W_blocks, bfs, canon_of
import anchor_ladders as al

MHI = 110
CENSUS = {}
PARENTS = {}


def census(m):
    if m not in CENSUS:
        seen, par = bfs(m, 20 * m)
        CENSUS[m] = seen
        PARENTS[m] = par
    return CENSUS[m]


def parents(m):
    if m not in CENSUS:
        census(m)
    return PARENTS[m]


def P_state(m, r, d):
    U = (r + 1) * d
    return ((-d, r - d), (r + 1, m - 1 - U), (m - U + 1, 4 * m))


def P_inc(m, r, d):
    return (r + 1) * d * (2 * m - r * (d + 1))


def ladder3_points():
    pts = set()
    for m in range(1, MHI + 1):
        for j in range(0, 16):
            if al.dom_TL(m, j):
                pts.add((m, al.st_TL(m, j)))
            if al.dom_BJ(m, j):
                pts.add((m, al.st_BJ(m, j)))
            if al.dom_BJp(m, j):
                pts.add((m, al.st_BJp(m, j)))
    return pts


def sq(n):
    return n * n


def norm_state(st):
    t = 0
    for s, e in st:
        t += sum(k * k for k in range(s, e + 1))
    return t


def norm_W(m):
    return sum(k * k for k in range(0, m)) + \
        sum(k * k for k in range(m + 1, 4 * m + 1))


def valid_state(st):
    return (all(lo <= hi for lo, hi in st)
            and all(st[i][1] + 2 <= st[i + 1][0]
                    for i in range(len(st) - 1)))


# ======================================================================
# Family generators: (m, params) -> state or None; plus inc closed form.
# Each family also carries its grammar generator for replay.
# ======================================================================

def g_F0(m):
    """F0: {-m} u [2, 4m-1] u {4m+1}; grammar (0,0),(0,1)^(m-1); m>=2."""
    if m < 2:
        return None
    return ((-m, -m), (2, 4 * m - 1), (4 * m + 1, 4 * m + 1))


def inc_F0(m):
    return 2 * m * m + 8 * m


def g_F1a(m, u):
    """F1a(u): {-(m-3-u)} u {-u} u [3, 4m]; u >= 1, m >= 2u+5.
    (u=0 handled by g_F1a0.)"""
    if u < 1 or m < 2 * u + 5:
        return None
    v = m - 3 - u
    return ((-v, -v), (-u, -u), (3, 4 * m))


def g_F1a0(m):
    """F1a(0): {-(m-3)} u {0} u [3, 4m]; grammar (0,0),(0,1)^(m-4),(1,1)."""
    if m < 5:
        return None
    return ((-(m - 3), -(m - 3)), (0, 0), (3, 4 * m))


def g_F1b(m, u):
    """F1b(u): [-(m-3-u), -(u+1)] u [3, 4m-1] u {4m+1}; DIAGONAL ONLY:
    m = 2u+5 (merge condition; off-diagonal states are unreachable --
    the census biconditional fails for m=6,7,8 off-diagonal, which is
    how the restriction was caught).  Grammar: F1a(u) then one (1,2)."""
    if m != 2 * u + 5 or u < 0:
        return None
    v = m - 3 - u
    return ((-v, -(u + 1)), (3, 4 * m - 1), (4 * m + 1, 4 * m + 1))


def g_F2(m, u):
    """F2(u): {-(m-7-2u)} u [-u-1, -u] u [4, 4m]; u >= 0, v >= u+3."""
    v = m - 7 - 2 * u
    if u < 0 or v < u + 3:
        return None
    return ((-v, -v), (-u - 1, -u), (4, 4 * m))


def g_F2p(m):
    """F2': [-(c+1), -c] u {0} u [4, 4m], c = (m-7)/2, m odd >= 11."""
    if m < 11 or m % 2 != 1:
        return None
    c = (m - 7) // 2
    return ((-c - 1, -c), (0, 0), (4, 4 * m))


def g_F3(m, c):
    """F3(c): {-(m+3c-7)} u [c, c+2] u [5, 4m]; c <= -1."""
    if c > -1:
        return None
    v = m + 3 * c - 7
    if v < -c + 3:  # gap between {-v} and [c, c+2]: c >= -v+3
        return None
    return ((-v, -v), (c, c + 2), (5, 4 * m))


def g_Godd(m):
    """G-odd: m = 2t+3: [-1, t] u [t+3, 4m-1] u {4m+1}."""
    if m < 5 or m % 2 != 1:
        return None
    t = (m - 3) // 2
    return ((-1, t), (t + 3, 4 * m - 1), (4 * m + 1, 4 * m + 1))


def g_Geven(m):
    """G-even: m = 2t+4: [-1, t+1] u [t+4, 4m-2] u [4m, 4m+1]."""
    if m < 6 or m % 2 != 0:
        return None
    t = (m - 4) // 2
    return ((-1, t + 1), (t + 4, 4 * m - 2), (4 * m, 4 * m + 1))


def g_STK(m, a, k):
    """STK(a,k) (Theorem STK, l3_stk.py): [-(a+1), k-a-1] u [k, k+j]
    u [k+j+3, 4m], j = (m-(k+1)a-2k-4)/2, a >= 1, k >= 2, j >= 1.
    Subsumes the earlier ST(a) (k=2) and ST3(a) (k=3) slices; the k=3
    column's earlier j=(m-8a-6)/2 was a mis-fit of the a=1 ladder."""
    if a < 1 or k < 2:
        return None
    c = (k + 1) * a + 2 * k + 4
    if m < c + 2 or (m - c) % 2 != 0:
        return None
    j = (m - c) // 2
    return ((-(a + 1), k - a - 1), (k, k + j), (k + j + 3, 4 * m))


FAMILIES = [
    # (name, generator, param_iter, grammar note)
    ("F0", g_F0, lambda m: [()]),
    ("F1a", g_F1a, lambda m: [(u,) for u in range(1, max(1, (m - 5) // 2) + 1)]),
    ("F1a0", g_F1a0, lambda m: [()]),
    ("F1b", g_F1b, lambda m: [((m - 5) // 2,)]
        if m % 2 == 1 and m >= 5 else []),
    ("F2", g_F2, lambda m: [(u,) for u in range(0, max(0, (m - 10) // 3) + 1)]),
    ("F2p", g_F2p, lambda m: [()]),
    ("F3", g_F3, lambda m: [(c,) for c in range(-((m - 10) // 3) - 1, 0)]),
    ("Godd", g_Godd, lambda m: [()]),
    ("Geven", g_Geven, lambda m: [()]),
    ("STK", g_STK, lambda m: [(a, k) for a in range(1, 34)
                              for k in range(2, 34)]),
]


def main():
    R3 = set()
    for m in range(1, MHI + 1):
        for st in census(m):
            if len(st) == 3 and al.classify(st, m) is None:
                R3.add((m, st))
    lad3 = ladder3_points()
    uncovered = R3 - (R3 & lad3)
    P_vis = set()
    for r in range(1, 60):
        for d in range(1, 60):
            lo = r + 2 + (r + 1) * d
            if lo > MHI:
                break
            for m in range(lo, MHI + 1):
                if P_inc(m, r, d) <= 20 * m:
                    P_vis.add((m, P_state(m, r, d)))
    leftover = uncovered - P_vis
    assert len(leftover) == 173, len(leftover)
    print("leftover = %d" % len(leftover))

    # generate all family members on [1,110], verify census membership
    # biconditional: member in census <=> inc <= 20m (and inc matches)
    fam_members = defaultdict(set)   # name -> {(m, st)}
    fam_all = defaultdict(list)      # name -> [(m, params, st, inc)]
    bad = 0
    n_pts = 0
    for m in range(1, MHI + 1):
        for (name, gen, pit) in FAMILIES:
            for params in pit(m):
                st = gen(m, *params)
                if st is None or not valid_state(st):
                    continue
                inc = norm_state(st) - norm_W(m)
                n_pts += 1
                fam_all[name].append((m, params, st, inc))
                vis = inc <= 20 * m
                in_c = st in census(m)
                if vis != in_c or (vis and census(m)[st] != inc):
                    bad += 1
                    if bad <= 20:
                        print("BICONDITIONAL FAIL %s m=%d %s inc=%d "
                              "vis=%s in_c=%s" % (name, m, params, inc,
                                                  vis, in_c))
                if vis:
                    fam_members[name].add((m, st))
    print("family points generated: %d, biconditional failures: %d" % (n_pts, bad))
    for name in fam_all:
        n_vis = len(fam_members[name])
        ms = sorted(set(m for (m, st) in fam_members[name]))
        print("  %s: %d visible members, m in %s..%s" %
              (name, n_vis, ms[0] if ms else "-", ms[-1] if ms else "-"))

    # coverage of the leftover
    all_members = set()
    for name in fam_members:
        all_members |= fam_members[name]
    covered = leftover & all_members
    uncovered_left = leftover - all_members
    print("\ncoverage: %d/%d leftover states covered by the families"
          % (len(covered), len(leftover)))
    # also: family members NOT in the leftover (should be in covered3 or
    # classified or 4-block... they are 3-block by construction; check)
    outside = all_members - leftover
    print("family visible members outside leftover: %d" % len(outside))
    out_not_R3 = [(m, st) for (m, st) in outside if (m, st) not in R3]
    print("  of which NOT in R3 (classified by published families): %d"
          % len(out_not_R3))
    cls_hist = defaultdict(int)
    for (m, st) in out_not_R3:
        cls_hist[al.classify(st, m)] += 1
    print("  classification: %s" % dict(cls_hist))
    in_R3_not_left = [(m, st) for (m, st) in outside
                      if (m, st) in R3 and (m, st) not in leftover]
    print("  in R3 but covered3 (K2313 ladders): %d" % len(in_R3_not_left))

    print("\nuncovered leftover states (%d):" % len(uncovered_left))
    for (m, st) in sorted(uncovered_left):
        path = canon_of(st, parents(m))
        print("  m=%d inc=%d %s canon=%s" % (m, census(m)[st],
                                             [list(b) for b in st],
                                             [list(p) for p in path]))

    # per-family leftover coverage detail
    print("\nper-family coverage of leftover:")
    for name in sorted(fam_members):
        n = len(fam_members[name] & leftover)
        print("  %s: %d" % (name, n))


if __name__ == "__main__":
    main()
