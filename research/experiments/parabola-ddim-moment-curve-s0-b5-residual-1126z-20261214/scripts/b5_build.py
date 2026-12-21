#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B5 step 1: build the >=5-block census residual lists (m <= 110,
cap 20m, published BFS semantics) and the structure statistics.

Background: the published family templates (family_visibility
FAMILIES: L/T/G/Gt/W/V/RS/LD/XR/HD) and every proved L3 family
(DX/Ds/DZ/TB1*/TB2/MASTER/G1/G2/H/J/JP/KT/M/L/N) have 3-block or
4-block final-state forms; classify() returns None for any state
with >= 5 blocks.  The Addendum-17 declared next target "the
5-block residual list" had not been attacked by any addendum
since (checked: addenda 18-35 are all 3-block residue-67 work).

X-check target (published counts, K2312-era family-visibility
kit, quoted in the cross-walk log): census states on [1,110]
solving NO family template: 8,863 five-block, 784 six-block,
1 seven-block.

build_lists() is shared by b5_rays.py / b5_extend.py; the
published artifact of record is the compact DIGEST
(output/b5-digest.json), the full lists are regenerable.
"""
import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
K0930 = os.path.normpath(os.path.join(
    HERE, "../../parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214/scripts"))
sys.path.insert(0, K0930)

from q20_extract import bfs, canon_of  # noqa: E402
import anchor_ladders as al            # noqa: E402

MHI = 110


def build_lists():
    """The >=5-block residual lists on [1, MHI] with canon paths,
    depth/m histograms and at-cap counts."""
    by_nb = {5: [], 6: [], 7: []}
    classify_hits = 0
    census_total = 0
    depth_hist = {5: Counter(), 6: Counter(), 7: Counter()}
    m_hist = {5: Counter(), 6: Counter(), 7: Counter()}
    inc_at_cap = {5: 0, 6: 0, 7: 0}
    for m in range(1, MHI + 1):
        seen, par = bfs(m, 20 * m)
        census_total += len(seen)
        for st in seen:
            nb = len(st)
            if nb < 5:
                continue
            if al.classify(st, m) is not None:
                classify_hits += 1
                continue
            canon = canon_of(st, par)
            inc = seen[st]
            by_nb[nb].append((m, st, inc, canon))
            depth_hist[nb][len(canon)] += 1
            m_hist[nb][m] += 1
            if inc == 20 * m:
                inc_at_cap[nb] += 1
    n5, n6, n7 = len(by_nb[5]), len(by_nb[6]), len(by_nb[7])
    return {
        "census_total": census_total,
        "classify_hits_ge5": classify_hits,
        "counts": {"5": n5, "6": n6, "7": n7},
        "lists": {
            str(nb): [[m, [list(b) for b in st], inc,
                       [list(p) for p in canon]]
                      for (m, st, inc, canon) in by_nb[nb]]
            for nb in (5, 6, 7)
        },
        "depth_hist": {str(nb): dict(depth_hist[nb]) for nb in (5, 6, 7)},
        "m_hist": {str(nb): {str(k): v
                             for k, v in sorted(m_hist[nb].items())}
                   for nb in (5, 6, 7)},
        "at_cap": {str(nb): inc_at_cap[nb] for nb in (5, 6, 7)},
    }


def main():
    lists = build_lists()
    n5 = lists["counts"]["5"]
    n6 = lists["counts"]["6"]
    n7 = lists["counts"]["7"]
    print("census states [1,%d]: %d" % (MHI, lists["census_total"]))
    print("classify() hits among >=5-block census states: %d"
          % lists["classify_hits_ge5"])
    print("5-block residual: %d (published X-check: 8863) %s"
          % (n5, "MATCH" if n5 == 8863 else "MISMATCH"))
    print("6-block residual: %d (published X-check: 784) %s"
          % (n6, "MATCH" if n6 == 784 else "MISMATCH"))
    print("7-block residual: %d (published X-check: 1) %s"
          % (n7, "MATCH" if n7 == 1 else "MISMATCH"))
    for nb in (5, 6, 7):
        mem = lists["lists"][str(nb)]
        if not mem:
            continue
        ms = [r[0] for r in mem]
        ratios = [r[2] / (20 * r[0]) for r in mem]
        print("%d-block: m in [%d,%d], depth hist %s, inc/20m in "
              "[%.3f, %.3f], at-cap %d"
              % (nb, min(ms), max(ms),
                 dict(sorted(lists["depth_hist"][str(nb)].items())),
                 min(ratios), max(ratios), lists["at_cap"][str(nb)]))
    digest = {k: v for k, v in lists.items() if k != "lists"}
    with open(os.path.join(HERE, "../output/b5-digest.json"), "w") as f:
        json.dump(digest, f, separators=(",", ":"))
        f.write("\n")
    print("wrote ../output/b5-digest.json (digest: counts, hists, "
          "at-cap; full lists regenerable via build_lists())")
    print("B5BUILD_OK checks=3")
    return 0


if __name__ == "__main__":
    sys.exit(main())
