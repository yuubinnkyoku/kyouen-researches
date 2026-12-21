#!/usr/bin/env python3
# analyze_mu6p2.py — structural analysis of the q=6 mu+2 level census
# (m=6..11, Sigma = mu(4,m)+2).  Reads the census stats JSONs (profile
# distribution, deficiency structure) and the solution JSONLs (D2 orbit
# statistics via orbit-stabilizer counting; cross-checked against the
# explicit orbit construction of the published analyze_mu6p1.py method for
# m=6,7,8).
#
# Deficiency position classes (rows 0,3 = outer, 1,2 = inner):
#   single-deficient profiles (exactly one row < 5): outer vs inner;
#   two-deficient profiles: both-outer / mixed / both-inner.
#
# D2 = {e, V, H, R} with V = vertical mirror (x -> m-1-x), H = horizontal
# mirror (y -> 3-y), R = VH.  Orbits have size 4 (generic) or 2 (fixed by
# exactly one non-identity symmetry) or 1 (fixed by all).  With
#   nV/nH/nR = #solutions fixed by V/H/R, nVH = #fixed by both V and H
# (=> fixed by all), orbit-stabilizer gives
#   size1 orbits  = nVH
#   size2 orbits = (nV + nH + nR - 3*nVH) / 2
#   size4 orbits = (N - nVH - 2*size2_orbits) / 4
import json, collections, sys

# cell lists per level; mu(4,m) = 12,13,14,16,16,17,17,18,19,19 (m=6..15,
# K1662 lineage), so mu+1 / mu+2 Sigma values are:
CELLS = {
    # mu+1 cells m=6..9 (m=10,11,12 are published: K1698 / mu1p2 experiment)
    "mu1": [(6, 13), (7, 14), (8, 15), (9, 17)],
    # mu+2 cells m=6..9 (m=10,11 are published: K1699 / mu1p2 experiment;
    # this host's m=10,11 runs are the second-host byte-identical replication)
    "mu2": [(6, 14), (7, 15), (8, 16), (9, 18)],
}
LEVEL = sys.argv[1] if len(sys.argv) > 1 else "mu2"
CELLS = CELLS[LEVEL]

def profile_classes(profile):
    d = [(i, profile[i]) for i in range(4) if profile[i] < 5]
    return d

def analyze_profiles():
    print("== profile / deficiency structure (from census stats JSONs) ==")
    for m, s in CELLS:
        d = json.load(open(f"output/census_m{m}_s{s}.json"))
        assert d["total"]["unknown"] == 0
        N = d["total"]["solutions"]
        cnt = collections.Counter()
        outer_def = inner_def = 0
        single_outer = single_inner = 0
        two_bothouter = two_mixed = two_bothinner = 0
        multi3 = multi4 = 0
        for a in d["arrangements"]:
            p = a["profile"]
            cnt[",".join(map(str, p))] = a["solutions"]
            dd = profile_classes(p)
            if any(i in (0, 3) for i, _ in dd):
                outer_def += a["solutions"]
            if any(i in (1, 2) for i, _ in dd):
                inner_def += a["solutions"]
            if len(dd) == 1:
                if dd[0][0] in (0, 3): single_outer += a["solutions"]
                else: single_inner += a["solutions"]
            elif len(dd) == 2:
                out = sum(1 for i, _ in dd if i in (0, 3))
                if out == 2: two_bothouter += a["solutions"]
                elif out == 1: two_mixed += a["solutions"]
                else: two_bothinner += a["solutions"]
            elif len(dd) == 3:
                multi3 += a["solutions"]
            elif len(dd) == 4:
                multi4 += a["solutions"]
        print(f"m={m} Sigma={s}: N={N} profiles={dict(sorted(cnt.items()))}")
        print(f"  deficiency: single outer/inner = {single_outer}/{single_inner},"
              f" two both-outer/mixed/both-inner = {two_bothouter}/{two_mixed}/{two_bothinner},"
              f" 3-deficient = {multi3}, 4-deficient = {multi4}")
        print(f"  any-outer-deficient = {outer_def}, any-inner-deficient = {inner_def}")

def norm(m, S):
    return tuple(tuple(sorted(x for (x, y) in S if y == yy)) for yy in range(4))

def d2_stats(m, s, explicit=False):
    nV = nH = nR = nVH = 0
    N = 0
    orbits = collections.Counter()
    seen = set()
    with open(f"output/census_m{m}_s{s}.jsonl") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            w = json.loads(line)
            S = frozenset((x, y) for y, row in enumerate(w["rows"]) for x in row)
            N += 1
            v = frozenset((m - 1 - x, y) for (x, y) in S)
            h = frozenset((x, 3 - y) for (x, y) in S)
            r = frozenset((m - 1 - x, 3 - y) for (x, y) in S)
            fv, fh, fr = v == S, h == S, r == S
            nV += fv; nH += fh; nR += fr
            if fv and fh: nVH += 1
            if explicit:
                key = norm(m, S)
                if key not in seen:
                    o = {norm(m, T) for T in (S, v, h, r)}
                    seen |= o
                    orbits[len(o)] += 1
    size2 = (nV + nH + nR - 3 * nVH) // 2
    size4 = (N - nVH - 2 * size2) // 4
    out = {"m": m, "sigma": s, "N": N, "fixedV": nV, "fixedH": nH,
           "fixedR": nR, "fixedAll": nVH,
           "orbits_size1": nVH, "orbits_size2": size2, "orbits_size4": size4,
           "orbit_sum_check": nVH + 2 * size2 + 4 * size4 == N}
    if explicit:
        out["explicit_orbits"] = dict(orbits)
        out["explicit_match"] = (orbits.get(1, 0) == nVH and
                                 orbits.get(2, 0) == size2 and
                                 orbits.get(4, 0) == size4)
    return out

def main():
    analyze_profiles()
    print("\n== D2 orbit statistics (orbit-stabilizer counting) ==")
    results = []
    for m, s in CELLS:
        explicit = m <= 8
        r = d2_stats(m, s, explicit=explicit)
        results.append(r)
        print(json.dumps(r))
    with open(f"output/d2_orbit_stats_{LEVEL}.json", "w") as f:
        json.dump({"level": LEVEL, "cells": [list(c) for c in CELLS], "results": results}, f, indent=1)
        f.write("\n")
    bad = [r for r in results if not r["orbit_sum_check"] or
           (r.get("explicit_match") is False)]
    print("\nD2 ANALYSIS:", "PASS" if not bad else f"FAIL {bad}")

if __name__ == "__main__":
    main()
