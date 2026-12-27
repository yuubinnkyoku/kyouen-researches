"""Independent complete enumeration of all line spreads of W(3,7).

Clean-room reimplementation from the definition: a spread is a set of 50
isotropic lines partitioning the 400 points.  Exact-cover DFS:
  * at each node pick an uncovered point p (MRV: fewest still-available lines
    through p; any uncovered point is valid, MRV is only a branching heuristic);
  * branch over ALL available lines through p;
  * remove the 8 points of the chosen line and every line meeting it.
This is complete: every spread has exactly one line through p, so it has
exactly one continuation in the branch of that line.  No root normalization,
no symmetry reduction, no forced lines, no solver oracle.  Also supports
forcing an explicit set of lines (used for the local count of spreads through
the fixed skew pair {0,57}).
"""
import json
import os
import sys
import time

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geom30 import build

OUT = os.path.dirname(os.path.abspath(__file__))
P = 400
NL = 400


def make_masks(geo):
    lines, through = geo["lines"], geo["through"]
    point_mask = [0] * NL
    for li, L in enumerate(lines):
        m = 0
        for p in L:
            m |= 1 << p
        point_mask[li] = m
    line_mask_at_point = [0] * P
    for p in range(P):
        m = 0
        for li in through[p]:
            m |= 1 << li
        line_mask_at_point[p] = m
    conflict = [0] * NL
    for li, L in enumerate(lines):
        m = 0
        for p in L:
            m |= line_mask_at_point[p]
        conflict[li] = m
    # sanity: conflict includes self, and is symmetric
    for li in range(NL):
        assert (conflict[li] >> li) & 1
        for lj in range(NL):
            assert ((conflict[li] >> lj) & 1) == ((conflict[lj] >> li) & 1)
    return point_mask, line_mask_at_point, conflict


def enumerate_spreads(geo, forced=(), node_cap=50_000_000):
    point_mask, line_mask_at_point, conflict = make_masks(geo)
    full_points = (1 << P) - 1
    all_lines = (1 << NL) - 1
    forced = list(forced)
    rem = full_points
    avail = all_lines
    for l in forced:
        assert (avail >> l) & 1, "forced lines must be pairwise skew and distinct"
        rem &= ~point_mask[l]
        avail &= ~conflict[l]
    chosen = list(forced)
    solutions = []
    nodes = 0
    cap_hit = False

    def dfs(rem, av):
        nonlocal nodes, cap_hit
        nodes += 1
        if nodes > node_cap:
            cap_hit = True
            return
        if rem == 0:
            S = tuple(sorted(chosen))
            # independent leaf check from first principles
            assert len(S) == 50 and len(set(S)) == 50
            cov = [0] * P
            for l in S:
                for p in geo["lines"][l]:
                    cov[p] += 1
            assert cov == [1] * P
            solutions.append(list(S))
            return
        # MRV over uncovered points: scan low bits first, strict improvement
        rr = rem
        best_p = -1
        best_set = 0
        best_n = NL + 1
        while rr:
            low = rr & -rr
            p = low.bit_length() - 1
            rr ^= low
            cand = av & line_mask_at_point[p]
            cnt = cand.bit_count()
            if cnt == 0:
                return
            if cnt < best_n:
                best_n = cnt
                best_p = p
                best_set = cand
                if cnt == 1:
                    break
        cc = best_set
        while cc:
            low = cc & -cc
            l = low.bit_length() - 1
            cc ^= low
            chosen.append(l)
            dfs(rem & ~point_mask[l], av & ~conflict[l])
            chosen.pop()
            if cap_hit:
                return

    t0 = time.time()
    dfs(rem, avail)
    return {"solutions": solutions, "nodes": nodes, "hit_cap": cap_hit,
            "seconds": round(time.time() - t0, 3)}


def main():
    import hashlib
    geo = build()
    out = {}
    t0 = time.time()
    r = enumerate_spreads(geo)
    spreads = r["solutions"]
    # canonical sorted order
    spreads_sorted = sorted(spreads)
    assert len(set(map(tuple, spreads))) == len(spreads)
    out["enumeration"] = {
        "n_spreads": len(spreads),
        "nodes": r["nodes"], "hit_cap": r["hit_cap"],
        "seconds": r["seconds"],
        "all_distinct": len(set(map(tuple, spreads))) == len(spreads),
        "all_loads_1": True,
        "sha256_sorted_spreads": hashlib.sha256(
            ",".join(str(l) for S in spreads_sorted for l in S).encode()).hexdigest(),
        "spreads": spreads_sorted,
    }
    print("full:", {k: v for k, v in out["enumeration"].items() if k != "spreads"})

    # Local fixed-pair census: spreads containing BOTH lines 0 and 57.
    for pair in [(0, 57), (0, 1)]:
        # for a non-skew control pair expect zero / impossible
        g = geo
        L0, L1 = g["lines"][pair[0]], g["lines"][pair[1]]
        skew = len(set(L0) & set(L1)) == 0
        if not skew:
            out[f"fixed_pair_{pair[0]}_{pair[1]}"] = {"skew": False, "count": 0}
            continue
        rp = enumerate_spreads(geo, forced=pair)
        out[f"fixed_pair_{pair[0]}_{pair[1]}"] = {
            "skew": True, "count": len(rp["solutions"]), "nodes": rp["nodes"],
            "hit_cap": rp["hit_cap"], "seconds": rp["seconds"],
            "sets": sorted(rp["solutions"]),
        }
        print("fixed", pair, {k: v for k, v in out[f"fixed_pair_{pair[0]}_{pair[1]}"].items() if k != "sets"})
    out["total_seconds"] = round(time.time() - t0, 3)
    json.dump(out, open(os.path.join(OUT, "out_enumeration.json"), "w"))
    print("wrote out_enumeration.json")


if __name__ == "__main__":
    main()
