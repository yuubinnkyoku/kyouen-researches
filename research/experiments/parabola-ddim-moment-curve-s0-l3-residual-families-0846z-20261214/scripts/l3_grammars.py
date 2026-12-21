#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""L3 step 6: extract canon-path RLEs for the core family members and fit
run counts as affine functions of (m, r)."""
import os
import sys
from collections import defaultdict
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from q20_extract import sym_apply, W_blocks, bfs, canon_of
import anchor_ladders as al
from l3_cover import (MHI, census, parents, norm_state, norm_W,
                      valid_state, FAMILIES)


def rle(path):
    out = []
    for s in path:
        if out and out[-1][0] == s:
            out[-1][1] += 1
        else:
            out.append([s, 1])
    return [tuple(x) for x in out]


def main():
    # collect members of each family (visible ones) with canon paths
    for (name, gen, pit) in FAMILIES:
        rows = []
        for m in range(1, MHI + 1):
            for params in pit(m):
                st = gen(m, *params)
                if st is None or not valid_state(st):
                    continue
                inc = norm_state(st) - norm_W(m)
                if inc > 20 * m:
                    continue
                if st not in census(m):
                    print("!! %s m=%d %s NOT IN CENSUS" % (name, m, params))
                    continue
                path = canon_of(st, parents(m))
                rows.append((m, params, st, inc, rle(path)))
        sigs = defaultdict(list)
        for (m, params, st, inc, r) in rows:
            sigs[tuple(s for s, c in r)].append((m, params, r))
        print("\n=== %s: %d members, %d RLE signatures" %
              (name, len(rows), len(sigs)))
        for sig, lst in sorted(sigs.items(), key=lambda kv: -len(kv[1])):
            print("  sig %s (%d members)" % (list(sig), len(lst)))
            for (m, params, r) in sorted(lst)[:8]:
                print("     m=%-3d p=%-8s runs=%s" % (m, params, [c for s, c in r]))
            if len(lst) > 8:
                print("     ...")
        # fit run counts as affine in (m, r) per signature
        for sig, lst in sorted(sigs.items(), key=lambda kv: -len(kv[1])):
            nrun = len(sig)
            ok_all = True
            coeffs = []
            for i in range(nrun):
                # solve count = a*m + b*r + c  (r = params[0] if any)
                pts = []
                for (m, params, r) in lst:
                    cnt = r[i][1]
                    rr = params[0] if params else 0
                    pts.append((m, rr, cnt))
                # exact solve with 3 pts, verify rest
                if len(pts) >= 3:
                    (m1, r1, c1), (m2, r2, c2), (m3, r3, c3) = pts[:3]
                    det = (m1 * (r2 - r3) - r1 * (m2 - m3) + (m2 * r3 - m3 * r2))
                    if det == 0:
                        ok_all = False
                        coeffs.append(None)
                        continue
                    a = (c1 * (r2 - r3) - r1 * (c2 - c3) + (c2 * r3 - c3 * r2)) / det
                    b = (m1 * (c2 - c3) - c1 * (m2 - m3) + (m2 * c3 - m3 * c2)) / det
                    cc = (m1 * (r2 * c3 - r3 * c2) - r1 * (m2 * c3 - m3 * c2)
                          + c1 * (m2 * r3 - m3 * r2)) / det
                    good = all(a * m + b * rr + cc == cnt
                               for (m, rr, cnt) in pts)
                    if not good:
                        ok_all = False
                        coeffs.append(None)
                    else:
                        coeffs.append((a, b, cc))
                else:
                    ok_all = False
                    coeffs.append(None)
            print("  -> sig %s run-count fits: %s %s" %
                  (list(sig), ["%gm%+gr%+g" % c if c else "?" for c in coeffs],
                   "OK" if ok_all else "FIT-FAIL"))


if __name__ == "__main__":
    main()
