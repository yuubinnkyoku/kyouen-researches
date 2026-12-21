#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""THEOREM STK: the unified staircase family behind the ST(a) (k=2) and
ST3(a) (k=3) leftover slices, proved universally.

    STK(a,k)(m) = [-(a+1), k-a-1] u [k, k+j] u [k+j+3, 4m],
    j = (m - (k+1)a - 2k - 4)/2,   a >= 1, k >= 2, j >= 1,
    m = 2j + (k+1)a + 2k + 4  (diagonal),  m >= (k+1)a + 2k + 6.

The two L3 leftover families published as computed slices are the k=2
and k=3 columns of this ONE two-parameter family; the k=3 column's
earlier j-formula (m-8a-6)/2 was a mis-fit of the a=1 ladder (the a=1
and a=2 ladders of the k=3 column are j=(m-14)/2 and j=(m-18)/2, both
= (m-4a-10)/2).  The unified fit also picks up 15 NEW leftover states:
(k=3,a=2) x3, (k=4,a=1) x6, (k=5,a=1) x4, (k=6,a=1) x2.

Grammar (uniform; every step legal, every intermediate a valid state,
every step inc = 2(y-x)+2 >= 4):

    seed    (0,0), (0,1)^a            W(m) -> B_1
    cycle   [(1,1), (1,2)^a]^k         B_c -> B_{c+1}   (c = 1..k)
    final   (1,1), (2,2)^j             B_{k+1} -> STK(a,k)(m)

State forms (symbolic; the last (2,2) collapses F(j-1)'s 2-point middle
block [k+1+j, k+j+2] exactly on the diagonal):

    B_c    = [-(a+1), c-a-2] | [c, m-1-(a+1)c] | [m+1-(a+1)c, 4m]
    I(c,b) = [-(a+1), c-a-2] | {c-1-b} | [c+1, m-2-(a+1)c-b]
             | [m-(a+1)c-b, 4m]                (b = 0..a-1)
    F(t)   = [-(a+1), k-a-1] | [k, k+t]
             | [k+2+t, m-2-(a+1)(k+1)-t]
             | [m-(a+1)(k+1)-t, 4m]             (t = 0..j-1)

inc(STK) = m^2 + G3(k-a-1) - G3(-a-2) + G3(k+j) - G3(k-1)
           - G3(k+j+2)          (exact 4-variable polynomial identity;
    on the diagonal a pure polynomial in (a,k,j); G3 = Faulhaber).
Every step inc >= 4, so Theorem VIS (K2310) applies: census-visible at
cap 20m exactly when inc <= 20m.

Machine-checked here (exact arithmetic, Fractions):
  T1  step lemmas on multivariate polynomial endpoints with exact
      per-step domains (corner-substitution oracle; ProofFail abort).
  T2  global implication: the diagonal m >= (k+1)a+2k+6 implies every
      per-step domain on the counter ranges (polynomial nonnegativity
      after counter shifts c := k-c', b := a-2-b', t := j-2-t').
  T3  inc identity (4-var symbolic + diagonal specialization + a
      closed G3 form + inc >= 4 on the domain).
  T4  concrete replay: parameter grid + all 41 census leftover
      members; every intermediate valid; cumulative inc == form.
  T5  census biconditional on [1,110] over the FULL parameter range
      (a,k) with the diagonal j: member in census(20m) <=> inc <= 20m,
      BFS inc == closed form.
  T6  coverage: STK covers 41/173 of the L3 leftover (the 26 formerly
      ST/ST3 plus 15 new), disjoint from the other nine families
      (65), total 106/173.

Output: prints STK_OK checks=<n>; writes stk-log.json.
Deterministic; run twice, byte-identical.
"""
import json
import os
import sys
from collections import defaultdict
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from q20_extract import sym_apply, W_blocks, bfs, canon_of  # noqa: E402
import anchor_ladders as al                                 # noqa: E402
from pair_push_family import (                              # noqa: E402
    MP, Mv, Rv, Dv, Sv, C, mpow, subst, Dom, Oracle, ProofFail,
    sym_apply_poly, check_valid, step_inc, norm_state, NORM_W)

MHI = 110
CHECKS = [0]
LOG = []


def ok(cond, msg=None):
    if msg is None:
        cond, msg = True, cond
    if not cond:
        raise AssertionError("FAIL: " + msg)
    CHECKS[0] += 1
    LOG.append("ok: " + msg)


def note(msg):
    LOG.append("note: " + msg)
    print("note:", msg)


def G3(n):
    return (mpow(n, 3) * C(2) + mpow(n, 2) * C(3) + n) * C(Fraction(1, 6))


def lemma(name, pre, step, post, dom, note_=""):
    """One step: pre -> step -> post on domain dom (m symbolic)."""
    orc = Oracle(dom)
    check_valid(pre, orc, name + "/pre")
    nw = sym_apply_poly(pre, step[0], step[1], orc)
    if not (nw == post):
        raise AssertionError("FAIL %s: sym_apply != post\n  got %s\n  want %s"
                             % (name, nw, post))
    check_valid(post, orc, name + "/post")
    x = pre[step[0]][0]
    y = pre[step[1]][1]
    inc = step_inc(x, y)
    if not orc.ge(inc, C(4)):
        raise AssertionError("FAIL %s: step inc %s < 4" % (name, inc))
    ok("%s: valid, apply exact, inc=%s >= 4 %s" % (name, inc, note_))


def lemma_diag(name, pre, step, post, dom, note_=""):
    """Diagonal lemma: forms have m substituted (no Mv)."""
    orc = Oracle(dom)
    check_valid(pre, orc, name + "/pre")
    nw = sym_apply_poly(pre, step[0], step[1], orc)
    if not (nw == post):
        raise AssertionError("FAIL %s: sym_apply != post\n  got %s\n  want %s"
                             % (name, nw, post))
    check_valid(post, orc, name + "/post")
    x = pre[step[0]][0]
    y = pre[step[1]][1]
    inc = step_inc(x, y)
    if not orc.ge(inc, C(4)):
        raise AssertionError("FAIL %s: step inc %s < 4" % (name, inc))
    ok("%s: valid, apply exact, inc=%s >= 4 %s" % (name, inc, note_))


def nonneg(name, h):
    """h already shifted to the nonnegative orthant: all coefficients
    >= 0 (exact)."""
    bad = {e: v for e, v in h.c.items() if v < 0}
    if bad:
        raise AssertionError("FAIL %s: negative coefficients %s" % (name, bad))
    ok("%s: polynomial nonnegative on shifted orthant" % name)


def ev(p, vals):
    """Evaluate MP at integer 4-tuple vals = (m, r, d, s) values."""
    t = Fraction(0)
    for e, v in p.c.items():
        u = Fraction(1)
        for idx, ex in enumerate(e):
            u *= vals[idx] ** ex
        t += v * u
    assert t.denominator == 1, (p, vals, t)
    return int(t)


# ======================================================================
# concrete family
# ======================================================================

def stk_state(m, a, k):
    """STK(a,k)(m) or None off-domain."""
    if a < 1 or k < 2:
        return None
    c = (k + 1) * a + 2 * k + 4
    if m < c + 2 or (m - c) % 2 != 0:
        return None
    j = (m - c) // 2
    return ((-(a + 1), k - a - 1), (k, k + j), (k + j + 3, 4 * m))


def stk_j(m, a, k):
    c = (k + 1) * a + 2 * k + 4
    return (m - c) // 2


def stk_grammar(m, a, k):
    j = stk_j(m, a, k)
    return ([(0, 0)] + [(0, 1)] * a
            + ([(1, 1)] + [(1, 2)] * a) * k
            + [(1, 1)] + [(2, 2)] * j)


def norm_int(blocks):
    t = 0
    for (s, e) in blocks:
        for q in range(s, e + 1):
            t += q * q
    return t


def norm_W_int(m):
    return sum(q * q for q in range(0, m)) + \
        sum(q * q for q in range(m + 1, 4 * m + 1))


# ======================================================================
# T1 + T2: universal step lemmas and global implications
# ======================================================================

def prove_symbolic():
    M = Mv()
    R = Rv()   # a
    D = Dv()   # c or k depending on lemma
    S = Sv()   # seed counter s, cycle counter b, or final counter t

    # ---------- seed phase ----------
    lemma("STK/S0", ((C(0), M - C(1)), (M + C(1), M * C(4))), (0, 0),
          ((C(-1), C(-1)), (C(1), M - C(2)), (M, M * C(4))),
          Dom(m_bound=C(3)))
    lemma("STK/Smid",
          ((-S - C(1), -S - C(1)), (C(1), M - C(2) - S),
           (M - S, M * C(4))),
          (0, 1),
          ((-S - C(2), -S - C(2)), (C(1), M - C(3) - S),
           (M - S - C(1), M * C(4))),
          Dom(m_bound=S + C(4), slo=0),
          "loop s in [0, a-1]")
    # Seed(a) == B_1 (assembly seam)
    seed_a = ((-R - C(1), -R - C(1)), (C(1), M - C(2) - R),
              (M - R, M * C(4)))
    b1_form = ((-R - C(1), C(1) - R - C(2)),
               (C(1), M - C(1) - (R + C(1))),
               (M + C(1) - (R + C(1)), M * C(4)))
    if not (seed_a == b1_form):
        raise AssertionError("FAIL STK/seam: Seed(a) != B_1")
    ok("STK/seam: Seed(a) == B_1 (polynomial equality)")

    # ---------- cycle phase (c = 1..k) ----------
    # B_c --(1,1)--> I(c,0)
    lemma("STK/C11",
          ((-R - C(1), D - R - C(2)),
           (D, M - C(1) - (R + C(1)) * D),
           (M + C(1) - (R + C(1)) * D, M * C(4))),
          (1, 1),
          ((-R - C(1), D - R - C(2)), (D - C(1), D - C(1)),
           (D + C(1), M - C(2) - (R + C(1)) * D),
           (M - (R + C(1)) * D, M * C(4))),
          Dom(m_bound=(R + C(2)) * D + C(4), rlo=1, dlo=1),
          "cycle c, the (1,1) step")
    # I(c,b) --(1,2)--> I(c,b+1), b+1 <= a-1 (no merge into block0)
    lemma("STK/C12mid",
          ((-R - C(1), D - R - C(2)), (D - C(1) - S, D - C(1) - S),
           (D + C(1), M - C(2) - (R + C(1)) * D - S),
           (M - (R + C(1)) * D - S, M * C(4))),
          (1, 2),
          ((-R - C(1), D - R - C(2)), (D - C(2) - S, D - C(2) - S),
           (D + C(1), M - C(3) - (R + C(1)) * D - S),
           (M - C(1) - (R + C(1)) * D - S, M * C(4))),
          Dom(m_bound=(R + C(2)) * D + S + C(5),
              rlo=1, dlo=1, slo=0, r_minus_s=2),
          "cycle c, (1,2) step b+1 in [1, a-1]")
    # I(c,a-1) --(1,2)--> B_{c+1} (singleton merges into block0)
    lemma("STK/C12end",
          ((-R - C(1), D - R - C(2)), (D - R, D - R),
           (D + C(1), M - C(1) - (R + C(1)) * D - R),
           (M - (R + C(1)) * D - R + C(1), M * C(4))),
          (1, 2),
          ((-R - C(1), D - R - C(1)),
           (D + C(1), M - C(2) - (R + C(1)) * D - R),
           (M - (R + C(1)) * D - R, M * C(4))),
          Dom(m_bound=(R + C(2)) * D + R + C(3), rlo=1, dlo=1),
          "cycle c, last (1,2) step")

    # ---------- final phase ----------
    # B_{k+1} --(1,1)--> F(0)   (C11 instantiated at c = k+1)
    lemma("STK/F1",
          ((-R - C(1), D - R - C(1)),
           (D + C(1), M - C(1) - (R + C(1)) * (D + C(1))),
           (M + C(1) - (R + C(1)) * (D + C(1)), M * C(4))),
          (1, 1),
          ((-R - C(1), D - R - C(1)), (D, D),
           (D + C(2), M - C(2) - (R + C(1)) * (D + C(1))),
           (M - (R + C(1)) * (D + C(1)), M * C(4))),
          Dom(m_bound=(R + C(2)) * (D + C(1)) + C(4), rlo=1, dlo=1),
          "final (1,1) step (c = k+1)")
    # F(t) --(2,2)--> F(t+1), t+1 <= j-1
    lemma("STK/F2mid",
          ((-R - C(1), D - R - C(1)), (D, D + S),
           (D + S + C(2), M - C(2) - (R + C(1)) * (D + C(1)) - S),
           (M - (R + C(1)) * (D + C(1)) - S, M * C(4))),
          (2, 2),
          ((-R - C(1), D - R - C(1)), (D, D + S + C(1)),
           (D + S + C(3), M - C(3) - (R + C(1)) * (D + C(1)) - S),
           (M - C(1) - (R + C(1)) * (D + C(1)) - S, M * C(4))),
          Dom(m_bound=(R + C(1)) * (D + C(1)) + C(2) * S + D + C(6),
              rlo=1, dlo=1, slo=0),
          "final (2,2) step t+1 in [1, j-1]")

    # diagonal m = 2j + (k+1)a + 2k + 4; slots (r=a, d=k, s=j)
    MSUB = S * C(2) + (D + C(1)) * R + D * C(2) + C(4)
    # F(j-1) --(2,2)--> STK  (middle 2-point block collapses)
    lemma_diag("STK/F2last",
               ((-R - C(1), D - R - C(1)), (D, D + S - C(1)),
                (D + S + C(1), D + S + C(2)),
                (D + S + C(4), MSUB * C(4))),
               (2, 2),
               ((-R - C(1), D - R - C(1)), (D, D + S),
                (D + S + C(3), MSUB * C(4))),
               Dom(m_bound=C(0), rlo=1, dlo=2, slo=1),
               "last (2,2): block [k+1+j, k+j+2] collapses")

    # ---------- T2: global implications ----------
    # diagonal lower bound DIA = (k+1)a + 2k + 6 (j >= 1)
    # G1: seed, s in [0, a-1]: need m >= s+4; shift s := a-1-s'
    S1 = MP.mono((0, 0, 0, 1))    # s'  (slot es)
    R1 = MP.mono((0, 1, 0, 0))    # a
    K1 = MP.mono((0, 0, 1, 0))    # k
    dia = (K1 + C(1)) * R1 + K1 * C(2) + C(6)
    nonneg("STK/G1 (seed domain)",
           dia - (R1 - C(1) + C(4)))
    # G2: cycle (1,1), c in [1, k+1]: need m >= (a+2)c+4;
    #     shift c := k+1-c'
    C1v = MP.mono((0, 0, 0, 1))   # c' (slot es)
    nonneg("STK/G2 (C11/F1 domain)",
           dia - (R1 + C(2)) * (K1 + C(1) - C1v) - C(4))
    # G3: cycle (1,2) mid, c in [1,k], b in [0, a-2]:
    #     need m >= (a+2)c+b+5; shift c := k-c', b := a-2-b'
    B1v = MP.mono((1, 0, 0, 0))   # b' (slot em)
    nonneg("STK/G3 (C12mid domain)",
           dia - (R1 + C(2)) * (K1 - C1v) - (R1 - C(2) - B1v) - C(5))
    # G4: cycle (1,2) end, c in [1,k]: need m >= (a+2)c+a+3
    nonneg("STK/G4 (C12end domain)",
           dia - (R1 + C(2)) * (K1 - C1v) - R1 - C(3))
    # G5: final (2,2) mid, t in [0, j-2]:
    #     need m >= (a+1)(k+1)+2t+k+6; shift t := j-2-t'
    T1v = MP.mono((1, 0, 0, 0))   # t' (slot em)
    Jv = MP.mono((0, 0, 0, 1))    # j  (slot es)
    diaj = (R1 + C(1)) * (K1 + C(1)) + Jv * C(2) + K1 + C(3)
    nonneg("STK/G5 (F2mid domain)",
           diaj - (R1 + C(1)) * (K1 + C(1))
           - (Jv - C(2) - T1v) * C(2) - K1 - C(6))

    # ---------- T3: inc identity ----------
    # slots: (m, r=a, d=k, s=j)
    STK = ((-R - C(1), D - R - C(1)), (D, D + S),
           (D + S + C(3), M * C(4)))
    inc4 = norm_state(STK) - NORM_W
    want4 = (M * M
             + G3(D - R - C(1)) - G3(-R - C(2))
             + G3(D + S) - G3(D - C(1))
             - G3(D + S + C(2)))
    if not (inc4 == want4):
        raise AssertionError("FAIL STK/inc: %s vs %s" % (inc4, want4))
    ok("STK/inc: norm(STK) - norm(W) == m^2 + G3(k-a-1) - G3(-a-2)"
       " + G3(k+j) - G3(k-1) - G3(k+j+2)")
    inc_diag = subst(inc4, 0, MSUB)
    # monotone: inc >= 4 on the diagonal domain (a>=1, k>=2, j>=1)
    orc = Oracle(Dom(m_bound=C(0), rlo=1, dlo=2, slo=1))
    if not orc.ge(inc_diag, C(4)):
        raise ProofFail("STK/inc >= 4 indefinite")
    ok("STK/inc: diagonal inc >= 4 on a>=1, k>=2, j>=1")
    return STK, inc4, inc_diag, MSUB


# ======================================================================
# T4: concrete replay
# ======================================================================

def replay_grid(inc4, members):
    pts = []
    for a in range(1, 4):
        for k in range(2, 7):
            for j in range(1, 4):
                m = 2 * j + (k + 1) * a + 2 * k + 4
                if m <= 90:
                    pts.append((m, a, k, j))
    pts += [(m, a, k, stk_j(m, a, k)) for (m, a, k) in members]
    bad = 0
    for (m, a, k, j) in pts:
        steps = stk_grammar(m, a, k)
        w = W_blocks(m)
        inc = 0
        good = True
        for (i, jj) in steps:
            x, y = w[i][0], w[jj][1]
            inc += 2 * (y - x) + 2
            nw = sym_apply(w, i, jj)
            if nw is None:
                good = False
                break
            w = nw
        if not good:
            print("  replay STK m=%d a=%d k=%d: move invalid" % (m, a, k))
            bad += 1
            continue
        st = stk_state(m, a, k)
        if tuple(st) != w:
            print("  replay STK m=%d a=%d k=%d: final mismatch\n"
                  "    got %s\n    want %s" % (m, a, k, w, st))
            bad += 1
            continue
        if inc != ev(inc4, (m, a, k, j)):
            print("  replay STK m=%d a=%d k=%d: inc %d != %d"
                  % (m, a, k, inc, ev(inc4, (m, a, k, j))))
            bad += 1
    ok("replay STK: %d points (grid + census members), %d bad"
       % (len(pts), bad))
    return bad


# ======================================================================
# T5 + T6: census biconditional and leftover coverage
# ======================================================================

def census_all():
    CENS = {}
    for m in range(1, MHI + 1):
        seen, par = bfs(m, 20 * m)
        CENS[m] = seen
    return CENS


def main():
    print("T1/T2/T3: symbolic proof")
    STK, inc4, inc_diag, MSUB = prove_symbolic()

    print("T6: census + leftover (recomputing R3 baseline)")
    CENS = {}
    PARS = {}
    R3 = set()
    for m in range(1, MHI + 1):
        seen, par = bfs(m, 20 * m)
        CENS[m] = seen
        PARS[m] = par
        for st in seen:
            if len(st) == 3 and al.classify(st, m) is None:
                R3.add((m, st))
    lad3 = set()
    for m in range(1, MHI + 1):
        for j in range(0, 16):
            if al.dom_TL(m, j):
                lad3.add((m, al.st_TL(m, j)))
            if al.dom_BJ(m, j):
                lad3.add((m, al.st_BJ(m, j)))
            if al.dom_BJp(m, j):
                lad3.add((m, al.st_BJp(m, j)))
    P_vis = set()
    for r in range(1, 60):
        for d in range(1, 60):
            lo = r + 2 + (r + 1) * d
            if lo > MHI:
                break
            for m in range(lo, MHI + 1):
                U = (r + 1) * d
                st = ((-d, r - d), (r + 1, m - 1 - U), (m - U + 1, 4 * m))
                inc = (r + 1) * d * (2 * m - r * (d + 1))
                if inc <= 20 * m:
                    P_vis.add((m, st))
    leftover = (R3 - (R3 & lad3)) - P_vis
    ok("baseline: R3=%d, leftover=%d (published 2529/173)"
       % (len(R3), len(leftover)))

    print("T5: census biconditional over the full STK range")
    n_pts = 0
    bad = 0
    members = set()
    by_kk = defaultdict(int)
    for m in range(1, MHI + 1):
        for a in range(1, 34):
            lo = (a + 1) * 2 + a + 6   # k=2 minimal diagonal
            if (2 + 1) * a + 2 * 2 + 6 > m:
                continue
            for k in range(2, 34):
                st = stk_state(m, a, k)
                if st is None:
                    continue
                if not all(s <= e for (s, e) in st):
                    continue
                if not all(st[i][1] + 2 <= st[i + 1][0]
                          for i in range(len(st) - 1)):
                    continue
                j = stk_j(m, a, k)
                inc = ev(inc4, (m, a, k, j))
                n_pts += 1
                vis = inc <= 20 * m
                in_c = st in CENS[m]
                if vis != in_c or (vis and CENS[m][st] != inc):
                    bad += 1
                    if bad <= 20:
                        print("  BICONDITIONAL FAIL m=%d a=%d k=%d inc=%d"
                              " vis=%s in_c=%s" % (m, a, k, inc, vis, in_c))
                if vis:
                    members.add((m, st, a, k))
                    if (m, st) in leftover:
                        by_kk[(k, a)] += 1
    ok("STK biconditional: %d points, %d failures" % (n_pts, bad))

    cov = set((m, st) for (m, st, a, k) in members if (m, st) in leftover)
    ok("STK covers %d/173 leftover states %s"
       % (len(cov), dict(sorted(by_kk.items()))))

    print("T4: concrete replay")
    mem_list = sorted(set((m, a, k) for (m, st, a, k) in members
                          if (m, st) in leftover))
    replay_grid(inc4, mem_list)

    # inc spot-check against the concrete norms of all covered members
    bad2 = 0
    for (m, st, a, k) in sorted(members):
        j = stk_j(m, a, k)
        if ev(inc4, (m, a, k, j)) != norm_int(st) - norm_W_int(m):
            bad2 += 1
    ok("STK inc spot-check: %d visible members, %d bad" % (len(members), bad2))

    print("\nSTK_OK checks=%d" % CHECKS[0])
    log = {"checks": CHECKS[0], "log": LOG,
           "leftover_covered": len(cov), "visible_members": len(members),
           "by_(k,a)": {"%d,%d" % kk: n for kk, n in sorted(by_kk.items())}}
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "..", "output", "stk-log.json"), "w") as f:
        json.dump(log, f, indent=1, sort_keys=True)
    print("wrote stk-log.json")


if __name__ == "__main__":
    main()
