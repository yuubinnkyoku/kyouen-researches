#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=== L3 K2338-CORNER-FULLWEDGE: the visibility classification of the
K2338 off-lattice corner law on the COMPLETE (infinite) wedge domain,
PROVED by coordinate monotonicity, plus the corner law and edge
regime computed beyond the census window ===

Continuation of the 1740z singcensus xcheck (its FINDING 1 positive
residue): the singcensus kit (K2345) computed the corner law and the
f-split on a 220-point box; the 1740z xcheck extended the computed
checks to the complete m_corner <= 110 wedge domain (29,036 points).
This kit upgrades the VISIBILITY HALF to a universal statement and
extends the computed half past the census window.

Setting (identical to the published census protocol): the K2338
off-lattice grammar (0,0),(0,1)^b,(1,1),(1,2)^d,(2,2),(2,3)^f on the
wedge W = {(b,d,f) in Z^3 : b >= d+1, d >= 2, 1 <= f <= d-1}, corner
m_corner = b+d+f+6, corner state
  C(b,d,f,m) = ((-1-b,-1-b),(-d,-d),(1-f,1-f),(4,4m)),
total inc the quadratic form
  QF(b,d,f) = 2(b^2+d^2+f^2+bd+bf+df)+14b+12d+10f+24,
visibility gap g(b,d,f) = 20*m_corner - QF (visible iff g >= 0, by
the VIS theorem K2310: visible members are exactly {inc <= 20m}).

THEOREM (PROVED here, W1+W2):
  g is strictly decreasing in each coordinate on W, and
  g >= 0 on exactly the 14 points
    (3,2,1)g90 (4,2,1)g76 (4,3,1)g64 (4,3,2)g54 (5,2,1)g58
    (5,3,1)g44 (5,3,2)g32 (5,4,1)g26 (5,4,2)g12 (6,2,1)g36
    (6,3,1)g20 (6,3,2)g6 (6,4,1)g0 (7,2,1)g10;
  the 4 with f=2 are exactly the published K2338 off-lattice
  singletons and the 10 with f=1 are exactly the published
  proven-side (non-singleton) points.  On the INFINITE wedge there
  are no others.

Proof skeleton (each step machine-checked):
  W1  symbolic: dg/db = g(b+1,d,f)-g(b,d,f) = 4-4b-2d-2f (exact
      polynomial identity), dg/dd = 6-4d-2b-2f, dg/df =
      8-4f-2b-2d; each is affine and coordinate-decreasing, so its
      maximum on W is at the W-minimum (3,2,1): -14, -10, -6 < 0.
      Hence g strictly decreasing in each coordinate on W.
  W2  g(b,d,f) <= g(b,2,1) = 108-2b^2 on W (monotonicity in d,f);
      108-2b^2 >= 0 iff b <= 7, so visible => b <= 7.  The complete
      candidate box b in [3,7], d in [2,b-1], f in [1,d-1] (35
      points) is enumerated: g >= 0 exactly on the 14 points above,
      byte-equal to the published singcensus S5 sets.

COMPUTED (W3-W5): the corner law (completion + corner state + QF)
and the edge regime (pre-corner X' at m_corner-1, open ray at
m_corner+k, k=1..5) on the complete wedge domain with m_corner <= 150
(78,684 points, 0 failures; 49,648 of them beyond the census window
m <= 110), and on far-beyond sparse slices up to m_corner ~ 1000
((d,f)=(2,1) slice b <= 991; the diagonal (k,k-1,k-2), k <= 332;
five extreme structured points), 0 failures.

Protocol core: re-implemented from the published protocol
description only (the same independent core as the 1740z xcheck
kit, zero import from any published verifier or dependency).

Deterministic; run twice, byte-identical stdout+json.
Final line K2338FW_OK.
"""
import hashlib
import json
import os
import sys

KIT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(KIT)
EXPROOT = os.path.dirname(ROOT)
SING = os.path.join(
    EXPROOT, "parabola-ddim-moment-curve-s0-l3-singcensus-"
    "1715z-20261214")
B4LOG = os.path.join(
    EXPROOT, "parabola-ddim-moment-curve-s0-b4-residual-1145z-"
    "20261214", "output", "b4-log.json")

PIN_SINGOUT = ("66c5e64fa3b50045010dd66afe8344948036af1ff5bd6a46"
               "62d521c9346d408a")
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
# exact polynomial engine (monomial dicts over (b,d,f))
# ------------------------------------------------------------------

def padd(p, q):
    r = dict(p)
    for m, c in q.items():
        r[m] = r.get(m, 0) + c
        if r[m] == 0:
            del r[m]
    return r


def pmul(p, q):
    r = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            m = (m1[0] + m2[0], m1[1] + m2[1], m1[2] + m2[2])
            r[m] = r.get(m, 0) + c1 * c2
    return {m: c for m, c in r.items() if c != 0}


def psub(p, q):
    return padd(p, {m: -c for m, c in q.items()})


def pscale(p, k):
    return {m: k * c for m, c in p.items() if k * c != 0}


def psub_var(p, var, expr):
    """substitute variable var (0/1/2) by polynomial expr."""
    r = {}
    for m, c in p.items():
        piece = {(0, 0, 0): c}
        for v in range(3):
            factor = {(1, 0, 0): 1} if v == 0 else (
                {(0, 1, 0): 1} if v == 1 else {(0, 0, 1): 1})
            for _ in range(m[v]):
                piece = pmul(piece, expr if v == var else factor)
        r = padd(r, piece)
    return r


def peval(p, b, d, f):
    return sum(c * b ** m[0] * d ** m[1] * f ** m[2]
               for m, c in p.items())


def peq(p, q):
    return p == {m: c for m, c in q.items() if c != 0}


B = {(1, 0, 0): 1}
D = {(0, 1, 0): 1}
F = {(0, 0, 1): 1}
ONE = {(0, 0, 0): 1}




# ------------------------------------------------------------------
# independent protocol core (same as the 1740z xcheck kit)
# ------------------------------------------------------------------

def W0(m):
    return ((0, m - 1), (m + 1, 4 * m))


def push(state, i, j):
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


def my_replay(seq, m):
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


def g_k2338corner(b, d, f):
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


# ------------------------------------------------------------------
# wedge domains
# ------------------------------------------------------------------

def wedge_up_to(M):
    """Complete wedge domain with m_corner <= M."""
    pts = []
    for b in range(3, M - 5):
        for d in range(2, min(b, M - 7 - b + 1)):
            fmax = min(d - 1, M - 6 - b - d)
            for f in range(1, fmax + 1):
                pts.append((b, d, f, b + d + f + 6))
    return pts


def candidate_box():
    """b in [3,7], d in [2,b-1], f in [1,d-1] (the complete visible
    candidate box by W2)."""
    return [(b, d, f) for b in range(3, 8) for d in range(2, b)
            for f in range(1, d)]


def main():
    out = {"kit": "parabola-ddim-moment-curve-s0-l3-k2338-corner-"
           "fullwedge-1745z-20261214"}

    # ---------------- W0: pins ----------------
    ok(sha256file(os.path.join(SING, "output",
                               "singcensus_output.json"))
       == PIN_SINGOUT, "W0: singcensus_output.json pin")
    ok(sha256file(B4LOG) == PIN_LOG, "W0: b4-log.json pin")
    with open(os.path.join(SING, "output",
                           "singcensus_output.json")) as f:
        pub = json.load(f)
    with open(B4LOG) as f:
        log = json.load(f)
    singles = [g for g in log["groups"] if g["n"] == 1]
    ok(len(singles) == 26, "W0: b4-log singletons != 26")
    out["W0"] = {"pins": 2}

    # ---------------- W1: monotonicity (PROVED, symbolic) ----------------
    # QF as an exact polynomial
    QF = pscale(padd(padd(padd(pmul(B, B), pmul(D, D)),
                          padd(pmul(F, F), pmul(B, D))),
                     padd(pmul(B, F), pmul(D, F))), 2)
    QF = padd(QF, padd(pscale(B, 14), padd(pscale(D, 12),
                                           pscale(F, 10))))
    QF = padd(QF, {(0, 0, 0): 24})
    # g = 20*(b+d+f+6) - QF
    G = psub(padd(pscale(B, 20), padd(pscale(D, 20),
                                      pscale(F, 20))),
             {(0, 0, 0): -120})
    G = psub(G, QF)
    # coordinate shifts
    Gb = psub(psub_var(G, 0, padd(B, ONE)), G)
    Gd = psub(psub_var(G, 1, padd(D, ONE)), G)
    Gf = psub(psub_var(G, 2, padd(F, ONE)), G)
    ok(peq(Gb, padd({(0, 0, 0): 4}, padd(pscale(B, -4),
                                         padd(pscale(D, -2),
                                              pscale(F, -2))))),
       "W1: dg/db identity")
    ok(peq(Gd, padd({(0, 0, 0): 6}, padd(pscale(D, -4),
                                         padd(pscale(B, -2),
                                              pscale(F, -2))))),
       "W1: dg/dd identity")
    ok(peq(Gf, padd({(0, 0, 0): 8}, padd(pscale(F, -4),
                                         padd(pscale(B, -2),
                                              pscale(D, -2))))),
       "W1: dg/df identity")
    # each shift is affine with all-negative coefficients except the
    # constant: max on W at the W-minimum (3,2,1)
    ok(peval(Gb, 3, 2, 1) == -14 and peval(Gd, 3, 2, 1) == -10 and
       peval(Gf, 3, 2, 1) == -6,
       "W1: shift values at the W-minimum")
    # the affine shifts are coordinate-decreasing themselves (all
    # variable coefficients negative), so the W-minimum is their max
    for P in (Gb, Gd, Gf):
        for m, c in P.items():
            if m != (0, 0, 0):
                ok(c < 0, "W1: affine shift has positive var coeff")
    # numeric spot-confirmation of the shift identities on a box
    for b in range(3, 12):
        for d in range(2, min(b, 9)):
            for f in range(1, min(d, 7)):
                g0 = 20 * (b + d + f + 6) - qf(b, d, f)
                ok(g0 + peval(Gb, b, d, f) ==
                   20 * (b + 1 + d + f + 6) - qf(b + 1, d, f),
                   "W1: numeric dg/db at (%d,%d,%d)" % (b, d, f))
                ok(g0 + peval(Gd, b, d, f) ==
                   20 * (b + d + 1 + f + 6) - qf(b, d + 1, f),
                   "W1: numeric dg/dd at (%d,%d,%d)" % (b, d, f))
                ok(g0 + peval(Gf, b, d, f) ==
                   20 * (b + d + f + 1 + 6) - qf(b, d, f + 1),
                   "W1: numeric dg/df at (%d,%d,%d)" % (b, d, f))
    # g(b,2,1) == 108 - 2b^2
    Gb21 = psub_var(psub_var(G, 1, {(0, 0, 0): 2}), 2,
                    {(0, 0, 0): 1})
    ok(peq(Gb21, padd(pscale(pmul(B, B), -2), {(0, 0, 0): 108})),
       "W1: g(b,2,1) == 108-2b^2")
    out["W1"] = {"db": "4-4b-2d-2f", "dd": "6-4d-2b-2f",
                 "df": "8-4f-2b-2d", "at_wedge_min": [-14, -10, -6],
                 "g_b21": "108-2b^2"}

    # ---------------- W2: the 14-point classification (PROVED) --------
    # visible => b <= 7 (g <= g(b,2,1) = 108-2b^2 < 0 for b >= 8)
    ok(108 - 2 * 64 < 0 and all(108 - 2 * b * b >= 0
                                for b in range(0, 8)),
       "W2: b-bound 108-2b^2")
    box = candidate_box()
    ok(len(box) == 35, "W2: candidate box != 35 points")
    vis = []
    for (b, d, f) in box:
        g0 = 20 * (b + d + f + 6) - qf(b, d, f)
        if g0 >= 0:
            vis.append((b, d, f, b + d + f + 6, g0))
    ok(len(vis) == 14, "W2: visible != 14 (%d)" % len(vis))
    f2 = sorted(v for v in vis if v[2] == 2)
    f1 = sorted(v for v in vis if v[2] == 1)
    ok(len(f2) == 4 and len(f1) == 10, "W2: f-split 4+10")
    # the 4 f=2 == the published K2338 singletons
    k2338 = {(4, 3, 2, 15, 246), (5, 3, 2, 16, 288),
             (6, 3, 2, 17, 334), (5, 4, 2, 17, 328)}
    ok(set((b, d, f, mc, qf(b, d, f)) for (b, d, f, mc, g0)
           in f2) == k2338, "W2: f=2 != the K2338 singletons")
    by_m_inc = {(g["mlo"], g["inc"]): g for g in singles}
    for (b, d, f, mc, g0) in f2:
        rec = by_m_inc.get((mc, qf(b, d, f)))
        ok(rec is not None and rec["kind"] == "singleton",
           "W2: f=2 point not a b4-log singleton")
        seq = g_k2338corner(b, d, f)
        ok([list(p) for p in seq] == rec["canon"],
           "W2: f=2 grammar != published canon")
    # the 10 f=1 == the published proven-side points (verbatim)
    pub_f1 = sorted((p[0], p[1], p[2], p[3], p[4])
                    for p in pub["S5"]["f1_points"])
    ok(sorted((v[0], v[1], v[2], v[3], v[4]) for v in f1) == pub_f1,
       "W2: f=1 != published S5 f1_points")
    out["W2"] = {"visible": 14, "f2_singletons": 4,
                 "f1_proven_side": 10,
                 "points": [[v[0], v[1], v[2], v[3], v[4]]
                            for v in sorted(vis)]}

    # ---------------- W3: corner law, complete wedge mc <= 150 --------
    pts = wedge_up_to(150)
    ok(len(pts) == 78684, "W3: domain != 78,684 points")
    bad = 0
    for (b, d, f, mc) in pts:
        seq = g_k2338corner(b, d, f)
        st, tot = my_replay(seq, mc)
        if (st is None or st != corner_state(b, d, f, mc)
                or tot != qf(b, d, f)):
            bad += 1
    ok(bad == 0, "W3: %d corner-law failures" % bad)
    beyond = sum(1 for p in pts if p[3] > 110)
    ok(beyond == 49648, "W3: beyond-census count != 49,648")
    out["W3"] = {"points": len(pts), "beyond_census": beyond,
                 "failures": bad}

    # ---------------- W4: edge regime on the same domain --------------
    badx = 0
    bado = 0
    for (b, d, f, mc) in pts:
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
    ok(badx == 0, "W4: %d X' failures" % badx)
    ok(bado == 0, "W4: %d open-ray failures" % bado)
    out["W4"] = {"points": len(pts), "xprime_failures": badx,
                 "open_failures": bado}

    # ---------------- W5: far-beyond sparse slices --------------------
    sparse = []
    for b in range(3, 992):
        sparse.append((b, 2, 1, b + 9))
    for k in range(3, 333):
        sparse.append((k, k - 1, k - 2, 3 * k + 3))
    sparse.extend([(900, 50, 3, 959), (700, 100, 50, 856),
                   (500, 180, 90, 776), (950, 20, 5, 981),
                   (333, 300, 150, 789)])
    bad5 = 0
    maxmc = 0
    for (b, d, f, mc) in sparse:
        maxmc = max(maxmc, mc)
        seq = g_k2338corner(b, d, f)
        st, tot = my_replay(seq, mc)
        if (st is None or st != corner_state(b, d, f, mc)
                or tot != qf(b, d, f)):
            bad5 += 1
            continue
        st1, tot1 = my_replay(seq, mc - 1)
        if (st1 is None or st1 != xprime_state(b, d, f, mc)
                or tot1 != qf(b, d, f) + 6 * (mc - 1)):
            bad5 += 1
        for k in range(1, 6):
            stk, totk = my_replay(seq, mc + k)
            if (stk is None or stk != open_state(b, d, f, mc + k, k)
                    or totk != qf(b, d, f) + 2 * (mc - 3) * k):
                bad5 += 1
    ok(bad5 == 0, "W5: %d sparse failures" % bad5)
    ok(maxmc == 1000, "W5: max m_corner != 1000")
    ok(len(sparse) == 989 + 330 + 5, "W5: sparse count")
    out["W5"] = {"points": len(sparse), "max_m_corner": maxmc,
                 "failures": bad5}

    # ---------------- W6: published tie-in ----------------
    ok(pub["S5"]["visible"] == 14 and
       pub["S5"]["f2_singletons"] == 4 and
       pub["S5"]["f1_proven_side"] == 10, "W6: published S5 scalars")
    out["W6"] = {"published_s5_match": True}

    out["checks"] = CHECKS[0]
    out["failures"] = FAILS[0]
    outp = os.path.join(ROOT, "output", "fw-log.json")
    with open(outp, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("checks:", CHECKS[0], "failures:", FAILS[0])
    if FAILS[0] == 0:
        print("K2338FW_OK")
    else:
        print("K2338FW_BAD")


if __name__ == "__main__":
    main()
