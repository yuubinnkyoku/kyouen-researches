#!/usr/bin/env python3
"""XCHECK (third-party, independent) of the published kit
parabola-ddim-moment-curve-s0-l3-b4t9-universal-1445z-20261214
(K2339: the 9-ray template T(b,f) universal proof, the deg2-loo
anomaly resolution, the first single-immortal template and the
first t-dependent per-step inc).

Independent implementation: the protocol core (push, census BFS,
replay, norm, valid_state) is re-implemented from the README
protocol description ONLY (same core as the 1455z/1645z/1715z
xchecks, zero import from the published verifier).  All family
algebra (T9 word, F state, inc closed form, m0, per-step incs,
E1/E1b edges, Q/D/G window algebra) is re-derived from the
published README claim text and checked by finite replay +
census + integer algebra.

Checks (each `ck` is one check):
  X0  sha256 transport pins (9 files: the b4t9 kit 4 + deps 5)
      + kit MANIFEST internal consistency.
  X1  R1 replay grid 1,666 pts (b,f in [1,7]^2, m in
      [m0,m0+30] u {200,500,1000}): completion, F state, per-step
      incs (incl. the t-dependent (2,2) loop), total == closed
      form, norm telescope, every step inc >= 4.
  X2  R1b edges: m0-1 (E1 completes to the 3-block state, last
      inc 4, total == closed form) and m0-2 (E1b STALL at the
      final (2,2) push, x == y == f+4, completed steps 4b+f+4);
      E2 block-2 hi-lo identity and F-valid iff m >= m0.
  X3  cap algebra identity, Q irreducibility (both discriminants
      negative on the domain, slope factor non-divisor), Q > 0.
  X4  immortality (exactly (1,1), constant gap 124), death law
      m* = floor(Q/D) over all 575 windowed pairs with m0 <= 110
      (567 empty windows), window classification G, exactly 8
      windowed pairs with lengths 60/28/16/10/6/3 + 6/3, NO
      one-point window.
  X5  census m in [1,110] (total 26,954 == published), R2
      biconditional 19,000 pts (226 visible states over exactly
      the 9 pairs = 1 immortal + 8 windowed).
  X6  R3 tie-in with b4-log.json: exactly 9 T9 canon groups (all
      kind 'ray', 0 singletons), mlo == m0 9/9, mhi == predicted,
      inc == closed form, schema == affine F, first-relation
      (census membership exactly [mlo, mhi], rays contiguous).
  X7  R4 off-lattice probe replication (234 grammars in [1,3]^5
      with NOT(c1=c2=c3=b), probed at m=100 and m=87: 213
      stalled, 21 completed outside, 0 reached F, robust in m).
  X8  published output JSON + stdout field comparison.
"""

import json
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = "/home/user/kwork/xcheck/b4t9x/kit"
D0930 = ("/home/user/kwork/xcheck/research/experiments/"
         "parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214")
D1145 = ("/home/user/kwork/xcheck/research/experiments/"
         "parabola-ddim-moment-curve-s0-b4-residual-1145z-20261214")

PINS = [
    (KIT, "scripts/l3_b4t9.py",
     "e864de259a15b3685803f009ccaf1bcfc47b645b59f3982bd71b4218641d145a"),
    (KIT, "output/b4t9_output.json",
     "ff624a5b216b11e532e8002610bc89584e133ac465153806bc8d44a81b538ec2"),
    (KIT, "output/l3_b4t9_stdout.txt",
     "71ca7c26435529aef549a8c71404c89d6de3c41247357c0684b1c57d790b74f3"),
    (KIT, "README.md",
     "77f6a760eec4f37124c598b3138984c83e520b1d50a8bc271c1db705c5d1a36a"),
    (D0930, "scripts/q20_extract.py",
     "de8329e27bb7becc823d7fd6c0371df656feb7468cf808069fee5fb20104e191"),
    (D0930, "scripts/pair_push_family.py",
     "f2cee9c7ade81b1953c75563a947c9b96eceee1cb9ae47d6c2588e1a0a73ea65"),
    (D0930, "scripts/family_visibility.py",
     "7dd6ffac4f3652a7b904537efdb371e2fd794d7523e8132371101da697704055"),
    (D0930, "scripts/anchor_ladders.py",
     "1ade95ab65e626726428efc9b4a42f2c0374099dcc416a8e6cbc1d5577b3c152"),
    (D1145, "output/b4-log.json",
     "c32c178b9cb983110f2c1660a1c3637158d13d8b00aa6074069b35fd7aacb01d"),
]

CHECKS = 0
FAILS = []
FINDINGS = []


def ck(cond, label):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILS.append(label)
        print("FAIL:", label)
    return cond


def finding(label):
    if label not in FINDINGS:
        FINDINGS.append(label)


# =====================================================================
# Independent protocol core (README protocol description only)
# =====================================================================
def push(w, i, j):
    x = w[i][0]
    y = w[j][1]
    if x == y or x == y + 2:
        return None
    out = []
    for h in range(len(w)):
        s, e = w[h]
        if h == i and h == j:
            ns, ne = x + 1, y - 1
        elif h == i:
            ns, ne = x + 1, e
        elif h == j:
            ns, ne = s, y - 1
        else:
            ns, ne = s, e
        if ns <= ne:
            out.append((ns, ne))
    out.append((x - 1, x - 1))
    out.append((y + 1, y + 1))
    out.sort()
    res = []
    for s, e in out:
        if res and s <= res[-1][1] + 1:
            if e > res[-1][1]:
                res[-1] = (res[-1][0], e)
        else:
            res.append((s, e))
    return tuple(res)


def W_of(m):
    return ((0, m - 1), (m + 1, 4 * m))


def census(m):
    cap = 20 * m
    W = W_of(m)
    seen = {W: 0}
    frontier = [W]
    while frontier:
        nxt = []
        for w in frontier:
            nb = len(w)
            base = seen[w]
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
                    nxt.append(nw)
        frontier = nxt
    return seen


def replay(m, word):
    st = W_of(m)
    states = [st]
    incs = []
    for (i, j) in word:
        if i >= len(st) or j >= len(st):
            return ("IDX", states, incs)
        nw = push(st, i, j)
        if nw is None:
            return ("SKIP", states, incs)
        incs.append(2 * (st[j][1] - st[i][0]) + 2)
        st = nw
        states.append(st)
    return ("OK", states, incs)


def sq_sum(n):
    return n * (n + 1) * (2 * n + 1) // 6


def norm(st):
    t = 0
    for s, e in st:
        t += sq_sum(e) - sq_sum(s - 1)
    return t


def valid_state(st):
    for k in range(len(st)):
        s, e = st[k]
        if s > e:
            return False
        if k and st[k - 1][1] + 2 > s:
            return False
    return True


# =====================================================================
# B4T9 family algebra (re-derived from the published README text)
# =====================================================================
def T9word(b, f):
    return ([(0, 0)] + [(0, 1)] * b + [(1, 1)] + [(1, 2)] * b
            + [(1, 1)] + [(1, 2)] * b + [(1, 1)] + [(1, 2)] * b
            + [(1, 1)] + [(2, 2)] * f)


def F_state(b, f, m):
    return ((-1 - b, 2 - b), (3, f + 3), (f + 5, m - 4 * b - 6 - f),
            (m - 4 * b - 4 - f, 4 * m))


def E1_state(b, f, m):
    return ((-1 - b, 2 - b), (3, f + 3), (f + 6, 4 * m))


def inc9(b, f, m):
    return ((10 + 8 * b + 2 * f) * m
            - (12 * b * b + 8 * b * f + 44 * b + 2 * f * f + 18 * f + 40))


def m0_9(b, f):
    return 4 * b + 2 * f + 11


def perstep9(b, f, m):
    # t in the (2,2) loop is the 0-indexed loop variable (Q(t) -> Q(t+1))
    return ([2 * m] + [2 * m] * b + [2 * m - 2 * b - 4] * (1 + b)
            + [2 * m - 4 * b - 8] * (1 + b) + [2 * m - 6 * b - 12] * (1 + b)
            + [2 * m - 8 * b - 16]
            + [2 * m - 8 * b - 4 * t - 20 for t in range(f)])


def Q_of(b, f):
    return 6 * b * b + 4 * b * f + f * f + 22 * b + 9 * f + 20


def D_of(b, f):
    return 4 * b + f - 5


def Gfun(b, f):
    return -10 * b * b - 8 * b * f - f * f - 2 * b + 8 * f + 75


MHI = 110
WIN8 = [(1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (1, 7), (2, 1), (2, 2)]
WIN_LEN = {(1, 2): 60, (1, 3): 28, (1, 4): 16, (1, 5): 10, (1, 6): 6,
           (1, 7): 3, (2, 1): 6, (2, 2): 3}


def main():
    res = {"kit": "parabola-ddim-moment-curve-s0-l3-b4t9-universal"
                 "-1445z-20261214"}

    # ---------------- X0: pins ----------------
    for base, rel, want in PINS:
        p = os.path.join(base, rel)
        h = hashlib.sha256(open(p, "rb").read()).hexdigest()
        ck(h == want, "X0 pin %s/%s" % (os.path.basename(base), rel))
    # kit MANIFEST internal consistency: every pinned dep hash appears
    man = open(os.path.join(KIT, "MANIFEST-sha256")).read()
    for _, rel, want in PINS[4:]:
        ck(want in man, "X0 MANIFEST lists dep pin %s" % rel)
    pub = json.load(open(os.path.join(KIT, "output/b4t9_output.json")))
    blog = json.load(open(os.path.join(D1145, "output/b4-log.json")))

    # ---------------- X1: R1 replay grid ----------------
    r1_pts = r1_bad = 0
    for b in range(1, 8):
        for f in range(1, 8):
            m0 = m0_9(b, f)
            for m in list(range(m0, m0 + 31)) + [200, 500, 1000]:
                r1_pts += 1
                status, states, incs = replay(m, T9word(b, f))
                ok = (status == "OK"
                      and states[-1] == F_state(b, f, m)
                      and incs == perstep9(b, f, m)
                      and sum(incs) == inc9(b, f, m)
                      and norm(states[-1]) - norm(W_of(m)) == inc9(b, f, m)
                      and valid_state(states[-1])
                      and min(incs) >= 4)
                if not ok:
                    r1_bad += 1
                ck(ok, "X1 R1 replay (%d,%d,%d)" % (b, f, m))
    ck(r1_pts == 1666, "X1 R1 point count != 1666")
    ck(r1_bad == 0, "X1 R1 mismatches")
    res["r1"] = {"points": r1_pts, "bad": r1_bad}

    # ---------------- X2: R1b edges + E2 ----------------
    e1_pts = e1_ok = stall_pts = stall_ok = 0
    for b in range(1, 8):
        for f in range(1, 8):
            # m0-1: E1 completes to the 3-block state
            m = m0_9(b, f) - 1
            status, states, incs = replay(m, T9word(b, f))
            e1_pts += 1
            if ck(status == "OK" and states[-1] == E1_state(b, f, m)
                  and incs[-1] == 4 and sum(incs) == inc9(b, f, m),
                  "X2 E1 edge (%d,%d)" % (b, f)):
                e1_ok += 1
            # m0-2: E1b stall at the final (2,2) push
            m = m0_9(b, f) - 2
            status, states, incs = replay(m, T9word(b, f))
            w = T9word(b, f)
            stall_pts += 1
            stalled = (status == "SKIP"
                       and len(incs) == 4 * b + f + 4
                       and len(states) == 4 * b + f + 5
                       and states[-1][2] == (f + 4, f + 4)
                       and w[len(incs)] == (2, 2))
            if ck(stalled, "X2 E1b stall (%d,%d)" % (b, f)):
                stall_ok += 1
    ck(e1_pts == 49 and e1_ok == 49, "X2 E1 count")
    ck(stall_pts == 49 and stall_ok == 49, "X2 E1b count")
    # E2: block-2 hi-lo identity; F valid iff m >= m0 (finite box)
    for b in range(1, 8):
        for f in range(1, 8):
            m0 = m0_9(b, f)
            st = F_state(b, f, m0 + 5)
            ck(st[2][1] - st[2][0] == (m0 + 5) - 4 * b - 2 * f - 11,
               "X2 E2 block2 hi-lo (%d,%d)" % (b, f))
            ck(valid_state(st), "X2 E2 F valid at m0+5 (%d,%d)" % (b, f))
            ck(not valid_state(F_state(b, f, m0 - 1)),
               "X2 E2 F invalid at m0-1 (%d,%d)" % (b, f))
    res["r1b"] = {"edge_points": e1_pts, "stall_points": stall_pts}

    # ---------------- X3: cap algebra + irreducibility ----------------
    for b in range(1, 8):
        for f in range(1, 8):
            for m in [m0_9(b, f), m0_9(b, f) + 7, 500]:
                ck(20 * m - inc9(b, f, m)
                   == 2 * ((5 - 4 * b - f) * m + Q_of(b, f)),
                   "X3 cap identity (%d,%d,%d)" % (b, f, m))
    # irreducibility: both discriminants negative on the domain
    for b in range(1, 101):
        ck(-8 * b * b - 16 * b + 1 < 0, "X3 disc_f(b=%d) < 0" % b)
    for f in range(1, 101):
        ck(-8 * f * f - 40 * f + 4 < 0, "X3 disc_b(f=%d) < 0" % f)
    # slope factor non-divisor: Q at f = 5-4b is 6b^2-34b+90 != 0
    for b in range(1, 101):
        ck(Q_of(b, 5 - 4 * b) == 6 * b * b - 34 * b + 90,
           "X3 slope-slice intercept b=%d" % b)
        ck(6 * b * b - 34 * b + 90 > 0, "X3 slope-slice nonzero b=%d" % b)
    # Q > 0 on the domain (positive monomials, finite box)
    ck(all(Q_of(b, f) > 0 for b in range(1, 60) for f in range(1, 60)),
       "X3 Q > 0 on [1,59]^2")
    res["cap"] = {"q": "6b^2+4bf+f^2+22b+9f+20", "irreducible": True}

    # ---------------- X4: immortality / death / windows ----------------
    imm = [(b, f) for b in range(1, 11) for f in range(1, 11)
           if 4 * b + f <= 5]
    ck(imm == [(1, 1)], "X4 immortal pairs != [(1,1)]")
    for m in range(15, 200):
        ck(20 * m - inc9(1, 1, m) == 124, "X4 constant gap 124 m=%d" % m)
    # every non-immortal pair in the box dies (finite witness)
    for b in range(1, 11):
        for f in range(1, 11):
            if (b, f) == (1, 1):
                continue
            ck(any(inc9(b, f, m) > 20 * m for m in range(1, 300)),
               "X4 death witness (%d,%d)" % (b, f))
    # death law over ALL windowed pairs with m0 <= 110 (the published sweep)
    allpairs = [(b, f) for b in range(1, 60) for f in range(1, 60)
                if m0_9(b, f) <= MHI]
    ck(len(allpairs) == 576, "X4 pair count with m0<=110 != 576")
    windowed = [p for p in allpairs if D_of(*p) > 0]
    ck(len(windowed) == 575, "X4 windowed pairs != 575")
    death_ok = empty_win = 0
    for (b, f) in windowed:
        D = D_of(b, f)
        mstar = Q_of(b, f) // D
        if (inc9(b, f, mstar) <= 20 * mstar
                and inc9(b, f, mstar + 1) > 20 * (mstar + 1)):
            death_ok += 1
        if mstar < m0_9(b, f):
            empty_win += 1
    ck(death_ok == 575, "X4 death law m* = floor(Q/D) 575/575")
    ck(empty_win == 567, "X4 empty windows != 567")
    # window classification: G identity + exactly 8 nonempty + lengths
    for b in range(1, 30):
        for f in range(1, 30):
            ck(Gfun(b, f) == Q_of(b, f) - m0_9(b, f) * D_of(b, f),
               "X4 G identity (%d,%d)" % (b, f))
    gpos = [(b, f) for b in range(1, 30) for f in range(1, 30)
            if Gfun(b, f) >= 0 and D_of(b, f) > 0]
    ck(set(gpos) == set(WIN8) and len(gpos) == 8,
       "X4 G>=0 (D>0) set != the 8 windowed pairs")
    # the only D<=0 pair is the immortal (1,1); G(1,1)=62 >= 0 but the
    # window algebra (division by D) does not apply there
    dle = [(b, f) for b in range(1, 30) for f in range(1, 30)
           if D_of(b, f) <= 0]
    ck(dle == [(1, 1)], "X4 D<=0 pairs != [(1,1)]")
    ck(Gfun(1, 1) == 62, "X4 G(1,1) == 62 (immortal, window n/a)")
    for f in range(1, 51):
        ck(Gfun(3, f) == -f * f - 16 * f - 21 and Gfun(3, f) < 0,
           "X4 G(3,f) kill f=%d" % f)
    mono = all(Gfun(b + 1, f) < Gfun(b, f)
               for b in range(1, 30) for f in range(1, 30))
    ck(mono, "X4 G strictly decreasing in b (box)")
    for p in WIN8:
        ck(Gfun(*p) // D_of(*p) + 1 == WIN_LEN[p],
           "X4 window length %s" % (p,))
        ck(Q_of(*p) // D_of(*p) - m0_9(*p) + 1 == WIN_LEN[p],
           "X4 death/window consistency %s" % (p,))
    # NO one-point window: no pair with 0 <= G < D (box)
    ck(all(not (0 <= Gfun(b, f) < D_of(b, f))
           for b in range(1, 30) for f in range(1, 30)),
       "X4 no one-point window (box)")
    ck(Gfun(1, 7) == 14 and D_of(1, 7) == 6, "X4 closest (1,7) G=14 D=6")
    ck(Gfun(2, 2) == 11 and D_of(2, 2) == 5, "X4 closest (2,2) G=11 D=5")
    res["immortal_pairs"] = 1
    res["windowed"] = {str(k): v for k, v in WIN_LEN.items()}
    res["death_sweep"] = {"windowed": 575, "empty": 567}

    # ---------------- X5: census + R2 ----------------
    cen = {m: census(m) for m in range(1, MHI + 1)}
    tot = sum(len(cen[m]) for m in range(1, MHI + 1))
    ck(tot == blog["census_total"],
       "X5 census total %d != published %d" % (tot, blog["census_total"]))
    res["census_total"] = tot
    r2_pts = r2_bad = r2_vis = 0
    vis_pairs = set()
    for (b, f) in allpairs:
        m0 = m0_9(b, f)
        for m in range(m0, MHI + 1):
            r2_pts += 1
            status, states, incs = replay(m, T9word(b, f))
            st = states[-1]
            total = sum(incs)
            inc = cen[m].get(st)
            if (inc is not None) != (total <= 20 * m):
                r2_bad += 1
            if inc is not None:
                if inc != inc9(b, f, m):
                    r2_bad += 1
                r2_vis += 1
                vis_pairs.add((b, f))
    ck(r2_pts == 19000, "X5 R2 points %d != 19000" % r2_pts)
    ck(r2_bad == 0, "X5 R2 biconditional mismatches")
    ck(r2_vis == 226, "X5 R2 visible %d != 226" % r2_vis)
    ck(vis_pairs == set(WIN8) | {(1, 1)},
       "X5 R2 visible pairs != 9 (immortal + 8 windowed)")
    res["r2"] = {"points": r2_pts, "visible": r2_vis,
                 "visible_pairs": len(vis_pairs)}

    # ---------------- X6: R3 tie-in with b4-log ----------------
    def canon_str(b, f):
        return json.dumps([[i, j] for i, j in T9word(b, f)],
                          separators=(", ", ": "))

    def as_list(c):
        if isinstance(c, str):
            return json.loads(c)
        return c

    gs = blog["groups"]
    by_canon = {json.dumps(as_list(g["canon"]), separators=(", ", ": ")): g
                for g in gs}
    # exactly 9 T9 canon groups exist in the log (b,f in [1,12]^2 sweep)
    t9_groups = {}
    for b in range(1, 13):
        for f in range(1, 13):
            g = by_canon.get(canon_str(b, f))
            if g is not None:
                t9_groups[(b, f)] = g
    ck(set(t9_groups) == set(WIN8) | {(1, 1)},
       "X6 T9 canon groups != the 9 pairs (0 singletons, 0 extra)")
    found = 0
    for (b, f), g in sorted(t9_groups.items()):
        found += 1
        m0 = m0_9(b, f)
        D = D_of(b, f)
        ck(g["kind"] == "ray", "X6 (%d,%d) kind == ray" % (b, f))
        ck(g["mlo"] == m0, "X6 (%d,%d) mlo == m0" % (b, f))
        ck(g["inc"] == [10 + 8 * b + 2 * f,
                        -(12 * b * b + 8 * b * f + 44 * b
                          + 2 * f * f + 18 * f + 40)],
           "X6 (%d,%d) inc slope/intercept" % (b, f))
        if (b, f) == (1, 1):
            ck(g["mhi"] == MHI, "X6 immortal (1,1) mhi == 110")
        else:
            mstar = Q_of(b, f) // D
            ck(g["mhi"] == mstar, "X6 (%d,%d) mhi == floor(Q/D)" % (b, f))
        ck(g["holes"] == [], "X6 (%d,%d) holes empty" % (b, f))
        ck(g["n"] == g["mhi"] - g["mlo"] + 1, "X6 (%d,%d) n" % (b, f))
        ck(g["k2313"] == 0 and g["at_cap"] is False,
           "X6 (%d,%d) k2313/at_cap" % (b, f))
        # schema == affine form of F
        want_schema = [[[0, -1 - b], [0, 2 - b]],
                       [[0, 3], [0, f + 3]],
                       [[0, f + 5], [1, -4 * b - 6 - f]],
                       [[1, -4 * b - 4 - f], [4, 0]]]
        ck(as_list(g["schema"]) == want_schema,
           "X6 (%d,%d) schema == affine F" % (b, f))
        # first-relation: census membership exactly [mlo, mhi]
        mem = [m for m in range(1, MHI + 1)
               if F_state(b, f, m) in cen[m]]
        ck(mem == list(range(g["mlo"], g["mhi"] + 1)),
           "X6 (%d,%d) first-relation contiguous" % (b, f))
    ck(found == 9, "X6 found 9 on-lattice ray groups")
    res["r3"] = {"groups": 9, "immortal": 1, "windowed": 8,
                 "kinds": {"ray": 9}}

    # ---------------- X7: R4 off-lattice probe ----------------
    import itertools
    grammars = [(b, c1, c2, c3, f)
                for (b, c1, c2, c3, f)
                in itertools.product(range(1, 4), repeat=5)
                if not (c1 == c2 == c3 == b)]
    ck(len(grammars) == 234, "X7 off-lattice grammar count != 234")
    for mtry in (100, 87):
        st = comp = fam = 0
        for (b, c1, c2, c3, f) in grammars:
            w = ([(0, 0)] + [(0, 1)] * b + [(1, 1)] + [(1, 2)] * c1
                 + [(1, 1)] + [(1, 2)] * c2 + [(1, 1)] + [(1, 2)] * c3
                 + [(1, 1)] + [(2, 2)] * f)
            status, states, incs = replay(mtry, w)
            if status != "OK":
                st += 1
                continue
            comp += 1
            if states[-1] == F_state(b, f, mtry):
                fam += 1
        ck(st == 213, "X7 R4 stalls %d != 213 (m=%d)" % (st, mtry))
        ck(comp == 21, "X7 R4 completed %d != 21 (m=%d)" % (comp, mtry))
        ck(fam == 0, "X7 R4 reached F %d != 0 (m=%d)" % (fam, mtry))
    res["r4"] = {"probed": 234, "stalled": 213, "other_regime": 21,
                 "family": 0}

    # ---------------- X8: published output comparison ----------------
    ck(pub["checks"] == 2603, "X9 published checks != 2603")
    ck(pub["immortal_pairs"] == 1, "X8 immortal_pairs")
    for k, v in [("bad", 0), ("edge_points", 49), ("points", 1666),
                 ("stall_points", 49)]:
        ck(pub["r1"][k] == v, "X8 pub r1.%s" % k)
    for k, v in [("bad", 0), ("points", 19000), ("visible", 226),
                 ("visible_pairs", 9)]:
        ck(pub["r2"][k] == v, "X8 pub r2.%s" % k)
    for k, v in [("groups", 9), ("immortal", 1), ("windowed", 8)]:
        ck(pub["r3"][k] == v, "X8 pub r3.%s" % k)
    ck(pub["r3"]["kinds"] == {"ray": 9}, "X8 pub r3.kinds")
    for k, v in [("family", 0), ("other_regime", 21), ("probed", 234),
                 ("stalled", 213)]:
        ck(pub["r4"][k] == v, "X8 pub r4.%s" % k)
    # lemma table: keys + inc strings vs my replay-derived formulas
    lem = pub["lemmas"]
    ck(set(lem.keys()) == {"L1", "L2", "L3", "L4a", "L4b", "L5", "L6a",
                           "L6b", "L7", "L8a", "L8b", "L9", "L10",
                           "E1", "E1b", "E2"},
       "X8 lemma table keys")
    want_inc = {"L1": "2m", "L2": "2m", "L3": "2m-2b-4",
                "L4a": "2m-2b-4", "L4b": "2m-2b-4", "L5": "2m-4b-8",
                "L6a": "2m-4b-8", "L6b": "2m-4b-8", "L7": "2m-6b-12",
                "L8a": "2m-6b-12", "L8b": "2m-6b-12", "L9": "2m-8b-16",
                "L10": "2m-8b-4t-20", "E1": "4"}
    for k, v in want_inc.items():
        ck(lem[k]["inc"] == v, "X8 lemma %s inc string" % k)
    ck(lem["L10"]["domain"] == "m >= 4b+2t+13, b >= 1, t >= 0",
       "X8 L10 domain")
    # the L10 corner t=f-1 is exactly m0 (TIGHT): 4b+2(f-1)+13 == m0
    ck(all(4 * b + 2 * (f - 1) + 13 == m0_9(b, f)
           for b in range(1, 50) for f in range(1, 50)),
       "X8 L10 corner t=f-1 == m0 identity")
    ck(lem["E1"]["inc"] == "4" and lem["E1b"]["inc"] is None,
       "X8 E1/E1b inc fields")
    # stdout: checks line + OK banner
    so = open(os.path.join(KIT, "output/l3_b4t9_stdout.txt")).read()
    ck("checks: 2603" in so and "B4T9PROOF_OK" in so,
       "X8 published stdout banner")
    ck("B4T9 universal" in pub["theorem"], "X8 theorem string")
    ck("UNKNOWN" in pub["epistemic"], "X8 epistemic 11x11 UNKNOWN")

    # ---------------- wrap up ----------------
    res["checks"] = CHECKS
    res["failures"] = FAILS
    res["findings"] = FINDINGS
    out = os.path.join(HERE, "..", "output", "xcheck_b4t9_output.json")
    with open(out, "w") as fh:
        json.dump(res, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("XCHECKB4T9 checks=%d failures=%d findings=%d"
          % (CHECKS, len(FAILS), len(FINDINGS)))
    for f in FINDINGS:
        print("FINDING:", f[:140])
    if FAILS:
        print("XCHECKB4T9_FAIL")
        sys.exit(1)
    print("XCHECKB4T9_OK")


if __name__ == "__main__":
    main()
