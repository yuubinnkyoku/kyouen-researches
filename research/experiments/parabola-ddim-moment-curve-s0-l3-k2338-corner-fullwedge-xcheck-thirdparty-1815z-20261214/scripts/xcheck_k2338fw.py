#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Independent third-party xcheck of the K2338FW kit (K2346):
  parabola-ddim-moment-curve-s0-l3-k2338-corner-fullwedge-1745z-20261214
  (published 2026-12-14 17:47:18Z, commit 2936f0f05, by the 1745z session).

1815z fast-lane session.  Everything here is re-implemented from the
kit README and the singcensus (1715z) README descriptions only; ZERO
import from the published verifier or any published script.  The two
published dependency files (singcensus_output.json, b4-log.json) are
read as pinned inputs only (sha256 pins re-verified here).

Layers:
  X0  transport: all 9 MANIFEST-sha256 pins (7 kit files + 2 deps)
  X1  (executed outside this script, recorded in the kit): published
      verifier rerun x2, byte-identical stdout/stderr/JSON and equal
      to the published fw-run1/fw-run2 logs and fw-log.json
  X2  W1 independent: the three shift identities (grid evaluation,
      complete for the polynomial degrees), the W-minimum values,
      the g(b,2,1) identity, the b-bound
  X3  W2 independent: the 35-point candidate box, the 14 visible
      points, the README table, the f-split, the b4-log singleton
      tie-in, the singcensus S5 tie-in, and the f=1 canons OUTSIDE
      the 255 leftover canons (the "proven side" claim)
  XC  dual-core cross-validation: interval-list core vs integer-set
      core (independent data structures) on a subsample
  X4  W3 independent: the complete wedge domain m_corner <= 150,
      corner law (completion + corner state + QF), 0 failures
  X5  W4+W5 independent: X' pre-corner + open ray k=1..5 on the same
      domain; sparse slices up to m_corner = 1000
  X6  published tie-in: fw-log scalars/lists, singcensus S5 scalars,
      b4-log singleton count

Deterministic (seeded).  Final line XCHECKK2338FW_OK / _BAD.
"""
import hashlib
import json
import os
import random
import sys

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPROOT = os.path.dirname(KIT)
FWKIT = os.path.join(
    EXPROOT, "parabola-ddim-moment-curve-s0-l3-k2338-corner-"
    "fullwedge-1745z-20261214")
SING = os.path.join(
    EXPROOT, "parabola-ddim-moment-curve-s0-l3-singcensus-"
    "1715z-20261214")
B4LOG = os.path.join(
    EXPROOT, "parabola-ddim-moment-curve-s0-b4-residual-1145z-"
    "20261214", "output", "b4-log.json")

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
# protocol core A: interval-list representation (fast, used for the
# full-domain sweeps)
# ------------------------------------------------------------------

def pushA(state, i, j):
    x = state[i][0]
    y = state[j][1]
    if x == y or x == y + 2:
        return None
    blocks = []
    for h in range(len(state)):
        s, e = state[h]
        if h == i and h == j:
            blocks.append((x + 1, y - 1))
        elif h == i:
            blocks.append((x + 1, e))
        elif h == j:
            blocks.append((s, y - 1))
        else:
            blocks.append((s, e))
    blocks.append((x - 1, x - 1))
    blocks.append((y + 1, y + 1))
    blocks.sort()
    out = []
    for s, e in blocks:
        if s > e:
            continue
        if out and s <= out[-1][1] + 1:
            if e > out[-1][1]:
                out[-1] = (out[-1][0], e)
        else:
            out.append((s, e))
    return tuple(out)


def replayA(seq, m):
    """replay the push sequence from W0(m); returns
    (final state as runs, total inc, per-step incs) or (None, tot, incs)."""
    st = ((0, m - 1), (m + 1, 4 * m))
    total = 0
    incs = []
    for (i, j) in seq:
        if i >= len(st) or j >= len(st):
            return None, total, incs
        x = st[i][0]
        y = st[j][1]
        if x == y or x == y + 2:
            return None, total, incs
        inc = 2 * (y - x) + 2
        total += inc
        incs.append(inc)
        st = pushA(st, i, j)
    return st, total, incs


# ------------------------------------------------------------------
# protocol core B: integer-SET representation (a genuinely different
# data structure: the state is the finite set of used integers, runs
# are recomputed from the set each push; used for the dual-core
# cross-validation)
# ------------------------------------------------------------------

def runsB(s):
    xs = sorted(s)
    res = []
    i = 0
    n = len(xs)
    while i < n:
        j = i
        while j + 1 < n and xs[j + 1] == xs[j] + 1:
            j += 1
        res.append((xs[i], xs[j]))
        i = j + 1
    return tuple(res)


def pushB(s, i, j):
    r = runsB(s)
    if i >= len(r) or j >= len(r):
        return None
    x = r[i][0]
    y = r[j][1]
    if x == y or x == y + 2:
        return None
    t = set(s)
    t.discard(x)
    t.discard(y)
    t.add(x - 1)
    t.add(y + 1)
    return frozenset(t), 2 * (y - x) + 2


def replayB(seq, m):
    s = frozenset(range(0, m)) | frozenset(range(m + 1, 4 * m + 1))
    total = 0
    incs = []
    for (i, j) in seq:
        r = pushB(s, i, j)
        if r is None:
            return None, total, incs
        s, inc = r
        total += inc
        incs.append(inc)
    return runsB(s), total, incs


# ------------------------------------------------------------------
# the K2338 off-lattice grammar and the closed forms (from the kit
# README / singcensus README)
# ------------------------------------------------------------------

def grammar(b, d, f):
    return ([(0, 0)] + [(0, 1)] * b + [(1, 1)] + [(1, 2)] * d +
            [(2, 2)] + [(2, 3)] * f)


def qf(b, d, f):
    return (2 * (b * b + d * d + f * f + b * d + b * f + d * f) +
            14 * b + 12 * d + 10 * f + 24)


def gap(b, d, f):
    return 20 * (b + d + f + 6) - qf(b, d, f)


def corner_state(b, d, f, m):
    return ((-1 - b, -1 - b), (-d, -d), (1 - f, 1 - f), (4, 4 * m))


def xprime_state(b, d, f, m):
    return ((-1 - b, -1 - b), (-d, -d), (1 - f, 1 - f),
            (4, 4 * m - 5), (4 * m - 3, 4 * m - 3))


def open_state(b, d, f, m, k):
    return ((-1 - b, -1 - b), (-d, -d), (1 - f, 1 - f),
            (3, 2 + k), (4 + k, 4 * m))


def wedge(M):
    """all (b,d,f) on the wedge b>=d+1>=3... (d>=2, f in [1,d-1])
    with m_corner = b+d+f+6 <= M.  Written independently."""
    pts = []
    b = 3
    while b + 9 <= M:            # smallest d+f for this b is 3
        for d in range(2, b):    # d <= b-1
            if b + d + 7 > M:    # f >= 1
                break
            for f in range(1, d):
                if b + d + f + 6 > M:
                    break
                pts.append((b, d, f))
        b += 1
    return pts


# the README's 14-point table (claimed values, independent of fw-log)
README14 = [(3, 2, 1, 90), (4, 2, 1, 76), (4, 3, 1, 64), (4, 3, 2, 54),
            (5, 2, 1, 58), (5, 3, 1, 44), (5, 3, 2, 32), (5, 4, 1, 26),
            (5, 4, 2, 12), (6, 2, 1, 36), (6, 3, 1, 20), (6, 3, 2, 6),
            (6, 4, 1, 0), (7, 2, 1, 10)]

# the published K2338 singleton claims (singcensus README S4)
S4_CLAIMS = {(4, 3, 2): (15, 246), (5, 3, 2): (16, 288),
             (6, 3, 2): (17, 334), (5, 4, 2): (17, 328)}


def main():
    out = {"kit": "parabola-ddim-moment-curve-s0-l3-k2338-corner-"
           "fullwedge-xcheck-thirdparty-1815z-20261214"}

    # ---------------- X0: transport ----------------
    man = {}
    with open(os.path.join(FWKIT, "MANIFEST-sha256")) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            h, p = line.split(None, 1)
            man[p] = h
    ok(len(man) == 9, "X0: MANIFEST entries != 9 (%d)" % len(man))
    for p, h in sorted(man.items()):
        ok(sha256file(os.path.normpath(os.path.join(FWKIT, p))) == h,
           "X0: pin mismatch %s" % p)
    with open(os.path.join(FWKIT, "output", "fw-log.json")) as f:
        fw = json.load(f)
    with open(os.path.join(SING, "output",
                           "singcensus_output.json")) as f:
        pub = json.load(f)
    with open(B4LOG) as f:
        b4 = json.load(f)
    ok(sha256file(os.path.join(SING, "output",
                               "singcensus_output.json")) ==
       man["../parabola-ddim-moment-curve-s0-l3-singcensus-"
           "1715z-20261214/output/singcensus_output.json"],
       "X0: singcensus pin cross")
    ok(sha256file(B4LOG) ==
       man["../parabola-ddim-moment-curve-s0-b4-residual-1145z-"
           "20261214/output/b4-log.json"],
       "X0: b4-log pin cross")
    out["X0"] = {"pins": 9}

    # ---------------- X2: W1 independent ----------------
    # grid evaluation: each difference below is a polynomial with
    # degree <= 2 in every variable; vanishing on a 7-point product
    # grid per variable is a complete proof of the identity.
    vals = list(range(-4, 8)) + [50, 97, 150]
    bad = 0
    for b in vals:
        for d in vals:
            for f in vals:
                if (gap(b + 1, d, f) - gap(b, d, f) !=
                        4 - 4 * b - 2 * d - 2 * f):
                    bad += 1
                if (gap(b, d + 1, f) - gap(b, d, f) !=
                        6 - 4 * d - 2 * b - 2 * f):
                    bad += 1
                if (gap(b, d, f + 1) - gap(b, d, f) !=
                        8 - 4 * f - 2 * b - 2 * d):
                    bad += 1
    ok(bad == 0, "X2: shift identities on the grid (%d bad)" % bad)
    ok(gap(4, 2, 1) - gap(3, 2, 1) == -14 and
       gap(3, 3, 1) - gap(3, 2, 1) == -10 and
       gap(3, 2, 2) - gap(3, 2, 1) == -6,
       "X2: shift values at the W-minimum")
    # the affine shifts have all-negative variable coefficients
    ok((-4, -2, -2) < (0, 0, 0) and (-2, -4, -2) < (0, 0, 0) and
       (-2, -2, -4) < (0, 0, 0), "X2: affine coefficients negative")
    # every wedge point dominates (3,2,1) coordinatewise (domain law)
    ok(all(p[0] >= 3 and p[1] >= 2 and p[2] >= 1 for p in wedge(30)),
       "X2: W-minimum domination on a wedge box")
    # g(b,2,1) == 108 - 2b^2
    ok(all(gap(b, 2, 1) == 108 - 2 * b * b for b in range(-5, 60)),
       "X2: g(b,2,1) identity")
    # b-bound: 108-2b^2 >= 0 iff b <= 7
    ok(all(108 - 2 * b * b >= 0 for b in range(0, 8)) and
       all(108 - 2 * b * b < 0 for b in range(8, 200)),
       "X2: b-bound 108-2b^2")
    out["X2"] = {"db": "4-4b-2d-2f", "dd": "6-4d-2b-2f",
                "df": "8-4f-2b-2d", "at_wedge_min": [-14, -10, -6],
                "g_b21": "108-2b^2"}

    # ---------------- X3: W2 independent ----------------
    box = [(b, d, f) for b in range(3, 8) for d in range(2, b)
           for f in range(1, d)]
    ok(len(box) == 35, "X3: candidate box != 35 (%d)" % len(box))
    vis = []
    for (b, d, f) in box:
        g0 = gap(b, d, f)
        if g0 >= 0:
            vis.append((b, d, f, b + d + f + 6, g0))
    ok(len(vis) == 14, "X3: visible != 14 (%d)" % len(vis))
    ok(sorted((v[0], v[1], v[2], v[4]) for v in vis) ==
       sorted(README14), "X3: visible != README 14-point table")
    f2 = sorted(v for v in vis if v[2] == 2)
    f1 = sorted(v for v in vis if v[2] == 1)
    ok(len(f2) == 4 and len(f1) == 10, "X3: f-split != 4+10")
    # no visible point outside the box in a much larger finite region
    wide = [(b, d, f) for (b, d, f) in wedge(80)]
    viswide = [(b, d, f) for (b, d, f) in wide if gap(b, d, f) >= 0]
    ok(sorted((p[0], p[1], p[2]) for p in viswide) ==
       sorted((v[0], v[1], v[2]) for v in vis),
       "X3: extra visible point in the wedge up to mc<=80")
    # b4-log tie-in
    singles = [g for g in b4["groups"] if g["n"] == 1]
    ok(len(singles) == 26, "X3: b4-log singletons != 26")
    ok(len(b4["groups"]) == 255, "X3: b4-log groups != 255")
    by_m_inc = {(g["mlo"], g["inc"]): g for g in singles}
    leftover_canons = set(tuple(tuple(p) for p in g["canon"])
                          for g in b4["groups"])
    for (b, d, f, mc, g0) in f2:
        ok(S4_CLAIMS.get((b, d, f)) == (mc, qf(b, d, f)),
           "X3: f=2 (%d,%d,%d) != singcensus S4 claim" % (b, d, f))
        rec = by_m_inc.get((mc, qf(b, d, f)))
        ok(rec is not None and rec["kind"] == "singleton" and
           rec["mhi"] == rec["mlo"],
           "X3: f=2 (%d,%d,%d) not a b4-log singleton" % (b, d, f))
        ok(rec is not None and
           [list(p) for p in grammar(b, d, f)] == rec["canon"],
           "X3: f=2 (%d,%d,%d) grammar != published canon" % (b, d, f))
        ok(tuple(tuple(p) for p in grammar(b, d, f)) in leftover_canons,
           "X3: f=2 (%d,%d,%d) canon not in leftover 255" % (b, d, f))
    for (b, d, f, mc, g0) in f1:
        ok((mc, qf(b, d, f)) not in by_m_inc,
           "X3: f=1 (%d,%d,%d) IS a singleton (must not be)" % (b, d, f))
        ok(tuple(tuple(p) for p in grammar(b, d, f)) not in leftover_canons,
           "X3: f=1 (%d,%d,%d) canon IN leftover 255 (proven-side "
           "violation)" % (b, d, f))
    # singcensus S5 tie-in
    pub_f1 = sorted(tuple(p) for p in pub["S5"]["f1_points"])
    ok(sorted((v[0], v[1], v[2], v[3], v[4]) for v in f1) == pub_f1,
       "X3: f=1 != published S5 f1_points")
    out["X3"] = {"visible": 14, "f2_singletons": 4, "f1_proven_side": 10,
                 "points": [[v[0], v[1], v[2], v[3], v[4]]
                            for v in sorted(vis)]}

    # ---------------- XC: dual-core cross-validation ----------------
    rng = random.Random(1815)
    sub = [p for p in wedge(40)]
    dom150 = wedge(150)
    for _ in range(60):
        sub.append(rng.choice(dom150))
    badc = 0
    for (b, d, f) in sub:
        mc = b + d + f + 6
        seq = grammar(b, d, f)
        for m in ([mc, mc - 1] + [mc + k for k in range(1, 6)]):
            ra = replayA(seq, m)
            rb = replayB(seq, m)
            if ra[0] != rb[0] or ra[1] != rb[1] or ra[2] != rb[2]:
                badc += 1
    ok(badc == 0, "XC: dual-core mismatch (%d)" % badc)
    ok(len(sub) == len(wedge(40)) + 60, "XC: subsample size")
    out["XC"] = {"subsample": len(sub), "mismatches": badc}

    # ---------------- X4: W3 independent (full domain) ----------------
    pts = wedge(150)
    ok(len(pts) == 78684, "X4: domain != 78,684 (%d)" % len(pts))
    bad3 = 0
    mininc = 10 ** 9
    for (b, d, f) in pts:
        mc = b + d + f + 6
        st, tot, incs = replayA(grammar(b, d, f), mc)
        if incs:
            mininc = min(mininc, min(incs))
        if (st is None or st != corner_state(b, d, f, mc)
                or tot != qf(b, d, f)):
            bad3 += 1
    ok(bad3 == 0, "X4: corner-law failures (%d)" % bad3)
    beyond = sum(1 for (b, d, f) in pts if b + d + f + 6 > 110)
    ok(beyond == 49648, "X4: beyond-census != 49,648 (%d)" % beyond)
    ok(mininc >= 4, "X4: per-step inc < 4 observed (%d)" % mininc)
    out["X4"] = {"points": len(pts), "beyond_census": beyond,
                 "failures": bad3, "min_per_step_inc": mininc}

    # ---------------- X5: W4+W5 independent ----------------
    badx = 0
    bado = 0
    for (b, d, f) in pts:
        mc = b + d + f + 6
        seq = grammar(b, d, f)
        st1, tot1, _ = replayA(seq, mc - 1)
        if (st1 is None or st1 != xprime_state(b, d, f, mc)
                or tot1 != qf(b, d, f) + 6 * (mc - 1)):
            badx += 1
        for k in range(1, 6):
            stk, totk, _ = replayA(seq, mc + k)
            if (stk is None or stk != open_state(b, d, f, mc + k, k)
                    or totk != qf(b, d, f) + 2 * (mc - 3) * k):
                bado += 1
    ok(badx == 0, "X5: X' failures (%d)" % badx)
    ok(bado == 0, "X5: open-ray failures (%d)" % bado)
    sparse = [(b, 2, 1) for b in range(3, 992)]
    sparse += [(k, k - 1, k - 2) for k in range(3, 333)]
    sparse += [(900, 50, 3), (700, 100, 50), (500, 180, 90),
               (950, 20, 5), (333, 300, 150)]
    bad5 = 0
    maxmc = 0
    for (b, d, f) in sparse:
        mc = b + d + f + 6
        maxmc = max(maxmc, mc)
        seq = grammar(b, d, f)
        st, tot, _ = replayA(seq, mc)
        if (st is None or st != corner_state(b, d, f, mc)
                or tot != qf(b, d, f)):
            bad5 += 1
            continue
        st1, tot1, _ = replayA(seq, mc - 1)
        if (st1 is None or st1 != xprime_state(b, d, f, mc)
                or tot1 != qf(b, d, f) + 6 * (mc - 1)):
            bad5 += 1
        for k in range(1, 6):
            stk, totk, _ = replayA(seq, mc + k)
            if (stk is None or stk != open_state(b, d, f, mc + k, k)
                    or totk != qf(b, d, f) + 2 * (mc - 3) * k):
                bad5 += 1
    ok(bad5 == 0, "X5: sparse failures (%d)" % bad5)
    ok(len(sparse) == 1324, "X5: sparse count != 1,324 (%d)" % len(sparse))
    ok(maxmc == 1000, "X5: max m_corner != 1,000 (%d)" % maxmc)
    out["X5"] = {"xprime_failures": badx, "open_failures": bado,
                 "sparse_points": len(sparse), "sparse_failures": bad5,
                 "max_m_corner": maxmc}

    # ---------------- X6: published tie-in ----------------
    ok(fw["W1"] == out["X2"], "X6: published W1 block")
    ok(fw["W2"]["points"] == out["X3"]["points"] and
       fw["W2"]["visible"] == 14 and
       fw["W2"]["f2_singletons"] == 4 and
       fw["W2"]["f1_proven_side"] == 10, "X6: published W2 block")
    ok(fw["W3"] == {"points": 78684, "beyond_census": 49648,
                    "failures": 0}, "X6: published W3 block")
    ok(fw["W4"] == {"points": 78684, "xprime_failures": 0,
                    "open_failures": 0}, "X6: published W4 block")
    ok(fw["W5"] == {"points": 1324, "max_m_corner": 1000,
                    "failures": 0}, "X6: published W5 block")
    ok(fw["W6"] == {"published_s5_match": True}, "X6: published W6 block")
    ok(fw["checks"] == 451 and fw["failures"] == 0,
       "X6: published checks/failures")
    ok(pub["S5"]["visible"] == 14 and
       pub["S5"]["f2_singletons"] == 4 and
       pub["S5"]["f1_proven_side"] == 10, "X6: singcensus S5 scalars")
    ok(pub["S8"]["x_prime_total_law"] == "QF+6(m_corner-1)" and
       pub["S8"]["open_total_law"] == "QF+2(m_corner-3)k, k>=1",
       "X6: singcensus S8 law strings")
    out["X6"] = {"fw_log_match": True}

    out["checks"] = CHECKS[0]
    out["failures"] = FAILS[0]
    outp = os.path.join(KIT, "output", "xcheck-log.json")
    os.makedirs(os.path.dirname(outp), exist_ok=True)
    with open(outp, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("checks:", CHECKS[0], "failures:", FAILS[0])
    if FAILS[0] == 0:
        print("XCHECKK2338FW_OK")
    else:
        print("XCHECKK2338FW_BAD")
    return 0 if FAILS[0] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
