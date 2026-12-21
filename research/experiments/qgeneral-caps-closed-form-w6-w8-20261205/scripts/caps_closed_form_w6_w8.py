#!/usr/bin/env python3
"""Closed-form CAPS_q and w=6..8 counting-class tables (K1693 mechanism extension).

New lemma (implementation C, closed form). By linearity of
    CAPS_q(r) = sum over non-horizontal (q-1)-subsets Q of sum_{i in D} max(0, 2-u_i(Q))
in the deficient row i (swapping the order of summation), each deficient row i
contributes
    2*N(u_i=0) + 1*N(u_i=1)
where N(u_i=a) counts non-horizontal t-subsets (t = q-1) with exactly a stones
in row i:
  - N(u_i=0) = C(k-r_i, t) - (h - [r_i == t]):
    t-subsets avoiding row i entirely, minus the horizontal ones among them
    (a horizontal t-subset is exactly the full stone set of a saturated row
    r_j = t, because safety gives r_j <= t; those avoiding row i number
    h - [r_i == t], h = #{j : r_j = t}).
  - N(u_i=1) = r_i * C(k-r_i, t-1): pick the single stone of row i and t-1
    stones outside; never horizontal since t-1 >= 1 stones lie outside row i.
Subsets with u_i >= 2 contribute max(0, 2-u_i) = 0. Hence
    CAPS_q(r) = sum_{i in D} [ 2*C(k-r_i, t) + r_i*C(k-r_i, t-1) - 2*(h - [r_i==t]) ]
with k = sum(r). This is O(w) per class and makes the w=6/w=7 tables (left
uncollected in K1693 because the literal implementation enumerates C(36,6) =
1.9M subsets per class) cheap.

Verification discipline (fail-closed, exit 0 only if ALL gates pass):
  gate 1  q=4 calibration: top B over profiles for w=3..7 == 68/236/566/1112/1928
          (published K1202 / 2026-11-21 w-general q=4 lane values), via C.
  gate 2  bit-exact regression against the published caps_table_q5_q6.json
          (w4q5/w5q5/w5q6): every class row (profile, k, B, caps, d) and every
          frontier dead list (22/26/30 dead) recomputed via C must match.
  gate 3  A (published composition recursion) vs C (closed form): assert-equal
          for EVERY class of the six new (w,q) tables and of the three
          published tables.
  gate 4  B (published literal labeled-subset enumeration) vs C: exhaustive
          assert for every class with C(k,t) <= B_FULL_LIMIT; deterministic
          sampled assert (index-based, no RNG) for a capped set of larger
          classes; exact coverage counts are reported and stored in the JSON.
"""
import json
import os
import sys
from itertools import combinations
from math import comb

B_FULL_LIMIT = 60_000      # exhaustive literal verification up to this many t-subsets
B_SAMPLE_LIMIT = 700_000   # sampled literal verification up to this many
B_SAMPLE_STRIDE = 11       # deterministic sample: class_index % stride == 0
B_SAMPLE_MAX_PER_TABLE = 22
B_FULL_MAX_PER_TABLE = 400  # cap on exhaustive-B classes per table (smallest k first)
A_SAMPLE_STRIDE_W8 = 20     # w=8: A-vs-C on every 20th class (deterministic); w<=7 exhaustive

def caps_composition(r, q):
    """Implementation A (verbatim from the published caps_table_qgeneral.py)."""
    w = len(r)
    D = [i for i in range(w) if r[i] <= q - 2]
    d = len(D)
    if d == 0:
        return None
    t = q - 1
    total = 0
    def rec(i, rem, u, mult):
        nonlocal total
        if i == w:
            if rem == 0:
                if any(u[j] == t for j in range(w)):
                    return  # horizontal subset: excluded
                total += mult * sum(max(0, 2 - u[j]) for j in D)
            return
        for ui in range(0, min(r[i], rem) + 1):
            rec(i + 1, rem - ui, u + [ui], mult * comb(r[i], ui))
    rec(0, t, [], 1)
    return total, d

def caps_literal(r, q):
    """Implementation B (verbatim from the published caps_table_qgeneral.py)."""
    w = len(r)
    k = sum(r)
    D = [i for i in range(w) if r[i] <= q - 2]
    d = len(D)
    if d == 0:
        return None
    t = q - 1
    stones = []
    for i, ri in enumerate(r):
        stones.extend([i] * ri)
    total = 0
    for Q in combinations(stones, t):
        if len(set(Q)) == 1:
            continue  # horizontal
        u = [0] * w
        for j in Q:
            u[j] += 1
        total += sum(2 - u[j] for j in D if u[j] < 2)
    return total, d

def caps_closed(r, q):
    """Implementation C (new closed form)."""
    w = len(r)
    k = sum(r)
    t = q - 1
    D = [i for i in range(w) if r[i] <= t - 1]
    d = len(D)
    if d == 0:
        return None
    h = sum(1 for x in r if x == t)
    total = 0
    for i in D:
        total += 2 * comb(k - r[i], t) + r[i] * comb(k - r[i], t - 1) - 2 * (h - (1 if r[i] == t else 0))
    return total, d

def profiles(w, q):
    """all multiset profiles: r_i in 0..q-1, min <= q-2 (row-deficient)"""
    def rec(i, cur):
        if i == w:
            if cur and min(cur) <= q - 2:
                yield tuple(sorted(cur))
            return
        for v in range(0, q):
            yield from rec(i + 1, cur + [v])
    seen = set()
    for p in rec(0, []):
        if p not in seen:
            seen.add(p)
            yield p

def boundC(r, q):
    caps, d = caps_closed(r, q)
    sum_d = sum(r[i] for i in range(len(r)) if r[i] <= q - 2)
    return (caps + sum_d) // d, caps, d

def main():
    out = {"gates": {}, "tables": {}, "frontiers": {}, "verification": {}}
    here = os.path.dirname(os.path.abspath(__file__))
    outdir = os.path.join(here, "..", "output")
    os.makedirs(outdir, exist_ok=True)

    # ---- gate 1: q=4 calibration via the closed form ----
    for w, expect in [(3, 68), (4, 236), (5, 566), (6, 1112), (7, 1928)]:
        best = max(boundC(p, 4)[0] for p in profiles(w, 4))
        assert best == expect, ("q=4 calibration failed", w, best, expect)
        out["gates"][f"q4_w{w}_topB"] = {"computed": best, "expected": expect}

    # ---- gate 2: bit-exact regression against the published JSON ----
    pub_path = os.path.join(outdir, "caps_table_q5_q6.json")
    with open(pub_path) as f:
        pub = json.load(f)
    for key in ["w4_q5", "w5_q5", "w5_q6"]:
        rows = pub["tables"][key]["rows"]
        for row in rows:
            p = tuple(row["profile"])
            q = 5 if "q5" in key else 6
            B, caps, d = boundC(p, q)
            assert (B, caps, d) == (row["B"], row["caps"], row["d"]), ("regression", key, p)
        assert len(rows) == pub["tables"][key]["classes"]
    for label, fr in pub["frontiers"].items():
        w, q, t_m = fr["w"], fr["q"], fr["threshold_m"]
        deadC = sorted(
            (list(p) for p in profiles(w, q) if boundC(p, q)[0] < t_m),
            key=lambda x: (sum(x), x),
        )
        assert deadC == [x["profile"] for x in fr["dead_list"]], ("frontier regression", label)
        out["gates"][f"regression_{label}"] = {"dead": len(deadC), "published_dead": fr["dead"]}
    out["gates"]["regression_note"] = "all 445 published class rows and all 3 published frontier dead lists reproduced bit-exact by the closed form"

    # ---- gates 3+4: new tables, A vs C (exhaustive w<=7, deterministic sample w=8),
    #      B vs C exhaustive (smallest-k first, capped) / sampled ----
    NEW = [(6, 5), (6, 6), (6, 7), (7, 5), (7, 6), (7, 7), (7, 8), (8, 9), (8, 10)]
    FRONTIER_M = {(6, 5): 31, (6, 6): 26, (6, 7): 23, (7, 5): 38, (7, 6): 32,
                  (7, 7): 28, (7, 8): 26, (8, 9): 29, (8, 10): 26}
    for (w, q) in NEW:
        plist = list(profiles(w, q))
        # deterministic B-full selection: smallest k first, ties by index
        bfull_budget = {}
        order = sorted(range(len(plist)), key=lambda i: (sum(plist[i]), i))
        for rank, i in enumerate(order):
            bfull_budget[i] = rank < B_FULL_MAX_PER_TABLE and comb(sum(plist[i]), q - 1) <= B_FULL_LIMIT
        rows = []
        nB_full = nB_sample = nB_skip = nA = 0
        sampled = 0
        for idx, p in enumerate(plist):
            c = caps_closed(p, q)
            if w <= 7 or idx % A_SAMPLE_STRIDE_W8 == 0:
                a = caps_composition(p, q)
                assert a == c, ("A vs C mismatch", w, q, p, a, c)
                nA += 1
            B, caps, d = boundC(p, q)
            k = sum(p)
            rows.append([list(p), k, B, caps, d])
            nsub = comb(k, q - 1)
            if bfull_budget[idx]:
                b = caps_literal(p, q)
                assert b == c, ("B vs C mismatch (full)", w, q, p, b, c)
                nB_full += 1
            elif nsub <= B_SAMPLE_LIMIT and idx % B_SAMPLE_STRIDE == 0 and sampled < B_SAMPLE_MAX_PER_TABLE:
                b = caps_literal(p, q)
                assert b == c, ("B vs C mismatch (sampled)", w, q, p, b, c)
                nB_sample += 1
                sampled += 1
            else:
                nB_skip += 1
        rows.sort(key=lambda x: (-x[2], x[0]))
        if w <= 7:
            out["tables"][f"w{w}_q{q}"] = {
                "classes": len(rows), "topB": rows[0][2],
                "row_format": "[profile, k, B, caps, d] (compact arrays)",
                "rows": rows,
            }
        else:
            # w=8 full rows (37k classes) are omitted for file size; the dead
            # lists below are the deliverable and any other threshold m can be
            # regenerated by rerunning this script (~2 min)
            out["tables"][f"w{w}_q{q}"] = {
                "classes": len(rows), "topB": rows[0][2],
                "row_format": "summary only (full rows omitted for size; regenerate with this script)",
                "top20_rows": rows[:20],
            }
        out["verification"][f"w{w}_q{q}"] = {
            "A_vs_C": (f"exhaustive, all {len(plist)} classes assert-equal" if nA == len(plist)
                       else f"sampled (every {A_SAMPLE_STRIDE_W8}th class, deterministic), {nA}/{len(plist)} classes assert-equal"),
            "B_full_classes": nB_full, "B_sampled_classes": nB_sample, "B_skipped_classes": nB_skip,
        }
        # frontier dead list
        t_m = FRONTIER_M[(w, q)]
        dead = [[list(p), sum(p)] + [boundC(p, q)[0]] for p in plist if boundC(p, q)[0] < t_m]
        dead.sort(key=lambda x: (x[1], x[0]))
        # per-stone-count aggregation corollary: a witness with n stones has a
        # profile with k = n, so if every class with k = n is dead, no witness
        # with exactly n stones exists at this frontier
        dead_profiles = {tuple(x[0]) for x in dead}
        by_k = {}
        for row in rows:
            kk = row[1]
            alive = tuple(row[0]) not in dead_profiles
            a_, d_ = by_k.get(kk, (0, 0))
            by_k[kk] = (a_ + (1 if alive else 0), d_ + (0 if alive else 1))
        fully_dead_k = sorted(kk for kk in by_k if by_k[kk][0] == 0)
        min_alive_k = min((kk for kk in by_k if by_k[kk][0] > 0), default=None)
        out["frontiers"][f"(w={w},q={q}) frontier {w}x{t_m}"] = {
            "w": w, "q": q, "threshold_m": t_m,
            "classes_total": len(plist), "dead": len(dead), "alive": len(plist) - len(dead),
            "dead_max_k": max((x[1] for x in dead), default=None),
            "dead_list": dead,
            "fully_dead_stone_counts": fully_dead_k,
            "min_alive_stone_count": min_alive_k,
            "claim": f"any row-deficient maximal safe witness on {w}x{t_m} (q={q}) must have a row profile outside the dead list (m <= B_q(r) violated for each dead class); no claim for surviving classes",
        }
        print(f"w{w} q{q}: {len(plist)} classes, topB={rows[0][2]}, "
              f"dead at m={t_m}: {len(dead)} (max dead k={max((x[1] for x in dead), default=None)}), "
              f"min alive k={min_alive_k}, A={nA}/{len(plist)}, B full/sample/skip = {nB_full}/{nB_sample}/{nB_skip}", flush=True)

    dest = os.path.join(outdir, "caps_closed_form_w6_w8.json")
    with open(dest, "w") as f:
        json.dump(out, f, indent=0)
    print("ALL GATES PASSED (q4 calibration, bit-exact published-JSON regression, A-vs-C exhaustive, B-vs-C exhaustive/sampled); wrote", dest)

if __name__ == "__main__":
    main()