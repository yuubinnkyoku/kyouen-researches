#!/usr/bin/env python3
"""L3 QUASI-UNIFORM: the 3 quasi rays of the K2331 4-block leftover
decomposition are STRUCTURALLY UNIFORM (machine-checked).

Published census (b4-log.json, 1145z kit): 255 canon groups = 226 clean
rays + 3 quasi rays + 26 singletons.  The 3 quasi groups:

  Q1 = groups[1]   canon [[0,1],[1,2]]                       m[1,110] holes[2]
  Q2 = groups[27]  canon T(2,1) of the 6-ray family          m[10,110] holes[11]
                   (K2341: FULLY PROVED universal)
  Q3 = groups[55]  canon T(2,1)+(2,2),(2,3)                  m[13,110] holes[14]

UNIFORMITY THESIS (this kit): each quasi group is the uniquely
prefix-visible member of a grammar family F with natural domain
threshold m0, and the group decomposes as

  prefix @ m0-2 : a 4-block regime-exit state (E1b-type), census-visible
                  for EXACTLY ONE family member (a strictly decreasing
                  visibility function with a single nonneg root);
  hole  @ m0-1 : a 3-block edge state (E1-type), OUTSIDE the 4-block
                  universe, with total inc ON the ray law (an identity,
                  verified exactly in all 3 families);
  ray [m0,110] : the affine schema with the structural threshold m0
                  (a block-length validity identity).

Families (closed forms DERIVED and VERIFIED by exact replay; this kit
is a COMPUTED result, not a universal proof):

  F1 = T''(e) = (0,1),(1,2)^e          (no seed; e >= 1)
      G''(e,m)  = ((-1,e-1),(e+1,m-1),(m+1,4m-1-e),(4m-e+1,4m+1))
      inc''     = (e+1)(8m+2-2e)   [e=1: 16m, the published law]
      m0''(e)   = e+2             (block1 length identity m-e-2)
      census: e=1 ONLY (immortal, cap diff 4m); e>=2 EMPTY window.
      Q1 = T''(1): prefix@1 = ((-1,-1),(1,1),(3,3),(6,6)) inc 18
                   (dev +2e = +2; visible: 18 <= 20, margin 2);
                   hole@2 = ((-1,0),(3,6),(8,9)) 3-block, total 32
                   = 16*2 ON the ray law; ray [3,110] n_ray=108.

  F2 = T(b,e) = the 6-ray template family (K2341, PROVED):
      m0 = 2b+e+7; Q2 = T(2,1): prefix@10 inc 180 (E1c2 identity),
      hole@11 inc-on-law (E1c identity), ray [12,110] n_ray=99.
      Prefix visible ONLY at (2,1): D3b(vii) f strictly decreasing,
      f(2,1)=20, f(3,1)=-12.

  F3 = T'(b) = (0,0),(0,1)^b,(1,1),(1,2)^b,(1,1),(1,2),(2,2),(2,3)
      G'(b,m)  = ((-1-b,-b),(0,1),(4,m-7-2b),(m-5-2b,4m))
      inc'      = (4b+12)m - 2(b+3)(b+8)   [FULLY FACTORED;
                 b=2: 20m-100, the published law]
      m0'(b)    = 2b+11            (block2 length identity m-2b-11)
      census: b=2 quasi (immortal, cap diff CONSTANT 100, slope 0);
              b=3 ray [17,33]; b=4 ray [19,21]; b>=5 EMPTY window.
      Q3 = T'(2): prefix@13 = ((-3,-2),(0,1),(5,51),(53,53)) inc 258
                   (dev 16b+66 = 98; visible: 258 <= 260, margin 2);
                   hole@14 = ((-3,-2),(0,1),(5,56)) 3-block, total 180
                   = 20*14-100 ON the ray law; ray [15,110] n_ray=96.
      Prefix visible ONLY at b=2: f(b) = -6b^2-14b+54 strictly
      decreasing (increment -12b-20), f(2)=2 >= 0, f(3)=-42 < 0.
      NEW EDGE TYPE: at m0-3 the (2,2) tail push SKIPS (x==y==3),
      a skip point one below the prefix (absent in F1/F2 members).

Checks (all exact integer arithmetic; replay via the PUBLISHED
q20_extract.sym_apply):
  A1  F1 closed form: state+inc+per-step incs for e in [1,6],
      m in [m0..m0+20] u {200,500,1000}
  A2  F1 m0 law: smallest 4-block closed-form m == e+2, e in [1,6]
  A3  F1 hole: m0-1 -> 3-block ((-1,e-1),(e+2,3m),(4m+1-e,4m+1)),
      total == ray law (inc-on-law identity), e in [1,6]
  A4  F1 prefix: m0-2 -> state + total == ray law + 2e, e in [1,6]
  A5  F1 census: e=1 immortal (cap diff 4m >= 0 all m >= m0);
      e>=2 empty window (slope < 0 and cap diff(m0) < 0);
      prefix visible only e=1 (18 <= 20; e>=2 prefix inc > cap)
  A6  F1 tie-in: published groups[1] canon/inc/schema/prefix/n/mlo/
      mhi/holes/n_ray all byte-equal
  B1  F3 closed form: state+inc for b in [2,8],
      m in [m0..m0+20] u {200,500,1000}
  B2  F3 m0 law: smallest 4-block closed-form m == 2b+11, b in [2,8]
  B3  F3 hole: m0-1 -> 3-block ((-1-b,-b),(0,1),(5,4m)), total ==
      ray law, b in [2,8]
  B4  F3 prefix: m0-2 -> ((-1-b,-b),(0,1),(5,4m-1),(4m+1,4m+1)),
      total == ray law + 16b+66, b in [2,8]
  B5  F3 skip: m0-3 -> SKIP at push (2,2) with x==y==3, b in [2,8]
  B6  F3 census: b=2 immortal (cap diff constant 100); b=3 window
      [17,33]; b=4 window [19,21]; b>=5 empty; prefix visible only
      b=2 (f(b) = -6b^2-14b+54: strictly decreasing, f(2)=2>=0,
      f(3)=-42<0 -- exact polynomial algebra)
  B7  F3 tie-in: published groups[55] (quasi) + groups[124] (T'(3)
      ray) + groups[200] (T'(4) ray) canon/inc/schema/n/mlo/mhi/
      holes/n_ray all byte-equal; T'(b) canon ABSENT for b in [5,8]
  C1  F2 re-tie-in (uniformity): published groups[27] prefix/hole/
      ray records byte-equal with the K2341 E1b/E1/E2 structure
  C2  uniformity: for all 3 quasi groups -- mlo == m0-2,
      holes == [m0-1], n_ray == 110-m0+1, prefix state/inc byte-equal
      the published anomalous_prefix, hole total == ray law at
      m0-1 (inc-on-law), m0 == the family threshold (structural)

Output: prints notes, writes output/quasi_uniform_output.json, final
line QUASIUNIFORM_OK.  Deterministic; run twice, byte-identical.
"""
import json
import os
import sys

KIT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(KIT)
EXPROOT = os.path.dirname(ROOT)
SIB = os.path.join(EXPROOT,
                   "parabola-ddim-moment-curve-s0-l3-dx-ds-universal-"
                   "0930z-20261214", "scripts")
B4LOG = os.path.join(EXPROOT,
                     "parabola-ddim-moment-curve-s0-b4-residual-1145z-"
                     "20261214", "output", "b4-log.json")
sys.path.insert(0, SIB)

from q20_extract import W_blocks, sym_apply  # noqa: E402

CHECKS = [0]


def ok(cond, msg):
    CHECKS[0] += 1
    if not cond:
        raise AssertionError("FAIL: " + msg)


def note(msg):
    print("note: " + msg)


def replay(grammar, m):
    """Exact replay with the published sym_apply. Returns
    (state_or_marker, steps, total)."""
    st = W_blocks(m)
    total = 0
    steps = []
    for (i, j) in grammar:
        if st is None or i >= len(st) or j >= len(st):
            return ("OOB", st), steps, total
        x, y = st[i][0], st[j][1]
        if x == y or x == y + 2:
            return ("SKIP", (i, j, x, y), st), steps, total
        inc = 2 * (y - x) + 2
        total += inc
        steps.append(inc)
        st = sym_apply(st, i, j)
    return st, steps, total


# ---------- family definitions ----------

def g_F1(e):
    return [[0, 1]] + [[1, 2]] * e


def G_F1(e, m):
    return ((-1, e - 1), (e + 1, m - 1), (m + 1, 4 * m - 1 - e),
            (4 * m - e + 1, 4 * m + 1))


def INC_F1(e, m):
    return (e + 1) * (8 * m + 2 - 2 * e)


def m0_F1(e):
    return e + 2


def g_F3(b):
    return ([[0, 0]] + [[0, 1]] * b + [[1, 1]] + [[1, 2]] * b +
            [[1, 1]] + [[1, 2]] + [[2, 2]] + [[2, 3]])


def G_F3(b, m):
    return ((-1 - b, -b), (0, 1), (4, m - 7 - 2 * b),
            (m - 5 - 2 * b, 4 * m))


def INC_F3(b, m):
    return (4 * b + 12) * m - 2 * (b + 3) * (b + 8)


def m0_F3(b):
    return 2 * b + 11


def g_F2(b, e):
    return ([[0, 0]] + [[0, 1]] * b + [[1, 1]] + [[1, 2]] * b +
            [[1, 1]] + [[1, 2]] * e)


def main():
    log = json.load(open(B4LOG))
    groups = log["groups"]

    def find_group(canon):
        for g in groups:
            if g["canon"] == canon:
                return g
        return None

    # ================= A: family F1 = T''(e) =================
    note("A: family F1 = T''(e) = (0,1),(1,2)^e (no seed)")
    bad = 0
    for e in range(1, 7):
        for m in (list(range(m0_F1(e), m0_F1(e) + 21)) +
                  [200, 500, 1000]):
            st, steps, total = replay(g_F1(e), m)
            if st != G_F1(e, m) or total != INC_F1(e, m):
                bad += 1
        # per-step incs at one large m
        st, steps, total = replay(g_F1(e), 500)
        pred = [8 * 500 + 2] + [8 * 500 - 4 * t + 2
                                for t in range(1, e + 1)]
        if steps != pred:
            bad += 1
    ok(bad == 0, "A1 F1 closed form state/inc/per-step")
    note("A1: F1 closed form verified: state G''(e,m)=((-1,e-1),"
         "(e+1,m-1),(m+1,4m-1-e),(4m-e+1,4m+1)), inc=(e+1)(8m+2-2e) "
         "[e=1: 16m], per-step [8m+2, 8m-4t+2 (t=1..e)] -- e in [1,6],"
         " m in [m0..m0+20] u {200,500,1000}, 0 mismatches")

    bad = 0
    for e in range(1, 7):
        found = None
        for m in range(1, 40):
            st, _, total = replay(g_F1(e), m)
            if st == G_F1(e, m) and total == INC_F1(e, m):
                found = m
                break
        if found != m0_F1(e):
            bad += 1
    ok(bad == 0, "A2 F1 m0 law")
    note("A2: F1 m0(e) = e+2 verified e in [1,6] (block1 length "
         "identity m-e-2: below m0 block1 (e+1,m-1) is empty or the "
         "state degenerates)")

    bad = 0
    for e in range(1, 7):
        m = m0_F1(e) - 1
        st, steps, total = replay(g_F1(e), m)
        tgt = ((-1, e - 1), (e + 2, 3 * m), (4 * m + 1 - e, 4 * m + 1))
        if st != tgt or total != INC_F1(e, m):
            bad += 1
    ok(bad == 0, "A3 F1 hole")
    note("A3: F1 hole @ m0-1: 3-block ((-1,e-1),(e+2,3m),(4m+1-e,"
         "4m+1)), total == ray law (inc-ON-law identity), e in [1,6]")

    bad = 0
    for e in range(1, 7):
        m = m0_F1(e) - 2
        st, steps, total = replay(g_F1(e), m)
        if total != INC_F1(e, m) + 2 * e:
            bad += 1
    ok(bad == 0, "A4 F1 prefix inc")
    note("A4: F1 prefix @ m0-2: total == ray law + 2e (dev +2e; e=1: "
         "state ((-1,-1),(1,1),(3,3),(6,6)) inc 18 = 16+2, 4-block; "
         "e>=2: 5-block, outside the 4-block universe), e in [1,6]")

    # A5 census footprint of F1
    ok((12 - 8 * 1) * 3 + 2 * (1 - 1) == 4 * 3,
       "A5 e=1 cap diff slope")
    ok(all((12 - 8 * e) < 0 for e in range(2, 7)), "A5 e>=2 slope")
    ok(all((12 - 8 * e) * (e + 2) + 2 * (e * e - 1) < 0
           for e in range(2, 7)), "A5 e>=2 capdiff(m0)")
    # prefix visibility: e=1 visible (18<=20), e>=2 not
    ok(INC_F1(1, 1) + 2 == 18 and 18 <= 20, "A5 e=1 prefix visible")
    ok(all(INC_F1(e, e) + 2 * e > 20 * e for e in range(2, 7)),
       "A5 e>=2 prefix invisible")
    note("A5: F1 census footprint: e=1 ONLY -- immortal (cap diff 4m "
         ">= 0 for all m; published mhi=110 is the census window, the "
         "ray continues), prefix visible with margin 2 (18 <= 20); "
         "e>=2 EMPTY window (slope 12-8e < 0 and cap diff at m0 < 0) "
         "and prefix inc > cap. Exact integer algebra.")

    gq1 = find_group([[0, 1], [1, 2]])
    ok(gq1 is not None, "A6 groups[1] found")
    ok(gq1["inc"] == [16, 0], "A6 inc law")
    ok(gq1["mlo"] == 1 and gq1["mhi"] == 110 and gq1["holes"] == [2],
       "A6 range")
    ok(gq1["n"] == 109 and gq1["n_ray"] == 108, "A6 n/n_ray")
    ok(gq1["kind"] == "quasi", "A6 kind")
    sch = gq1["schema"]
    pred_sch = [[[0, -1], [0, 0]], [[0, 2], [1, -1]],
                [[1, 1], [4, -2]], [[4, 0], [4, 1]]]
    ok(sch == pred_sch, "A6 schema byte-equal")
    # schema == G''(1,m) affine form
    ok(all((sch[k][0][0] * 50 + sch[k][0][1],
             sch[k][1][0] * 50 + sch[k][1][1]) == G_F1(1, 50)[k]
           for k in range(4)), "A6 schema == closed form at m=50")
    pre = gq1["anomalous_prefix"]
    ok(pre == [[1, [[-1, -1], [1, 1], [3, 3], [6, 6]], 18]],
       "A6 prefix record")
    st, steps, total = replay(g_F1(1), 1)
    ok(st == ((-1, -1), (1, 1), (3, 3), (6, 6)) and total == 18,
       "A6 prefix replay byte-equal")
    note("A6: F1 tie-in with published groups[1]: canon/inc law "
         "[16,0]/schema/n=109/mlo=1/mhi=110/holes=[2]/n_ray=108 all "
         "byte-equal; the anomalous_prefix record [[1, [state], 18]] "
         "is the exact replay of T''(1) at m=1")

    # ================= B: family F3 = T'(b) =================
    note("B: family F3 = T'(b) = 6-ray grammar + (1,2) + (2,2),(2,3)")
    bad = 0
    for b in range(2, 9):
        for m in (list(range(m0_F3(b), m0_F3(b) + 21)) +
                  [200, 500, 1000]):
            st, steps, total = replay(g_F3(b), m)
            if st != G_F3(b, m) or total != INC_F3(b, m):
                bad += 1
    ok(bad == 0, "B1 F3 closed form")
    note("B1: F3 closed form verified: state G'(b,m)=((-1-b,-b),(0,1),"
         "(4,m-7-2b),(m-5-2b,4m)), inc=(4b+12)m-2(b+3)(b+8) (FULLY "
         "FACTORED intercept; b=2: 20m-100, the published law) -- "
         "b in [2,8], m in [m0..m0+20] u {200,500,1000}, 0 mismatches")

    bad = 0
    for b in range(2, 9):
        found = None
        for m in range(2, 60):
            st, _, total = replay(g_F3(b), m)
            if st == G_F3(b, m) and total == INC_F3(b, m):
                found = m
                break
        if found != m0_F3(b):
            bad += 1
    ok(bad == 0, "B2 F3 m0 law")
    note("B2: F3 m0(b) = 2b+11 verified b in [2,8] (block2 length "
         "identity m-2b-11: block2 (4,m-7-2b) is empty below m0)")

    bad = 0
    for b in range(2, 9):
        m = m0_F3(b) - 1
        st, steps, total = replay(g_F3(b), m)
        tgt = ((-1 - b, -b), (0, 1), (5, 4 * m))
        if st != tgt or total != INC_F3(b, m):
            bad += 1
    ok(bad == 0, "B3 F3 hole")
    note("B3: F3 hole @ m0-1: 3-block ((-1-b,-b),(0,1),(5,4m)), total "
         "== ray law (inc-ON-law identity), b in [2,8] (b=2: 180 = "
         "20*14-100, the published hole)")

    bad = 0
    for b in range(2, 9):
        m = m0_F3(b) - 2
        st, steps, total = replay(g_F3(b), m)
        tgt = ((-1 - b, -b), (0, 1), (5, 4 * m - 1),
               (4 * m + 1, 4 * m + 1))
        if st != tgt or total != INC_F3(b, m) + 16 * b + 66:
            bad += 1
    ok(bad == 0, "B4 F3 prefix")
    note("B4: F3 prefix @ m0-2: 4-block ((-1-b,-b),(0,1),(5,4m-1),"
         "(4m+1,4m+1)), total == ray law + 16b+66 (b=2: 258 = 160+98, "
         "the published anomalous prefix), b in [2,8]")

    bad = 0
    for b in range(2, 9):
        m = m0_F3(b) - 3
        st, steps, total = replay(g_F3(b), m)
        if st[0] != "SKIP" or st[1] != (2, 2, 3, 3):
            bad += 1
    ok(bad == 0, "B5 F3 skip point")
    note("B5: F3 NEW EDGE TYPE: at m0-3 the (2,2) tail push SKIPS "
         "(x==y==3, the block2 corner (3,3)), b in [2,8] -- a skip "
         "point one below the prefix, absent in the F1/F2 quasi "
         "members (F2's m0-3 is a completion, F1's m0-3 is below the "
         "W-domain)")

    # B6 census footprint of F3 (exact algebra)
    ok((8 - 4 * 2) == 0 and 2 * (2 + 3) * (2 + 8) == 100,
       "B6 b=2 immortal constant cap diff")
    for b, wlo, whi in [(3, 17, 33), (4, 19, 21)]:
        ok(m0_F3(b) == wlo, "B6 m0 window low")
        death = whi + 1
        capd = (8 - 4 * b) * death + 2 * (b + 3) * (b + 8)
        ok(capd < 0 and (8 - 4 * b) * whi + 2 * (b + 3) * (b + 8) >= 0,
           "B6 window death point b=%d" % b)
    ok(all((8 - 4 * b) * m0_F3(b) + 2 * (b + 3) * (b + 8) < 0
           for b in range(5, 9)), "B6 b>=5 empty window")
    # prefix visibility f(b) = -6b^2-14b+54
    f = lambda b: -6 * b * b - 14 * b + 54
    ok(f(2) == 2 and f(2) >= 0, "B6 f(2)")
    ok(f(3) == -42 and f(3) < 0, "B6 f(3)")
    ok(all(f(b + 1) - f(b) == -(12 * b + 20) for b in range(2, 12)),
       "B6 f strictly decreasing")
    ok(all(f(b) < 0 for b in range(3, 13)), "B6 f negative b>=3")
    # cross-check f against the direct prefix inc vs cap
    for b in range(2, 9):
        m = m0_F3(b) - 2
        direct = 20 * m - (INC_F3(b, m) + 16 * b + 66)
        ok(direct == f(b), "B6 f == direct cap margin b=%d" % b)
    note("B6: F3 census footprint: b=2 quasi (immortal, cap diff "
         "CONSTANT 100 -- slope exactly 0); b=3 windowed ray [17,33] "
         "(death 34); b=4 windowed ray [19,21] (death 22); b>=5 EMPTY "
         "window. Prefix visible ONLY at b=2: f(b) = -6b^2-14b+54 is "
         "strictly decreasing (increment -(12b+20) < 0), f(2) = 2 >= "
         "0, f(3) = -42 < 0 (margin 2: 258 <= 260); f == the direct "
         "cap margin at every b in [2,8]. Exact polynomial algebra.")

    gq3 = find_group(g_F3(2))
    ok(gq3 is not None and gq3["kind"] == "quasi", "B7 Q3 found")
    ok(gq3["inc"] == [20, -100] and INC_F3(2, 100) == 20 * 100 - 100,
       "B7 Q3 inc law")
    ok(gq3["mlo"] == 13 and gq3["mhi"] == 110 and
       gq3["holes"] == [14], "B7 Q3 range")
    ok(gq3["n"] == 97 and gq3["n_ray"] == 96, "B7 Q3 n/n_ray")
    pre = gq3["anomalous_prefix"]
    ok(pre == [[13, [[-3, -2], [0, 1], [5, 51], [53, 53]], 258]],
       "B7 Q3 prefix record")
    st, steps, total = replay(g_F3(2), 13)
    ok(st == ((-3, -2), (0, 1), (5, 51), (53, 53)) and total == 258,
       "B7 Q3 prefix replay byte-equal")
    sch = gq3["schema"]
    ok(all((sch[k][0][0] * 50 + sch[k][0][1],
             sch[k][1][0] * 50 + sch[k][1][1]) == G_F3(2, 50)[k]
           for k in range(4)), "B7 Q3 schema == closed form")
    # T'(3), T'(4) clean rays
    g3 = find_group(g_F3(3))
    g4 = find_group(g_F3(4))
    ok(g3 is not None and g3["kind"] == "ray", "B7 T'(3) ray found")
    ok(g3["inc"] == [24, -132] and g3["mlo"] == 17 and
       g3["mhi"] == 33 and g3["n"] == 17 and g3["holes"] == [],
       "B7 T'(3) record")
    ok(all((g3["schema"][k][0][0] * 50 + g3["schema"][k][0][1],
             g3["schema"][k][1][0] * 50 + g3["schema"][k][1][1]) ==
           G_F3(3, 50)[k] for k in range(4)), "B7 T'(3) schema")
    ok(g4 is not None and g4["kind"] == "ray", "B7 T'(4) ray found")
    ok(g4["inc"] == [28, -168] and g4["mlo"] == 19 and
       g4["mhi"] == 21 and g4["n"] == 3 and g4["holes"] == [],
       "B7 T'(4) record")
    ok(all((g4["schema"][k][0][0] * 50 + g4["schema"][k][0][1],
             g4["schema"][k][1][0] * 50 + g4["schema"][k][1][1]) ==
           G_F3(4, 50)[k] for k in range(4)), "B7 T'(4) schema")
    # T'(b) absent for b in [5,8]
    ok(all(find_group(g_F3(b)) is None for b in range(5, 9)),
       "B7 T'(b>=5) absent")
    note("B7: F3 tie-in with published b4-log: groups[55] (quasi: inc "
         "[20,-100], m[13,110], holes [14], n=97, n_ray=96, prefix "
         "byte-equal the exact replay, schema byte-equal the closed "
         "form) + groups[124] (T'(3) CLEAN RAY: inc [24,-132], "
         "m[17,33], n=17, schema byte-equal) + groups[200] (T'(4) "
         "CLEAN RAY: inc [28,-168], m[19,21], n=3, schema byte-equal); "
         "T'(b) canon ABSENT for b in [5,8] (empty windows, as "
         "predicted). The F3 family's census footprint is EXACTLY "
         "1 quasi + 2 clean rays.")

    # ================= C: F2 re-tie-in + uniformity =================
    note("C: F2 (K2341, proved) re-tie-in and the uniformity thesis")
    gq2 = find_group(g_F2(2, 1))
    ok(gq2 is not None and gq2["kind"] == "quasi", "C1 Q2 found")
    ok(gq2["mlo"] == 10 and gq2["mhi"] == 110 and
       gq2["holes"] == [11], "C1 Q2 range")
    ok(gq2["n"] == 100 and gq2["n_ray"] == 99, "C1 Q2 n/n_ray")
    ok(gq2["inc"] == [16, -56], "C1 Q2 inc law")
    pre = gq2["anomalous_prefix"]
    ok(pre == [[10, [[-3, -2], [0, 0], [4, 39], [41, 41]], 180]],
       "C1 Q2 prefix record")
    st, steps, total = replay(g_F2(2, 1), 10)
    ok(st == ((-3, -2), (0, 0), (4, 39), (41, 41)) and total == 180,
       "C1 Q2 prefix replay byte-equal (the K2341 E1b exit state X)")
    st, steps, total = replay(g_F2(2, 1), 11)
    ok(st == ((-3, -2), (0, 0), (4, 44)) and total == 16 * 11 - 56,
       "C1 Q2 hole replay (the K2341 E1 edge, inc-on-law)")
    note("C1: F2 tie-in re-verified: groups[27] prefix/hole records "
         "byte-equal the K2341 E1b exit state X(2,1,10) (inc 180) and "
         "the E1 3-block edge at m=11 (total 120 = 16*11-56, "
         "inc-on-law). K2341 proves these UNIVERSALLY (E1c/E1c2 "
         "identities); this kit re-checks the records.")

    # C2 uniformity across the 3 quasi groups
    u = []
    # (family threshold m0, published group)
    for (m0f, gq) in [(m0_F1(1), gq1), (12, gq2), (m0_F3(2), gq3)]:
        ok(gq["mlo"] == m0f - 2, "C2 mlo == m0-2")
        ok(gq["holes"] == [m0f - 1], "C2 holes == [m0-1]")
        ok(gq["n_ray"] == 110 - m0f + 1, "C2 n_ray == 110-m0+1")
        ok(gq["mhi"] == 110, "C2 mhi")
        u.append((m0f, gq["inc"]))
    # hole inc-on-law in all 3 (replay)
    for (gram, m, law) in [(g_F1(1), 2, 16 * 2),
                           (g_F2(2, 1), 11, 16 * 11 - 56),
                           (g_F3(2), 14, 20 * 14 - 100)]:
        st, steps, total = replay(gram, m)
        ok(len(st) == 3 and total == law, "C2 hole 3-block inc-on-law")
    # prefix 4-block + byte-equal published record in all 3
    for (gram, m, gq) in [(g_F1(1), 1, gq1), (g_F2(2, 1), 10, gq2),
                          (g_F3(2), 13, gq3)]:
        st, steps, total = replay(gram, m)
        rec = gq["anomalous_prefix"][0]
        ok(rec[0] == m and [list(b) for b in st] == rec[1] and
           total == rec[2], "C2 prefix byte-equal")
    note("C2: UNIFORMITY verified across all 3 quasi groups: mlo == "
         "m0-2, holes == [m0-1], n_ray == 110-m0+1, the prefix is a "
         "4-block state byte-equal the published anomalous_prefix "
         "(state AND inc), the hole is a 3-block state with total "
         "EXACTLY the ray law (inc-on-law identity in all 3 "
         "families), and m0 is the family's structural threshold "
         "(block-length validity identity). The quasi/clean "
         "dichotomy inside each family is EXACTLY the prefix "
         "visibility: a strictly decreasing visibility function with "
         "a single nonneg root (F1: e=1 margin 2; F2: (2,1) -- "
         "PROVED, D3b(vii) f(2,1)=20, f(3,1)=-12; F3: b=2 margin 2).")

    out = {
        "checks": CHECKS[0],
        "families": {
            "F1_Tpp": {
                "grammar": "(0,1),(1,2)^e",
                "state": "((-1,e-1),(e+1,m-1),(m+1,4m-1-e),"
                         "(4m-e+1,4m+1))",
                "inc": "(e+1)(8m+2-2e)",
                "m0": "e+2",
                "census": "e=1 only (immortal, cap diff 4m)",
                "quasi_member": "e=1 = groups[1]",
            },
            "F2_T6ray": {
                "grammar": "(0,0),(0,1)^b,(1,1),(1,2)^b,(1,1),(1,2)^e",
                "m0": "2b+e+7",
                "status": "PROVED universal (K2341)",
                "quasi_member": "(2,1) = groups[27]",
            },
            "F3_Tprime": {
                "grammar": "(0,0),(0,1)^b,(1,1),(1,2)^b,(1,1),(1,2),"
                           "(2,2),(2,3)",
                "state": "((-1-b,-b),(0,1),(4,m-7-2b),(m-5-2b,4m))",
                "inc": "(4b+12)m-2(b+3)(b+8) [FULLY FACTORED]",
                "m0": "2b+11",
                "census": "b=2 quasi (immortal, cap diff 100 "
                          "constant); b=3 ray [17,33]; b=4 ray "
                          "[19,21]; b>=5 empty",
                "quasi_member": "b=2 = groups[55]",
                "prefix_visibility": "f(b)=-6b^2-14b+54, strictly "
                                     "decreasing, f(2)=2, f(3)=-42",
                "skip_point": "m0-3: (2,2) push x==y==3",
            },
        },
        "epistemic": ("COMPUTED (not a universal proof): F1/F3 closed "
                      "forms are DERIVED and verified by exact replay "
                      "(published sym_apply) at m in [m0..m0+20] u "
                      "{200,500,1000} for every family member in "
                      "range, m0 laws verified by smallest-match "
                      "search and explained by block-length validity "
                      "identities, edge/prefix/skip structure "
                      "verified at every member, census footprints "
                      "tied byte-exactly to the published b4-log "
                      "(groups[1]/[27]/[55]/[124]/[200]); the "
                      "prefix-visibility monotonicity is exact "
                      "polynomial algebra. F2 is PROVED universal "
                      "(K2341); F1/F3 universality (all e/b, all m) "
                      "is NOT proved here -- the single-step lemma "
                      "machinery (K2318/K2341 pattern) is the natural "
                      "next step, and F1 (a 2-loop merge-every-step "
                      "family) is the smallest candidate. 11x11 empty "
                      "board: UNKNOWN; verdicts not consumed; "
                      "check.py/build.py not run (no repo checkout, "
                      "fast-lane convention)."),
    }
    with open(os.path.join(ROOT, "output", "quasi_uniform_output.json"),
              "w") as f:
        json.dump(out, f, indent=1)
    print("checks: %d" % CHECKS[0])
    print("QUASIUNIFORM_OK")


if __name__ == "__main__":
    main()
