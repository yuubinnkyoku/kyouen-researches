#!/usr/bin/env python3
"""Witness extraction for mixed/branching signatures.

q=11: for each mixed signature (k,M) with multiple Grundy values, find one
witness position per G value (cone positions over the base triangle).
q=9: for the single mixed signature 5|7.8.9, count the maximal-cap-size
profile of every position, per G value (branch characterization), plus
witnesses.

Usage: witnesses.py <q> <out.json>
"""
import sys, json, os
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cone_analysis import build, mex

def run(q, outpath):
    q, n, pts, pl = build(q)
    F = [0, 1, q]
    Fmask = (1 << 0) | (1 << 1) | (1 << q)  # bits 0,1,q
    FULL = (1 << n) - 1
    memo = {}
    # mask -> (G, Mmask, maximal)
    stack = [Fmask]
    def solve(mask):
        r = memo.get(mask)
        if r is not None:
            return r
        pts_l = [p for p in range(n) if mask >> p & 1]
        cand = FULL & ~mask
        for a in range(len(pts_l)):
            row = pl[pts_l[a]]
            for b in range(a + 1, len(pts_l)):
                cand &= ~row[pts_l[b]]
        if cand == 0:
            res = (0, 1 << len(pts_l), True)
        else:
            gs = set()
            Mm = 0
            c = cand
            while c:
                lb = c & -c
                c ^= lb
                g, m, _ = solve(mask | lb)
                gs.add(g)
                Mm |= m
            res = (mex(gs), Mm, False)
        memo[mask] = res
        return res
    solve(Fmask)

    # maximal-cap-size profile of a position: DFS over all maximal extensions
    def max_profile(mask):
        pts_l = [p for p in range(n) if mask >> p & 1]
        cand = FULL & ~mask
        for a in range(len(pts_l)):
            row = pl[pts_l[a]]
            for b in range(a + 1, len(pts_l)):
                cand &= ~row[pts_l[b]]
        if cand == 0:
            return {len(pts_l): 1}
        prof = defaultdict(int)
        c = cand
        while c:
            lb = c & -c
            c ^= lb
            for t, cnt in max_profile(mask | lb).items():
                prof[t] += cnt
        return prof

    wit = defaultdict(lambda: defaultdict(list))  # "k|M" -> G -> [points]
    q9_profiles = defaultdict(lambda: defaultdict(int))  # G -> profile(str) -> count
    for mask, (g, Mm, _) in memo.items():
        k = mask.bit_count()
        Ms = tuple(t for t in range(n + 1) if Mm >> t & 1)
        key = f"{k}|{'.'.join(map(str, Ms))}"
        # collect witnesses for mixed signatures
        count_here = None
        if q == 11 and len(SIGSET11) and key in SIGSET11:
            if len(wit[key][g]) < 3:
                wit[key][g].append([p for p in range(n) if mask >> p & 1])
        if q == 9 and key == "5|7.8.9":
            prof = max_profile(mask)
            pk = "{" + ",".join(f"{t}:{prof[t]}" for t in sorted(prof)) + "}"
            q9_profiles[g][pk] += 1
            if len(wit[key][g]) < 3:
                wit[key][g].append([p for p in range(n) if mask >> p & 1])

    out = {"q": q, "F": F, "witnesses": {k: {g: v for g, v in d.items()} for k, d in wit.items()}}
    if q == 9:
        out["q9_exception_profiles"] = {g: dict(d) for g, d in q9_profiles.items()}
    if q == 11:
        # explicit pre-registered witnesses for signature 6|8.9 (G in {0,1,3})
        checks = []
        for pts_l, g_expect in [([0, 1, 11, 16, 23, 24], 0),
                                ([0, 1, 11, 15, 23, 24], 1),
                                ([0, 1, 11, 21, 23, 24], 3)]:
            m = 0
            for p in pts_l:
                m |= 1 << p
            g, Mm, _ = solve(m)
            Ms = sorted(t for t in range(n + 1) if Mm >> t & 1)
            assert Ms == [8, 9], (pts_l, Ms)
            assert g == g_expect, (pts_l, g, g_expect)
            checks.append({"points": pts_l, "G": g, "M": Ms})
        out["prereg_witness_checks"] = checks
    with open(outpath, "w") as f:
        json.dump(out, f, sort_keys=True)
    print(f"q={q}: witnesses written; keys={sorted(wit)}")
    if q == 9:
        for g, d in q9_profiles.items():
            print(f"  G={g}: {d}")

SIGSET11 = ["5|8.9.10", "5|8.9.10.12", "6|7.8.9", "6|8.9", "6|8.9.10", "6|8.9.11", "6|8.9.12"]

if __name__ == "__main__":
    run(int(sys.argv[1]), sys.argv[2])
