#!/usr/bin/env python3
"""FRONTIER-ARITH probe (census + closed-form conjectures, NOT universal).

Extends K8439 FRONTIER-CENSUS: first-k frontier values for targeted (j, v)
up to k = 160, testing two closed-form conjectures:
  CONJ-FRONT1: k_frontier(j, 1) = ceil(13j/3) + 1   for j >= 5
  CONJ-FRONT3: k_frontier(j, 3) = ceil((33j + 29)/2) for j >= 1
Targets: v=1 j in [1,30], v=2 j in [1,20], v=3 j in [1,8], v=4 j in [1,4].
Deterministic integer arithmetic."""
import json
import sys
import time
from math import comb, ceil, floor

KLO, KHI = 10, 160
TARGETS = {1: 30, 2: 20, 3: 8, 4: 4}  # v -> j_max

def prodr(xs):
    r = 1
    for x in xs: r *= x
    return r

def NumL_a(a, t, v):
    N = t * (v + 1); tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6

def diff(k, t0, a, v):
    return sum((-1) ** (k - j) * comb(k, j) * NumL_a(a, t0 + j, v)
               for j in range(k + 1))

def main():
    t0 = time.time()
    table = {}
    n_cells = 0
    for v, jmax in TARGETS.items():
        for j in range(1, jmax + 1):
            found = None
            for k in range(KLO, KHI + 1):
                n_cells += 1
                if diff(k, 0, k + j, v) < 0:
                    found = k
                    break
            table[f"({j},{v})"] = found  # None = not negative up to KHI

    # conjecture checks
    conj1 = {}
    for j in range(5, 31):
        pred = ceil(13 * j / 3) + 1
        got = table[f"({j},1)"]
        conj1[str(j)] = {"predicted": pred, "observed": got,
                         "match": got == pred}
    conj3 = {}
    for j in range(1, 9):
        pred = ceil((33 * j + 29) / 2)
        got = table[f"({j},3)"]
        conj3[str(j)] = {"predicted": pred, "observed": got,
                         "match": got == pred}

    report = {
        "theorem": "FRONTIER-ARITH",
        "kind": "census_plus_conjectures_not_universal",
        "kit": "caps-m4row-frontier-arith-20270101",
        "range": {"k_lo": KLO, "k_hi": KHI, "targets": {str(v): jm for v, jm in TARGETS.items()}},
        "table": table,
        "conj_front1": conj1,
        "conj_front3": conj3,
        "conj1_matches": sum(1 for e in conj1.values() if e["match"]),
        "conj1_total": len(conj1),
        "conj3_matches": sum(1 for e in conj3.values() if e["match"]),
        "conj3_total": len(conj3),
        "cells_computed": n_cells,
        "seconds": round(time.time() - t0, 3),
    }
    out = sys.argv[1] if len(sys.argv) > 1 else "output/arith_results.json"
    with open(out, "w") as f:
        json.dump(report, f, sort_keys=True, indent=1)
    print(json.dumps({k: report[k] for k in
                      ["theorem", "cells_computed", "conj1_matches", "conj1_total",
                       "conj3_matches", "conj3_total", "seconds"]}, sort_keys=True))

if __name__ == "__main__":
    main()
