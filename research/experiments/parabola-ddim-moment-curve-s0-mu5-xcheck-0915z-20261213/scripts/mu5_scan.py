#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""mu5 complete computation via depth-4 capped BFS.

By K2258's containment hierarchy theorem (proved, universal):
- mu_j witness lies in P_1 u ... u P_{j-1} (depth <= j-1), reached by a
  norm-monotone increasing outward chain from W1.
- Hence BFS with maxdepth=4 and norm cap C >= mu5 collects ALL sets with
  norm <= C at depth <= 4, including witnesses of mu_1..mu_5.
- The 5th smallest distinct norm in that closure is the TRUE mu5
  (universal, not just finite check), PROVIDED cap >= mu5.

Self-verification: re-run with cap = mu5gap exactly; the 5th distinct must
be unchanged (completeness below the cap).

Emits mu5_data.json: {d, k, m, mu1, g2, g3, g4, g5, depth5 (min depth of a
mu5 witness), from2 (True if 5th distinct of depth<=2 closed list == g5)}.
"""
import json, time
from s0_minnorm_theorem import candidate, norm_of
from mu4_closed import mu4_cf, p1_vals, w2_vals
from mu4_final_check import bfs_depth3

def fifth_gap(d, s0, cap, maxdepth=4):
    _, seen = bfs_depth3(d, s0, cap, maxdepth=maxdepth)
    mu1 = norm_of(tuple(candidate(d, s0)))
    norms = sorted(set(norm_of(X) for X in seen))
    if len(norms) < 5:
        return None, None
    return norms[4] - mu1, seen

def main():
    DMAX = int(__import__("sys").argv[1]) if len(__import__("sys").argv) > 1 else 12
    t0 = time.time()
    rows = []
    fails = 0
    for d in range(2, DMAX + 1):
        for r in range(0, 2 * d):
            k = (d - r) % (2 * d)
            s0 = r
            g4, _ = mu4_cf(d, k)
            cap = g4 + 4 * d + 40
            g5, seen = fifth_gap(d, s0, cap)
            if g5 is None:
                print(f"d={d} k={k}: <5 values below cap {cap}", flush=True)
                fails += 1
                continue
            # self-verification: cap exactly at mu5
            g5b, _ = fifth_gap(d, s0, g5)
            ok = (g5b == g5)
            if not ok:
                fails += 1
                print(f"SELFFAIL d={d} k={k}: g5={g5} g5b={g5b}", flush=True)
            # min depth of mu5 witness + whether depth<=2 list already has it
            mu1 = norm_of(tuple(candidate(d, s0)))
            target = mu1 + g5
            depth5 = min((dep for X, dep in seen.items() if norm_of(X) == target), default=None)
            vals2 = sorted(set([0] + p1_vals(d, k) + list(w2_vals(d, k))))
            from2 = (len(vals2) >= 5 and vals2[4] == g5)
            rows.append(dict(d=d, k=k, m=min(k, 2*d-k), mu1=mu1, g2=vals2[1] if len(vals2)>1 else None,
                             g3=vals2[2] if len(vals2)>2 else None, g4=g4, g5=g5,
                             depth5=depth5, from2=from2, selfok=ok))
        print(f"d={d} done ({time.time()-t0:.0f}s)", flush=True)
    with open("mu5_data.json", "w") as f:
        json.dump(rows, f)
    print(f"rows={len(rows)} self-fails={fails} wall {time.time()-t0:.0f}s")
    # quick pattern view: g5 - g4 by (d, m)
    print("d  m  g4  g5  g5-g4  depth5 from2")
    for row in rows:
        if row["m"] <= 8 or row["m"] == row["d"] or row["m"] == 0:
            print(f"{row['d']:2d} {row['m']:2d} {row['g4']:4d} {row['g5']:4d} {row['g5']-row['g4']:4d}  {row['depth5']}  {row['from2']}")

if __name__ == "__main__":
    main()
