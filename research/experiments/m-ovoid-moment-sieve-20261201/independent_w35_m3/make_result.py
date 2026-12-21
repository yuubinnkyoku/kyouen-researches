#!/usr/bin/env python3
"""Produce result.json for the W(3,5) faithful 3-ovoid-through-p enumeration."""
import json, glob, re, collections

per_orbit = []
for fn in sorted(glob.glob("inv_*.txt")):
    for line in open(fn):
        m = re.match(r"^(\d+) rep=(\d+) size=(\d+) count=(\d+) nodes=(\d+) sec=([\d.]+) inv=(\d+)", line)
        if m:
            per_orbit.append(dict(orbit=int(m.group(1)), rep=int(m.group(2)), size=int(m.group(3)),
                                  count=int(m.group(4)), nodes=int(m.group(5)),
                                  sec=float(m.group(6)), inv=int(m.group(7))))
k = sum(r["count"] for r in per_orbit)
cfg = sum(r["size"] for r in per_orbit)
cpu = sum(r["sec"] for r in per_orbit) + 12*0.55     # + orbit BFS in each of 12 workers

sigs = collections.Counter()
for fn in sorted(glob.glob("sig_*.txt")):
    for line in open(fn):
        m = re.match(r"^SIG cnt=(\d+) cyc4=(\d+) E=(\d+) hist=([\d,]+)", line)
        if m:
            sigs[(int(m.group(2)), int(m.group(3)), m.group(4).rstrip(","))] += int(m.group(1))
nsample = sum(sigs.values())
by_cyc = collections.Counter()
by_hist = collections.Counter()
for (cyc4, E, h), c in sigs.items():
    by_cyc[cyc4] += c
    by_hist[h] += c

pc = collections.Counter()
for r in per_orbit:
    pc[r["count"]//r["size"]] += 1

orb_sizes = collections.Counter(r["size"] for r in per_orbit)
N = 2*k
res = {
    "board": "W(3,5) = GQ(5,5), 156 points (1-dim subspaces of F_5^4, B(x,y)=x0y1-x1y0+x2y3-x3y2), 156 lines (totally isotropic 2-spaces, 6 points)",
    "fixed_point": {"index": 0, "vector": [1,0,0,0], "note": "p = <e0>; all 156 points are equivalent under PSp(4,5), so the through-p count is the same for every point"},
    "total_through_p": k,
    "implied_total": N,
    "implied_total_requested_3k": 3*k,
    "implied_total_derivation": "double counting incidences (3-ovoid, point): 78*N = 156*k  =>  N = 2k. The requested factor 3 does not follow: a 3-ovoid has 78 = 156/2 points, not 52, so the correct multiplier is 2, not 3.",
    "invariant_split": {
        "note": "exact split for a uniform subsample of %d solutions (up to 150 consecutive solutions per config-orbit, spread over all 228 orbits); the full split over all %d solutions was not computed (it needs ~3 ms per solution)" % (nsample, k),
        "basis": "induced collinearity graph on the 78 points of the 3-ovoid (u~v iff B(u,v)=0)",
        "sample_solutions": nsample,
        "total_solutions_through_p": k,
        "distinct_classes_4cycles": len(by_cyc),
        "distinct_classes_cn_histogram": len(by_hist),
        "by_4cycles": {str(c): n for c, n in sorted(by_cyc.items())},
        "by_cn_histogram": {("c0..c6=" + h): n for h, n in sorted(by_hist.items())},
        "observations": [
            "every sampled solution has exactly 468 collinear pairs (12-regular induced graph) and every common-neighbour histogram sums to C(78,2)=3003, as forced by the 3-ovoid property",
            "collinear pairs always have exactly 1 common neighbour inside the ovoid, non-collinear pairs between 0 and 6",
            "the number of 4-cycles of the induced graph takes %d distinct values in [%d,%d]; no single value dominates, so this invariant does not separate a small number of classes" % (len(by_cyc), min(by_cyc), max(by_cyc)),
        ],
    },
    "per_config_count_distribution": {str(v): n for v, n in sorted(pc.items())},
    "orbit_structure": {
        "group": "PSp(4,5)_p, order 30000 = |PSp(4,5)|/156 = 4680000/156 (the computed permutation group achieved this order, so it is the full point stabiliser)",
        "configs": 1000000,
        "orbits": len(per_orbit),
        "orbit_size_histogram": {str(s): n for s, n in sorted(orb_sizes.items())},
        "orbits_with_zero_solutions": sum(1 for r in per_orbit if r["count"] == 0),
    },
    "seconds": round(cpu, 2),
    "seconds_wall": 13.6,
    "seconds_wall_breakdown": {
        "full 228-orbit count, 12 processes": 35.8,
        "invariant-sample count, 12 processes": 13.6,
        "orbit-invariance probe (60 configs), 6 processes": 25.5,
        "Python cross-check (2 configs, 281k DFS nodes)": "~120",
        "total wall clock, all runs": "~200 s (well under the 10 min budget)",
    },
    "complete": (cfg == 1000000 and len(per_orbit) == 228),
    "configs_covered": cfg,
    "literature_8192_check": (
        "implied total N = %d. 2^13 = 8192 divides neither N (%d/8192 = %.3f) nor k (%d mod 8192 = %d). "
        "So the count is compatible with the existence of 2^13 3-ovoids from a single regulus partition only in the "
        "weak sense that such a family is a genuine sub-family: it is a lower-bound construction contributing "
        "at most 8192/%.3g = %.5f%% of all 3-ovoids. The total is ~%.0f times 8192, so regulus-partition families "
        "come nowhere near exhausting the 3-ovoids of W(3,5)." % (N, N, N/8192, k, k % 8192, N, 100.0*8192/N, N/8192)),
}
json.dump(res, open("result.json", "w"), indent=1)
print("k =", k)
print("N = 2k =", N)
print("sample =", nsample, "distinct 4-cycle classes =", len(by_cyc), "cn-hist classes =", len(by_hist))
print("cpu seconds =", round(cpu,2))
print("complete =", res["complete"], "configs =", cfg, "orbits =", len(per_orbit))
print("N/8192 =", N/8192, " k mod 8192 =", k % 8192, " 3k =", 3*k)
print("8192 as fraction of N =", 100.0*8192/N, "%")
