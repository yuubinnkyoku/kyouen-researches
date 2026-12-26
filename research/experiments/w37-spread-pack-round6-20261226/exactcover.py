"""Independent exact-cover (Algorithm X / MRV) for line spreads of W(3,7).

Bitset DFS over the 400 points: choose the uncovered point with the fewest
available lines through it, branch on those lines, delete every line meeting
the chosen line.  Every leaf is a 50-line spread.

Modes:
  fixed : find a spread S0 from scratch, then exhaustively decide whether the
          other 350 lines (those not in S0) contain a second spread with no
          line in common with S0 (complete UNSAT search).  Note: two spreads
          can never be disjoint as point sets (both cover all 400 points);
          "disjoint spreads" always means line-disjoint here.
  all   : enumerate every spread (node-capped; prints count and pairwise
          disjoint pairs among all found spreads).
  verify_spread <json> : verify a tracked explicit spread list.
"""
import sys
sys.dont_write_bytecode = True
import json
import os
import time

from common import SCR, ROOT, load_geometry, loads, sha256_lines, P, NL


def build_masks(lines, through):
    lm = [sum(1 << p for p in L) for L in lines]
    tm = [sum(1 << li for li in through[p]) for p in range(P)]
    cm = []
    for L in lines:
        m = 0
        for p in L:
            m |= tm[p]
        cm.append(m)
    return lm, tm, cm


def search(lm, tm, cm, avail=None, collect=None, node_cap=None, want_first=False):
    if avail is None:
        avail = (1 << NL) - 1
    full = (1 << P) - 1
    chosen = []
    nodes = 0
    hit_cap = False
    first = None

    def dfs(rem, av):
        nonlocal nodes, hit_cap, first
        nodes += 1
        if node_cap is not None and nodes > node_cap:
            hit_cap = True
            return
        if rem == 0:
            s = sorted(chosen)
            if collect is not None:
                collect.append(s)
            if want_first and first is None:
                first = s
            return
        if want_first and first is not None:
            return
        # MRV: uncovered point with fewest available lines
        best_p = -1
        best_c = None
        best_n = 99
        rr = rem
        while rr:
            lb = rr & -rr
            p = lb.bit_length() - 1
            rr ^= lb
            c = av & tm[p]
            n = c.bit_count()
            if n == 0:
                return
            if n < best_n:
                best_n = n
                best_c = c
                best_p = p
                if n == 1:
                    break
        cc = best_c
        while cc:
            lb = cc & -cc
            l = lb.bit_length() - 1
            cc ^= lb
            chosen.append(l)
            dfs(rem & ~lm[l], av & ~cm[l])
            chosen.pop()
            if hit_cap:
                return
            if want_first and first is not None:
                return

    t0 = time.time()
    dfs(full, avail)
    return {"first": first, "collect": collect, "nodes": nodes,
            "hit_cap": hit_cap, "seconds": round(time.time() - t0, 3)}


def verify_spread(S, lines):
    S = sorted(S)
    assert len(S) == 50 and len(set(S)) == 50 and all(0 <= x < 400 for x in S)
    L = loads(S, lines)
    return all(v == 1 for v in L)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "fixed"
    lines, through = load_geometry(verbose=True)
    lm, tm, cm = build_masks(lines, through)
    out = {}
    if mode == "verify_spread":
        d = json.load(open(sys.argv[2]))
        # locate the tracked spread
        res = d["results"]["7"]
        S = res["spread_by_search"]["spread"]
        out["tracked_spread_is_spread_in_wplane_geometry"] = verify_spread(S, lines)
        out["tracked_spread_sha256"] = sha256_lines(S)
        out["tracked_spread_nodes_recorded"] = res["spread_by_search"]["nodes"]
        out["ilp_max_packing_recorded"] = res["ilp_max_packing"]
        out["complete_disjoint_search_recorded"] = {
            k: v for k, v in res["complete_disjoint_search_per_spread"].items()
            if k != "rows_sample"}
        out["random_pool_recorded"] = res["random_pool"]
        print(json.dumps(out, indent=1))
    elif mode == "fixed":
        r0 = search(lm, tm, cm, want_first=True)
        S0 = r0["first"]
        print("first spread:", len(S0) if S0 else None, "nodes", r0["nodes"], "sec", r0["seconds"])
        assert S0 is not None and verify_spread(S0, lines)
        out["first_spread"] = S0
        out["first_spread_sha256"] = sha256_lines(S0)
        out["first_search"] = {"nodes": r0["nodes"], "seconds": r0["seconds"]}
        # exhaustive: the 350 lines NOT in S0 (line-disjoint spreads are
        # spreads with no common line; as point sets both cover everything)
        blocked = 0
        for l in S0:
            blocked |= 1 << l
        avail = ((1 << NL) - 1) & ~blocked
        out["remaining_lines_disjoint_from_S0"] = avail.bit_count()
        r1 = search(lm, tm, cm, avail=avail, want_first=True)
        out["second_spread_disjoint_from_S0"] = r1["first"]
        out["second_spread_search_exhausted"] = (r1["first"] is None and not r1["hit_cap"])
        out["second_search_nodes"] = r1["nodes"]
        out["second_search_seconds"] = r1["seconds"]
        print("second search:", {k: out[k] for k in
              ("remaining_lines_disjoint_from_S0", "second_spread_disjoint_from_S0",
               "second_spread_search_exhausted", "second_search_nodes", "second_search_seconds")})
    elif mode == "all":
        cap = int(sys.argv[2]) if len(sys.argv) > 2 else 5_000_000
        collect = []
        r = search(lm, tm, cm, collect=collect, node_cap=cap)
        spreads = collect
        out["mode"] = "all"
        out["node_cap"] = cap
        out["hit_cap"] = r["hit_cap"]
        out["nodes"] = r["nodes"]
        out["seconds"] = r["seconds"]
        out["n_spreads_found"] = len(spreads)
        out["all_verified_spreads"] = all(verify_spread(s, lines) for s in spreads)
        out["all_sizes_50"] = all(len(s) == 50 for s in spreads)
        # all pairwise intersection sizes; disjoint pairs count
        masks = []
        sets = []
        for s in spreads:
            m = 0
            for l in s:
                m |= 1 << l
            masks.append(m)
            sets.append(set(s))
        disjoint = []
        inter_hist = {}
        for i in range(len(sets)):
            for j in range(i + 1, len(sets)):
                x = (masks[i] & masks[j]).bit_count()
                inter_hist[str(x)] = inter_hist.get(str(x), 0) + 1
                if x == 0:
                    disjoint.append([i, j])
        out["pairwise_intersection_size_histogram"] = inter_hist
        out["pairs_checked"] = len(sets) * (len(sets) - 1) // 2
        out["disjoint_pair_count"] = len(disjoint)
        out["disjoint_pairs"] = disjoint[:10]
        out["sha256_sorted_spreads"] = sha256_lines([l for s in sorted(spreads) for l in s])
        out["spreads"] = spreads
        if not r["hit_cap"]:
            out["enumeration_complete"] = True
        print({k: out[k] for k in ("nodes", "seconds", "hit_cap", "n_spreads_found",
                                   "all_verified_spreads", "pairs_checked",
                                   "pairwise_intersection_size_histogram",
                                   "disjoint_pair_count")})
    path = os.path.join(SCR, "exactcover_" + mode + ".json")
    json.dump(out, open(path, "w"), indent=1)
    print("wrote", path)


if __name__ == "__main__":
    main()
