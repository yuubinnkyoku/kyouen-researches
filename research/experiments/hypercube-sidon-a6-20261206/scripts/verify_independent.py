#!/usr/bin/env python3
"""Independent Python verifier for the a(d) Sidon/circle-4 capacity results.

Shares NO code with the JS searchers: feasibility is tested directly on pair
sums (the Sidon definition), not on difference classes.

V1: recompute a(d) for d=1..5 by exhaustive index-order B&B (max mode) and
    verify the decision claims dec(a(d)+1) -> no witness for d=3,4,5.
V2: direct pair-sum verification of the published witnesses
    (d=5 K1742 witness, d=6 15-witness, d=7 24-witness, d=8 32-witness).
V3: budget bound check: a(d) <= max m with m(m-1)/2 <= (3^d-1)/2.
V6: symmetry invariance spot checks: xor-translation and coordinate
    permutation preserve the Sidon property (random trials, d=4,5,6).
V7: coverage check of the bb3 symmetry scheme on ALL maximum sets of
    d=4 and d=5: for every max Sidon set S there is a group element
    g in 2^d x S_d with 0 in g(S) and canon(minweight) in g(S).
"""
import itertools
import json
import random
import sys

def popcount(x):
    return bin(x).count("1")

def sums_key(d):
    def key(p, q):
        return tuple(((p >> i) & 1) + ((q >> i) & 1) for i in range(d))
    return key

def is_sidon(d, pts):
    """Direct check: all pair sums of distinct pairs are different."""
    seen = set()
    mk = sums_key(d)
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            k = mk(pts[i], pts[j])
            if k in seen:
                return False
            seen.add(k)
    return True

# ---------- V1: exhaustive max Sidon for small d (index-order B&B) ----------

def max_sidon(d, target=None):
    """Exhaustive B&B over subsets in index order, direct pair-sum feasibility.
    If target is None: return max size (with witness). If target is set:
    return a witness of size >= target or None."""
    N = 1 << d
    mk = sums_key(d)
    nsums = 3 ** d
    max_by_budget = 1
    while (max_by_budget + 2) * (max_by_budget + 1) // 2 <= nsums:
        max_by_budget += 1
    # simpler: recompute
    max_by_budget = 1
    while (max_by_budget + 1) * max_by_budget // 2 <= nsums:
        max_by_budget += 1
    max_by_budget -= 1

    used = set()
    S = []
    best = [0, None]
    nodes = [0]

    def feasible_add(p):
        for s in S:
            if mk(p, s) in used:
                return False
        return True

    def dfs(min_idx):
        nodes[0] += 1
        if target is not None:
            if len(S) >= target:
                return S[:]
            if len(S) + (N - min_idx - 1) < target:
                return None
            if min(max_by_budget, len(S) + (N - min_idx - 1)) < target:
                return None
        else:
            if len(S) > best[0]:
                best[0] = len(S)
                best[1] = S[:]
            if len(S) + (N - min_idx - 1) <= best[0]:
                return None
        for p in range(min_idx + 1, N):
            if not feasible_add(p):
                continue
            ks = [mk(p, s) for s in S]
            used.update(ks)
            S.append(p)
            r = dfs(p)
            if r is not None:
                return r
            S.pop()
            used.difference_update(ks)
        return None

    if target is not None:
        r = dfs(-1)
        return r, nodes[0]
    dfs(-1)
    return best, nodes[0]

# ---------- V7: enumerate all maximum Sidon sets of {0,1}^d ----------

def all_max_sets(d, size):
    """All Sidon subsets of {0,1}^d of the given size (no symmetry reduction)."""
    N = 1 << d
    mk = sums_key(d)
    used = set()
    S = []
    out = []

    def dfs(min_idx):
        if len(S) == size:
            out.append(S[:])
            return
        if len(S) + (N - min_idx - 1) < size:
            return
        for p in range(min_idx + 1, N):
            ok = True
            for s in S:
                if mk(p, s) in used:
                    ok = False
                    break
            if not ok:
                continue
            ks = [mk(p, s) for s in S]
            used.update(ks)
            S.append(p)
            dfs(p)
            S.pop()
            used.difference_update(ks)

    dfs(-1)
    return out

def covered_by_bb3_scheme(d, S):
    """Exists g in 2^d x S_d with 0 in g(S) and canon(minweight(g(S)-{0})) in g(S)?
    xor part: pick v in S so that 0 in S xor v. permutation part: try all S_d."""
    Sset = set(S)
    for v in S:
        Sp = [x ^ v for x in S if x != v]
        if not Sp:
            continue
        w = min(popcount(x) for x in Sp)
        canon = (1 << w) - 1
        if canon in Sp:
            return True, v, w
    return False, None, None

# ---------- main ----------

def main():
    results = {}

    # V1: a(d) for d=1..5 and dec claims
    v1 = {}
    known = {1: 2, 2: 3, 3: 5, 4: 7, 5: 12}
    for d in range(1, 6):
        (bs, wit), nodes = max_sidon(d)
        dec = None
        if d >= 3:
            r, _ = max_sidon(d, target=known[d] + 1)
            dec = (r is None)
        v1[f"d{d}"] = {
            "maxSize": bs,
            "witness": wit,
            "nodes": nodes,
            "matchesKnown": bs == known[d],
            "dec_plus1_no_witness": dec,
        }
        assert bs == known[d], f"V1 FAIL d={d}: got {bs}, expected {known[d]}"
        if dec is not None:
            assert dec, f"V1 FAIL d={d}: dec({known[d]+1}) found a witness?!"
    results["V1_max_and_dec_d1_5"] = v1

    # V2: witnesses
    witnesses = {
        "d5_K1742": (5, [0, 1, 6, 10, 13, 15, 19, 20, 23, 25, 26, 28]),
        "d6_15": (6, [0, 1, 2, 5, 10, 21, 27, 28, 39, 42, 44, 48, 51, 54, 57]),
        "d7_24": (7, [1, 7, 9, 10, 20, 23, 32, 46, 47, 49, 51, 56, 67, 70, 82, 84, 88, 93, 97, 102, 109, 117, 123, 127]),
        "d8_32": (8, None),  # filled from file below if present
    }
    try:
        with open("/home/user/kwork/sidon6/output/sa_d8_51.json") as f:
            j = json.load(f)
        witnesses["d8_32"] = (8, j["witness"])
    except Exception as e:
        print("d8 witness file:", e)
    v2 = {}
    for name, (d, pts) in witnesses.items():
        ok = is_sidon(d, pts)
        n_pairs = len(pts) * (len(pts) - 1) // 2
        v2[name] = {"d": d, "size": len(pts), "sidon": ok, "pairs": n_pairs}
        assert ok, f"V2 FAIL {name}"
    results["V2_witnesses"] = v2

    # V3: budget bounds
    v3 = {}
    for d, val in [(6, 15), (7, 24), (8, 32)]:
        ncls = (3 ** d - 1) // 2
        m = 1
        while (m + 1) * m // 2 <= ncls:
            m += 1
        v3[f"d{d}"] = {"value_or_lb": val, "budgetBound": m, "consistent": val <= m}
        assert val <= m
    results["V3_budget_bounds"] = v3

    # V6: symmetry invariance spot checks
    rng = random.Random(20261206)
    v6 = {}
    for d in [4, 5, 6]:
        N = 1 << d
        mk = sums_key(d)
        trials = 0
        fails = 0
        for _ in range(300):
            order = list(range(N))
            rng.shuffle(order)
            S = []
            used = set()
            for p in order:
                if all(mk(p, s) not in used for s in S):
                    for s in S:
                        used.add(mk(p, s))
                    S.append(p)
            if len(S) < 5:
                continue
            trials += 1
            v = rng.randrange(N)
            Sx = [x ^ v for x in S]
            if not is_sidon(d, Sx):
                fails += 1
            perm = list(range(d))
            rng.shuffle(perm)
            Sp = [sum(((x >> i) & 1) << perm[i] for i in range(d)) for x in S]
            if not is_sidon(d, Sp):
                fails += 1
        v6[f"d{d}"] = {"trials": trials, "fails": fails}
        assert fails == 0
    results["V6_symmetry_invariance"] = v6

    # V7: coverage of the bb3 scheme on all max sets of d=4 and d=5
    v7 = {}
    for d, size in [(4, 7), (5, 12)]:
        sets = all_max_sets(d, size)
        bad = 0
        for S in sets:
            cov, _, _ = covered_by_bb3_scheme(d, S)
            if not cov:
                bad += 1
        v7[f"d{d}"] = {"maxSets": len(sets), "uncovered": bad}
        assert bad == 0, f"V7 FAIL d={d}: {bad} uncovered max sets"
    results["V7_bb3_coverage_all_max_sets"] = v7

    results["ALL_PASS"] = True
    print(json.dumps(results, indent=1))

if __name__ == "__main__":
    main()
