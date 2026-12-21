#!/usr/bin/env python3
"""Level-2 determinacy test for AG(2,q) s=2 cone DP (q = 5,7,9,11).

Keys tested (all computed from game-independent geometric data):
  A: (k, M(S), profile(S))                       [depth-1, published q9 result]
  B: (k, M(S), multiset{M(S+p) : p addable})     [depth-2, no profile]
  C: (k, M(S), profile(S), multiset{M(S+p)})     [depth-2 with profile]
  D: multiset{(k+1, M(S+p))} alone               [pure child signature multiset]

Reports, per key, the number of G-mixed classes and the cone positions lying in
them. If a key has zero mixed classes, then G is a function of that key over the
whole cone (and by AGL(2,q) triangle-transitivity, over the whole board's
triangle-containing positions).

Usage: level2_determinacy.py <q> <F0,F1,F2> <out.json>
"""
import sys, json, os
from collections import defaultdict
from array import array
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from refined_determinacy import build


def run(q, F, outpath):
    q, n, pts, pl = build(q)
    F = sorted(F)
    assert not (pl[F[0]][F[1]] >> F[2]) & 1, "F is collinear"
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
                g, m, _ = solve(mask | lb)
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
    npos = len(masks)
    maximal = [m for m in masks if memo[m][2]]
    prof = array("I", bytes(4 * 16 * npos))
    for m in maximal:
        t = m.bit_count()
        sub = m
        while True:
            if sub & Fmask == Fmask:
                i = idx.get(sub)
                if i is not None:
                    prof[i * 16 + t] += 1
            if sub == 0:
                break
            sub = (sub - 1) & m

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

    keys = {"A_kM_profile": defaultdict(lambda: defaultdict(int)),
            "B_kM_childM": defaultdict(lambda: defaultdict(int)),
            "C_kM_profile_childM": defaultdict(lambda: defaultdict(int)),
            "D_childMsig": defaultdict(lambda: defaultdict(int))}
    for i, m in enumerate(masks):
        g, Mm, maxi = memo[m]
        k = m.bit_count()
        Ms = ".".join(str(t) for t in range(n + 1) if Mm >> t & 1)
        pr = ".".join(f"{t}:{prof[i*16+t]}" for t in range(16) if prof[i * 16 + t])
        chs = children_of(m)
        childMs = sorted(memo[cm][1] for cm in chs)
        childMs_s = ",".join(
            ".".join(str(t) for t in range(n + 1) if cM >> t & 1) for cM in childMs)
        childSigs = ",".join(
            f"{ck}|{'.'.join(str(t) for t in range(n + 1) if cM >> t & 1)}"
            for ck, cM in sorted((cm.bit_count(), memo[cm][1]) for cm in chs))
        keys["A_kM_profile"][f"{k}|{Ms}|{pr}"][g] += 1
        keys["B_kM_childM"][f"{k}|{Ms}|{childMs_s}"][g] += 1
        keys["C_kM_profile_childM"][f"{k}|{Ms}|{pr}|{childMs_s}"][g] += 1
        keys["D_childMsig"][childSigs][g] += 1

    out = {"impl": "py-level2", "q": q, "F": F, "cone_size": npos,
           "max_g": max(v[0] for v in memo.values())}
    res = {}
    for name, d in keys.items():
        mixed = {k2: {str(g): c for g, c in sorted(v.items())}
                 for k2, v in d.items() if len(v) > 1}
        n_mixed_pos = sum(sum(v.values()) for v in d.values() if len(v) > 1)
        res[name] = {"classes": len(d), "mixed_classes": len(mixed),
                     "mixed_positions": n_mixed_pos, "mixed_detail": mixed}
    out["results"] = res
    with open(outpath, "w") as f:
        json.dump(out, f, sort_keys=True, indent=1)
    print(json.dumps({k: {kk: v[kk] for kk in ("classes", "mixed_classes",
        "mixed_positions")} for k, v in res.items()}, sort_keys=True))


if __name__ == "__main__":
    q = int(sys.argv[1])
    F = list(map(int, sys.argv[2].split(",")))
    run(q, F, sys.argv[3])
