#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""mu4 table generation + extended-range verification.

Emits:
- mu4_table.tsv: d=2..40 (exact range), all registries: mu1, gaps mu2..mu4,
  mu4 witness count (depth<=2), mu4 min depth.
- Extended checks:
  X1: closed form vs full BFS (complete enumeration of outward closure),
      d=21..30 (extends C2).
  X2: containment for mu3 (no depth-3 set below mu3 gap), d=2..40
      -> mu3 exact for d<=40 via the new machinery (strengthens K2256).
  X3: mu3 from closed list == K2256 formula min(P1_2, R), d=2..60.
  X4: simplified piecewise vs generator, d=2..200.
  X5: containment for mu4, d=41..100 (extends exactness range).
"""
import sys, time
from s0_minnorm_theorem import candidate, norm_of
from mu4_closed import mu4_cf, p1_vals, w2_vals
from mu4_final_check import bfs_depth3, exchanges_of, simplified
from mu3_final_check import p1_2, r_formula

def main():
    t0 = time.time()
    fails = 0
    # X1: closed form vs full BFS d=21..30
    n = 0
    for d in range(21, 31):
        for r in range(0, 2 * d):
            k = (d - r) % (2 * d)
            s0 = r
            gap, _ = mu4_cf(d, k)
            cap = max(gap + 8, 9 * d + 8)
            _, seen = bfs_depth3(d, s0, cap, maxdepth=cap // 4)
            W = tuple(candidate(d, s0))
            mu1 = norm_of(W)
            norms = sorted(set(norm_of(X) for X in seen))
            bfs4 = norms[3] - mu1
            n += 1
            if bfs4 != gap:
                fails += 1
                print(f"X1 FAIL d={d} k={k}: cf={gap} bfs={bfs4}")
        print(f"X1 d={d} done ({time.time()-t0:.0f}s)", flush=True)
    print(f"X1 closed-form vs full BFS d=21..30 ({n} cases): fails={fails}")
    fx1 = fails
    # X2: mu3 containment d=2..40
    fails = 0
    n = 0
    for d in range(2, 41):
        for r in range(0, 2 * d):
            k = (d - r) % (2 * d)
            s0 = r
            vals = sorted(set([0] + p1_vals(d, k) + list(w2_vals(d, k))))
            gap3 = vals[2]
            new3, _ = bfs_depth3(d, s0, gap3 - 1, maxdepth=3)
            n += 1
            if new3 != 0:
                fails += 1
                print(f"X2 FAIL d={d} k={k} gap3={gap3}: {new3}")
    print(f"X2 mu3 containment d=2..40 ({n} cases): fails={fails}")
    fx2 = fails
    # X3: mu3 closed-list vs K2256 formula, d=2..60
    fails = 0
    n = 0
    for d in range(2, 61):
        for r in range(0, 2 * d):
            k = (d - r) % (2 * d)
            vals = sorted(set([0] + p1_vals(d, k) + list(w2_vals(d, k))))
            gap3 = vals[2]
            k2256 = min(v for v in [p1_2(d, k), r_formula(d, k)] if v is not None)
            n += 1
            if gap3 != k2256:
                fails += 1
                if fails <= 10:
                    print(f"X3 FAIL d={d} k={k}: list={gap3} K2256={k2256}")
    print(f"X3 mu3 list-vs-K2256 d=2..60 ({n} cases): fails={fails}")
    fx3 = fails
    # X4: simplified vs generator d=2..200
    fails = 0
    n = 0
    for d in range(2, 201):
        for r in range(0, 2 * d):
            k = (d - r) % (2 * d)
            gap, _ = mu4_cf(d, k)
            n += 1
            if gap != simplified(d, k):
                fails += 1
                if fails <= 10:
                    print(f"X4 FAIL d={d} k={k}")
    print(f"X4 simplified vs generator d=2..200 ({n} cases): fails={fails}")
    fx4 = fails
    # X5: mu4 containment d=41..100
    fails = 0
    n = 0
    for d in range(41, 101):
        for r in range(0, 2 * d):
            k = (d - r) % (2 * d)
            s0 = r
            gap, _ = mu4_cf(d, k)
            new3, _ = bfs_depth3(d, s0, gap - 1, maxdepth=3)
            n += 1
            if new3 != 0:
                fails += 1
                print(f"X5 FAIL d={d} k={k} gap={gap}: {new3}")
        if d % 20 == 0:
            print(f"X5 d={d} done ({time.time()-t0:.0f}s)", flush=True)
    print(f"X5 mu4 containment d=41..100 ({n} cases): fails={fails}")
    fx5 = fails
    # table d=2..40
    rows = []
    for d in range(2, 41):
        for r in range(0, 2 * d):
            k = (d - r) % (2 * d)
            s0 = r
            gap, vals = mu4_cf(d, k)
            W = tuple(candidate(d, s0))
            mu1 = norm_of(W)
            # witness count + min depth at gap (depth<=2)
            wit = 0
            dep = None
            for X, inc in exchanges_of(W):
                if inc == gap:
                    wit += 1
                    dep = 1
            seen1 = {X for X, inc in exchanges_of(W) if inc > 0}
            for A, inc1 in exchanges_of(W):
                if inc1 <= 0:
                    continue
                for X, inc2 in exchanges_of(A):
                    if inc2 <= 0 or X == W or X in seen1:
                        continue
                    if inc1 + inc2 == gap:
                        wit += 1
                        dep = 2 if dep is None else dep
            rows.append(f"{d}\t{k}\t{min(k, 2*d-k)}\t{mu1}\t{vals[1]}\t{vals[2]}\t{gap}\t{wit}\t{dep}")
    with open("mu4_table.tsv", "w") as f:
        f.write("d\tk\tm\tmu1\tmu2-mu1\tmu3-mu1\tmu4-mu1\twit4\tdepth4\n")
        f.write("\n".join(rows) + "\n")
    print(f"table written: {len(rows)} rows (d=2..40)")
    total = fx1 + fx2 + fx3 + fx4 + fx5
    print(f"TOTAL fails={total} {'ALL PASS' if total == 0 else 'FAIL'} (wall {time.time()-t0:.0f}s)")

if __name__ == "__main__":
    main()
