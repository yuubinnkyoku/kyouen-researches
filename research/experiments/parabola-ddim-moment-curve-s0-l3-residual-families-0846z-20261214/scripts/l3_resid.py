#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""L3 step 7 (s0 fast lane): structure of the 67 uncovered leftover states.

All statements below are COMPUTED facts over the census range
m <= 110, cap 20m (BFS semantics of q20_extract.bfs); nothing here
claims reachability beyond the census witnesses.

R1  m-split of the 67 uncovered leftover states (l3_cover): 16
    sporadic with m <= 4; 51 with m >= 5, and every one of those has
    m in [6,26].  There are ZERO uncovered leftover states in
    [27,110].

R2  grammar-intermediate check: replay every proved family grammar
    (F0, F1a, F1a0, F1b, Godd, Geven, F2, F2p, F3, STK) over its
    full l3_cover parameter domain at every m in [1,110], collect
    every intermediate state, and intersect with the 67 uncovered.
    Result: 0 hits.  The residue is NOT made of intermediates of
    the proved grammars (the "family intermediate" explanation is
    falsified; the uncovered states are off-path states).

R3  inc/cap profile of the 51 (m >= 5) uncovered states.

R4  linear-diagonal ansatz fit of the 51 (computed classification
    only; a reachability proof for these families is the posed next
    task, not a claim of this run):
    Type A (b3 = [*, 4m]): ansatz D(A,B,C; t): b1 = (A,B) fixed,
    b2 = (C,t), b3 = (t+E, 4m) with E = B-A-C+3 (stone count),
    m = 3t+F.  Sliding variant Ds(A,u1,u2; t): b1 = (A, t-u1),
    b2 = (t-u2, t), b3 = (t+E, 4m), E = u2-u1-A+3, m = 3t+F.
    Type B (b3.hi = 4m+1 or 4m+2): listed separately.

R5  census cross-check of every fitted family: enumerate all t with
    m = 3t+F in [1,110] and a valid state, and report for each
    member inc, whether inc <= 20m, and whether the state is in the
    census.  Biconditional failures (in census with inc > 20m, or
    the reverse) would mean a mis-fit; expected: none.
"""
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from q20_extract import sym_apply, W_blocks, canon_of
import anchor_ladders as al
from l3_cover import (MHI, census, parents, ladder3_points, P_state,
                      P_inc, norm_state, norm_W, valid_state, FAMILIES)
from l3_stk import stk_state, stk_grammar


def build_leftover():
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
    return uncovered - P_vis


def fam_members_all():
    mem = set()
    for m in range(1, MHI + 1):
        for (name, gen, pit) in FAMILIES:
            for params in pit(m):
                st = gen(m, *params)
                if st is None or not valid_state(st):
                    continue
                if norm_state(st) - norm_W(m) <= 20 * m:
                    mem.add((m, st))
    return mem


# ---------------- R2: grammar-intermediate check ----------------

def grammar_of(name, m, params):
    """Step list for family `name` at (m, params), or None if the
    grammar is not defined there (out of domain)."""
    if name == "F0":
        if m < 2:
            return None
        return [(0, 0)] + [(0, 1)] * (m - 1)
    if name == "F1a":
        (u,) = params
        return [(0, 0)] + [(0, 1)] * (m - 4 - u) + [(1, 1)] \
            + [(1, 2)] * u
    if name == "F1a0":
        return [(0, 0)] + [(0, 1)] * (m - 4) + [(1, 1)]
    if name == "F1b":
        (u,) = params
        return [(0, 0)] + [(0, 1)] * (u + 1) + [(1, 1)] \
            + [(1, 2)] * (u + 1)
    if name == "Godd":
        (r,) = params if params else ((m - 3) // 2,)
        return [(0, 0)] + [(1, 1)] * r + [(1, 2)]
    if name == "Geven":
        (r,) = params if params else ((m - 4) // 2,)
        return [(0, 0)] + [(1, 1)] * r + [(1, 2), (1, 2)]
    if name == "F2":
        (u,) = params
        return [(0, 0)] + [(0, 1)] * (m - 8 - 2 * u) + [(1, 1)] \
            + [(1, 2)] * (u + 1) + [(2, 2)] + [(2, 3)] * (u + 1)
    if name == "F2p":
        (c,) = params if params else ((m - 7) // 2,)
        return [(0, 0)] + [(0, 1)] * c + [(1, 1)] + [(1, 2)] * c \
            + [(1, 1), (1, 2)]
    if name == "F3":
        (c,) = params
        return [(0, 0)] + [(0, 1)] * (m + 3 * c - 8) + [(1, 1)] \
            + [(1, 2)] * (-c) + [(2, 2)] + [(2, 3)] * (-c) \
            + [(2, 2)] + [(2, 3)] * (-c)
    if name == "STK":
        return stk_grammar(m, params[0], params[1])
    return None


def r2_intermediates(unc):
    inter = set()
    replays = 0
    errors = 0
    for m in range(1, MHI + 1):
        w0 = W_blocks(m)
        jobs = []
        for (name, gen, pit) in FAMILIES:
            if name == "STK":
                for a in range(1, 34):
                    for k in range(2, 34):
                        if stk_state(m, a, k) is not None:
                            jobs.append((name, (a, k)))
                continue
            for params in pit(m):
                if gen(m, *params) is None:
                    continue
                if name in ("Godd", "Geven", "F2p") and not params:
                    continue  # single-state families: grammar below
                jobs.append((name, params))
        # Godd/Geven/F2p/F0/F1a0 have empty param tuples; build them
        for (name, gen, pit) in FAMILIES:
            if name in ("F0", "F1a0") and gen(m) is not None:
                jobs.append((name, ()))
            if name == "Godd" and gen(m) is not None:
                jobs.append(("Godd", ((m - 3) // 2,)))
            if name == "Geven" and gen(m) is not None:
                jobs.append(("Geven", ((m - 4) // 2,)))
            if name == "F2p" and gen(m) is not None:
                jobs.append(("F2p", ((m - 7) // 2,)))
        for (name, params) in jobs:
            steps = grammar_of(name, m, params)
            if steps is None:
                continue
            w = w0
            replays += 1
            bad = False
            for (i, j) in steps:
                nw = sym_apply(w, i, j)
                if nw is None:
                    bad = True
                    errors += 1
                    break
                w = nw
                inter.add((m, w))
            if bad:
                print("  REPLAY ERROR %s m=%d p=%s" % (name, m, params))
    hits = unc & inter
    print("R2: grammar replays: %d, step errors: %d, distinct "
          "intermediates: %d" % (replays, errors, len(inter)))
    print("R2: uncovered states that are grammar intermediates: %d / %d"
          % (len(hits), len(unc)))
    return hits


# ---------------- R4: linear-diagonal ansatz fit ----------------

def r4_fit(unc51):
    typeA = []
    typeB = []
    for (m, st) in sorted(unc51):
        if st[2][1] == 4 * m:
            typeA.append((m, st))
        else:
            typeB.append((m, st))
    print("R4: Type A (b3 ends at 4m): %d, Type B: %d"
          % (len(typeA), len(typeB)))
    fixed = defaultdict(list)
    slid = defaultdict(list)
    for (m, st) in typeA:
        (A, B), (C, t), (lo3, hi3) = st
        E = lo3 - t
        if E == B - A - C + 3:
            F = m - 3 * t
            fixed[(A, B, C, E, F)].append((m, t))
        u2 = t - C
        u1 = t - B
        if u1 >= 0 and u2 >= 0 and lo3 - t == u2 - u1 - A + 3:
            F = m - 3 * t
            slid[(A, u1, u2, lo3 - t, F)].append((m, t))
    print("R4: fixed-b1 families (A,B,C,E,F) -> instances:")
    tot = 0
    for key in sorted(fixed, key=lambda k: -len(fixed[k])):
        lst = fixed[key]
        tot += len(lst)
        print("   D%s: %d states %s" % (key, len(lst),
                                        sorted(set(m for m, t in lst))))
    print("   fixed-b1 matched: %d / %d" % (tot, len(typeA)))
    print("R4: sliding-b1 families (A,u1,u2,E,F) -> instances:")
    tot = 0
    for key in sorted(slid, key=lambda k: -len(slid[k])):
        lst = slid[key]
        tot += len(lst)
        print("   Ds%s: %d states %s" % (key, len(lst),
                                        sorted(set(m for m, t in lst))))
    print("   sliding-b1 matched: %d / %d" % (tot, len(typeA)))
    print("R4: Type B states:")
    for (m, st) in typeB:
        print("   m=%d %s" % (m, [list(b) for b in st]))
    return fixed, slid, typeA, typeB


# ---------------- R5: census cross-check of fitted families ----

def r5_crosscheck(fixed, slid):
    fams = []
    for (A, B, C, E, F) in fixed:
        fams.append(("D", (A, B, C, E, F)))
    for (A, u1, u2, E, F) in slid:
        fams.append(("Ds", (A, u1, u2, E, F)))
    bad = 0
    for (kind, key) in sorted(fams):
        if kind == "D":
            (A, B, C, E, F) = key
        else:
            (A, u1, u2, E, F) = key
        rows = []
        for t in range(-40, 60):
            m = 3 * t + F
            if m < 1 or m > MHI:
                continue
            if kind == "D":
                st = ((A, B), (C, t), (t + E, 4 * m))
            else:
                st = ((A, t - u1), (t - u2, t), (t + E, 4 * m))
            if not valid_state(st):
                continue
            inc = norm_state(st) - norm_W(m)
            in_c = st in census(m)
            vis = inc <= 20 * m
            if in_c != vis:
                bad += 1
                print("  BICONDITIONAL FAIL %s%s t=%d m=%d inc=%d "
                      "vis=%s in_c=%s" % (kind, key, t, m, inc, vis,
                                         in_c))
            rows.append((t, m, inc, vis, in_c))
        nvis = sum(1 for r in rows if r[3])
        ncens = sum(1 for r in rows if r[4])
        print("R5: %s%s: valid members in range: %d, visible: %d, "
              "in census: %d" % (kind, key, len(rows), nvis, ncens))
    print("R5: biconditional failures: %d" % bad)


# ---------------- R6: unified schema DX + Ds ----------------
# The 8 multi-instance fixed-b1 families of R4 all collapse into ONE
# 3-parameter schema (computed observation):
#   DX(w,A,t): b1 = (A, A+w-1), b2 = (w-2, t), b3 = (t+4, 4m),
#              m = 3t - w*A + 9 - 2w        (E = 4 automatically)
# plus the 1-parameter sliding family
#   Ds(t): b1 = (-2, t-2), b2 = (t, t), b3 = (t+3, 4m), m = 3t+5.
# R6 checks the census biconditional (in census <=> inc <= 20m) for
# every DX/Ds member with m in [1,110], and classifies every census
# member (uncovered residue / covered by proved families / ladder /
# P_vis / classified by published families).

def r6_unified(unc, mem):
    from collections import Counter
    lad3 = ladder3_points()
    R3all = set()
    cls = {}
    for m in range(1, MHI + 1):
        for st in census(m):
            if len(st) == 3:
                c = al.classify(st, m)
                if c is None:
                    R3all.add((m, st))
                else:
                    cls[(m, st)] = c
    P_vis = set()
    for r in range(1, 60):
        for d in range(1, 60):
            lo = r + 2 + (r + 1) * d
            if lo > MHI:
                break
            for m in range(lo, MHI + 1):
                if P_inc(m, r, d) <= 20 * m:
                    P_vis.add((m, P_state(m, r, d)))

    def classify(m, st):
        if (m, st) in unc:
            return "residue"
        if (m, st) in mem:
            return "family"
        if (m, st) in lad3:
            return "ladder"
        if (m, st) in P_vis:
            return "P_vis"
        if (m, st) in cls:
            return "classified"
        if (m, st) in R3all:
            return "R3-other"
        return "non-3-block?"

    for label, gen in (("DX", lambda w, A, t: (
                        ((A, A + w - 1), (w - 2, t), (t + 4, 4 * m))
                        if 1 <= m <= MHI else None)),
                       ("Ds", lambda w, A, t: (
                        ((-2, t - 2), (t, t), (t + 3, 4 * m))
                        if 1 <= m <= MHI else None))):
        bad = 0
        nvalid = nvis = ncens = 0
        hist = Counter()
        resid = 0
        if label == "DX":
            rng = [(w, A, t) for w in range(1, 9) for A in range(-12, 0)
                   for t in range(-10, 45)]
            mof = lambda w, A, t: 3 * t - w * A + 9 - 2 * w
        else:
            rng = [(0, 0, t) for t in range(2, 36)]
            mof = lambda w, A, t: 3 * t + 5
        for (w, A, t) in rng:
            m = mof(w, A, t)
            if m < 1 or m > MHI:
                continue
            st = gen(w, A, t)
            if st is None or not valid_state(st):
                continue
            nvalid += 1
            inc = norm_state(st) - norm_W(m)
            in_c = st in census(m)
            vis = inc <= 20 * m
            if in_c != vis:
                bad += 1
                if bad <= 15:
                    print("  BICONDITIONAL FAIL %s w=%d A=%d t=%d m=%d "
                          "inc=%d vis=%s in_c=%s" % (label, w, A, t, m,
                                                     inc, vis, in_c))
                continue
            if vis:
                nvis += 1
                hist[classify(m, st)] += 1
                if (m, st) in unc:
                    resid += 1
        print("R6: %s: valid members in range: %d, visible: %d, "
              "biconditional failures: %d" % (label, nvalid, nvis, bad))
        print("    visible member classification: %s" % dict(hist))


def main():
    leftover = build_leftover()
    mem = fam_members_all()
    unc = leftover - mem
    assert len(leftover) == 173, len(leftover)
    print("leftover = %d, uncovered = %d" % (len(leftover), len(unc)))

    # R1
    spor = sorted((m, st) for (m, st) in unc if m <= 4)
    unc51 = sorted((m, st) for (m, st) in unc if m >= 5)
    ms = sorted(set(m for (m, st) in unc51))
    n27 = sum(1 for (m, st) in unc if m >= 27)
    print("R1: sporadic m<=4: %d; m>=5: %d with m in [%d..%d]; "
          "uncovered in [27,110]: %d" % (len(spor), len(unc51),
                                        ms[0], ms[-1], n27))

    # R2
    r2_intermediates(unc)

    # R3
    ratios = []
    for (m, st) in unc51:
        inc = census(m)[st]
        ratios.append((inc / (20.0 * m), m, inc))
    ratios.sort()
    n70 = sum(1 for (r, m, inc) in ratios if r >= 0.70)
    nexact = sum(1 for (m, st) in unc51
                 if census(m)[st] == 20 * m)
    print("R3: inc/cap ratios of the 51: min=%.3f max=%.3f, "
          ">=0.70: %d, inc==cap: %d"
          % (ratios[0][0], ratios[-1][0], n70, nexact))

    # R4 + R5
    fixed, slid, typeA, typeB = r4_fit(unc51)
    r5_crosscheck(fixed, slid)

    # R6
    r6_unified(unc, mem)

    print("\nL3_RESID_OK")


if __name__ == "__main__":
    main()
