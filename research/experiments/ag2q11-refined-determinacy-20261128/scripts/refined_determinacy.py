#!/usr/bin/env python3
"""Refined-determinacy analysis for AG(2,q) s=2 cone DP (q = 9, 11). v2 (memory-lean).

Same semantics as v1 but profiles are accumulated in flat u32 arrays keyed by
cone position index, avoiding per-submask dict storage.

Usage: refined_determinacy.py <q> <F0,F1,F2> <out.json>
"""
import sys, json, os
from array import array
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_boards import gf_new


def build(q):
    add, mul = gf_new(q)
    n = q * q
    pts = [(x, y) for x in range(q) for y in range(q)]

    if q == 9:
        def sub(a, b):
            negb = ((3 - b // 3) % 3) * 3 + (3 - b % 3) % 3
            return add(a, negb)
    else:
        def sub(a, b):
            return add(a, (-b) % q)

    pl = [[0] * n for _ in range(n)]
    for i in range(n):
        x1, y1 = pts[i]
        for j in range(i + 1, n):
            x2, y2 = pts[j]
            dx = sub(x2, x1)
            dy = sub(y2, y1)
            m = 0
            for t in range(q):
                m |= 1 << (add(mul(t, dx), x1) * q + add(mul(t, dy), y1))
            m &= ~((1 << i) | (1 << j))
            pl[i][j] = pl[j][i] = m
    return q, n, pts, pl


def run(q, F, outpath):
    q, n, pts, pl = build(q)
    F = sorted(F)
    assert len(F) == 3 and len(set(F)) == 3
    assert not (pl[F[0]][F[1]] >> F[2]) & 1, "F is collinear"
    Fmask = 0
    for p in F:
        Fmask |= 1 << p
    FULL = (1 << n) - 1

    memo = {}  # mask -> (G, Mmask, maximal, childG tuple)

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
            res = (0, 1 << L, True, ())
        else:
            gs = set()
            child_g = []
            Mm = 0
            c = cand
            while c:
                lb = c & -c
                c ^= lb
                g, m, _, _ = solve(mask | lb)
                gs.add(g)
                child_g.append(g)
                Mm |= m
            g = 0
            while g in gs:
                g += 1
            res = (g, Mm, False, tuple(sorted(child_g)))
        memo[mask] = res
        return res

    solve(Fmask)

    masks = list(memo.keys())
    idx = {m: i for i, m in enumerate(masks)}
    npos = len(masks)
    maximal = [m for m in masks if memo[m][2]]
    msizes = defaultdict(int)
    work = 0
    for m in maximal:
        t = m.bit_count()
        msizes[t] += 1
        work += 1 << t
    assert all(t < 16 for t in msizes), "profile slot overflow"

    # profile accumulation: flat array npos x 16 u32
    prof = array("I", bytes(4 * 16 * npos))
    Fmask_l = Fmask
    for m in maximal:
        t = m.bit_count()
        slot = t
        sub = m
        while True:
            if sub & Fmask_l == Fmask_l:
                i = idx.get(sub)
                if i is not None:
                    prof[i * 16 + slot] += 1
            if sub == 0:
                break
            sub = (sub - 1) & m

    sig_key_G = defaultdict(lambda: defaultdict(int))
    profM_key_G = defaultdict(lambda: defaultdict(int))
    prof_key_G = defaultdict(lambda: defaultdict(int))
    child_key_G = defaultdict(lambda: defaultdict(int))
    bykey = defaultdict(list)
    for i, m in enumerate(masks):
        g, Mm, maxi, childg = memo[m]
        k = m.bit_count()
        Ms = ".".join(str(t) for t in range(n + 1) if Mm >> t & 1)
        pr = ".".join(f"{t}:{prof[i*16+t]}" for t in range(16) if prof[i * 16 + t])
        sig_key_G[f"{k}|{Ms}"][g] += 1
        profM_key_G[f"{k}|{Ms}|{pr}"][g] += 1
        prof_key_G[f"{k}|{pr}"][g] += 1
        child_key_G[f"{k}|{Ms}|{','.join(map(str, childg))}"][g] += 1
        bykey[f"{k}|{Ms}|{pr}"].append((g, m))

    def mixed(d):
        return sorted(k2 for k2, v in d.items() if len(v) > 1)

    wit = {}
    for key, lst in bykey.items():
        gs = set(g for g, _ in lst)
        if len(gs) > 1:
            lst.sort()
            wit[key] = {
                "g_values": sorted(gs),
                "example_masks": [hex(m) for g, m in lst[:8]],
                "positions": len(lst),
            }

    out = {
        "impl": "py-refined2",
        "q": q,
        "F": F,
        "cone_size": npos,
        "maximal_counts": {str(t): c for t, c in sorted(msizes.items())},
        "submask_work": work,
        "max_g": max(v[0] for v in memo.values()),
        "mixed_kM": mixed(sig_key_G),
        "mixed_kM_profile": mixed(profM_key_G),
        "mixed_kprofile_only": mixed(prof_key_G),
        "mixed_kM_childG": mixed(child_key_G),
        "counts": {
            "kM": len(sig_key_G),
            "kM_profile": len(profM_key_G),
            "kprofile": len(prof_key_G),
            "kM_childG": len(child_key_G),
        },
        "witnesses_kM_profile": wit,
    }
    with open(outpath, "w") as f:
        json.dump(out, f, sort_keys=True, indent=1)
    print(json.dumps({k: out[k] for k in
        ("q", "cone_size", "maximal_counts", "max_g", "mixed_kM",
         "mixed_kM_profile", "mixed_kprofile_only", "mixed_kM_childG", "counts")},
        sort_keys=True))


if __name__ == "__main__":
    q = int(sys.argv[1])
    F = list(map(int, sys.argv[2].split(",")))
    run(q, F, sys.argv[3])
