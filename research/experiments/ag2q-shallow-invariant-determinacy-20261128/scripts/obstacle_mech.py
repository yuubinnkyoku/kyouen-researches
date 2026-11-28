#!/usr/bin/env python3
"""Mechanism drill-down: within the q=11 B-mixed class 5|8.9.10.12 (90 cone
positions, G in {1,2}), report the child-profile multiset statistics per
g-group: how the 39 children's profiles differ between G=1 and G=2 members.

Usage: obstacle_mech.py <out.json>
"""
import sys, json, os
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shallow_determinacy import build

def main(outpath):
    q = 11
    F = [0, 1, 11]
    q, n, pts, pl = build(q)
    Fmask = 0
    for p in F:
        Fmask |= 1 << p
    FULL = (1 << n) - 1
    memo = {}

    def solve(mask):
        r = memo.get(mask)
        if r is not None:
            return r
        pts_l = [p for p in range(n) if mask >> p & 1]
        cand = FULL & ~mask
        L = len(pts_l)
        for a in range(L):
            row = pl[pts_l[a]]
            for b in range(a + 1, L):
                cand &= ~row[pts_l[b]]
        if cand == 0:
            res = (0, 1 << L, True)
        else:
            gs = set()
            Mm = 0
            c = cand
            while c:
                lb = c & -c
                c ^= lb
                g, m, _, = solve(mask | lb)
                gs.add(g)
                Mm |= m
            g = 0
            while g in gs:
                g += 1
            res = (g, Mm, False)
        memo[mask] = res
        return res

    solve(Fmask)
    masks = sorted(memo.keys())
    idx = {m: i for i, m in enumerate(masks)}
    maximal = [m for m in masks if memo[m][2]]
    prof = {}
    from array import array
    pa = array("I", bytes(4 * 16 * len(masks)))
    for m in maximal:
        t = m.bit_count()
        sub = m
        while True:
            if sub & Fmask == Fmask:
                i = idx.get(sub)
                if i is not None:
                    pa[i * 16 + t] += 1
            if sub == 0:
                break
            sub = (sub - 1) & m
    def profstr(m):
        i = idx[m]
        return ".".join(f"{t}:{pa[i*16+t]}" for t in range(16) if pa[i * 16 + t])
    def Ms_of(Mm):
        return ".".join(str(t) for t in range(n + 1) if Mm >> t & 1)
    def children_of(mask):
        pts_l = [p for p in range(n) if mask >> p & 1]
        cand = FULL & ~mask
        L = len(pts_l)
        for a in range(L):
            row = pl[pts_l[a]]
            for b in range(a + 1, L):
                cand &= ~row[pts_l[b]]
        out = []
        c = cand
        while c:
            lb = c & -c
            c ^= lb
            out.append(mask | lb)
        return out

    groups = defaultdict(list)
    for m in masks:
        g, Mm, _ = memo[m]
        if m.bit_count() == 5 and Ms_of(Mm) == "8.9.10.12":
            groups[g].append(m)
    out = {"q": q, "F": F, "class": "5|8.9.10.12",
           "counts": {str(g): len(v) for g, v in groups.items()}}
    detail = {}
    for g, ms in groups.items():
        # child profile multiset stats
        childprof_stats = defaultdict(int)
        child_g_of_profile = defaultdict(lambda: defaultdict(int))
        for m in ms:
            chs = children_of(m)
            cps = sorted(profstr(cm) for cm in chs)
            childprof_stats[",".join(cps)] += 1
            for cm in chs:
                child_g_of_profile[profstr(cm)][memo[cm][0]] += 1
        # per-child aggregated: which profile entries distinguish the groups
        agg = defaultdict(lambda: defaultdict(int))
        for m in ms:
            for cm in children_of(m):
                agg[profstr(cm)][memo[cm][0]] += 0  # placeholder
        # distribution of children's G per group
        childGdist = defaultdict(int)
        for m in ms:
            for cm in children_of(m):
                childGdist[memo[cm][0]] += 1
        detail[str(g)] = {
            "positions": len(ms),
            "distinct_childprofile_multisets": len(childprof_stats),
            "top_childprofile_multisets": sorted(childprof_stats.items(),
                                                 key=lambda kv: -kv[1])[:3],
            "children_G_histogram": dict(sorted(childGdist.items())),
        }
    # cross-group child profile -> G table (which child profiles appear in which group)
    cross = defaultdict(lambda: defaultdict(int))
    for g, ms in groups.items():
        for m in ms:
            for cm in children_of(m):
                cross[profstr(cm)][str(g)] += 1
    # separating profiles: child profiles that appear only with one group
    sep = {p: d for p, d in cross.items() if len(d) == 1}
    detail["child_profiles_total"] = len(cross)
    detail["child_profiles_separating"] = len(sep)
    detail["separating_profiles"] = sorted(sep.items())[:20]
    detail["child_profile_g_support"] = {p: dict(d) for p, d in
        sorted(cross.items())}
    out["detail"] = detail
    with open(outpath, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print(json.dumps({"counts": out["counts"],
        "child_profiles_total": len(cross),
        "separating": len(sep)}, sort_keys=True))

if __name__ == "__main__":
    main(sys.argv[1])
