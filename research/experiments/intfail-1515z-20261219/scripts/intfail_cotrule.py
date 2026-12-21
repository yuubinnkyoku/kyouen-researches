#!/usr/bin/env python3
"""intfail_cotrule.py — test the cot-proximity rule for integer failures.

Rule candidate: (k,t) integer failure (k>=3) requires a value rung R <= k with
2R*arctan(1/t) ~ m*pi, i.e. t ~ cot(m*pi/(2R)). Test discriminating power:
for each (k,t) in the census range, is there R<=k, m>=1 with
|t - cot(m*pi/(2R))| < 1/2 (t is the nearest integer)?
"""
import json, math
from fractions import Fraction

def nearest_cot_hits(t, kmax):
    """All (R, m, dist) with R <= kmax, 1 <= m <= R//2, |t - cot(m*pi/(2R))| <= 0.5."""
    hits = []
    for R in range(2, kmax + 1):
        for m in range(1, R // 2 + 1):
            ang = math.pi * m / (2 * R)
            c = 1.0 / math.tan(ang)
            d = abs(c - t)
            if d <= 0.5:
                hits.append((R, m, c, d))
    return hits

def main():
    d = json.load(open("outputs/census.json"))
    KMAX = d["KMAX"]; TMAX = d["TMAX"]
    fail_by_k = {int(k): set(v) for k, v in d["fail_by_k"].items() if int(k) >= 3}
    # cross-tab: for each (k,t), k>=3: fail? has cot-hit (R<=k)?
    tab = {"fail_hit": 0, "fail_nohit": 0, "nofail_hit": 0, "nofail_nohit": 0}
    nohit_fails = []
    hit_nofails = []
    for k in range(3, KMAX + 1):
        fk = fail_by_k.get(k, set())
        for t in range(2, TMAX + 1):
            hits = nearest_cot_hits(t, k)
            has = len(hits) > 0
            f = t in fk
            if f and has: tab["fail_hit"] += 1
            elif f and not has:
                tab["fail_nohit"] += 1; nohit_fails.append((k, t))
            elif (not f) and has:
                tab["nofail_hit"] += 1; hit_nofails.append((k, t, len(hits)))
            else: tab["nofail_nohit"] += 1
    print("cross-tab (k=3..%d, t=2..%d): %s" % (KMAX, TMAX, tab))
    print("failures WITHOUT cot-hit:", nohit_fails)
    print("non-failures WITH cot-hit: %d (sample %s)" % (tab["nofail_hit"], hit_nofails[:20]))
    # for each failure, the hit list
    print()
    for k in sorted(fail_by_k):
        for t in sorted(fail_by_k[k]):
            hits = nearest_cot_hits(t, k)
            hs = "; ".join("R=%d m=%d cot=%.4f d=%.4f" % h for h in hits[:6])
            print("k=%d t=%d : %s" % (k, t, hs))

if __name__ == "__main__":
    main()
