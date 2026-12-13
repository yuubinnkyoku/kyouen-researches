#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extend the merged mu-index beyond mu_35 (cap raised to 16m).

For m in SAMPLES: census BFS at cap = 16m, merged true spectrum =
pool (E) u model (M) u G/G2/H families (F). Checks:
  X1': census extras beyond pool+model are all family values.
  X2': family non-pool values in (mu14, cap] are all observed (no phantoms).
Then extract merged mu_j for j >= 15, fit affine closed forms per index
across m, report stability and tag attribution.
"""
import sys

sys.path.insert(0, ".")
from s0_minnorm_theorem import candidate, norm_of
from d2m_deep_model import model_values
from d2m_deep_census import census
from family_coverage import family_values

SAMPLES = [33, 40, 50, 58, 64, 100]


def merged_index(m, cap_mult=16):
    cap = cap_mult * m
    W, values, cap, wit, discharged, nstates = census(m, cap)
    vals, M, E = model_values(m, cap=cap)
    F = family_values(m, cap)
    # X1': extras (census beyond pool+model) subset of family
    extras = sorted(v for v in values if v not in E and v not in M)
    unexplained = [v for v in extras if v not in F]
    # X2': family non-pool values in (mu14, cap] all observed
    mu14 = 10 * m - 40
    fam_expected = sorted(v for v in F if mu14 < v <= cap and v not in E)
    fam_missing = [v for v in fam_expected if v not in values]
    # merged sorted nonzero values
    merged = sorted(v for v in values if v > 0)
    return {
        "m": m, "cap": cap, "nstates": nstates, "merged": merged,
        "extras": extras, "unexplained": unexplained,
        "fam_missing": fam_missing, "E": E, "M": M, "F": F,
    }


def tag_of(m, v, E, M, F):
    tags = []
    if v in M:
        tags.append("model:" + "/".join(M[v]))
    if v in F:
        tags.append("fam:" + "/".join(F[v][:3]))
    if not tags:
        tags.append("pool")
    return ",".join(tags)


def main():
    results = {}
    for m in SAMPLES:
        r = merged_index(m)
        results[m] = r
        print(f"m={m}: cap={r['cap']} nstates={r['nstates']} merged_len={len(r['merged'])} "
              f"unexplained={len(r['unexplained'])} fam_missing={len(r['fam_missing'])}")
        if r["unexplained"]:
            print("   UNEXPLAINED:", r["unexplained"][:10])
        if r["fam_missing"]:
            print("   FAM MISSING:", r["fam_missing"][:10])

    # merged mu-index table for j >= 15
    base = results[SAMPLES[0]]
    n = min(len(r["merged"]) for r in results.values())
    print("\n== merged mu-index (j >= 15), affine fit across m")
    print("j | values at m=33..100 | fit a*m+b | stable | tags (m=100)")
    stable_from = 15
    rows = []
    for j in range(15, n + 1):
        vals = [results[m]["merged"][j - 1] for m in SAMPLES]
        # affine fit from first two, verify on all
        a = vals[0] - vals[1]  # m=33 -> 40 diff is 7m? no: fit on (33, vals[0]), (40, vals[1])
        a = (vals[1] - vals[0]) / (40 - 33)
        b = vals[0] - a * 33
        ok = all(abs(v - (a * m + b)) < 1e-9 for v, m in zip(vals, SAMPLES))
        if ok and abs(a - round(a)) < 1e-9 and abs(b - round(b)) < 1e-9:
            fit = f"{round(a)}m{'+' if b >= 0 else ''}{round(b) if b else ''}"
        else:
            fit = "NON-AFFINE"
        m100 = 100
        v100 = results[100]["merged"][j - 1]
        tg = tag_of(100, v100, results[100]["E"], results[100]["M"], results[100]["F"])
        rows.append((j, vals, fit, ok, tg))
        print(f"mu_{j} | {vals} | {fit} | {ok} | {tg}")
    return results, rows


if __name__ == "__main__":
    main()
