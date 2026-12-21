#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""L3 step 5: trace canon paths of uncovered leftover states, cluster the
intermediate 3-block states by form, and fit affine families."""
import json
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from q20_extract import sym_apply, W_blocks, bfs, canon_of
import anchor_ladders as al
from l3_cover import (MHI, census, parents, ladder3_points, P_state, P_inc,
                      norm_state, norm_W, valid_state, FAMILIES)

MLO = 5  # sporadic m<=4 handled separately


def main():
    # rebuild leftover & coverage exactly as l3_cover
    R3 = set()
    for m in range(1, MHI + 1):
        for st in census(m):
            if len(st) == 3 and al.classify(st, m) is None:
                R3.add((m, st))
    lad3 = ladder3_points()
    uncovered = R3 - (R3 & lad3)
    P_vis = set()
    for r in range(1, 60):
        for d in range(1, 60):
            lo = r + 2 + (r + 1) * d
            if lo > MHI:
                break
            for m in range(lo, MHI + 1):
                if P_inc(m, r, d) <= 20 * m:
                    P_vis.add((m, P_state(m, r, d)))
    leftover = uncovered - P_vis
    fam_members = set()
    for m in range(1, MHI + 1):
        for (name, gen, pit) in FAMILIES:
            for params in pit(m):
                st = gen(m, *params)
                if st is None or not valid_state(st):
                    continue
                if norm_state(st) - norm_W(m) <= 20 * m:
                    fam_members.add((m, st))
    unc = sorted((m, st) for (m, st) in leftover - fam_members if m >= MLO)
    print("uncovered with m>=%d: %d" % (MLO, len(unc)))

    # trace each: replay canon path, record all intermediate states
    traces = []
    for (m, st) in unc:
        path = canon_of(st, parents(m))
        w = W_blocks(m)
        seq = [w]
        inc = 0
        incs = [0]
        ok = True
        for (i, j) in path:
            nw = sym_apply(w, i, j)
            if nw is None:
                ok = False
                break
            inc += 2 * (w[j][1] - w[i][0]) + 2
            w = nw
            seq.append(w)
            incs.append(inc)
        assert ok and w == st, (m, st, w)
        traces.append((m, st, path, seq, incs))

    # cluster by canon-path RLE signature (step, runlength) with runlength
    # replaced by its relation to m: 'F' fixed, 'm' = linear in m
    def rle(path):
        out = []
        for s in path:
            if out and out[-1][0] == s:
                out[-1][1] += 1
            else:
                out.append([s, 1])
        return [tuple(x) for x in out]

    groups = defaultdict(list)
    for (m, st, path, seq, incs) in traces:
        groups[tuple(rle(path))].append((m, st, seq, incs))
    print("\ncanon-RLE groups: %d" % len(groups))
    for sig in sorted(groups, key=lambda s: -len(groups[s])):
        ms = sorted(set(m for (m, st, seq, incs) in groups[sig]))
        print("\n== sig %s : %d states, m in %s" %
              (sig, len(groups[sig]), ms))
        for (m, st, seq, incs) in sorted(groups[sig])[:3]:
            print("   m=%d final=%s inc=%d" % (m, [list(b) for b in st],
                                               incs[-1]))
            # print the intermediate states compactly
            for k, w in enumerate(seq):
                pass
    # dump full traces to json for fitting
    out = []
    for (m, st, path, seq, incs) in traces:
        out.append({
            "m": m, "final": [list(b) for b in st],
            "path": [list(p) for p in path],
            "rle": [list(x) for x in rle(path)],
            "seq": [[list(b) for b in w] for w in seq],
            "incs": incs, "inc_final": incs[-1]})
    with open("/home/user/kwork/output/uncovered-traces.json", "w") as f:
        json.dump(out, f)
    print("\nwrote /home/user/kwork/output/uncovered-traces.json")


if __name__ == "__main__":
    main()
