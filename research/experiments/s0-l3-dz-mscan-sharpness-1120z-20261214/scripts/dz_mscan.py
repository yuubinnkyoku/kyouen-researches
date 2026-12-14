#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""DZ m-scan diagonal exactness + census shape completeness
(COMPUTED evidence; the reachability itself is PROVED in
K2327/K2328 and independently re-proved in the 1120z reproof kit).

This is the DZ analog of the MASTER T1b m-scan (K2320, computed):
for the DZ grammar the state shape was proved reachable exactly
on the two diagonals; here we scan OFF the diagonals and find
nothing, and we sweep the full census for dz-shaped states and
find exactly the on-diagonal members.

S1  Diagonal exactness (grammar replay m-scan).  For every
    (w, p) in w in [1,15], p in [1,15] and every m in [2, 220):
    replay dz_grammar(w,p) at m; a q1-shape hit is a final state

        [-(p+1), w-p-2] | {w-1} | [w+2, 4m]

    a q0-shape hit is

        [-(p+1), w-p-2] | {w} | [w+2, 4m-2] | [4m, 4m+1].

    Expected and found: q1 hits exactly at m = w(p+2)+2, q0 hits
    exactly at m = w(p+2)-1, nowhere else (for m* <= 210; tuples
    with larger m* are skipped and disclosed).

S2  Census shape completeness (m in [2, 110], cap 20m).  For
    every state of every census(m) that matches a dz shape, the
    shape parameters are uniquely invertible (p = -lo(block0)-1,
    w = hi(block0)+p+2, m from the right block, q from the block
    count); every such state has m* == m, i.e. it IS an
    on-diagonal DZ member; and conversely every member with
    inc <= 20m appears in its census.  Expected and found:
    zero off-diagonal dz-shaped census states.

Output: prints DZMSCAN_OK; writes output/dzmscan-log.json.
Deterministic; run twice, byte-identical.
"""
import json
import os
import sys

KIT = os.path.dirname(os.path.abspath(__file__))
SIB1 = os.path.join(KIT, "..", "..",
                    "parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214",
                    "scripts")
SIB2 = os.path.join(KIT, "..", "..",
                    "parabola-ddim-moment-curve-s0-l3-master-family-1000z-20261214",
                    "scripts")
sys.path.insert(0, SIB1)
sys.path.insert(0, SIB2)
sys.path.insert(0, KIT)

from q20_extract import W_blocks, sym_apply                  # noqa: E402
from l3_cover import census, valid_state, MHI                 # noqa: E402
from l3_master import dz_grammar, dz_m, dz_state, replay, inc_of  # noqa: E402

LOG = []
CHECKS = [0]


def log(msg):
    LOG.append(msg)
    print(msg)


def ok(msg):
    CHECKS[0] += 1
    LOG.append("ok: " + msg)
    print("ok:", msg)


def dz_shape_hit(st, w, p, q, m):
    if q == 1:
        return (st == ((-(p + 1), w - p - 2), (w - 1, w - 1),
                       (w + 2, 4 * m)))
    return (st == ((-(p + 1), w - p - 2), (w, w),
                  (w + 2, 4 * m - 2), (4 * m, 4 * m + 1)))


def invert_dz(st, m):
    """If st is a dz-shaped state at board m, return (w, p, q);
    else None."""
    if not (2 <= len(st) <= 5):
        return None
    a1, a2 = st[0]
    if a1 > -2:
        return None
    p = -a1 - 1
    if p < 1:
        return None
    w = a2 + p + 2
    if w < 1:
        return None
    if a2 != w - p - 2:
        return None
    if len(st) == 3:
        b1, b2 = st[1]
        c1, c2 = st[2]
        if (b1 == w - 1 and b2 == w - 1 and c1 == w + 2
                and c2 == 4 * m):
            return (w, p, 1)
        return None
    if len(st) == 4:
        b1, b2 = st[1]
        c1, c2 = st[2]
        d1, d2 = st[3]
        if (b1 == w and b2 == w and c1 == w + 2 and c2 == 4 * m - 2
                and d1 == 4 * m and d2 == 4 * m + 1):
            return (w, p, 0)
    return None


def s1_mscan():
    log("S1 diagonal exactness: replay m-scan, w,p in [1,15], "
        "m in [2,220), both q shapes")
    tuples = 0
    skipped = 0
    bad = 0
    for w in range(1, 16):
        for p in range(1, 16):
            m1 = dz_m(w, p, 1)
            m0 = dz_m(w, p, 0)
            if m1 > 210:
                skipped += 1
                continue
            tuples += 1
            g = dz_grammar(w, p)
            hits1 = []
            hits0 = []
            for m in range(2, 220):
                st = replay(m, g)
                if st is None:
                    continue
                if dz_shape_hit(st, w, p, 1, m):
                    hits1.append(m)
                if dz_shape_hit(st, w, p, 0, m):
                    hits0.append(m)
            if hits1 != [m1] or hits0 != [m0]:
                bad += 1
                log("  OFF-DIAG w=%d p=%d q1=%s want [%d]; "
                    "q0=%s want [%d]"
                    % (w, p, hits1, m1, hits0, m0))
    log("  tuples=%d skipped(m*>210)=%d violations=%d"
        % (tuples, skipped, bad))
    if bad:
        raise AssertionError("S1 FAIL: %d violations" % bad)
    ok("S1: q1 hit exactly at m*=w(p+2)+2, q0 exactly at "
       "m*=w(p+2)-1, nowhere else in m<220 (%d tuples)"
       % tuples)
    return tuples, skipped


def members(mmax):
    out = {}
    for w in range(1, mmax):
        for p in range(1, mmax):
            for q in (0, 1):
                m = dz_m(w, p, q)
                if m > mmax:
                    continue
                st = dz_state(m, w, p, q)
                if valid_state(st):
                    out[(w, p, q)] = (m, st)
    return out


def s2_census_sweep():
    log("S2 census shape completeness: m in [2,110], cap 20m")
    mem = members(MHI)
    bad_offdiag = 0
    bad_missing = 0
    found = 0
    for m in range(2, MHI + 1):
        cen = census(m)
        derived = {}
        for st in cen:
            inv = invert_dz(st, m)
            if inv is None:
                continue
            w, p, q = inv
            found += 1
            if dz_m(w, p, q) != m:
                bad_offdiag += 1
                log("  OFF-DIAG SHAPE m=%d state=%s -> (w=%d,p=%d,"
                    "q=%d) m*=%d" % (m, st, w, p, q, dz_m(w, p, q)))
            else:
                derived[(w, p, q)] = st
        # every member at this m with inc <= 20m must be derived
        for (w, p, q), (mm, st) in mem.items():
            if mm != m:
                continue
            if st in cen:
                if (w, p, q) not in derived \
                        or derived[(w, p, q)] != st:
                    bad_offdiag += 1
                    log("  MEMBER/DERIVED MISMATCH m=%d (%d,%d,%d)"
                        % (m, w, p, q))
            else:
                if inc_of(st, m) <= 20 * m:
                    bad_missing += 1
                    log("  MISSING FROM CENSUS m=%d (%d,%d,%d) "
                        "inc=%d" % (m, w, p, q, inc_of(st, m)))
    log("  dz-shaped census states=%d off-diagonal=%d "
        "missing-visible-members=%d" % (found, bad_offdiag,
                                        bad_missing))
    if bad_offdiag or bad_missing:
        raise AssertionError("S2 FAIL: %d + %d"
                              % (bad_offdiag, bad_missing))
    ok("S2: every dz-shaped census state (m<=110) is an "
       "on-diagonal DZ member; every visible member is in its "
       "census (%d shape states)" % found)
    return found


def main():
    t, sk = s1_mscan()
    f = s2_census_sweep()
    print("DZMSCAN_OK checks=%d" % CHECKS[0])
    out = {
        "kit": "s0-l3-dz-mscan-sharpness-1120z-20261214",
        "checks": CHECKS[0],
        "log": LOG,
        "s1_tuples": t,
        "s1_skipped": sk,
        "s2_shape_states": f,
    }
    os.makedirs(os.path.join(KIT, "..", "output"), exist_ok=True)
    with open(os.path.join(KIT, "..", "output", "dzmscan-log.json"),
              "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")


if __name__ == "__main__":
    main()
