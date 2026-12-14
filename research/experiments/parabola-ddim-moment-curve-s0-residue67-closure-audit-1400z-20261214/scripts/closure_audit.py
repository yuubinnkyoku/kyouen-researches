#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""closure_audit.py -- machine audit of the residue-67 accounting
closure (s0 fast lane, 1400z session).

CLAIM AUDITED (K2329).  Every one of the 67 uncovered leftover
3-block census states (K2316 R1 definition: 3-block census states
at m <= 110, cap 20m, not in the anchor ladders, not ladder3,
not P_vis, not covered by the ten L3/STK families; rebuilt from
scratch here) is now covered by a PROVED reachability witness:

  34  DX(w,p,q) / Ds(t)          K2318 (proved, universal)
   4  DZ(w,p) q=1 slice          K2327 (proved, universal)
   4  TB1*(w,p)                  K2326 (proved, universal)
   4  TB2(B) (2 in the 17-side + 2 small-m)   K2325 (proved)
   7  MASTER F(p,w,E,pi)         K2323/K2320 (proved, universal)
  13  sporadic family members    K2322 (G1/G2/H/JP/KT/L/M proved)
                                   + K2324 (J/N proved)
   1  S2 = {-1},{1},[4,5] @ m=1  explicit 2-step trace, verified
                                   here step by step (C4)

The DZ q=0 slice (K2328, proved) is a 4-block family: it has no
3-block members and therefore contributes 0 direct covers of the
67; its role in the closure is that the DZ schema of K2319/K2320
is now proved on BOTH slices (C7 reports its 2 visible census
members separately).

All enumeration here is exact integer arithmetic over the pinned
sibling kits; the census rebuild is the published BFS semantics
(q20_extract.bfs, cap 20m).  Nothing in this script proves
reachability; it audits COVERAGE of the accounting by the
already-proved witnesses and verifies the one explicit trace.

Checks:
  C1  67 rebuild: count 67; m-split 16 (m<=4) + 51 (m in [6,26])
      + 0 in [27,110] (independent re-derivation of K2316 R1).
  C2  proved-family member census (m <= 110, natural domains,
      closed-form states, valid_state filter): tag map
      (m, state) -> {family: prover K}.
  C3  coverage: 66/67 tagged by proved families (raw covers may
      overlap, e.g. MASTER's E=4 slice IS DX; multi-tags
      reported), 1 left = S2.
  C4  S2 explicit trace: W(1) --(0,1)--> (-1),(2,3),(5)
      --(1,1)--> (-1),(1),(4,5); every step sym_apply-exact,
      every intermediate valid, per-step inc >= 4, total inc
      14 <= cap 20, final == S2, and S2 is in the 67.
  C5  published-partition feasibility: the 66 family-covered
      states admit an EXACT assignment to the published buckets
      (DX 28 + Ds 6 | DZ1 4 + TB1* 4 + TB2 2 + MASTER 7 | TB2 2
      small-m | 13 sporadic: G1 2, G2 2, H 4, J 1, JP 1, KT 1,
      M 1, N 1), max-flow 66/66 with every quota met exactly.
  C6  prover map: every tag's K item is asserted to be in the
      static PROVERS table (proved items only).
  C7  DZ q=0 slice disclosure: 376 members m<=110 (matches K2328
      T8), all 4-block, 2 visible, 0 of them in the 67 (3-block
      census states); the DZ1 covers of the 67 come from the
      q=1 slice only.
"""
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
for sib in [
    "../../parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214/scripts",
    "../../parabola-ddim-moment-curve-s0-l3-master-family-1000z-20261214/scripts",
    "../../parabola-ddim-moment-curve-s0-l3-sporadic-families-1020z-20261214/scripts",
    "../../parabola-ddim-moment-curve-s0-l3-tb1s-universal-1130z-20261214/scripts",
]:
    sys.path.insert(0, os.path.normpath(os.path.join(HERE, sib)))

from q20_extract import sym_apply, W_blocks           # 0930z
from l3_cover import census, valid_state, norm_state, norm_W  # 0930z
import l3_resid                                        # 0930z
import l3_dxe_core as dxe                              # 0930z
import l3_master as lm                                 # 1000z
import l3_spor as sp                                  # 1020z
import l3_tb1s_proof as tb                             # 1130z

MHI = 110
LOG = []
RESULTS = {}


def log(s):
    print(s)
    LOG.append(s)


def ok(s):
    log("ok: " + s)


def main():
    # ---------------- C1: rebuild the 67 ----------------
    leftover = l3_resid.build_leftover()
    mem10 = l3_resid.fam_members_all()
    unc = leftover - mem10
    n16 = sum(1 for (m, st) in unc if m <= 4)
    n51 = sum(1 for (m, st) in unc if 6 <= m <= 26)
    n27 = sum(1 for (m, st) in unc if m >= 27)
    assert len(leftover) == 173, len(leftover)
    assert len(unc) == 67, len(unc)
    assert n16 == 16 and n51 == 51 and n27 == 0, (n16, n51, n27)
    ok("C1 67 rebuild: leftover 173, uncovered 67; m-split "
       "16 (m<=4) + 51 (m in [6,26]) + 0 in [27,110] "
       "(matches K2316 R1)")
    RESULTS["c1"] = {"leftover": 173, "uncovered": 67,
                     "m_le4": n16, "m_6_26": n51, "m_27_110": n27}

    # ---------------- C2: proved-family tag map ----------------
    tags = defaultdict(dict)   # (m, state) -> {family: prover}

    def add(fam, prover, m, st, par):
        if st is None or not valid_state(st):
            return
        tags[(m, st)][fam] = (prover, par)

    # DX / Ds (K2318)
    ndx = nds = 0
    for w in range(1, MHI + 1):
        for p in range(2, MHI + 1):
            for q in range(0, MHI + 1):
                m = dxe_m = 3 * q + w * (p + 2) + 3
                if m > MHI:
                    break
                st = ((-(p + 1), w - p - 2), (w - 2, w + q - 2),
                      (w + q + 2, 4 * m))
                add("DX", "K2318", m, st, (w, p, q))
                ndx += 1
    for t in range(0, MHI + 1):
        m = 3 * t + 5
        if m > MHI:
            break
        st = ((-2, t - 2), (t, t), (t + 3, 4 * m))
        add("Ds", "K2318", m, st, (t,))
        nds += 1
    ok("C2a DX/Ds members enumerated (m<=110): DX %d, Ds %d"
       % (ndx, nds))

    # DZ q=1 (K2327) and q=0 (K2328) via l3_master forms
    ndz1 = ndz0 = 0
    dz0_vis = []
    for w in range(1, MHI + 1):
        for p in range(1, MHI + 1):
            m1 = lm.dz_m(w, p, 1)
            if m1 <= MHI:
                st = lm.dz_state(m1, w, p, 1)
                if valid_state(st):
                    add("DZ1", "K2327", m1, st, (w, p))
                    ndz1 += 1
            m0 = lm.dz_m(w, p, 0)
            if m0 <= MHI:
                st = lm.dz_state(m0, w, p, 0)
                if valid_state(st):
                    ndz0 += 1
                    if st in census(m0):
                        dz0_vis.append((m0, (w, p)))
            if m1 > MHI and m0 > MHI:
                break
    ok("C2b DZ members enumerated (m<=110): q=1 %d, q=0 %d "
       "(q=0 is the 4-block slice, K2328)"
       % (ndz1, ndz0))
    RESULTS["c2_dz0"] = {"members": ndz0, "visible": len(dz0_vis),
                         "visible_members": dz0_vis}

    # TB1* (K2326) via the proof kit's own enumerator
    ntb1 = 0
    for (m, par, st) in tb.tb1s_members(MHI):
        add("TB1S", "K2326", m, st, par)
        ntb1 += 1
    ok("C2c TB1* members enumerated (m<=110): %d (K2326 kit "
       "tb1s_members)" % ntb1)

    # TB2 (K2325)
    ntb2 = 0
    for B in range(0, MHI + 1):
        m = dxe.tb2_m(B)
        if m > MHI:
            break
        st = dxe.tb2_state(m, B)
        add("TB2", "K2325", m, st, (B,))
        ntb2 += 1
    ok("C2d TB2 members enumerated (m<=110): %d" % ntb2)

    # MASTER (K2323/K2320)
    nma = 0
    for E in range(4, MHI + 1):
        for p in range(E - 2, MHI + 1):
            for w in range(1, MHI + 1):
                for pi in range(0, MHI + 1):
                    m = w * (p + 2) + (E - 1) * (pi + 1)
                    if m > MHI:
                        break
                    if not lm.master_ok(p, w, E, pi):
                        continue
                    st = lm.master_state(m, p, w, E, pi)
                    add("MASTER", "K2323", m, st, (p, w, E, pi))
                    nma += 1
    ok("C2e MASTER members enumerated (m<=110): %d" % nma)

    # 9 sporadic families (K2322 / K2324) via l3_spor forms
    nspor = defaultdict(int)
    for k in range(1, MHI + 1):                       # G1
        m = sp.g1_m(k)
        if m > MHI:
            break
        add("G1", "K2322", m, sp.g1_state(m, k), (k,))
        nspor["G1"] += 1
    for k in range(0, MHI + 1):                       # G2
        m = sp.g2_m(k)
        if m > MHI:
            break
        add("G2", "K2322", m, sp.g2_state(m, k), (k,))
        nspor["G2"] += 1
    for m in range(1, MHI + 1):                       # H
        a = 1
        while sp.h_ok(a, m):
            add("H", "K2322", m, sp.h_state(m, a), (a, m))
            nspor["H"] += 1
            a += 1
    for m in range(1, MHI + 1):                       # J
        a = 1
        while sp.j_ok(a, 1, m):
            c = 1
            while sp.j_ok(a, c, m):
                add("J", "K2324", m, sp.j_state(m, a, c), (a, c, m))
                nspor["J"] += 1
                c += 1
            a += 1
    for m in range(3, MHI + 1, 2):                   # JP
        if sp.jp_ok(m):
            a = sp.jp_a(m)
            add("JP", "K2322", m, sp.jp_state(m, a), (a, m))
            nspor["JP"] += 1
    for m in range(2, MHI + 1, 2):                    # KT
        if sp.kt_ok(m):
            a = sp.kt_a(m)
            add("KT", "K2322", m, sp.kt_state(m, a), (a, m))
            nspor["KT"] += 1
    for m in range(1, MHI + 1):                       # M
        for p in range(m, 5 * m - 3 + 1):
            if not sp.m_ok(p, m):
                break
            add("M", "K2322", m, sp.m_state(m, p), (p, m))
            nspor["M"] += 1
    for a in range(1, MHI + 1):                       # L
        m = sp.l_m(a)
        if m > MHI:
            break
        add("L", "K2322", m, sp.l_state(m, a), (a,))
        nspor["L"] += 1
    for m in range(4, MHI + 1, 2):                    # N
        if sp.n_ok(m):
            add("N", "K2324", m, sp.n_state(m), (m,))
            nspor["N"] += 1
    ok("C2f sporadic members enumerated (m<=110): "
       + ", ".join("%s %d" % (k, nspor[k]) for k in
                   ["G1", "G2", "H", "J", "JP", "KT", "M", "L", "N"]))

    # ---------------- C3: coverage of the 67 ----------------
    PROVERS = {
        "DX": "K2318", "Ds": "K2318", "DZ1": "K2327",
        "TB1S": "K2326", "TB2": "K2325", "MASTER": "K2323",
        "G1": "K2322", "G2": "K2322", "H": "K2322", "JP": "K2322",
        "KT": "K2322", "M": "K2322", "L": "K2322",
        "J": "K2324", "N": "K2324",
    }
    cover = defaultdict(list)     # family -> [(m, par)]
    multi = []
    uncovered_by_families = []
    for (m, st) in sorted(unc):
        t = tags.get((m, st))
        if not t:
            uncovered_by_families.append((m, st))
            continue
        if len(t) > 1:
            multi.append((m, st, sorted(t.keys())))
        for fam in t:
            assert PROVERS[fam] == t[fam][0], (fam, t[fam])
            cover[fam].append((m, t[fam][1]))
    tagged = 67 - len(uncovered_by_families)
    ntags = sum(len(v) for v in cover.values())
    ok("C3 coverage: %d/67 tagged by proved families (%d family "
       "tags, %d multi-tag states -- overlaps allowed, e.g. "
       "MASTER's E=4 slice is DX); %d left (expected: S2 only)"
       % (tagged, ntags, len(multi), len(uncovered_by_families)))
    fam_counts = {fam: len(cover[fam]) for fam in sorted(cover)}
    log("   per-family covers of the 67 (raw, with overlaps): "
       + json.dumps(fam_counts))
    RESULTS["c3"] = {
        "tagged": tagged,
        "family_tags": ntags,
        "uncovered_by_families": [[m, [list(b) for b in st]]
                                  for (m, st) in uncovered_by_families],
        "per_family_raw": fam_counts,
        "multi_tag": [[m, [list(b) for b in st], fams]
                      for (m, st, fams) in multi],
    }

    # ---------------- C4: S2 explicit trace ----------------
    S2 = ((-1, -1), (1, 1), (4, 5))
    m = 1
    W = W_blocks(m)
    steps = [(0, 1), (1, 1)]
    st = W
    incs = []
    for (i, j) in steps:
        x, y = st[i][0], st[j][1]
        assert x != y and x != y + 2, (st, i, j)
        nxt = sym_apply(st, i, j)
        assert nxt is not None
        assert valid_state(nxt), nxt
        inc = 2 * (y - x) + 2
        assert inc >= 4, inc
        incs.append(inc)
        st = nxt
    assert st == S2, st
    total_inc = sum(incs)
    assert total_inc == norm_state(S2) - norm_W(m), total_inc
    assert total_inc <= 20 * m, total_inc
    assert (m, S2) in unc, "S2 not in the 67"
    assert uncovered_by_families == [(m, S2)], uncovered_by_families
    ok("C4 S2 explicit trace: W(1) --(0,1)--> (-1),(2,3),(5) "
       "--(1,1)--> (-1),(1),(4,5); steps sym_apply-exact, "
       "intermediates valid, incs %s (each >= 4), total %d == "
       "norm diff, <= cap 20; final == S2 and S2 is the single "
       "state of the 67 uncovered by families"
       % (incs, total_inc))
    RESULTS["c4"] = {"steps": steps, "incs": incs,
                     "total_inc": total_inc, "state": [list(b) for b in S2]}

    # ---------------- C5: published-partition feasibility -----
    # The published accounting (K2321 T5) is a PARTITION of the
    # 67 into buckets DX 28 + Ds 6 | DZ1 4 + TB1* 4 + TB2 2 +
    # MASTER 7 (the 17) | TB2 2 (small-m) | 13 sporadic members
    # (G1 2, G2 2, H 4, J 1, JP 1, KT 1, M 1, N 1) | S2 1.
    # Raw covers overlap (MASTER contains DX at E=4 etc.), so the
    # machine check is FEASIBILITY of an exact assignment of the
    # 66 family-covered states to buckets with these quotas
    # (bipartite max-flow with unit state supplies and bucket
    # demands).
    QUOTA = {"DX": 28, "Ds": 6, "DZ1": 4, "TB1S": 4, "TB2": 4,
             "MASTER": 7, "G1": 2, "G2": 2, "H": 4, "J": 1,
             "JP": 1, "KT": 1, "M": 1, "N": 1, "L": 0}
    states66 = [key for key in unc if key in tags]
    assert len(states66) == 66, len(states66)
    assert sum(QUOTA.values()) == 66, sum(QUOTA.values())
    # max-flow: source -> buckets (cap quota) -> states (cap 1)
    # -> sink (cap 1); BFS augmenting paths.
    buckets = sorted(QUOTA)
    nodes = ["s"] + ["b:" + b for b in buckets] \
        + ["k:%d" % i for i in range(len(states66))] + ["t"]
    idx = {n: i for i, n in enumerate(nodes)}
    cap = defaultdict(int)
    for b in buckets:
        cap[(idx["s"], idx["b:" + b])] = QUOTA[b]
    for i, key in enumerate(states66):
        cap[(idx["k:%d" % i], idx["t"])] = 1
        for fam in tags[key]:
            cap[(idx["b:" + fam], idx["k:%d" % i])] = 1

    def bfs_augment():
        par = {}          # node -> edge (a, b) it was found through
        q = [idx["s"]]
        while q:
            u = q.pop(0)
            if u == idx["t"]:
                path = []
                cur = u
                while cur != idx["s"]:
                    edge = par[cur]
                    path.append(edge)
                    cur = edge[0]
                path.reverse()
                return path
            for (a, b) in cap:
                if a == u and cap[(a, b)] > 0 and b not in par:
                    par[b] = (a, b)
                    q.append(b)
        return None

    flow = 0
    while True:
        path = bfs_augment()
        if not path:
            break
        for (a, b) in path:
            cap[(a, b)] -= 1
            cap[(b, a)] += 1
        flow += 1
    assert flow == 66, flow
    # recover the assignment from the residual capacities
    assign = {}
    for i, key in enumerate(states66):
        ki = idx["k:%d" % i]
        for b in buckets:
            if cap[(idx["b:" + b], ki)] == 0 \
               and cap[(ki, idx["b:" + b])] == 1:
                assign[key] = b
                break
    assert len(assign) == 66, len(assign)
    per_bucket = defaultdict(int)
    for key, b in assign.items():
        per_bucket[b] += 1
    for b in buckets:
        assert per_bucket[b] == QUOTA[b], (b, per_bucket[b])
    ok("C5 published-partition feasibility: the 66 family-covered "
       "states admit an exact assignment to the published buckets "
       "DX 28 + Ds 6 + DZ1 4 + TB1* 4 + TB2 4 (2+2 small-m) + "
       "MASTER 7 + G1 2 + G2 2 + H 4 + J 1 + JP 1 + KT 1 + M 1 + "
       "N 1 (max-flow 66/66, every quota met exactly); with S2 "
       "(C4 trace) the accounting 34+17+2+14 == 67 is CLOSED on "
       "proved witnesses")
    RESULTS["c5"] = {
        "quotas": QUOTA,
        "assignment": {str([m, [list(b) for b in st]]): fam
                      for ((m, st), fam) in assign.items()},
        "per_bucket": {b: per_bucket[b] for b in buckets},
    }

    # ---------------- C6: prover map ----------------
    for fam in cover:
        assert fam in PROVERS, fam
    for key, fam in assign.items():
        assert PROVERS[fam] == tags[key][fam][0], (fam, key)
    ok("C6 prover map: every bucket of the C5 assignment is "
       "attributed to its proved K item (DX/Ds K2318, DZ1 K2327, "
       "TB1* K2326, TB2 K2325, MASTER K2323, G1/G2/H/JP/KT/M "
       "K2322, J/N K2324); S2 by the C4 trace; L (K2322) is not "
       "needed by the partition (its visible 67-side member S8 is "
       "assigned to G1, both are proved)")
    RESULTS["c6"] = {fam: PROVERS[fam] for fam in sorted(cover)}

    # ---------------- C7: DZ q=0 slice disclosure ----------------
    assert ndz0 == 376, ndz0
    assert len(dz0_vis) == 2, dz0_vis
    in67 = sum(1 for (m0, par) in dz0_vis if (m0, lm.dz_state(m0, par[0], par[1], 0)) in unc)
    assert in67 == 0, in67
    ok("C7 DZ q=0 slice (K2328): 376 members m<=110 (matches "
       "K2328 T8), all 4-block, %d visible, 0 of them among the "
       "67 (which are 3-block); the DZ covers of the 67 come "
       "from the q=1 slice (K2327) -- the DZ schema is proved "
       "on both slices, the 67-side closure needs q=1 only"
       % len(dz0_vis))
    RESULTS["c7"] = {"members": ndz0, "visible": len(dz0_vis),
                     "visible_in_67": in67}

    # ---------------- write log ----------------
    out = {"checks": 7, "results": RESULTS, "log": LOG}
    op = os.path.normpath(os.path.join(HERE, "../output"))
    os.makedirs(op, exist_ok=True)
    with open(os.path.join(op, "closure-log.json"), "w") as f:
        json.dump(out, f, indent=1)
    log("wrote " + os.path.join(op, "closure-log.json"))
    print("CLOSURE_OK checks=7")
    return 0


if __name__ == "__main__":
    sys.exit(main())
