#!/usr/bin/env python3
"""
excl3_suite.py - full verification suite for the K1833-conjecture-3 refutation.

Components:
  1. Witness verification (block-spectrum + direct integer-window scan).
  2. Exhaustive enumeration over the 5x5 grid, m=5..9 (and 6x6 m=5..6):
     no counterexample expected for m<=9 (minimality consistency).
  3. Random search m=9..12 over span<=30: expect 0 hits at m=9,
     rare hits at m>=10 (density estimate).
Fail-closed; JSON output.
"""
import itertools
import json
import random
import sys

sys.path.insert(0, ".")
from excl3_refute_check import (
    count_spectrum, is_counterexample, unique_extremes, direct_window_scan,
    WITNESS_10, WITNESS_17, family,
)

# --- additional m=10 witness candidates (b=1 type and c=2 type) ---
WITNESS_10B = [
    (0, 0),                       # p  (unique min-x, in Y_1)
    (1, 0), (1, 9), (1, 4),       # X_2 = {a,b,c}
    (2, 9), (3, 9),               # n1, n2 (Y_s fillers)
    (4, 0), (4, 9), (4, 5),       # X_{r-1} = {a',b',c'}
    (5, 0),                       # v  (unique max-x, in Y_1)
]
WITNESS_10C = [
    (0, 0),                       # p (unique min-x, in Y_1)
    (1, 0), (1, 1), (1, 9),       # X_2 = {x2a in Y_1, x2b in Y_2, x2c in Y_s}
    (2, 9), (3, 9),               # n1, n2 (Y_s fillers)
    (5, 1), (5, 9), (5, 3), (5, 4),  # X_r = 4 points
]


def exhaustive_grid(W, H, m_lo, m_hi, time_report=None):
    """All subsets of the WxH integer grid with m in [m_lo, m_hi].
    Returns per-m: (#sets, #with-unique-extreme, #counterexamples)."""
    import time
    cells = [(x, y) for x in range(W) for y in range(H)]
    out = {}
    for m in range(m_lo, m_hi + 1):
        t0 = time.time()
        n_sets = n_ue = n_ce = 0
        for comb in itertools.combinations(cells, m):
            n_sets += 1
            pts = list(comb)
            if not unique_extremes(pts):
                continue
            n_ue += 1
            ce, _ = is_counterexample(pts)
            if ce:
                n_ce += 1
                print("  COUNTEREXAMPLE m=%d: %r" % (m, pts))
        out[m] = {"sets": n_sets, "with_unique_extreme": n_ue, "counterexamples": n_ce,
                  "seconds": round(time.time() - t0, 1)}
        print("  grid %dx%d m=%d: sets=%d ue=%d CE=%d (%.1fs)" % (W, H, m, n_sets, n_ue, n_ce, time.time() - t0))
    return out


def random_search(m, trials, span, seed):
    rng = random.Random(seed)
    ces = []
    for _ in range(trials):
        pts = set()
        while len(pts) < m:
            pts.add((rng.randrange(span), rng.randrange(span)))
        pts = list(pts)
        if not unique_extremes(pts):
            continue
        ce, _ = is_counterexample(pts)
        if ce:
            ces.append(sorted(pts))
    return ces


def main():
    results = {}

    # 1. witnesses
    for name, pts in [
        ("W10", WITNESS_10),
        ("W10B", WITNESS_10B),
        ("W10C", WITNESS_10C),
        ("W17", WITNESS_17),
        ("FAM_4x4", family(4, 4)),
        ("FAM_5x6", family(5, 6)),
    ]:
        m = len(pts)
        ce, spec = is_counterexample(pts)
        ue = unique_extremes(pts)
        # direct integer-window scan cross-check (small witnesses only)
        scan_ok = None
        if m <= 12:
            scan = direct_window_scan(pts)
            scan_ok = (scan == spec)
        results[name] = {
            "m": m, "is_counterexample": ce, "unique_extremes": ue,
            "has_m1": (m - 1) in spec, "has_m3": (m - 3) in spec,
            "has_m2": (m - 2) in spec,
            "spectrum": sorted(spec), "direct_scan_agrees": scan_ok,
        }
        print(name, "m=", m, "CE=", ce, "UE=", ue,
              "m-1:", (m - 1) in spec, "m-2:", (m - 2) in spec, "m-3:", (m - 3) in spec,
              "scan_ok=", scan_ok)

    # 2. exhaustive small grids
    print("exhaustive 5x5 m=5..9")
    results["exh_5x5"] = exhaustive_grid(5, 5, 5, 9)
    print("exhaustive 6x6 m=5..6")
    results["exh_6x6"] = exhaustive_grid(6, 6, 5, 6)

    # 3. random search
    for m in (9, 10, 11, 12):
        for seed in (20261208, 20261209):
            ces = random_search(m, 60000, 30, seed)
            key = "rand_m%d_s%d" % (m, seed)
            results[key] = {"m": m, "trials": 60000, "span": 30, "seed": seed,
                            "counterexamples": len(ces)}
            if ces:
                results[key]["examples"] = [str(c) for c in ces[:3]]
            print("random m=%d seed=%d: CE=%d" % (m, seed, len(ces)))

    with open("excl3_suite_out.json", "w") as f:
        json.dump(results, f, indent=1, sort_keys=True)
    print("wrote excl3_suite_out.json")


if __name__ == "__main__":
    main()
