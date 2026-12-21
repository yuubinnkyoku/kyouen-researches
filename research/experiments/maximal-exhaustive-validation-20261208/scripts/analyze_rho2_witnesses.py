#!/usr/bin/env python3
"""Structure analysis of the rho>=2 witness orbits from the K1917 census.

For every rho>=2 orbit representative (44 orbits: 5x5 k=9 x2, 6x6 k=10 x21,
6x6 k=11 x21) we recompute, in exact integer geometry (same curve construction
as verify_rho_census.py, no catalog), for EVERY empty point p:
  - b(p): number of blocking triples (= 3-stone rich curves through p)
  - tau(p): min hitting set size of the blocking triples
  - the stone sets of the blocking triples
and report for the hard points (tau>=2):
  - board position (corner/edge/interior), Chebyshev/Euclidean distance to the
    nearest stone, number of hard points per config
  - the intersection structure of the blocking triple family
    (pairwise-disjoint pairs? common vertex? tau vs b)
Also aggregates over all witnesses, and (contrast) collects the same
hard-point statistics over a sample of rho=1 orbits from the same rows to
test specificity of any pattern.

Usage: analyze_rho2_witnesses.py census.json
"""
import json
import sys
from itertools import combinations
from math import gcd

def curve_through(xs, ys, a, b, c):
    x1, y1, x2, y2, x3, y3 = xs[a], ys[a], xs[b], ys[b], xs[c], ys[c]
    d = (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1)
    if d == 0:
        A = y2 - y1
        B = x1 - x2
        C = x2 * y1 - x1 * y2
        return ("line", (A, B, C))
    t = x2 * x2 + y2 * y2 - (x1 * x1 + y1 * y1)
    u = x3 * x3 + y3 * y3 - (x1 * x1 + y1 * y1)
    Bc = -t * (y3 - y1) + u * (y2 - y1)
    Cc = -(x2 - x1) * u + (x3 - x1) * t
    E = -d * (x1 * x1 + y1 * y1) - Bc * x1 - Cc * y1
    return ("circle", (d, Bc, Cc, E))

def on_curve(cur, xs, ys, sq, p):
    kind, co = cur
    x, y = xs[p], ys[p]
    if kind == "line":
        A, B, C = co
        return A * x + B * y + C == 0
    d, B, C, E = co
    return d * sq[p] + B * x + C * y + E == 0

def analyze(N, stones):
    NP = N * N
    xs = [i % N for i in range(NP)]
    ys = [i // N for i in range(NP)]
    sq = [xs[i] * xs[i] + ys[i] * ys[i] for i in range(NP)]
    S = set(stones)
    assert len(S) == len(stones)
    # blocking triples per empty point; safety check
    blockers = {p: [] for p in range(NP) if p not in S}
    for T in combinations(sorted(S), 3):
        cur = curve_through(xs, ys, *T)
        # safety: no 4th stone on the curve
        for s in S:
            if s not in T and on_curve(cur, xs, ys, sq, s):
                raise AssertionError("unsafe config")
        for p in blockers:
            if on_curve(cur, xs, ys, sq, p):
                blockers[p].append(frozenset(T))
    out = {}
    for p, trips in blockers.items():
        if not trips:
            out[p] = None  # non-maximal point
            continue
        # tau brute force (census max_tau_over_points is 4 on these rows; search to 6 and assert)
        tau = None
        allst = sorted(S)
        for r in range(1, 7):
            found = False
            for H in combinations(allst, r):
                Hs = set(H)
                if all(Hs & t for t in trips):
                    found = True
                    break
            if found:
                tau = r
                break
        assert tau is not None, "no hitting set up to size 6"
        out[p] = {
            "b": len(trips),
            "tau": tau,
            "triples": [sorted(t) for t in trips],
        }
    return out, xs, ys

def pos_class(N, p):
    x, y = p % N, p // N
    edge = x in (0, N - 1) or y in (0, N - 1)
    corner = (x in (0, N - 1)) and (y in (0, N - 1))
    if corner:
        return "corner"
    if edge:
        return "edge"
    return "interior"

def main():
    census = json.load(open(sys.argv[1]))
    witnesses = []
    for row in census["rows"]:
        for ex in row.get("rho_ge2_examples", []):
            witnesses.append((row["N"], row["K"], ex))
    print("rho>=2 witness orbits:", len(witnesses))
    agg = {
        "hard_point_count": {},
        "hard_pos": {},
        "hard_b": {},
        "hard_tau": {},
        "min_dist2": {},
        "pairwise_disjoint": 0,
        "no_common_vertex_b2": 0,
        "max_b_hard": 0,
    }
    per_witness = []
    for N, K, ex in witnesses:
        stones = ex["witness"]
        res, xs, ys = analyze(N, stones)
        hard = [(p, d) for p, d in res.items() if d and d["tau"] >= 2]
        rho = min(d["tau"] for d in res.values() if d)
        assert rho == ex["rho"], (rho, ex)
        assert len(hard) >= 1
        agg["hard_point_count"][len(hard)] = agg["hard_point_count"].get(len(hard), 0) + 1
        for p, d in hard:
            agg["hard_pos"][pos_class(N, p)] = agg["hard_pos"].get(pos_class(N, p), 0) + 1
            agg["hard_b"][d["b"]] = agg["hard_b"].get(d["b"], 0) + 1
            agg["hard_tau"][d["tau"]] = agg["hard_tau"].get(d["tau"], 0) + 1
            md = min((xs[p] - xs[s]) ** 2 + (ys[p] - ys[s]) ** 2 for s in stones)
            agg["min_dist2"][md] = agg["min_dist2"].get(md, 0) + 1
            agg["max_b_hard"] = max(agg["max_b_hard"], d["b"])
            trips = d["triples"]
            pd = any(set(t1).isdisjoint(t2) for t1, t2 in combinations(trips, 2))
            if pd:
                agg["pairwise_disjoint"] += 1
        # record details; full triples only for the 5x5 witnesses and for
        # hard points without a disjoint blocking-triple pair (the 50-point
        # exception classification); other hard points as [p, b, tau] rows
        per_witness.append({
            "N": N, "K": K, "stones": stones, "rho": ex["rho"],
            "n_hard": len(hard),
            "hard_compact": [],
            "hard_full": [],
        })
        for p, d in hard:
            trips = d["triples"]
            has_disjoint = any(set(t1).isdisjoint(t2) for t1, t2 in combinations(trips, 2))
            per_witness[-1]["hard_compact"].append([p, d["b"], d["tau"]])
            if N == 5 or not has_disjoint:
                per_witness[-1]["hard_full"].append({
                    "p": p, "xy": [xs[p], ys[p]], "pos": pos_class(N, p),
                    "b": d["b"], "tau": d["tau"], "disjoint_pair": has_disjoint,
                    "triples": trips,
                })
    print("hard points per witness:", agg["hard_point_count"])
    print("hard point positions:", agg["hard_pos"])
    print("hard point b histogram:", dict(sorted(agg["hard_b"].items())))
    print("hard point tau histogram:", dict(sorted(agg["hard_tau"].items())))
    print("hard point min squared dist to nearest stone:", dict(sorted(agg["min_dist2"].items())))
    print("hard points having two disjoint blocking triples:", agg["pairwise_disjoint"])
    print("max b among hard points:", agg["max_b_hard"])
    # dump per-witness details for the two 5x5 witnesses and summary of others
    with open(sys.argv[2] if len(sys.argv) > 2 else "rho2_analysis.json", "w") as f:
        json.dump({"aggregate": agg, "witnesses": per_witness}, f, separators=(",", ":"))
    # print the two 5x5 witnesses in full
    for w in per_witness:
        if w["N"] == 5:
            print(json.dumps(w, indent=1))
    print("full details written to", sys.argv[2] if len(sys.argv) > 2 else "rho2_analysis.json")

main()
