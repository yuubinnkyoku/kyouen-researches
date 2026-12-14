#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=== L3 SINGCENSUS: the 26 singleton groups of the published b4
census, fully accounted (9 proved-theorem members + 4 K2338
off-lattice corners + 13 unclaimed shapes), and the K2338
off-lattice CORNER LAW as a computed 220-point fact with its
full edge regime (pre-corner X' + open ray) ===

Inputs (published, pinned, byte-verified):
  - 0930z q20_extract.py (W_blocks / sym_apply / bfs / canon_of)
  - 1145z b4-log.json (255 leftover canon groups over the
    m in [1,110] cap-20m census; 26 of them are singletons)

Stages:
  S0  pin + b4-log invariants (26 singletons, 255 groups,
      sum n == 10419, census_total 26954).
  S1  census re-derivation of every singleton: bfs(m, 20m),
      canon follow -> state, cumulative inc == recorded inc,
      canon_of(state) == canon (parent-tree consistency).
  S2  the 9 PROVED-theorem singletons: family grammar replay
      at the singleton m, byte-equal state + inc against the
      published closed forms (K2334 x2, K2336 x2, K2337 x3,
      K2344-OL x2) AND against the b4-log records.
  S3  K2338 corner law (COMPUTED, 220 points): grammar
      (0,0),(0,1)^b,(1,1),(1,2)^d,(2,2),(2,3)^f on the wedge
      b >= d+1 >= 2, 1 <= f <= d-1 completes at the corner
      m_corner = b+d+f+6 with corner state
        ((-1-b,-1-b),(-d,-d),(1-f,1-f),(4,4m))
      and total inc the quadratic form
        QF(b,d,f) = 2(b^2+d^2+f^2+bd+bf+df)
                    +14b+12d+10f+24.
  S4  the 4 published K2338 off-lattice singletons
      ((4,3,2)@15, (5,3,2)@16, (6,3,2)@17, (5,4,2)@17) are
      byte-equal corner-law points (state + inc + canon ==
      grammar path).
  S5  visibility classification of the corner grid: exactly
      14 visible corners (QF <= 20*m_corner); the 4 with f=2
      are exactly the S4 singletons; the 10 with f=1 have
      canon == grammar path and canon OUTSIDE the 255
      leftover canon set (proven side of the published
      decomposition: K2310 templates or the six ladder
      families).
  S6  the remaining 13 singletons: descriptive shape
      taxonomy (sporadic m<=5 / tail-(3,4) / loop-(2,3) /
      alt-chain / mixed), counts 3/2/4/3/1.
  S7  accounting: 26 = 9 (S2) + 4 (S4) + 13 (S6).
  S8  corner edge regime (COMPUTED, 220 points): at
      m_corner-1 the pre-corner state
        ((-1-b,-1-b),(-d,-d),(1-f,1-f),(4,4m-5),(4m-3,4m-3))
      with total QF + 6(m_corner-1); at m_corner+k (k=1..5)
      the open state
        ((-1-b,-1-b),(-d,-d),(1-f,1-f),(3,2+k),(4+k,4m))
      with total QF + 2(m_corner-3)k (open-ray slope
      2(m_corner-3)).

Grade: COMPUTED (finite census/grid facts).  No universal
claim is made here; the universal promotion of S3/S8 is the
next task (K2338-OL, machinery of K2344 OL1-OL3).

Deterministic; run twice, byte-identical stdout+json.
Final line SINGCENSUS_OK.
"""
import hashlib
import json
import os
import sys

KIT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(KIT)
EXPROOT = os.path.dirname(ROOT)
SIB = os.path.join(EXPROOT,
                   "parabola-ddim-moment-curve-s0-l3-dx-ds-"
                   "universal-0930z-20261214", "scripts")
sys.path.insert(0, SIB)

from q20_extract import W_blocks, sym_apply, bfs, canon_of  # noqa: E402

PIN_Q20 = ("de8329e27bb7becc823d7fd6c0371df656feb7468cf80806"
           "9fee5fb20104e191")
PIN_LOG = ("c32c178b9cb983110f2c1660a1c3637158d13d8b00aa60740"
           "69b35fd7aacb01d")
LOG_PATH = os.path.join(
    EXPROOT, "parabola-ddim-moment-curve-s0-b4-residual-1145z-"
    "20261214", "output", "b4-log.json")

CHECKS = [0]


def ok(cond, msg):
    CHECKS[0] += 1
    if not cond:
        raise AssertionError("FAIL: " + msg)


def sha256file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def replay(seq, m):
    """Push-sequence replay on W(m); (state, total inc) or (None, tot)."""
    st = W_blocks(m)
    total = 0
    for (i, j) in seq:
        x, y = st[i][0], st[j][1]
        if x == y or x == y + 2:
            return None, total
        total += 2 * (y - x) + 2
        st = sym_apply(st, i, j)
    return st, total


def g_k2334(b, d):
    return [(0, 0)] + [(0, 1)] * b + [(1, 1)] + [(2, 2)] * d


def g_k2336(b, d):
    return [(0, 0)] + [(0, 1)] * b + [(1, 1)] + [(1, 2)] * d


def g_k2337(b, e):
    return ([(0, 0)] + [(0, 1)] * b + [(1, 1)] + [(1, 2)] * b +
            [(1, 1)] + [(1, 2)] * b + [(1, 1)] + [(2, 2)] * e)


def g_k2344ol(b, e, f):
    return ([(0, 0)] + [(0, 1)] * b + [(1, 1)] + [(1, 2)] * b +
            [(1, 1)] + [(1, 2)] * e + [(2, 2)] + [(2, 3)] * f)


def g_k2338corner(b, d, f):
    return ([(0, 0)] + [(0, 1)] * b + [(1, 1)] + [(1, 2)] * d +
            [(2, 2)] + [(2, 3)] * f)


def qf(b, d, f):
    return (2 * (b * b + d * d + f * f + b * d + b * f + d * f) +
            14 * b + 12 * d + 10 * f + 24)


def corner_grid():
    pts = []
    for b in range(2, 13):
        for d in range(1, min(b, 12)):
            for f in range(1, d):
                mc = b + d + f + 6
                if mc <= 110:
                    pts.append((b, d, f, mc))
    return pts


def main():
    out = {"kit": "parabola-ddim-moment-curve-s0-l3-singcensus-"
           "1715z-20261214"}

    # ---------- S0: pins + b4-log invariants ----------
    ok(sha256file(os.path.join(SIB, "q20_extract.py")) == PIN_Q20,
       "q20_extract.py pin")
    ok(sha256file(LOG_PATH) == PIN_LOG, "b4-log.json pin")
    with open(LOG_PATH) as f:
        log = json.load(f)
    groups = log["groups"]
    singles = [g for g in groups if g["n"] == 1]
    ok(len(singles) == 26, "S0: singleton count != 26")
    ok(len(groups) == 255, "S0: group count != 255")
    ok(sum(g["n"] for g in groups) == 10419, "S0: leftover sum != 10419")
    ok(log["census_total"] == 26954, "S0: census_total != 26954")
    ok(log["checks"] == 273, "S0: b4-log checks != 273")
    for g in singles:
        ok(g["kind"] == "singleton", "S0: kind != singleton")
        ok(g["mlo"] == g["mhi"], "S0: singleton window not a point")
    out["S0"] = {"singletons": len(singles), "groups": len(groups)}

    # ---------- shared bfs cache ----------
    bfscache = {}

    def get_bfs(m):
        if m not in bfscache:
            bfscache[m] = bfs(m, 20 * m)
        return bfscache[m]

    def canon_key(cn):
        return tuple(tuple(p) for p in cn)

    leftover_canons = set(canon_key(g["canon"]) for g in groups)
    ok(len(leftover_canons) == 255, "S0: duplicate canon keys")

    # ---------- S1: census re-derivation of all 26 ----------
    s1 = []
    for g in singles:
        m = g["mlo"]
        seen, parent = get_bfs(m)
        cn = [tuple(p) for p in g["canon"]]
        st, tot = replay(cn, m)
        ok(st is not None, "S1: canon path stalls at m=%d" % m)
        ok(tot == g["inc"], "S1: canon inc != recorded at m=%d" % m)
        ok(st in seen, "S1: canon state not in census at m=%d" % m)
        ok(seen[st] == tot, "S1: bfs inc != canon inc at m=%d" % m)
        ok(canon_of(st, parent) == tuple(cn),
           "S1: parent-tree canon mismatch at m=%d" % m)
        s1.append({"m": m, "inc": g["inc"], "canon_len": len(cn)})
    out["S1"] = {"n": len(s1), "records": s1}

    # ---------- S2: the 9 proved-theorem singletons ----------
    proved = [
        # (family, params, m, inc, grammar, closed-form state)
        ("K2334", "(b,d)=(4,10)", 29, 576, g_k2334(4, 10),
         ((-5, -5), (0, 10), (12, 12), (14, 116))),
        ("K2334", "(b,d)=(1,15)", 36, 720, g_k2334(1, 15),
         ((-2, -2), (0, 15), (17, 17), (19, 144))),
        ("K2336", "(b,d)=(8,2)", 15, 300, g_k2336(8, 2),
         ((-9, -9), (-2, -2), (2, 2), (4, 60))),
        ("K2336", "(b,d)=(6,5)", 16, 320, g_k2336(6, 5),
         ((-7, -7), (-5, -5), (2, 2), (4, 64))),
        ("K2337", "(b,e)=(1,10)", 32, 634, g_k2337(1, 10),
         ((-2, 0), (2, 12), (14, 14), (16, 128))),
        ("K2337", "(b,e)=(2,6)", 27, 540, g_k2337(2, 6),
         ((-3, -1), (2, 8), (10, 10), (12, 108))),
        ("K2337", "(b,e)=(3,2)", 22, 438, g_k2337(3, 2),
         ((-4, -2), (2, 4), (6, 6), (8, 88))),
        ("K2344OL", "(b,e,f)=(3,2,1)", 17, 286, g_k2344ol(3, 2, 1),
         ((-4, -3), (-1, -1), (1, 1), (5, 68))),
        ("K2344OL", "(b,e,f)=(4,2,1)", 19, 374, g_k2344ol(4, 2, 1),
         ((-5, -4), (-1, -1), (1, 1), (5, 76))),
    ]
    by_m_inc = {(g["mlo"], g["inc"]): g for g in singles}
    ok(len(by_m_inc) == 26, "S2: (m,inc) keys not unique")
    s2 = []
    for fam, par, m, inc, seq, F in proved:
        st, tot = replay(seq, m)
        ok(st is not None, "S2: %s %s stalls" % (fam, par))
        ok(st == F, "S2: %s %s state != closed form" % (fam, par))
        ok(tot == inc, "S2: %s %s inc != closed form" % (fam, par))
        rec = by_m_inc.get((m, inc))
        ok(rec is not None, "S2: %s %s not a b4-log singleton"
           % (fam, par))
        cst, ctot = replay([tuple(p) for p in rec["canon"]], m)
        ok(cst == st, "S2: %s %s state != canon state" % (fam, par))
        ok(ctot == tot, "S2: %s %s inc != canon inc" % (fam, par))
        s2.append({"family": fam, "params": par, "m": m, "inc": inc})
    ok(len(s2) == 9, "S2: not 9 proved members")
    out["S2"] = {"n": 9, "members": s2}

    # ---------- S3: K2338 corner law, 220 points ----------
    pts = corner_grid()
    ok(len(pts) == 220, "S3: grid != 220 points")
    for (b, d, f, mc) in pts:
        seq = g_k2338corner(b, d, f)
        st, tot = replay(seq, mc)
        ok(st is not None, "S3: stall at (%d,%d,%d)" % (b, d, f))
        want = ((-1 - b, -1 - b), (-d, -d), (1 - f, 1 - f),
                (4, 4 * mc))
        ok(st == want, "S3: corner state mismatch at (%d,%d,%d)"
           % (b, d, f))
        ok(tot == qf(b, d, f), "S3: QF mismatch at (%d,%d,%d)"
           % (b, d, f))
    out["S3"] = {"grid_points": len(pts), "corner_state_form":
                "((-1-b,-1-b),(-d,-d),(1-f,1-f),(4,4m))",
                "qf": "2(b^2+d^2+f^2+bd+bf+df)+14b+12d+10f+24"}

    # ---------- S4: the 4 K2338 singletons are corner points ----
    k2338_singles = [(4, 3, 2, 15, 246), (5, 3, 2, 16, 288),
                     (6, 3, 2, 17, 334), (5, 4, 2, 17, 328)]
    for (b, d, f, mc, inc) in k2338_singles:
        ok(mc == b + d + f + 6, "S4: corner m wrong")
        ok(qf(b, d, f) == inc, "S4: QF != published inc")
        seq = g_k2338corner(b, d, f)
        st, tot = replay(seq, mc)
        ok(st == ((-1 - b, -1 - b), (-d, -d), (1 - f, 1 - f),
                  (4, 4 * mc)), "S4: state")
        ok(tot == inc, "S4: inc")
        rec = by_m_inc.get((mc, inc))
        ok(rec is not None, "S4: not a b4-log singleton")
        ok(rec["kind"] == "singleton", "S4: kind")
        ok([list(p) for p in seq] == rec["canon"],
           "S4: grammar path != published canon")
        seen, parent = get_bfs(mc)
        ok(canon_of(st, parent) == tuple(seq),
           "S4: parent-tree canon != grammar path")
    out["S4"] = {"n": 4, "members": [
        {"bdf": [4, 3, 2], "m": 15, "inc": 246},
        {"bdf": [5, 3, 2], "m": 16, "inc": 288},
        {"bdf": [6, 3, 2], "m": 17, "inc": 334},
        {"bdf": [5, 4, 2], "m": 17, "inc": 328}]}

    # ---------- S5: visibility classification ----------
    vis = []
    for (b, d, f, mc) in pts:
        gap = 20 * mc - qf(b, d, f)
        if gap >= 0:
            vis.append((b, d, f, mc, gap))
    ok(len(vis) == 14, "S5: visible corners != 14")
    f2 = [v for v in vis if v[2] == 2]
    f1 = [v for v in vis if v[2] == 1]
    ok(len(f2) == 4, "S5: f=2 visible != 4")
    ok(len(f1) == 10, "S5: f=1 visible != 10")
    ok(set((v[0], v[1], v[2], v[3], v[4]) for v in f2) ==
       set((b, d, f, mc, 20 * mc - inc)
           for (b, d, f, mc, inc) in k2338_singles),
       "S5: f=2 visible != the 4 singletons")
    for (b, d, f, mc, gap) in f1:
        seq = g_k2338corner(b, d, f)
        st, tot = replay(seq, mc)
        seen, parent = get_bfs(mc)
        ok(st in seen, "S5: f=1 corner not in census")
        ok(seen[st] == tot, "S5: f=1 bfs inc != grammar inc")
        cn = canon_of(st, parent)
        ok(cn == tuple(seq), "S5: f=1 canon != grammar path")
        ok(cn not in leftover_canons,
           "S5: f=1 canon inside leftover 255")
    out["S5"] = {"visible": len(vis), "f2_singletons": 4,
                 "f1_proven_side": 10,
                 "f1_points": [[v[0], v[1], v[2], v[3], v[4]]
                               for v in f1]}

    # ---------- S6: the remaining 13, shape taxonomy ----------
    claimed = set()
    for (_, _, m, inc, _, _) in proved:
        claimed.add((m, inc))
    for (b, d, f, mc, inc) in k2338_singles:
        claimed.add((mc, inc))
    rest = [g for g in singles if (g["mlo"], g["inc"]) not in claimed]
    ok(len(rest) == 13, "S6: remaining != 13")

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

    s6 = []
    for g in rest:
        cls = classify(g)
        s6.append({"m": g["mlo"], "inc": g["inc"],
                   "canon_len": len(g["canon"]), "shape": cls})
    counts = {}
    for r in s6:
        counts[r["shape"]] = counts.get(r["shape"], 0) + 1
    ok(counts == {"sporadic_small": 3, "tail_34": 2, "loop_23": 4,
                  "alt_chain": 3, "mixed": 1},
       "S6: shape counts %s" % counts)
    out["S6"] = {"n": 13, "counts": counts, "members": s6}

    # ---------- S7: accounting ----------
    ok(9 + 4 + 13 == 26, "S7: 9+4+13 != 26")
    out["S7"] = {"proved_members": 9, "k2338_corners": 4,
                 "unclaimed_shapes": 13, "total": 26}

    # ---------- S8: corner edge regime, 220 points ----------
    for (b, d, f, mc) in pts:
        seq = g_k2338corner(b, d, f)
        st1, tot1 = replay(seq, mc - 1)
        ok(st1 is not None, "S8: X' stall at (%d,%d,%d)" % (b, d, f))
        want1 = ((-1 - b, -1 - b), (-d, -d), (1 - f, 1 - f),
                 (4, 4 * mc - 5), (4 * mc - 3, 4 * mc - 3))
        ok(st1 == want1, "S8: X' state at (%d,%d,%d)" % (b, d, f))
        ok(tot1 == qf(b, d, f) + 6 * (mc - 1),
           "S8: X' total at (%d,%d,%d)" % (b, d, f))
        for k in range(1, 6):
            stk, totk = replay(seq, mc + k)
            ok(stk is not None, "S8: open stall k=%d" % k)
            wantk = ((-1 - b, -1 - b), (-d, -d), (1 - f, 1 - f),
                     (3, 2 + k), (4 + k, 4 * (mc + k)))
            ok(stk == wantk, "S8: open state k=%d (%d,%d,%d)"
               % (k, b, d, f))
            ok(totk == qf(b, d, f) + 2 * (mc - 3) * k,
               "S8: open total k=%d (%d,%d,%d)" % (k, b, d, f))
    out["S8"] = {"grid_points": len(pts),
                 "x_prime_total_law": "QF+6(m_corner-1)",
                 "open_total_law": "QF+2(m_corner-3)k, k>=1"}

    out["checks"] = CHECKS[0]
    outp = os.path.join(ROOT, "output", "singcensus_output.json")
    with open(outp, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("checks:", CHECKS[0])
    print("SINGCENSUS_OK")


if __name__ == "__main__":
    main()
