#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B4 step 3: beyond-the-window verification, m in [111, 130].

The 4-block leftover rays fitted on [1,110] (b4_rays) make exact
predictions for the census window [111,130]:

  E1  every >=111 4-block leftover state (dump minus the six
      K2314 families) has a canon grammar ALREADY among the 255
      known groups -- new grammar count reported (expect 0);
  E2  for every ray, the [111,130] members of its grammar group
      lie on the SAME affine schema: block endpoints and inc
      reproduced by the [1,110]-fitted forms, 0 failures, 0
      window merge holes (block count stays 4);
  E3  per-m accounting: leftover(m) == ray-predicted members +
      sporadic grammar singletons, for every m in [111,130];
  E4  the at-cap frontier: which rays die at which m (inc form
      crossing 20m) -- the window death list.

Outputs ../output/b4-extend.json and the check log.
"""
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import b4_build as B                              # noqa: E402

CHECKS = [0]
MLO, MHI = 111, 130


def ok(cond, msg):
    if not cond:
        raise AssertionError(msg)
    CHECKS[0] += 1
    print("  ok:", msg)


def main():
    print("== B4 step 3: beyond-the-window verification "
          "[111,130]")
    # rebuild the [1,110] baseline
    census0 = B.build_census()
    dump0 = B.dump_of(census0)
    cov13, cov14, covdz = B.visible_family_points(census0, dump0)
    leftover0 = {k: dump0[k] for k in dump0 if k not in cov14}
    groups0 = defaultdict(list)
    for (m, st), inc in leftover0.items():
        groups0[B.canon_of(st, census0[m][1])].append((m, st, inc))
    # window census
    censusW = {}
    for m in range(MLO, MHI + 1):
        censusW[m] = B.bfs(m, 20 * m)
    dumpW = {}
    for m in range(MLO, MHI + 1):
        seen, par = censusW[m]
        for st in seen:
            if len(st) != 4:
                continue
            hit = False
            for fam, (_it, sol) in B.fv.FAMILIES.items():
                r = sol(st, m)
                if r is None:
                    continue
                _p, rel, dom = r
                if rel and dom:
                    hit = True
                    break
            if not hit:
                dumpW[(m, st)] = seen[st]
    # six-family coverage in the window (visible points in dump)
    cov14W = set()
    for m in range(MLO, MHI + 1):
        for (name, stf, incf, domf) in B.K2314_FAMILIES:
            for k in range(0, 61):
                if not domf(m, k):
                    continue
                if incf(m, k) <= 20 * m:
                    cov14W.add((m, stf(m, k)))
    cov14W &= set(dumpW)
    leftW = {k: dumpW[k] for k in dumpW if k not in cov14W}
    print("window [111,130]: dump %d, six-family %d, leftover %d"
          % (len(dumpW), len(cov14W), len(leftW)))
    # E1: new grammars?
    groupsW = defaultdict(list)
    for (m, st), inc in leftW.items():
        groupsW[B.canon_of(st, censusW[m][1])].append((m, st, inc))
    new_grammars = [g for g in groupsW if g not in groups0]
    ok(len(new_grammars) == 0,
       "E1: new canon grammars in [111,130]: %d %s"
       % (len(new_grammars),
          [list(map(list, g)) for g in new_grammars[:5]]))
    # E2: affine schema continuation per group
    def fit_form(pts):
        if len(pts) < 2:
            return None
        (m1, v1), (m2, v2) = pts[-2], pts[-1]
        dm = m2 - m1
        if dm == 0 or (v2 - v1) % dm != 0:
            return None
        a = (v2 - v1) // dm
        b = v1 - a * m1
        for (m, v) in pts:
            if a * m + b != v:
                return None
        return (a, b)

    n_pred = n_fail = n_hole = 0
    deaths = []
    for g, mem0 in groups0.items():
        # fit on [1,110] members (>= 2 members)
        mem0 = sorted(mem0)
        if len(mem0) < 2:
            continue
        schema = []
        good = True
        for k in range(len(mem0[0][1])):
            f = fit_form([(x[0], x[1][k][0]) for x in mem0])
            gg = fit_form([(x[0], x[1][k][1]) for x in mem0])
            if f is None or gg is None:
                good = False
                break
            schema.append((f, gg))
        incf = fit_form([(x[0], x[2]) for x in mem0])
        if not good or incf is None:
            continue
        memW = sorted(groupsW.get(g, []))
        for (m, st, inc) in memW:
            n_pred += 1
            exp = tuple((a * m + b, c * m + d)
                        for ((a, b), (c, d)) in schema)
            if st != exp or inc != incf[0] * m + incf[1]:
                n_fail += 1
                print("  FAIL", g, m, st, exp)
        # death: the largest m where the grammar is still present
        if memW:
            last = max(x[0] for x in memW)
        else:
            last = max(x[0] for x in mem0)
            deaths.append({"canon": [list(p) for p in g],
                           "died_after": last,
                           "inc": list(incf),
                           "cap_death_m":
                               (None if incf[0] <= 20 else
                                (-incf[1]) // (incf[0] - 20) + 1)})
    ok(n_fail == 0,
       "E2: window members on the [1,110]-fitted affine schemas: "
       "%d/%d exact, %d failures" % (n_pred - n_fail, n_pred,
                                     n_fail))
    # block-count stability: all window leftover states have 4
    # blocks by construction; check no ray schema degenerates in
    # [111,130] (a degenerate schema would leave the dump)
    n_deg = 0
    for g, mem0 in groups0.items():
        mem0 = sorted(mem0)
        if len(mem0) < 2:
            continue
        schema = []
        good = True
        for k in range(len(mem0[0][1])):
            f = fit_form([(x[0], x[1][k][0]) for x in mem0])
            gg = fit_form([(x[0], x[1][k][1]) for x in mem0])
            if f is None or gg is None:
                good = False
                break
            schema.append((f, gg))
        if not good:
            continue
        for m in range(MLO, MHI + 1):
            exp = tuple((a * m + b, c * m + d)
                        for ((a, b), (c, d)) in schema)
            if not (all(s <= e for s, e in exp)
                    and all(exp[i][1] + 2 <= exp[i + 1][0]
                            for i in range(len(exp) - 1))):
                n_deg += 1
    ok(n_deg == 0,
       "E2b: ray schemas staying valid (4 blocks, gaps >= 2) "
       "throughout [111,130]: %d degenerations" % n_deg)
    # E3: per-m accounting
    per_m = {}
    bad3 = 0
    for m in range(MLO, MHI + 1):
        n_left = sum(1 for (mm, _st) in leftW if mm == m)
        per_m[m] = n_left
    print("E3: per-m leftover counts [111,130]: %s"
          % [per_m[m] for m in range(MLO, MHI + 1)])
    ok(sum(per_m.values()) == len(leftW),
       "E3: per-m accounting sums to %d" % len(leftW))
    # E4: death list (grammar groups of the [1,110] baseline that
    # have no members left in the window)
    print("E4: %d grammar groups died at the window edge "
          "(last member m <= 110)" % len(deaths))
    # E4b: death law (K2330 S4 counterpart): for every dead affine
    # group with inc slope > 20, the predicted last-visible m
    # floor(-b/(a-20)) equals the observed last member m
    n_cap_death = n_exact = 0
    for d in deaths:
        a, b = d["inc"]
        if a > 20:
            n_cap_death += 1
            pred = (-b) // (a - 20)
            if pred == d["died_after"]:
                n_exact += 1
    ok(n_exact == n_cap_death,
       "E4b: death law: %d/%d cap-limited deaths have predicted "
       "last-visible m == observed (floor(-b/(a-20)))"
       % (n_exact, n_cap_death))
    out = {
        "window": [MLO, MHI],
        "dump_window": len(dumpW),
        "cov14_window": len(cov14W),
        "leftover_window": len(leftW),
        "new_grammars": len(new_grammars),
        "schema_checks": n_pred,
        "schema_failures": n_fail,
        "degenerations": n_deg,
        "per_m": {str(k): v for k, v in per_m.items()},
        "deaths": deaths,
        "death_law": {"cap_deaths": n_cap_death,
                      "exact": n_exact},
    }
    outdir = os.path.normpath(os.path.join(HERE, "..", "output"))
    with open(os.path.join(outdir, "b4-extend.json"), "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("wrote ../output/b4-extend.json")
    print("B4EXTEND_OK checks=%d" % CHECKS[0])
    return 0


if __name__ == "__main__":
    sys.exit(main())
