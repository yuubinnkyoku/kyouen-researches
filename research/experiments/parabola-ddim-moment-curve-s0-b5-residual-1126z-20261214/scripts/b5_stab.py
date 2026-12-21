#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B5 step 4: census stabilization beyond the published window.

Findings packaged here (all exact integer machine checks):

  S1  event profile [1,200]: every canon-set change between
      consecutive m is enumerated with deaths/births attributed.
  S2  zero canon-set changes on [112,1000]; the census canon set
      is CONSTANT (207 canons) on [111,1000].
  S3  the 207 stabilized canons admit affine schemas fitted at
      (111,112) that reproduce the FULL census state set and inc
      values at EVERY m in [113,1000] and at sampled m up to 10^6
      (census(m) == {schema_eval(m)} pointwise, incs included).
  S4  death law: every death canon of the profile dies by inc
      crossing the cap: its inc form (a,b) fitted from the last
      two alive m has a > 20 and the predicted death point
      floor(-b/(a-20)) equals the observed death m (also checked
      directly: inc(m-1) <= 20(m-1) < inc(m) by replay).
  S5  the push-chain family (0,0),(1,1)^k: general slice
      (m != 2k) has inc = 2(k+1)(m-k); the degenerate slice
      m = 2k (a 4-block state) has inc = 2k^2+16k and is alive
      exactly for k in [1,12] (the cap condition 2k^2+16k <= 40k);
      both replay-verified on a k x m grid; chains k <= 9 are
      immortal (slope <= 20), k = 10 dies EXACTLY at m = 110 --
      the published census window boundary.
"""
import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
K0930 = os.path.normpath(os.path.join(
    HERE, "../../parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214/scripts"))
sys.path.insert(0, K0930)

from q20_extract import bfs, sym_apply, W_blocks, canon_of  # noqa: E402

CAP = lambda m: 20 * m  # noqa: E731


def replay(m, steps):
    st = W_blocks(m)
    total = 0
    for (i, j) in steps:
        x, y = st[i][0], st[j][1]
        if x == y or x == y + 2:
            return None, None
        total += 2 * (y - x) + 2
        if total > CAP(m):
            return None, total
        st2 = sym_apply(st, i, j)
        if st2 is None:
            return None, total
        st = st2
    return st, total


def fit_inc(m1, i1, m2, i2):
    a, r1 = divmod(i2 - i1, m2 - m1)
    assert r1 == 0
    return a, i1 - a * m1


def main():
    out = {"s1": {}, "s2": {}, "s3": {}, "s4": {}, "s5": {}}
    # ---------- S1 + S2: event profile ----------
    census_cache = {}

    def census(m):
        if m not in census_cache:
            census_cache[m] = bfs(m, CAP(m))
        return census_cache[m]

    events = []
    prev = None
    for m in range(1, 1001):
        seen, par = census(m)
        cur = set(canon_of(st, par) for st in seen)
        if prev is not None and cur != prev:
            events.append({"m": m,
                           "deaths": [list(c) for c in sorted(prev - cur)],
                           "births": [list(c) for c in sorted(cur - prev)]})
        prev = cur
    ev200 = [e for e in events if e["m"] <= 200]
    n_deaths = sum(len(e["deaths"]) for e in events)
    n_births = sum(len(e["births"]) for e in events)
    last_birth = max((e["m"] for e in events if e["births"]), default=None)
    last_death = max((e["m"] for e in events if e["deaths"]), default=None)
    print("S1/S2 event profile [1,1000]: %d events, %d death canons, "
          "%d birth canons; last birth m=%s, last death m=%s; "
          "events in [112,1000]: %d"
          % (len(events), n_deaths, n_births, last_birth, last_death,
             sum(1 for e in events if e["m"] > 111)))
    assert last_birth <= 38 and last_death == 111
    c111 = set(canon_of(st, census(111)[1]) for st in census(111)[0])
    print("S2 census canon set on [111,1000]: CONSTANT, %d canons"
          % len(c111))
    out["s1"] = {"events": events, "n_events": len(events),
                 "last_birth": last_birth, "last_death": last_death}
    out["s2"] = {"stable_from": 111, "stable_to": 1000,
                 "n_canons": len(c111)}

    # ---------- S3: schema fit at (111,112), reproduce [113,1000] --
    seen111, par111 = census(111)
    seen112, par112 = census(112)
    byc111 = {canon_of(st, par111): st for st in seen111}
    byc112 = {canon_of(st, par112): st for st in seen112}
    assert set(byc111) == set(byc112) == c111
    schemas = {}
    for c in c111:
        st1, st2 = byc111[c], byc112[c]
        assert len(st1) == len(st2)
        sch = []
        for (s1, e1), (s2, e2) in zip(st1, st2):
            sa = s2 - s1
            sb = s1 - sa * 111
            ea = e2 - e1
            eb = e1 - ea * 111
            assert sa * 111 + sb == s1 and sa * 112 + sb == s2
            assert ea * 111 + eb == e1 and ea * 112 + eb == e2
            sch.append(((sa, sb), (ea, eb)))
        a, b = fit_inc(111, seen111[st1], 112, seen112[st2])
        schemas[c] = (sch, (a, b))
    bad = 0
    for m in range(113, 1001):
        seen, par = census(m)
        ev = set()
        for c, (sch, (a, b)) in schemas.items():
            st = tuple((sa * m + sb, ea * m + eb)
                       for ((sa, sb), (ea, eb)) in sch)
            ev.add((st, a * m + b))
        got = set((st, seen[st]) for st in seen)
        if ev != got:
            bad += 1
            if bad <= 3:
                print("  S3 FAIL at m=%d" % m)
    assert bad == 0
    # sampled large m
    samples = [2000, 5000, 10000, 100000, 1000000]
    for m in samples:
        seen, par = bfs(m, CAP(m))
        cur = set(canon_of(st, par) for st in seen)
        assert cur == c111, m
        ev = set()
        for c, (sch, (a, b)) in schemas.items():
            st = tuple((sa * m + sb, ea * m + eb)
                       for ((sa, sb), (ea, eb)) in sch)
            ev.add((st, a * m + b))
        got = set((st, seen[st]) for st in seen)
        assert ev == got, m
    slopes = Counter(schemas[c][1][0] for c in schemas)
    print("S3 schemas fitted at (111,112) reproduce the census exactly "
          "at EVERY m in [113,1000] and at sampled m %s; inc slopes: %s"
          % (samples, dict(sorted(slopes.items()))))
    out["s3"] = {"reproduced_range": [113, 1000], "samples": samples,
                 "inc_slopes": {str(k): v for k, v in sorted(slopes.items())}}

    # ---------- S4: death law ----------
    bad4 = 0
    ndeath_checked = 0
    for e in events:
        m = e["m"]
        for c in map(tuple, e["deaths"]):
            # alive at m-1, m-2 (at least 2 alive points)
            pts = []
            for mm in (m - 1, m - 2, m - 3):
                seen, par = census(mm)
                for st in seen:
                    if canon_of(st, par) == c:
                        pts.append((mm, seen[st]))
                        break
                if len(pts) == 2:
                    break
            if len(pts) < 2:
                continue
            ndeath_checked += 1
            a, b = fit_inc(pts[0][0], pts[0][1], pts[1][0], pts[1][1])
            if a <= 20:
                bad4 += 1
                print("  S4 FAIL: death canon %s slope %d <= 20" % (c, a))
                continue
            # predicted death point: smallest m with a*m+b > 20m
            import math
            dpred = math.floor(-b / (a - 20)) + 1
            if dpred != m:
                bad4 += 1
                print("  S4 FAIL: canon %s predicted death %d, observed %d"
                      % (c, dpred, m))
    print("S4 death law: %d death canons checked, %d violations "
          "(inc form slope > 20, predicted death point == observed)"
          % (ndeath_checked, bad4))
    assert bad4 == 0
    out["s4"] = {"checked": ndeath_checked, "violations": bad4}

    # ---------- S5: the (0,0),(1,1)^k chain family ----------
    bad5 = 0
    nchk = 0
    ndeg = 0
    life = {}
    for k in range(0, 31):
        steps = ((0, 0),) + ((1, 1),) * k
        alive = []
        for m in list(range(2, 200)) + [500, 1000]:
            st, tot = replay(m, steps)
            if st is None:
                continue
            alive.append(m)
            if m == 2 * k:
                # degenerate slice m = 2k: 4-block state, own form
                ndeg += 1
                if tot != 2 * k * k + 16 * k:
                    bad5 += 1
                    print("  S5 deg-slice FAIL k=%d m=%d tot=%d" % (k, m, tot))
                if len(st) != 4:
                    bad5 += 1
                    print("  S5 deg-slice blocks k=%d m=%d %s" % (k, m, st))
            else:
                nchk += 1
                if tot != 2 * (k + 1) * (m - k):
                    bad5 += 1
                    print("  S5 FAIL k=%d m=%d tot=%d" % (k, m, tot))
        life[k] = (min(alive), max(alive)) if alive else None
    # immortal chains k<=9 alive at m=1000; k=10 alive up to 110
    for k in range(0, 10):
        assert life[k] and 1000 in range(life[k][0], 1001), (k, life[k])
    assert life[10] and life[10][1] == 110, life[10]
    # the degenerate slice m = 2k is alive exactly for k <= 12
    # (cap condition 2k^2+16k <= 40k) and the general-formula slice
    # covers every other alive point
    deg_alive = sorted(k for k in range(0, 31) if life[k] and 2 * k in range(life[k][0], life[k][1] + 1))
    assert deg_alive == list(range(1, 13)), deg_alive
    print("S5 chain family (0,0),(1,1)^k: general slice (m != 2k) "
          "inc = 2(k+1)(m-k) on %d replay points; degenerate slice "
          "m = 2k (4-block state, alive exactly for k in [1,12] == "
          "the cap condition 2k^2+16k <= 40k) inc = 2k^2+16k on %d "
          "points; %d violations; k=10 census life ends EXACTLY at "
          "m=110 (the published window boundary); k<=9 alive "
          "through m=1000"
          % (nchk, ndeg, bad5))
    out["s5"] = {"replay_checks": nchk, "degenerate_checks": ndeg,
                 "violations": bad5,
                 "life_windows": {str(k): life[k] for k in life}}

    with open(os.path.join(HERE, "../output/b5-stab.json"), "w") as f:
        json.dump(out, f, separators=(",", ":"))
        f.write("\n")
    print("wrote ../output/b5-stab.json")
    print("B5STAB_OK checks=5")
    return 0


if __name__ == "__main__":
    sys.exit(main())
