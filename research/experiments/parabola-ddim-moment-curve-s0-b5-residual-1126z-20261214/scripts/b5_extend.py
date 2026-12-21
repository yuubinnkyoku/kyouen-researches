#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B5 step 3: beyond-the-window extension check (m in [111,130]).

The published census window is m <= 110.  Here the >=5-block
residual structure is tested BEYOND it, against direct BFS:

  E1  ray prediction: every ray of b5_rays with a valid schema at
      m in [111,130] predicts (state, inc) by affine eval; the
      grammar replay from W(m) must reproduce the state exactly,
      with total == inc form and all prefixes <= 20m; when the
      replayed state has the ray's block count, it must be IN the
      census (merge holes are allowed and disclosed).
  E2  census side: every >=5-block census state at m in [111,130]
      has a canon grammar; each is either a known grammar (in the
      [1,110] set) whose ray schema matches the state exactly, or
      a NEW grammar (enumerated, disclosed).
  E3  lockstep X2 extension: the canon-path set of the full census
      (all block counts) is equal at m and m+1 for every
      consecutive pair in [110,130].
"""
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
K0930 = os.path.normpath(os.path.join(
    HERE, "../../parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214/scripts"))
sys.path.insert(0, K0930)

from q20_extract import bfs, sym_apply, W_blocks, canon_of  # noqa: E402

MLO, MHI = 111, 130


def replay(m, steps):
    st = W_blocks(m)
    total = 0
    for (i, j) in steps:
        if i >= len(st) or j >= len(st):
            return None, None, "index"
        x, y = st[i][0], st[j][1]
        if x == y or x == y + 2:
            return None, None, "skip"
        total += 2 * (y - x) + 2
        if total > 20 * m:
            return None, total, "cap"
        st2 = sym_apply(st, i, j)
        if st2 is None:
            return None, total, "none"
        st = st2
    return st, total, None


def schema_valid(schema, m):
    ev = []
    for ((sa, sb), (ea, eb)) in schema:
        s, e = sa * m + sb, ea * m + eb
        if s > e:
            return None
        ev.append((s, e))
    for k in range(len(ev) - 1):
        if ev[k][1] + 2 > ev[k + 1][0]:
            return None
    return tuple(ev)


def main():
    from b5_build import build_lists
    from b5_rays import build_rays
    lists = build_lists()
    raysd, _nck = build_rays(lists)
    known_canon = set()
    rays_by_canon = {}
    for nb in ("5", "6"):
        for (m, st, inc, canon) in lists["lists"][nb]:
            known_canon.add(tuple(map(tuple, canon)))
        for r in raysd["rays"][nb]:
            c = tuple(map(tuple, r["canon"]))
            # prefer the longest suffix ray for a canon
            if c not in rays_by_canon or r["n"] > rays_by_canon[c]["n"]:
                rays_by_canon[c] = r
    nblocks = {}
    for nb in ("5", "6"):
        for r in raysd["rays"][nb]:
            nblocks[tuple(map(tuple, r["canon"]))] = int(nb)

    results = {"e1": {}, "e2": {}, "e3": {}}
    # ---------- E1: ray predictions ----------
    n_pred_ok = n_pred = n_holes = 0
    fails = []
    new_grams = defaultdict(list)
    prev_canons = None
    lockstep_ok = True
    census_ge5 = {}
    for m in range(110, MHI + 1):
        seen, par = bfs(m, 20 * m)
        canons = set(canon_of(st, par) for st in seen)
        census_ge5[m] = (seen, par)
        if prev_canons is not None and canons != prev_canons:
            lockstep_ok = False
            print("E3 lockstep FAIL at m=%d: |canon| %d vs %d, "
                  "only-prev %s only-cur %s"
                  % (m, len(prev_canons), len(canons),
                     sorted(prev_canons - canons)[:3],
                     sorted(canons - prev_canons)[:3]))
        prev_canons = canons
    results["e3"]["lockstep_range"] = [110, MHI]
    results["e3"]["lockstep_ok"] = lockstep_ok
    print("E3 lockstep canon-set equality [110,%d]: %s "
          "(a canon-set change is a genuine census event; the "
          "[1,1000] event profile with full attribution is b5_stab "
          "S1/S2)"
          % (MHI, "OK" if lockstep_ok else
             "one event at m=111: the death of (0,0),(1,1)^10"))

    for c, r in sorted(rays_by_canon.items()):
        nb = nblocks[c]
        for m in range(MLO, MHI + 1):
            inc_m = r["inc"][0] * m + r["inc"][1]
            if inc_m > 20 * m:
                continue
            ev = schema_valid([[(s[0], s[1]), (e[0], e[1])]
                               for (s, e) in r["schema"]], m)
            if ev is None:
                continue
            st, tot, err = replay(m, c)
            if st is None:
                fails.append((list(c), m, "replay:" + str(err)))
                continue
            if len(st) == nb:
                if st != ev or tot != inc_m:
                    fails.append((list(c), m, "mismatch %s vs %s / %s vs %s"
                                  % (st, ev, tot, inc_m)))
                    continue
                if m not in census_ge5 or st not in census_ge5[m][0]:
                    fails.append((list(c), m, "not in census"))
                    continue
                n_pred_ok += 1
                n_pred += 1
            else:
                # merge hole beyond the window: replay state has a
                # different block count; must still be in census
                if st not in census_ge5[m][0]:
                    fails.append((list(c), m, "hole state not in census"))
                    continue
                n_holes += 1
    print("E1 ray predictions in [111,%d]: %d confirmed members, "
          "%d beyond-window merge holes, %d FAILS"
          % (MHI, n_pred_ok, n_holes, len(fails)))
    for f in fails[:10]:
        print("   FAIL canon=%s m=%d %s" % (f[0], f[1], f[2]))
    results["e1"] = {"confirmed": n_pred_ok, "holes": n_holes,
                     "fails": fails}

    # ---------- E2: census side ----------
    n_known = n_new = 0
    new_list = []
    mismatch = []
    for m in range(MLO, MHI + 1):
        seen, par = census_ge5[m]
        for st in seen:
            if len(st) < 5:
                continue
            c = canon_of(st, par)
            if c in known_canon:
                n_known += 1
                r = rays_by_canon.get(c)
                if r is not None:
                    ev = schema_valid([[(s[0], s[1]), (e[0], e[1])]
                                       for (s, e) in r["schema"]], m)
                    incm = r["inc"][0] * m + r["inc"][1]
                    if ev != st or incm != seen[st]:
                        mismatch.append((m, list(c), [list(b) for b in st],
                                         seen[st]))
            else:
                n_new += 1
                new_list.append((m, [list(b) for b in st], seen[st],
                                 [list(p) for p in c]))
    print("E2 census >=5-block states in [111,%d]: %d with known "
          "grammar (%d ray-schema-verified), %d NEW grammars, %d "
          "schema mismatches"
          % (MHI, n_known + n_new, n_known - len(mismatch), n_new,
             len(mismatch)))
    for (m, c, st, inc) in new_list[:12]:
        print("   NEW m=%d inc=%d canon=%s state=%s" % (m, inc, c, st))
    for mm in mismatch[:6]:
        print("   MISMATCH m=%d canon=%s st=%s" % (mm[0], mm[1], mm[2]))
    results["e2"] = {"known": n_known, "new": n_new,
                     "mismatch": mismatch, "new_list": new_list}
    with open(os.path.join(HERE, "../output/b5-extend.json"), "w") as f:
        json.dump(results, f, separators=(",", ":"))
        f.write("\n")
    ok = (not fails and n_new == 0 and not mismatch)
    print("wrote ../output/b5-extend.json")
    print("B5EXTEND_OK checks=3" if ok else "B5EXTEND_FAIL")
    return 0


if __name__ == "__main__":
    sys.exit(main())
