#!/usr/bin/env python3
"""Shallow (depth-0 line-secant) invariant determinacy for AG(2,q) s=2 cone DP.

Keys tested (all game-independent):
  E: (k, M(S), secant_hist(S))                    [depth-0 line invariant]
  F: (k, secant_hist(S))                          [no M]
  G: (k, M(S), secant_hist, childM multiset)      [depth-2 with secant hist]
  H: (k, M(S), secant_hist, profile)              [depth-1 with secant hist]

secant_hist(S)[j] = number of affine lines meeting S in exactly j points.
childM multiset = sorted list of M(S+p) over addable p.
profile(S)[t]    = number of cone-internal maximal positions of size t containing S.

Also reports, for every mixed E-class, the multiset of child G values per
g-group (game-dependent mechanism diagnostic).

Usage: shallow_determinacy.py <q> <F0,F1,F2> <out.json>
"""
import sys, json, os
from collections import defaultdict
from array import array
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

    # affine line masks for secant histograms
    line_masks = set()
    for i in range(n):
        for j in range(i + 1, n):
            if (pl[i][j] >> i) & 1 or (pl[i][j] >> j) & 1:
                continue
            line_masks.add(pl[i][j] | (1 << i) | (1 << j))
    line_masks = sorted(line_masks)
    assert len(line_masks) == q * (q + 1), (q, len(line_masks))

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

    masks = sorted(memo.keys())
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

    def sechist(mask):
        h = []
        for lm in line_masks:
            j = (mask & lm).bit_count()
            if j:
                h.append(j)
        hist = [0] * (n + 1)
        for j in h:
            hist[j] += 1
        return hist

    def Ms_of(Mm):
        return ".".join(str(t) for t in range(n + 1) if Mm >> t & 1)

    keys = {"kM": defaultdict(lambda: defaultdict(int)),
            "E_kM_sechist": defaultdict(lambda: defaultdict(int)),
            "F_k_sechist": defaultdict(lambda: defaultdict(int)),
            "G_kM_sechist_childM": defaultdict(lambda: defaultdict(int)),
            "H_kM_sechist_profile": defaultdict(lambda: defaultdict(int)),
            "I_kM_childProfile": defaultdict(lambda: defaultdict(int)),
            "J_kM_childM_childProfile": defaultdict(lambda: defaultdict(int))}
    # per mixed E-class: g -> childG multiset distribution
    mech = defaultdict(lambda: defaultdict(lambda: defaultdict(int)))
    witnesses = defaultdict(dict)

    for i, m in enumerate(masks):
        g, Mm, maxi, childg = memo[m]
        k = m.bit_count()
        Ms = Ms_of(Mm)
        hist = sechist(m)
        hs = ".".join(f"{j}:{hist[j]}" for j in range(n + 1) if hist[j])
        chs = children_of(m)
        # canonical multisets (sorted string lists: label-independent)
        childM_ms = sorted(Ms_of(memo[cm][1]) for cm in chs)
        childMs_s = ",".join(childM_ms)
        def profstr(cm):
            ci = idx[cm]
            return ".".join(f"{t}:{prof[ci*16+t]}" for t in range(16) if prof[ci * 16 + t])
        childprof_ms = sorted(profstr(cm) for cm in chs)
        childMP_ms = sorted(f"{Ms_of(memo[cm][1])};{profstr(cm)}" for cm in chs)
        pr = ".".join(f"{t}:{prof[i*16+t]}" for t in range(16) if prof[i * 16 + t])
        keys["kM"][f"{k}|{Ms}"][g] += 1
        keys["E_kM_sechist"][f"{k}|{Ms}|{hs}"][g] += 1
        keys["F_k_sechist"][f"{k}|{hs}"][g] += 1
        keys["G_kM_sechist_childM"][f"{k}|{Ms}|{hs}|{childMs_s}"][g] += 1
        keys["H_kM_sechist_profile"][f"{k}|{Ms}|{hs}|{pr}"][g] += 1
        keys["I_kM_childProfile"][f"{k}|{Ms}|{','.join(childprof_ms)}"][g] += 1
        keys["J_kM_childM_childProfile"][f"{k}|{Ms}|{','.join(childMP_ms)}"][g] += 1
        ekey = f"{k}|{Ms}|{hs}"
        mech[ekey][g][",".join(map(str, childg))] += 1
        witnesses[ekey].setdefault(str(g), hex(m))

    out = {"impl": "py-shallow2", "q": q, "F": F, "cone_size": npos,
           "maximal_counts": {str(t): c for t, c in sorted(msizes.items())},
           "submask_work": work, "max_g": max(v[0] for v in memo.values()),
           "lines": len(line_masks)}
    res = {}
    for name, d in keys.items():
        mixed = {k2: {str(g): c for g, c in sorted(v.items())}
                 for k2, v in d.items() if len(v) > 1}
        n_mixed_pos = sum(sum(v.values()) for v in d.values() if len(v) > 1)
        res[name] = {"classes": len(d), "mixed_classes": len(mixed),
                     "mixed_positions": n_mixed_pos, "mixed_detail": mixed}
    # secant-histogram-is-a-function-of-(k,M) check
    out["sechist_fn_of_kM"] = (res["kM"]["classes"] == res["E_kM_sechist"]["classes"])
    out["max_g"] = max(v[0] for v in memo.values())
    out["results"] = res
    # mechanism detail for E-mixed classes only (bounded output)
    mech_out = {}
    for name in ("E_kM_sechist",):
        for k2, v in keys[name].items():
            if len(v) > 1:
                mech_out[k2] = {str(g): {"childG_multisets": sorted(
                    {m2: c for m2, c in mech[k2][g].items()}.items())}
                    for g in mech[k2]}
                mech_out[k2]["witness"] = witnesses[k2]
    out["mechanism_E_mixed"] = mech_out
    with open(outpath, "w") as f:
        json.dump(out, f, sort_keys=True, indent=1)
    print(json.dumps({k: {kk: v[kk] for kk in ("classes", "mixed_classes",
        "mixed_positions")} for k, v in res.items()}, sort_keys=True))


if __name__ == "__main__":
    q = int(sys.argv[1])
    F = list(map(int, sys.argv[2].split(",")))
    run(q, F, sys.argv[3])
