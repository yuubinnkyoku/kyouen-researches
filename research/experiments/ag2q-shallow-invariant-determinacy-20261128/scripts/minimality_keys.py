#!/usr/bin/env python3
"""Minimality analysis of the new depth-2 child-profile key I.

Keys (all game-independent, canonical sorted multisets/sets):
  K1: (k, multiset{profile(S+p)})                  [I without M]
  K2: (M(S), multiset{profile(S+p)})               [I without k]
  K3: multiset{profile(S+p)} alone
  K4: (k, M(S), SET{profile(S+p)})                 [multiplicity dropped]
  K5: (k, M(S), multiset{(M(S+p), profile(S+p))})  [== J, control]

Usage: minimality_keys.py <q> <F0,F1,F2> <out.json>
"""
import sys, json, os
from collections import defaultdict
from array import array
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shallow_determinacy import build


def run(q, F, outpath):
    q, n, pts, pl = build(q)
    F = sorted(F)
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
    maximal = [m for m in masks if memo[m][2]]
    prof = array("I", bytes(4 * 16 * len(masks)))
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

    def Ms_of(Mm):
        return ".".join(str(t) for t in range(n + 1) if Mm >> t & 1)
    def profstr(cm):
        ci = idx[cm]
        return ".".join(f"{t}:{prof[ci*16+t]}" for t in range(16) if prof[ci * 16 + t])

    keys = {k: defaultdict(lambda: defaultdict(int)) for k in
            ("K1_k_childProfile", "K2_M_childProfile", "K3_childProfile",
             "K4_kM_childProfileSet", "K5_kM_childMP")}
    for m in masks:
        g, Mm, _ = memo[m]
        k = m.bit_count()
        Ms = Ms_of(Mm)
        chs = children_of(m)
        cp = sorted(profstr(cm) for cm in chs)
        cps = sorted(set(cp))
        cmp_ = sorted(f"{Ms_of(memo[cm][1])};{profstr(cm)}" for cm in chs)
        keys["K1_k_childProfile"][f"{k}|{','.join(cp)}"][g] += 1
        keys["K2_M_childProfile"][f"{Ms}|{','.join(cp)}"][g] += 1
        keys["K3_childProfile"][",".join(cp)][g] += 1
        keys["K4_kM_childProfileSet"][f"{k}|{Ms}|{','.join(cps)}"][g] += 1
        keys["K5_kM_childMP"][f"{k}|{Ms}|{','.join(cmp_)}"][g] += 1

    out = {"impl": "py-minimal1", "q": q, "F": F, "cone_size": len(masks)}
    res = {}
    for name, d in keys.items():
        mixed = {k2: {str(g): c for g, c in sorted(v.items())}
                 for k2, v in d.items() if len(v) > 1}
        res[name] = {"classes": len(d), "mixed_classes": len(mixed),
                     "mixed_positions": sum(sum(v.values()) for v in d.values() if len(v) > 1),
                     "mixed_detail": mixed}
    out["results"] = res
    with open(outpath, "w") as f:
        json.dump(out, f, sort_keys=True, indent=1)
    print(json.dumps({k: [v["classes"], v["mixed_classes"], v["mixed_positions"]]
                      for k, v in res.items()}, sort_keys=True))


if __name__ == "__main__":
    run(int(sys.argv[1]), list(map(int, sys.argv[2].split(","))), sys.argv[3])
