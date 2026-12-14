#!/usr/bin/env python3
"""XCHECK (third-party, independent) of the published kit
parabola-ddim-moment-curve-s0-l3-b4t4-universal-1700z-20261214
(K2344: 4-ray template T(b,e) universal proof + the off-lattice
singleton theorem OL1-OL3).

Independent implementation: the protocol core (push/sym_apply,
census BFS, replay, norm, valid_state) is re-implemented from the
README protocol description ONLY (same core as the 1645z xcheck,
zero import from the published verifier).  All family algebra
(G', INC', m0, P/E1/E3 states, OL corner, Q/D/Gfun/death, V) is
re-derived from the published README claim text and checked by
finite replay + census + integer algebra.

Checks (each `ck` is one check):
  X0  sha256 transport pins (9 files: the b4t4 kit 4 + deps 5).
  X1  R1 replay grid 2,244 pts: completion, G' state, per-step
      incs, total == INC', norm telescope.
  X2  R1b edges: m0-1 (E1 3-block, last inc 2e+4, total ON law),
      m0-2 (P exit state, last inc 8m+2e-4, total INC'+6m+4b+4e+8),
      m0-3 (e=1: 11 stalls; e>=2: E3 final state, two 8m+2e-6
      exits, E3d total).
  X3  cap algebra identity, Q, the e=1 slice (b+3)(b+8), and the
      FINDING probe: 12e^2+12e+1 IS a perfect square at e in
      {0,1,5,20,76,285,...} (Pell k^2-3u^2=-2, u=2e+1); the
      published prose "not a square" is false at e=5 (361=19^2,
      Q(b,5)=(b+4)(b+23)) -- DOC-NOTE, no census impact.
  X4  immortality ((2,1) only, constant gap 100), death law
      m* = floor(Q/D), window classification (17/5/3, no 1-pt),
      D3b(vii) prefix-visibility f (only (2,1)).
  X5  census m in [1,110] (total 26,954 == published), R2
      biconditional 20,200 pts (121 visible / 4 pairs), R2b edge
      census (P: 1/66, E1 hole: 4/66, E3: 0/55).
  X6  R2c off-lattice sweep (2,690 completed / 210 stalls, 220
      corner byte-equal, vis4 == {(3,2,1)@17,(4,2,1)@19}, 8
      other-block points), OL2 totals, OL3 V classification.
  X7  R3 tie-in with b4-log.json: the 6 footprint groups
      byte-equal (canon/kind/n/mlo/mhi/holes/inc/n_ray/schema/
      anomalous_prefix) + first-relation (mlo/mhi/holes vs my
      census) + replay verification.
  X8  R4 lattice-violation probe replication (348/264/84).
  X9  published output JSON field comparison.
"""

import json
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = "/home/user/kwork/xkit/b4t4"
D0930 = ("/home/user/kwork/xcheck/research/experiments/"
         "parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214")
D1145 = ("/home/user/kwork/xcheck/research/experiments/"
         "parabola-ddim-moment-curve-s0-b4-residual-1145z-20261214")

PINS = [
    (KIT, "scripts/l3_b4t4.py",
     "5f07de6ed4bb626d163b5cb38a41cf49fc99463f8e9b768e95abc022ad9c863b"),
    (KIT, "output/b4t4_output.json",
     "cb4f43e3bddf2785ab590e7faf36190515f0b859f10674499a64e29b9c391f42"),
    (KIT, "output/l3_b4t4_stdout.txt",
     "d4255d4b59281a23aa9aa41241efe94bebee51e527262b238bafbb3995bb32b5"),
    (KIT, "README.md",
     "4b076a25aacd66d53a8a6778b4e459f62753cabacc5c7afe5648770584af4f9f"),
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
# B4T4 family algebra (re-derived from the published README text)
# =====================================================================
def T4word(b, e, tail=None):
    if tail is None:
        tail = e
    return ([(0, 0)] + [(0, 1)] * b + [(1, 1)] + [(1, 2)] * b
            + [(1, 1)] + [(1, 2)] * e + [(2, 2)] + [(2, 3)] * tail)


def G4(b, e, m):
    return ((-1 - b, -b), (1 - e, 2 - e), (4, m - 5 - 2 * b - 2 * e),
            (m - 3 - 2 * b - 2 * e, 4 * m))


def inc4(b, e, m):
    return ((4 * b + 4 * e + 8) * m
            - (2 * b * b + 8 * b * e + 2 * e * e + 14 * b + 22 * e + 24))


def m0_4(b, e):
    return 2 * b + 2 * e + 9


def perstep4(b, e, m):
    return ([2 * m] + [2 * m] * b + [2 * m - 2 * b - 4] * (1 + b)
            + [2 * m - 4 * b - 8] * (1 + e)
            + [2 * m - 12 - 4 * b - 2 * e] * (1 + e))


def P_state(b, e, m):
    return ((-1 - b, -b), (1 - e, 2 - e),
            (m - 2 * b - 2 * e - 2, 4 * m - 1), (4 * m + 1, 4 * m + 1))


def E1_state(b, e, m):
    return ((-1 - b, -b), (1 - e, 2 - e), (5, 4 * m))


def E3F_state(b, e, m):
    return ((-1 - b, -b), (1 - e, 2 - e),
            (m - 2 * b - 2 * e - 1, 4 * m - 2), (4 * m, 4 * m + 1))


def OLF_state(b, e, f, m):
    return ((-1 - b, -b), (1 - e, 1 - e), (2 - f, 2 - f), (5, 4 * m))


def OL2_total(b, e, f):
    return (6 * b * b + 4 * b * e + 4 * b * f + 2 * e * e + 2 * e * f
            + 2 * f * f + 34 * b + 14 * e + 12 * f + 40)


def V_olf(b, e, f):
    return (-6 * b * b - 4 * b * e - 4 * b * f - 2 * e * e - 2 * e * f
            - 2 * f * f + 6 * b + 6 * e + 8 * f + 120)


def Q_of(b, e):
    return b * b + 4 * b * e + e * e + 7 * b + 11 * e + 12


def D_of(b, e):
    return 2 * b + 2 * e - 6


def Gfun(b, e):
    return -3 * b * b - 4 * b * e - 3 * e * e + b + 5 * e + 66


def f_vis(b, e):
    # D3b(vii): cap(m0-2) - P-total
    return -6 * b * b - 8 * b * e - 6 * e * e - 6 * b + 2 * e + 58


WEDGE66 = [(b, e) for b in range(2, 13)
           for e in range(1, min(b - 1, 11) + 1)]  # 66 pairs
MHI = 110


def main():
    res = {"kit": "parabola-ddim-moment-curve-s0-l3-b4t4-universal"
                 "-1700z-20261214"}

    # ---------------- X0: pins ----------------
    for base, rel, want in PINS:
        p = os.path.join(base, rel)
        h = hashlib.sha256(open(p, "rb").read()).hexdigest()
        ck(h == want, "X0 pin %s/%s" % (os.path.basename(base), rel))
    pub = json.load(open(os.path.join(KIT, "output/b4t4_output.json")))
    blog = json.load(open(os.path.join(D1145, "output/b4-log.json")))

    # ---------------- X1: R1 replay grid ----------------
    r1_pts = 0
    for (b, e) in WEDGE66:
        m0 = m0_4(b, e)
        for m in list(range(m0, m0 + 31)) + [200, 500, 1000]:
            r1_pts += 1
            status, states, incs = replay(m, T4word(b, e))
            ok = (status == "OK"
                  and states[-1] == G4(b, e, m)
                  and incs == perstep4(b, e, m)
                  and sum(incs) == inc4(b, e, m)
                  and norm(states[-1]) - norm(W_of(m)) == inc4(b, e, m)
                  and valid_state(states[-1]))
            ck(ok, "X1 R1 replay (%d,%d,%d)" % (b, e, m))
    ck(r1_pts == 2244, "X1 R1 point count != 2244")
    res["r1_points"] = r1_pts

    # ---------------- X2: R1b edges ----------------
    e1_pts = e1_ok = 0
    x_pts = x_ok = 0
    e3_pts = e3_ok = 0
    stall_pts = stall_ok = 0
    for (b, e) in WEDGE66:
        m0 = m0_4(b, e)
        # m0-1: E1
        m = m0 - 1
        status, states, incs = replay(m, T4word(b, e))
        e1_pts += 1
        if ck(status == "OK" and states[-1] == E1_state(b, e, m)
              and incs[-1] == 2 * e + 4
              and sum(incs) == inc4(b, e, m),
              "X2 E1 edge (%d,%d)" % (b, e)):
            e1_ok += 1
        # m0-2: E1b exit to P
        m = m0 - 2
        status, states, incs = replay(m, T4word(b, e))
        x_pts += 1
        want_tot = inc4(b, e, m) + 6 * m + 4 * b + 4 * e + 8
        if ck(status == "OK" and states[-1] == P_state(b, e, m)
              and incs[-1] == 8 * m + 2 * e - 4
              and sum(incs) == want_tot,
              "X2 E1b exit (%d,%d)" % (b, e)):
            x_ok += 1
        # m0-3: E3
        m = m0 - 3
        status, states, incs = replay(m, T4word(b, e))
        if e == 1:
            stall_pts += 1
            # the stall is the (2,2) push with x == y == 3
            stalled_at_22 = (status == "SKIP"
                             and len(states) == 2 * b + e + 4
                             and states[-1][2] == (3, 3)
                             and len(incs) == 2 * b + e + 3)
            if ck(stalled_at_22, "X2 E3a stall (%d,%d)" % (b, e)):
                stall_ok += 1
        else:
            e3_pts += 1
            want_tot = (6 * b * b + 8 * b * e + 6 * e * e + 58 * b
                        + 50 * e + 108)
            if ck(status == "OK" and states[-1] == E3F_state(b, e, m)
                  and incs[-1] == 8 * m + 2 * e - 6
                  and incs[-2] == 8 * m + 2 * e - 6
                  and sum(incs) == want_tot,
                  "X2 E3 edge (%d,%d)" % (b, e)):
                e3_ok += 1
    ck(e1_pts == 66 and e1_ok == 66, "X2 E1 count")
    ck(x_pts == 66 and x_ok == 66, "X2 E1b count")
    ck(e3_pts == 55 and e3_ok == 55, "X2 E3 count")
    ck(stall_pts == 11 and stall_ok == 11, "X2 stall count")
    res["r1b"] = {"edge_points": e1_pts, "exit_points": x_pts,
                  "m0m3_points": e3_pts, "m0m3_stalls": stall_pts}

    # ---------------- X3: cap algebra ----------------
    for (b, e) in WEDGE66:
        m0 = m0_4(b, e)
        m = m0 + 7
        ck(20 * m - inc4(b, e, m)
           == 2 * ((6 - 2 * b - 2 * e) * m + Q_of(b, e)),
           "X3 cap identity (%d,%d)" % (b, e))
    for b in range(2, 50):
        ck(Q_of(b, 1) == (b + 3) * (b + 8), "X3 e=1 slice b=%d" % b)
    # FINDING probe: 12e^2+12e+1 perfect squares (Pell k^2-3u^2=-2)
    sq_e = []
    k, u = 1, 1
    for _ in range(8):
        e = (u - 1) // 2
        if 12 * e * e + 12 * e + 1 == k * k:
            sq_e.append(e)
        k, u = 2 * k + 3 * u, k + 2 * u
    ck(sq_e == [0, 1, 5, 20, 76, 285, 1065, 3976],
       "X3 Pell square-slice list")
    ck(all((bb + 4) * (bb + 23) == Q_of(bb, 5) for bb in range(0, 60)),
       "X3 Q(b,5) == (b+4)(b+23) (the README 'not a square' prose "
       "is FALSE at e=5: disc 361 = 19^2)")
    ck(all((bb + 8) * (bb + 79) == Q_of(bb, 20) for bb in range(0, 60)),
       "X3 Q(b,20) == (b+8)(b+79) (disc 5041 = 71^2)")
    if 5 in sq_e:
        finding("D3 prose: 'discriminant 12e^2+12e+1, not a square' is "
                "false at e=5 (361=19^2; Q(b,5)=(b+4)(b+23)) and e=20 "
                "(5041=71^2; Q(b,20)=(b+8)(b+79)); infinitely many "
                "slices factor (Pell k^2-3u^2=-2, u=2e+1: e=0,1,5,20,"
                "76,285,...). The machine check is polynomial-level "
                "('not a square in Q[e]', a^2=12) and correct; the "
                "unqualified prose + 'first template non-factored in "
                "general yet factored on the census-relevant slice' "
                "overstates. No census impact (all e>=5 wedge pairs "
                "are dead: Gfun<0). DOC-NOTE.")
    res["pell_square_slices"] = sq_e[:6]

    # ---------------- X4: immortality / death / windows ----------------
    imm = [(b, e) for (b, e) in WEDGE66 if D_of(b, e) <= 0]
    ck(imm == [(2, 1)], "X4 immortal pairs != [(2,1)]")
    for m in range(15, 200):
        ck(20 * m - inc4(2, 1, m) == 100, "X4 constant gap 100 m=%d" % m)
    # death law over the R2 pair set (b+e <= 50)
    r2pairs = [(b, e) for e in range(1, 51) for b in range(e + 1, 51 - e)]
    death_ok = True
    for (b, e) in r2pairs:
        D = D_of(b, e)
        if D <= 0:
            if not (b, e) == (2, 1):
                death_ok = False
            continue
        mstar = Q_of(b, e) // D
        if inc4(b, e, mstar) <= 20 * mstar \
                and inc4(b, e, mstar + 1) > 20 * (mstar + 1):
            pass
        else:
            death_ok = False
    ck(death_ok, "X4 death law m* = floor(Q/D) over all 600 R2 pairs")
    # window classification: Gfun >= 0 exactly on the 4 pairs
    win = [(b, e) for (b, e) in r2pairs if Gfun(b, e) >= 0]
    ck(set(win) == {(2, 1), (3, 1), (3, 2), (4, 1)} and len(win) == 4,
       "X4 Gfun>=0 set != {(2,1),(3,1),(3,2),(4,1)}")
    lens = {p: (Gfun(*p) // D_of(*p)) + 1 for p in win if D_of(*p) > 0}
    ck(lens == {(3, 1): 17, (3, 2): 5, (4, 1): 3}, "X4 window lengths")
    ck(min(lens.values()) == 3, "X4 no one-point window (min len 3)")
    ck(Gfun(5, 1) == -22, "X4 Gfun(5,1) != -22")
    ck(Gfun(4, 1) == 2 * D_of(4, 1), "X4 (4,1) Gfun == 2D")
    # monotonicity of Gfun on the wedge (finite support)
    mono = all(Gfun(b + 1, e) < Gfun(b, e) and Gfun(b, e + 1) < Gfun(b, e)
               for b in range(2, 40) for e in range(1, min(b - 1, 30) + 1)
               if e + 1 <= b - 1)
    ck(mono, "X4 Gfun strictly decreasing on the wedge (finite box)")
    # D3b(vii): P-prefix visibility f
    ck(f_vis(2, 1) == 2 and f_vis(3, 1) == -42, "X4 f(2,1)/f(3,1)")
    fmono = all(f_vis(b + 1, e) < f_vis(b, e)
               and f_vis(b, e + 1) < f_vis(b, e)
               for b in range(2, 40) for e in range(1, min(b - 1, 30) + 1)
               if e + 1 <= b - 1)
    ck(fmono, "X4 f strictly decreasing (finite box)")
    fvis = [(b, e) for (b, e) in WEDGE66 if f_vis(b, e) >= 0]
    ck(fvis == [(2, 1)], "X4 P-prefix visible pairs != [(2,1)]")
    res["immortal_pairs"] = len(imm)
    res["windowed"] = {str(k): v for k, v in lens.items()}

    # ---------------- X5: census + R2 + R2b ----------------
    cen = {m: census(m) for m in range(1, MHI + 1)}
    tot = sum(len(cen[m]) for m in range(1, MHI + 1))
    ck(tot == blog["census_total"],
       "X5 census total %d != published %d" % (tot, blog["census_total"]))
    res["census_total"] = tot
    # R2 biconditional
    r2_pts = r2_bad = r2_vis = 0
    vis_pairs = set()
    for (b, e) in r2pairs:
        m0 = m0_4(b, e)
        if m0 > MHI:
            continue
        for m in range(m0, MHI + 1):
            r2_pts += 1
            status, states, incs = replay(m, T4word(b, e))
            st = states[-1]
            total = sum(incs)
            inc = cen[m].get(st)
            if (inc is not None) != (total <= 20 * m):
                r2_bad += 1
            if inc is not None:
                if inc != inc4(b, e, m):
                    r2_bad += 1
                r2_vis += 1
                vis_pairs.add((b, e))
    ck(r2_pts == 20200, "X5 R2 points %d != 20200" % r2_pts)
    ck(r2_bad == 0, "X5 R2 biconditional mismatches")
    ck(r2_vis == 121, "X5 R2 visible %d != 121" % r2_vis)
    ck(vis_pairs == {(2, 1), (3, 1), (3, 2), (4, 1)},
       "X5 R2 visible pairs")
    res["r2"] = {"points": r2_pts, "visible": r2_vis,
                 "visible_pairs": len(vis_pairs)}
    # R2b edge census
    xb = xr = 0
    e1_vis = []
    for (b, e) in WEDGE66:
        m0 = m0_4(b, e)
        st = P_state(b, e, m0 - 2)
        tot_p = inc4(b, e, m0 - 2) + 6 * (m0 - 2) + 4 * b + 4 * e + 8
        inc = cen[m0 - 2].get(st)
        if (inc is not None) != (tot_p <= 20 * (m0 - 2)):
            xr += 1
        if inc is not None:
            if inc != tot_p:
                xr += 1
            e1_vis.append((b, e))
        st = E1_state(b, e, m0 - 1)
        tot_e = inc4(b, e, m0 - 1)
        inc = cen[m0 - 1].get(st)
        if (inc is not None) != (tot_e <= 20 * (m0 - 1)):
            xr += 1
        if inc is not None:
            if inc != tot_e:
                xr += 1
            if not (b, e) in e1_vis:
                e1_vis = e1_vis  # separate lists below
    # recompute separately for clarity
    p_vis = []
    h_vis = []
    e3_vis = []
    for (b, e) in WEDGE66:
        m0 = m0_4(b, e)
        st = P_state(b, e, m0 - 2)
        tot_p = inc4(b, e, m0 - 2) + 6 * (m0 - 2) + 4 * b + 4 * e + 8
        if st in cen[m0 - 2]:
            p_vis.append((b, e))
            ck(cen[m0 - 2][st] == tot_p, "X5 R2b P BFS inc (%d,%d)" % (b, e))
        ck((st in cen[m0 - 2]) == (tot_p <= 20 * (m0 - 2)),
           "X5 R2b P biconditional (%d,%d)" % (b, e))
        st = E1_state(b, e, m0 - 1)
        tot_e = inc4(b, e, m0 - 1)
        if st in cen[m0 - 1]:
            h_vis.append((b, e))
            ck(cen[m0 - 1][st] == tot_e, "X5 R2b E1 BFS inc (%d,%d)" % (b, e))
        ck((st in cen[m0 - 1]) == (tot_e <= 20 * (m0 - 1)),
           "X5 R2b E1 biconditional (%d,%d)" % (b, e))
        if e >= 2:
            st = E3F_state(b, e, m0 - 3)
            tot_3 = (6 * b * b + 8 * b * e + 6 * e * e + 58 * b
                     + 50 * e + 108)
            if st in cen[m0 - 3]:
                e3_vis.append((b, e))
            ck((st in cen[m0 - 3]) == (tot_3 <= 20 * (m0 - 3)),
               "X5 R2b E3 biconditional (%d,%d)" % (b, e))
    ck(p_vis == [(2, 1)], "X5 R2b P visible 1/66 only (2,1)")
    ck(h_vis == [(2, 1), (3, 1), (3, 2), (4, 1)],
       "X5 R2b E1 hole visible 4/66 == the 4 ray-visible pairs")
    ck(e3_vis == [], "X5 R2b E3 visible 0/55")
    res["r2b"] = {"x_visible": len(p_vis), "e1_visible": len(h_vis),
                  "e3_visible": len(e3_vis)}

    # ---------------- X6: R2c off-lattice sweep + OL ----------------
    n = stalls = corner_ok = bad = 0
    vis4 = set()
    vis_other = []
    for b in range(2, 13):
        for e in range(2, min(b, 12)):
            if b < e + 1:
                continue
            for f in range(1, min(e, 12)):
                if f > e - 1:
                    continue
                corner = 2 * b + e + f + 8
                if corner > MHI:
                    continue
                for m in range(max(corner - 8, 2 * b + e + 7, 1),
                               min(corner + 8, MHI) + 1):
                    status, states, incs = replay(m, T4word(b, e, tail=f))
                    if status != "OK":
                        stalls += 1
                        continue
                    st = states[-1]
                    total = sum(incs)
                    n += 1
                    in_cen = st in cen[m]
                    if in_cen != (total <= 20 * m):
                        bad += 1
                    if in_cen:
                        if len(st) == 4:
                            vis4.add((b, e, f, m))
                        else:
                            vis_other.append((b, e, f, m, len(st)))
                    if m == corner:
                        if (st == OLF_state(b, e, f, m)
                                and total == OL2_total(b, e, f)):
                            corner_ok += 1
                        else:
                            bad += 1
    ck(n == 2690, "X6 R2c completed %d != 2690" % n)
    ck(stalls == 210, "X6 R2c stalls %d != 210" % stalls)
    ck(bad == 0, "X6 R2c mismatches")
    ck(corner_ok == 220, "X6 R2c corner byte-equal %d != 220" % corner_ok)
    ck(vis4 == {(3, 2, 1, 17), (4, 2, 1, 19)},
       "X6 R2c visible 4-block != the 2 singletons")
    ck(len(vis_other) == 8
       and all(v[:3] == (3, 2, 1) and 18 <= v[3] <= 25 and v[4] == 5
               for v in vis_other),
       "X6 R2c other-block visible != 8 pts of (3,2,1) 5-blocks")
    res["r2c"] = {"completed": n, "stalls": stalls, "bad": bad,
                  "corner_byte_equal": corner_ok,
                  "visible_4block": [list(t) for t in sorted(vis4)],
                  "visible_other_blocks": len(vis_other)}
    # OL3: V classification
    ck(V_olf(5, 2, 1) == -54 and V_olf(4, 3, 1) == -16,
       "X6 OL3 kill values")
    ck(V_olf(3, 2, 1) == 54 and V_olf(4, 2, 1) == 6,
       "X6 OL3 visible corner values")
    # V == 20*corner - OL2 total (the visibility margin), finite check
    vmar = all(V_olf(b, e, f)
               == 20 * (2 * b + e + f + 8) - OL2_total(b, e, f)
               for b in range(2, 13) for e in range(2, 12)
               for f in range(1, min(e, 11))
               if b >= e + 1 and 2 * b + e + f + 8 <= MHI)
    ck(vmar, "X6 V == 20*corner - OL2total (finite box)")
    vvis = [(b, e, f) for b in range(2, 13) for e in range(2, 12)
            for f in range(1, min(e, 11))
            if b >= e + 1 and 2 * b + e + f + 8 <= MHI
            and V_olf(b, e, f) >= 0]
    ck(vvis == [(3, 2, 1), (4, 2, 1)], "X6 OL3 visible corners (box)")
    vmono = all(V_olf(b + 1, e, f) < V_olf(b, e, f)
               and V_olf(b, e + 1, f) < V_olf(b, e, f)
               and V_olf(b, e, f + 1) < V_olf(b, e, f)
               for b in range(2, 20) for e in range(2, 20)
               for f in range(1, 20)
               if b >= e + 1 and e >= f + 1)
    ck(vmono, "X6 V strictly decreasing in b,e,f (finite box)")

    # ---------------- X7: R3 tie-in with b4-log ----------------
    def canon_str(b, e, tail=None):
        return json.dumps([[i, j] for i, j in T4word(b, e, tail)],
                          separators=(", ", ": "))

    def as_list(c):
        if isinstance(c, str):
            return json.loads(c)
        return c

    gs = blog["groups"]
    by_canon = {json.dumps(as_list(g["canon"]), separators=(", ", ": ")): g
                for g in gs}
    want_groups = {(3, 1): "ray", (3, 2): "ray", (4, 1): "ray",
                   (2, 1): "quasi"}
    found = 0
    for (b, e), kind in want_groups.items():
        g = by_canon.get(canon_str(b, e))
        if not ck(g is not None, "X7 group (%d,%d) canon not found" % (b, e)):
            continue
        found += 1
        m0 = m0_4(b, e)
        D = D_of(b, e)
        ck(g["kind"] == kind, "X7 (%d,%d) kind" % (b, e))
        ck(g["inc"] == [4 * b + 4 * e + 8,
                        -(2 * b * b + 8 * b * e + 2 * e * e
                          + 14 * b + 22 * e + 24)],
           "X7 (%d,%d) inc slope/intercept" % (b, e))
        if kind == "ray":
            mstar = Q_of(b, e) // D
            ck(g["mlo"] == m0 and g["mhi"] == mstar and g["holes"] == [],
               "X7 ray (%d,%d) mlo/mhi/holes" % (b, e))
            ck(g["n"] == mstar - m0 + 1, "X7 ray (%d,%d) n" % (b, e))
            # first-relation: census membership exactly on [m0, mstar]
            mem = [m for m in range(1, MHI + 1)
                   if G4(b, e, m) in cen[m]]
            ck(mem == list(range(m0, mstar + 1)),
               "X7 ray (%d,%d) first-relation" % (b, e))
        else:
            ck(g["mlo"] == m0 - 2 and g["mhi"] == MHI
               and g["holes"] == [m0 - 1],
               "X7 quasi (%d,%d) mlo/mhi/holes" % (b, e))
            ck(g["n_ray"] == MHI - m0 + 1 and g["n"] == 1 + g["n_ray"],
               "X7 quasi (%d,%d) n_ray/n" % (b, e))
            mp = m0 - 2
            want_ap = [[mp, [[-1 - b, -b], [1 - e, 2 - e],
                             [mp - 2 * b - 2 * e - 2, 4 * mp - 1],
                             [4 * mp + 1, 4 * mp + 1]],
                        inc4(b, e, mp) + 6 * mp + 4 * b + 4 * e + 8]]
            ck(as_list(g["anomalous_prefix"]) == want_ap,
               "X7 quasi anomalous_prefix byte-equal (P state, inc 258)")
            status, states, incs = replay(mp, T4word(b, e))
            ck(status == "OK" and states[-1] == P_state(b, e, mp)
               and sum(incs) == 258, "X7 quasi prefix replay")
            # first-relation for the quasi ray body
            mem = [m for m in range(m0, MHI + 1)
                   if G4(b, e, m) in cen[m]]
            ck(mem == list(range(m0, MHI + 1)),
               "X7 quasi ray first-relation")
    ck(found == 4, "X7 found 4 on-lattice groups")
    for (b, e, f), cm in [((3, 2, 1), 17), ((4, 2, 1), 19)]:
        g = by_canon.get(canon_str(b, e, tail=f))
        if not ck(g is not None,
                  "X7 singleton (%d,%d,%d) canon not found" % (b, e, f)):
            continue
        ck(g["kind"] == "singleton" and g["n"] == 1
           and g["mlo"] == cm and g["mhi"] == cm and g["holes"] == [],
           "X7 singleton (%d,%d,%d) fields" % (b, e, f))
        ck(g["inc"] == OL2_total(b, e, f),
           "X7 singleton (%d,%d,%d) inc == OL2" % (b, e, f))
        status, states, incs = replay(cm, T4word(b, e, tail=f))
        ck(status == "OK" and states[-1] == OLF_state(b, e, f, cm)
           and sum(incs) == OL2_total(b, e, f),
           "X7 singleton (%d,%d,%d) replay" % (b, e, f))
        ck(OLF_state(b, e, f, cm) in cen[cm],
           "X7 singleton (%d,%d,%d) in census" % (b, e, f))
    res["r3"] = {"groups": 6, "immortal": 1, "windowed": 3,
                 "kinds": {"ray": 3, "quasi": 1, "singleton": 2}}

    # ---------------- X8: R4 probe replication ----------------
    pr = st4 = nf = 0
    for b in range(2, 5):
        for c in range(1, 6):
            for e in range(1, 5):
                for g2 in range(0, 6):
                    if c == b and g2 == e:
                        continue
                    w = ([(0, 0)] + [(0, 1)] * b + [(1, 1)]
                         + [(1, 2)] * c + [(1, 1)] + [(1, 2)] * e
                         + [(2, 2)] + [(2, 3)] * g2)
                    m = max(2 * b + e + 12, 2 * b + 2 * e + 12, 30)
                    status, states, incs = replay(m, w)
                    pr += 1
                    if status != "OK":
                        st4 += 1
                        continue
                    fam = [G4(b, e, m), OLF_state(b, e, g2, m)]
                    if states[-1] not in fam:
                        nf += 1
    ck(pr == 348, "X8 R4 probed %d != 348" % pr)
    ck(st4 == 264, "X8 R4 stalls %d != 264" % st4)
    ck(nf == 84, "X8 R4 non-family %d != 84" % nf)
    res["r4"] = {"probed": pr, "stalls": st4, "nonfamily": nf}

    # ---------------- X9: published output comparison ----------------
    ck(pub["checks"] == 228, "X9 published checks != 228")
    ck(pub["m0"] == "2b+2e+9", "X9 m0 string")
    ck(pub["immortal_pairs"] == 1, "X9 immortal_pairs")
    for k, v in [("points", 2244), ("edge_points", 66),
                 ("exit_points", 66), ("m0m3_points", 55),
                 ("m0m3_stalls", 11)]:
        ck(pub["r1"][k] == v, "X9 pub r1.%s" % k)
    for k, v in [("points", 20200), ("visible", 121),
                 ("visible_pairs", 4)]:
        ck(pub["r2"][k] == v, "X9 pub r2.%s" % k)
    for k, v in [("x_points", 66), ("x_visible", 1),
                 ("e1_points", 66), ("e1_visible", 4),
                 ("e3_points", 55), ("e3_visible", 0)]:
        ck(pub["r2b"][k] == v, "X9 pub r2b.%s" % k)
    for k, v in [("completed", 2690), ("stalls", 210),
                 ("corner_byte_equal", 220)]:
        ck(pub["r2c"][k] == v, "X9 pub r2c.%s" % k)
    ck(pub["r2c"]["visible_4block"] == [[3, 2, 1, 17], [4, 2, 1, 19]],
       "X9 pub r2c.visible_4block")
    ck(pub["r2c"]["visible_other_blocks"] == 8,
       "X9 pub r2c.visible_other_blocks")
    for k, v in [("groups", 6), ("immortal", 1), ("windowed", 3),
                 ("quasi", 1), ("offlattice_singletons", 2)]:
        ck(pub["r3"][k] == v, "X9 pub r3.%s" % k)
    ck(pub["r3"]["kinds"] == {"ray": 3, "quasi": 1, "singleton": 2},
       "X9 pub r3.kinds")
    for k, v in [("probed", 348), ("stalls", 264), ("nonfamily", 84)]:
        ck(pub["r4"][k] == v, "X9 pub r4.%s" % k)

    # ---------------- README typo finding (P(2,1,13)) ----------------
    # The kit README writes P(2,1,13) = ((-3,-2),(0,1),(3,51),(53,53));
    # the correct block-2 lo is m-2b-2e-2 = 5 (the verifier's want_state
    # and the published b4-log record both have (5,51); replay confirms).
    ck(P_state(2, 1, 13)[2] == (5, 51),
       "X2 P(2,1,13) block2 == (5,51) (README writes (3,51): typo)")
    finding("README typo: the kit README states "
            "P(2,1,13) = ((-3,-2),(0,1),(3,51),(53,53)) but the "
            "correct state is ((-3,-2),(0,1),(5,51),(53,53)) "
            "(block-2 lo = m-2b-2e-2 = 5); the verifier's want_state "
            "and the published b4-log anomalous_prefix both carry "
            "(5,51), and my replay confirms (5,51) inc 258. "
            "Prose-only typo; no machine check affected. DOC-NOTE.")

    # ---------------- wrap up ----------------
    res["checks"] = CHECKS
    res["failures"] = FAILS
    res["findings"] = FINDINGS
    out = os.path.join(HERE, "..", "output", "xcheck_b4t4_output.json")
    with open(out, "w") as fh:
        json.dump(res, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("XCHECKB4T4 checks=%d failures=%d findings=%d"
          % (CHECKS, len(FAILS), len(FINDINGS)))
    for f in FINDINGS:
        print("FINDING:", f[:140])
    if FAILS:
        print("XCHECKB4T4_FAIL")
        sys.exit(1)
    print("XCHECKB4T4_OK")


if __name__ == "__main__":
    main()
