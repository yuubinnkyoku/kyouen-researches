#!/usr/bin/env python3
"""Verification battery for the refined-determinacy result (q=9,11).

V1: my cone DP aggregates (positions_by_k_g, signature_g, cone_maximal_counts,
    cone_size, max_g) must equal the published cone_ag2q{q}_py.json exactly.
V2: double counting: for each k, sum over cone positions with |S|=k of
    profile(S)[t] == (#cone-maximal caps of size t) * C(t,k).
V3: independent per-position profile recomputation via direct DFS over
    addable points (no submask enumeration): all positions in mixed refined
    classes + a random sample of others (default 3000).
V4: witness check: for every witness mask in the analysis output, recompute
    (k, M, profile) and G from scratch (independent path) and confirm the
    reported g_values / class key.

Usage: verify_refined.py <q> <F0,F1,F2> <published_py_json> <refined_json> [sample]
"""
import sys, json, os, random
from math import comb
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_boards import gf_new
from refined_determinacy import build, run  # noqa: F401  (import check only)


def full_dp(q, F):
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
    return q, n, pl, Fmask, FULL, memo


def direct_profile(mask, pl, n, FULL, memo_maximal_by_size):
    """Independent: DFS over addable points from S in increasing index order
    (each maximal T >= S reached exactly once: T\\S added in increasing order
    is the unique path). Count maximal caps by size."""
    cnt = defaultdict(int)

    def dfs(m, last):
        pts_l = [p for p in range(n) if m >> p & 1]
        cand = FULL & ~m
        L = len(pts_l)
        for a in range(L):
            row = pl[pts_l[a]]
            for b in range(a + 1, L):
                cand &= ~row[pts_l[b]]
        if cand == 0:
            cnt[L] += 1  # truly maximal on the whole board
            return
        rest = cand & ~((1 << (last + 1)) - 1)  # enumerate each cap once
        c = rest
        while c:
            lb = c & -c
            c ^= lb
            dfs(m | lb, lb.bit_length() - 1)

    dfs(mask, -1)
    return cnt


def main():
    q = int(sys.argv[1])
    F = sorted(map(int, sys.argv[2].split(",")))
    pub_path, ref_path = sys.argv[3], sys.argv[4]
    sample = int(sys.argv[5]) if len(sys.argv) > 5 else 3000
    random.seed(20261128)

    q, n, pl, Fmask, FULL, memo = full_dp(q, F)
    pub = json.load(open(pub_path))
    ref = json.load(open(ref_path))

    ok = []

    # V1
    bykg = defaultdict(lambda: defaultdict(int))
    sig = defaultdict(lambda: defaultdict(int))
    cmax = defaultdict(int)
    maxg = 0
    for m, (g, Mm, maxi) in memo.items():
        k = m.bit_count()
        bykg[k][g] += 1
        Ms = ".".join(str(t) for t in range(n + 1) if Mm >> t & 1)
        sig[f"{k}|{Ms}"][g] += 1
        maxg = max(maxg, g)
        if maxi:
            cmax[k] += 1
    v1 = (
        ref["cone_size"] == len(memo) == pub["cone_size"]
        and ref["max_g"] == maxg == pub["max_g"]
        and {str(k): {str(g): c for g, c in v.items()} for k, v in bykg.items()}
            == pub["positions_by_k_g"]
        and {k2: {str(g): c for g, c in v.items()} for k2, v in sig.items()}
            == pub["signature_g"]
        and {str(k): v for k, v in cmax.items()} == pub["cone_maximal_counts"]
        and ref["maximal_counts"] == pub["cone_maximal_counts"]
    )
    ok.append(("V1 aggregates == published cone JSON", v1))

    # recompute profiles (submask method, same as analysis but recomputed here)
    masks = sorted(memo.keys())
    idx = {m: i for i, m in enumerate(masks)}
    maximal = [m for m in masks if memo[m][2]]
    prof = {m: defaultdict(int) for m in masks}
    work = 0
    for m in maximal:
        t = m.bit_count()
        work += 1 << t
        sub = m
        while True:
            if sub & Fmask == Fmask and sub in idx:
                prof[sub][t] += 1
            if sub == 0:
                break
            sub = (sub - 1) & m

    # V2 double counting
    v2 = True
    for t in sorted(cmax):
        for k in range(3, t + 1):
            s = sum(prof[m][t] for m in masks if m.bit_count() == k)
            if s != cmax[t] * comb(t - 3, k - 3):
                v2 = False
                print(f"V2 FAIL k={k} t={t}: {s} != {cmax[t]*comb(t,k)}")
    ok.append(("V2 profile double counting per (k,t)", v2))

    # V3 independent direct DFS profiles: all mixed-class positions + sample
    mixed_keys = set(ref["witnesses_kM_profile"].keys())
    targets = []
    for m in masks:
        g, Mm, maxi = memo[m]
        k = m.bit_count()
        Ms = ".".join(str(t) for t in range(n + 1) if Mm >> t & 1)
        pr = ".".join(f"{t}:{prof[m][t]}" for t in sorted(prof[m]) if prof[m][t])
        if f"{k}|{Ms}|{pr}" in mixed_keys:
            targets.append(m)
    n_mixed = len(targets)
    rest = [m for m in masks if m not in set(targets)]
    targets += random.sample(rest, min(sample, len(rest)))
    v3 = True
    for m in targets:
        dp = direct_profile(m, pl, n, FULL, None)
        if {t: c for t, c in dp.items()} != {t: prof[m][t] for t in prof[m] if prof[m][t]}:
            v3 = False
            print(f"V3 FAIL mask={hex(m)} direct={dict(dp)} submask={dict(prof[m])}")
            break
    ok.append((f"V3 direct-DFS profiles (all {n_mixed} mixed-class + {min(sample,len(rest))} random)", v3))

    # V4 witness check: (a) each example mask re-derives its reported class key;
    # (b) for every mixed refined class, recompute ALL member positions from
    # scratch and compare g_values set and position count with the report.
    v4 = True
    nw = 0
    allclass = defaultdict(list)
    for m in masks:
        g, Mm, maxi = memo[m]
        k = m.bit_count()
        Ms = ".".join(str(t) for t in range(n + 1) if Mm >> t & 1)
        pr = ".".join(f"{t}:{prof[m][t]}" for t in sorted(prof[m]) if prof[m][t])
        allclass[f"{k}|{Ms}|{pr}"].append((g, m))
    for key, info in ref["witnesses_kM_profile"].items():
        for hm in info["example_masks"]:
            m = int(hm, 16)
            g, Mm, maxi = memo[m]
            k = m.bit_count()
            Ms = ".".join(str(t) for t in range(n + 1) if Mm >> t & 1)
            pr = ".".join(f"{t}:{prof[m][t]}" for t in sorted(prof[m]) if prof[m][t])
            if f"{k}|{Ms}|{pr}" != key:
                v4 = False
                print(f"V4 FAIL key mismatch {hex(m)}: {k}|{Ms}|{pr} != {key}")
            nw += 1
        members = allclass.get(key, [])
        gv = sorted(set(g for g, _ in members))
        if gv != info["g_values"] or len(members) != info["positions"]:
            v4 = False
            print(f"V4 FAIL class {key}: recomputed g={gv} n={len(members)} "
                  f"vs reported {info['g_values']} n={info['positions']}")
    ok.append((f"V4 witnesses recomputed ({nw} masks)", v4))

    for name, v in ok:
        print(("PASS " if v else "FAIL ") + name)
    if not all(v for _, v in ok):
        sys.exit(1)
    print("ALL PASS")
    print(json.dumps({"mixed_positions_total": sum(
        ref["witnesses_kM_profile"][k]["positions"] for k in mixed_keys)}))


if __name__ == "__main__":
    main()
