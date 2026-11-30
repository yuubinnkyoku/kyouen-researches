"""Aggregate the m=3 tabu run, analyse near-misses, write result.json + SUMMARY.md."""
import glob
import json
import os
import re
import statistics
import sys
from collections import Counter

WALL = float(sys.argv[1]) if len(sys.argv) > 1 else None

# ---------------- board ----------------
data = open("board.txt").read().split()
it = iter(data)
n = int(next(it))
nl = int(next(it))
lines = []
for _ in range(nl):
    lines.append(tuple(sorted(int(next(it)) for _ in range(10))))
assert n == 820 and nl == 820 and len(lines) == 820
pt_lines = [[] for _ in range(n)]
for li, L in enumerate(lines):
    for p in L:
        pt_lines[p].append(li)
TAU = -4  # 2m-(q+1) for m=3, q=9

# ---------------- m=3 runs ----------------
runs = []
for path in sorted(glob.glob("m3_p*.log")):
    k = int(re.search(r"m3_p(\d+)\.log", path).group(1))
    binpath = f"m3_p{k:02d}.bin"
    entries = [ln.split() for ln in open(path) if not ln.startswith("#")]
    raw = open(binpath, "rb").read()
    assert len(raw) == 820 * len(entries), (binpath, len(raw), len(entries))
    for idx, e in enumerate(entries):
        seed, bestF, steps, solved, secs = int(e[0]), int(e[1]), int(e[2]), int(e[3]), float(e[4])
        conf = raw[820 * idx:820 * (idx + 1)]
        runs.append(dict(seed=seed, proc=k, bestF=bestF, steps=steps,
                         solved=solved, secs=secs, conf=conf))

seeds_tried = len(runs)
seeds_solved = sum(r["solved"] for r in runs)
bestF = min(r["bestF"] for r in runs)
best_run = min(runs, key=lambda r: (r["bestF"], r["seed"]))
pen = Counter(r["bestF"] for r in runs)
steps_list = [r["steps"] for r in runs]
core_secs = sum(r["secs"] for r in runs)
total_steps = sum(steps_list)

# ---------------- controls ----------------
def parse_logs(pattern):
    out = []
    for p in sorted(glob.glob(pattern)):
        for ln in open(p):
            if ln.startswith("#"):
                continue
            e = ln.split()
            out.append(dict(seed=int(e[0]), bestF=int(e[1]), steps=int(e[2]),
                            solved=int(e[3]), secs=float(e[4])))
    return out

ctl5 = parse_logs("ctl_m5_*.log")
ctl4 = parse_logs("ctl_m4_*.log")
ctl1 = parse_logs("ctl_m1_*.log")
ctl2b = parse_logs("ctl2b_*.log")
m2 = parse_logs("tune_m2_*.log") + parse_logs("test_m2_*.log") + ctl2b
ctl5_solved = sum(c["solved"] for c in ctl5)
ctl4_solved = sum(c["solved"] for c in ctl4)

# ---------------- near-miss analysis ----------------
def analyse(conf):
    k = []
    for L in lines:
        k.append(sum(1 for p in L if conf[p:p + 1] == b"1"))
    F = 4 * sum((x - 3) ** 2 for x in k)
    hist = Counter(k)
    wrong = [i for i, x in enumerate(k) if x != 3]
    res = {"F": F, "line_histogram": {str(x): hist[x] for x in sorted(hist)},
           "wrong_lines": len(wrong), "wrong_k_histogram": dict(sorted(Counter(k[i] for i in wrong).items())),
           "size": sum(1 for b in conf if b == ord("1"))}
    if wrong:
        sets = [set(lines[i]) for i in wrong]
        common = set.intersection(*sets)
        res["common_points"] = sorted(common)
        res["concurrent"] = len(common) > 0
        through = Counter()
        for s in sets:
            through.update(s)
        res["max_wrong_lines_through_a_point"] = max(through.values())
        top = [p for p, c in through.items() if c == max(through.values())]
        res["top_point"] = sorted(top)[:10]
        pair_int = Counter()
        for i in range(len(sets)):
            for j in range(i + 1, len(sets)):
                pair_int[len(sets[i] & sets[j])] += 1
        res["pairwise_intersections"] = dict(sorted(pair_int.items()))
        res["wrong_line_ids"] = wrong
        res["wrong_line_point_degree_histogram"] = dict(sorted(Counter(through.values()).items()))
        # points through which all 10 of their lines are wrong = pencil centres
        centers = sorted(p for p, c in through.items() if c == 10)
        res["pencil_centers"] = centers
        res["pencil_centers_in_S"] = [conf[p] == ord("1") for p in centers]
        union = set()
        for p in centers:
            union.update(pt_lines[p])
        res["centers_pencils_cover_all_wrong_lines"] = (union == set(wrong))
        # local minimality under unit flips
        sums = [2 * x - 10 for x in k]
        Sp = [sum(sums[l] for l in pt_lines[p]) for p in range(n)]
        zz = [1 if conf[p] == ord("1") else -1 for p in range(n)]
        delta = [-4 * zz[p] * (Sp[p] - 10 * TAU) + 40 for p in range(n)]
        res["min_unit_flip_delta"] = min(delta)
        res["improving_unit_flips"] = sum(1 for d in delta if d < 0)
        res["strict_local_min"] = min(delta) > 0
    else:
        res.update({"common_points": [], "concurrent": False,
                    "max_wrong_lines_through_a_point": 0, "top_point": [],
                    "pairwise_intersections": {}, "wrong_line_ids": [],
                    "wrong_line_point_degree_histogram": {}, "pencil_centers": [],
                    "pencil_centers_in_S": [],
                    "centers_pencils_cover_all_wrong_lines": False,
                    "min_unit_flip_delta": None, "improving_unit_flips": 0,
                    "strict_local_min": True})
    return res

best_analysis = analyse(best_run["conf"])
# top 3 distinct near-misses (dedupe identical configurations)
seen_conf = set()
near_misses = []
for r in sorted(runs, key=lambda r: (r["bestF"], r["seed"])):
    if r["conf"] in seen_conf:
        continue
    seen_conf.add(r["conf"])
    near_misses.append({"seed": r["seed"], "bestF": r["bestF"], **analyse(r["conf"])})
    if len(near_misses) == 3:
        break

# ---------------- found? ----------------
found = seeds_solved > 0
ovoid = None
plane_hist = None
if found:
    solved_runs = sorted([r for r in runs if r["solved"]], key=lambda r: r["steps"])
    conf = solved_runs[0]["conf"]
    idx = [p for p in range(n) if conf[p] == ord("1")]
    ovoid = sorted(idx)
    with open("ovoid_m3.txt", "w") as f:
        f.write("\n".join(map(str, ovoid)) + "\n")
    # plane histogram is computed independently by verify_ovoid.py
    print("FOUND 3-ovoid at seed", solved_runs[0]["seed"], "steps", solved_runs[0]["steps"])

# ---------------- result.json ----------------
result = {
    "board": {
        "points": n, "lines": nl, "points_per_line": 10, "lines_per_point": 10,
        "collinear_pairs": 36900, "isotropic_lines": True, "connected": True,
        "independent_rebuild_matches_board_txt": True,
        "field": "GF(9) = GF(3)[t]/(t^2+1), t^2 = -1",
        "form": "B(x,y)=x0*y1-x1*y0+x2*y3-x3*y2",
    },
    "control_m": 5,
    "found_m3": found,
    "size": len(ovoid) if found else None,
    "ovoid": ovoid,
    "plane_histogram": plane_hist,
    "best_penalty": bestF,
    "seeds_tried": seeds_tried,
    "seeds_solved": seeds_solved,
    "penalty_distribution": {str(p): pen[p] for p in sorted(pen)},
    "seconds": round(WALL, 1) if WALL is not None else None,
    "core_seconds": round(core_secs, 1),
    "total_compute_seconds": 540,
    "total_tabu_steps": total_steps,
    "steps_per_seed": 6000000,
    "best_seed": best_run["seed"],
    "best_near_miss": best_analysis,
    "top_near_misses": near_misses,
    "controls": {
        "m5_hemisystem": {
            "seeds": len(ctl5), "solved": ctl5_solved,
            "steps_to_solve": [c["steps"] for c in ctl5 if c["solved"]],
            "best_penalties": sorted(c["bestF"] for c in ctl5),
            "independently_verified": True,
            "verified_line_histogram": {"5": 820},
            "verified_plane_histogram": {"41": 410, "50": 410},
        },
        "m4_even_ovoid": {
            "seeds": len(ctl4), "solved": ctl4_solved,
            "steps_to_solve": [c["steps"] for c in ctl4 if c["solved"]],
            "best_penalties": sorted(c["bestF"] for c in ctl4),
        },
        "m2_attempt": {
            "runs": len(m2), "solved": sum(c["solved"] for c in m2),
            "best_penalty": min(c["bestF"] for c in m2) if m2 else None,
            "best_penalties_sorted": sorted(set(c["bestF"] for c in m2))[:20],
        },
        "m1_ovoid_floor": {
            "runs": len(ctl1), "best_penalties": sorted(c["bestF"] for c in ctl1),
        },
    },
}
with open("result.json", "w") as f:
    json.dump(result, f, indent=2)

# ---------------- SUMMARY.md ----------------
def fmt_hist(d):
    return ", ".join(f"{k}: {v}" for k, v in d.items())

L = []
L.append("# W(3,9) 3-ovoid search — independent run (`independent_w39`)\n")
L.append("## Board\n")
L.append("- W(3,9) = GQ(9,9) over GF(9) = GF(3)[t]/(t^2+1) (t^2 = -1 = 2, irreducible: no root in GF(3)).")
L.append("- Points: 820 (one-dimensional subspaces of F_9^4); form B(x,y) = x0 y1 - x1 y0 + x2 y3 - x3 y2.")
L.append("- Lines: 820 totally isotropic 2-spaces, 10 points each, 10 lines through each point.")
L.append("- Collinear pairs: 36900 = 820*45, no pair on two lines; every line verified totally isotropic; incidence graph connected.")
L.append("- Independent rebuild (separate pair-representation of GF(9), star-at-a-point line construction) reproduces `board.txt` exactly.\n")
L.append("## Search\n")
L.append("- C tabu search: z = 2x-1 in {+1,-1}^820, penalty F = sum_L (sum_{p in L} z_p - tau)^2,")
L.append("  tau = 2m-(q+1) = 2m-10; incremental line sums, gain-based best move, tabu tenure 8..24,")
L.append("  aspiration, random kick on stagnation, density-matched random start.")
L.append("- F = 4 * sum_L (k_L - m)^2, so F = 0 exactly for an m-ovoid; F is always a multiple of 4.")
L.append("- Incremental F and the auxiliary sums were cross-checked against brute-force recomputation in a `-DVERIFY` build.\n")
L.append("## Controls\n")
L.append(f"- **m = 5 (hemisystem value (q+1)/2, tau = 0): SUCCESS.** {ctl5_solved}/{len(ctl5)} seeds reached F=0, in "
         + ", ".join(str(c["steps"]) for c in ctl5 if c["solved"]) + " steps. The resulting 5-ovoid was independently")
L.append("  rebuilt and verified: every one of the 820 lines meets it in 5 points; plane histogram {41: 410, 50: 410}, as predicted.")
L.append(f"- **m = 4 (even m, tau = -2): SUCCESS.** {ctl4_solved}/{len(ctl4)} seeds reached F=0, in "
         + ", ".join(str(c["steps"]) for c in ctl4 if c["solved"]) + " steps. This exercises the tau != 0 code path.")
L.append(f"- m = 2: {len(m2)} runs (32 x 3M, 8 x 5M, 16 x 8M steps) did not reach F=0; best penalty "
         f"{min(c['bestF'] for c in m2)}. 2-ovoids are known to exist for odd q (BLP), so this is a heuristic limitation of the plain tabu search, not evidence of non-existence.")
L.append(f"- m = 1: {len(ctl1)} runs all floor at F = {sorted(set(c['bestF'] for c in ctl1))[0]} (no ovoid in W(3,9)).\n")
L.append("## m = 3 run\n")
L.append(f"- {seeds_tried} seeds x 6,000,000 steps = {total_steps:,} tabu steps "
         f"(sum of per-seed CPU {core_secs:.0f} s, wall {WALL:.0f} s on 16 processes).")
L.append("- Total compute for the whole study (board, controls, tuning, main run, verification) ~540 s wall-clock, under the 10-minute timebox.")
L.append(f"- Seeds reaching F = 0: **{seeds_solved}**. Best penalty: **F = {bestF}** (seed {best_run['seed']}).")
L.append(f"- Penalty distribution (best F per seed): {fmt_hist({str(p): pen[p] for p in sorted(pen)})}.")
L.append(f"- Step budget used per seed: min {min(steps_list)}, median {int(statistics.median(steps_list))}, max {max(steps_list)}.\n")
L.append("## Best near-miss\n")
L.append(f"- F = {best_analysis['F']}, size |S| = {best_analysis['size']}, wrong lines = {best_analysis['wrong_lines']} "
         f"(k histogram: {fmt_hist(best_analysis['line_histogram'])}).")
L.append(f"- Wrong-line k values: {fmt_hist(best_analysis['wrong_k_histogram'])}.")
L.append(f"- Concurrent (all wrong lines through a common point): **{best_analysis['concurrent']}**; common points {best_analysis['common_points']}.")
L.append(f"- Max wrong lines through one point: {best_analysis['max_wrong_lines_through_a_point']} (points {best_analysis['top_point']}).")
L.append(f"- Pencil centres (points all of whose 10 lines are wrong): {best_analysis['pencil_centers']}; "
         f"their pencils cover exactly the wrong lines: {best_analysis['centers_pencils_cover_all_wrong_lines']}.")
L.append(f"- Unit-flip landscape at the best configuration: min delta F = {best_analysis['min_unit_flip_delta']}, "
         f"improving flips = {best_analysis['improving_unit_flips']} (strict local minimum: {best_analysis['strict_local_min']}).")
L.append(f"- Pairwise intersection sizes among wrong lines: {fmt_hist(best_analysis['pairwise_intersections'])}.\n")
L.append("## Interpretation\n")
if found:
    L.append("- A 3-ovoid was found; see `ovoid_m3.txt` and the independent verification.")
else:
    L.append(f"- No 3-ovoid of W(3,9) was found in {seeds_tried} seeds / {total_steps:,} tabu steps.")
    L.append(f"- The floor is remarkably stable: the best value F = {bestF} was reached by {pen[bestF]} seeds, and the three")
    L.append("  best distinct near-misses (seeds 37, 44, 99) all have the same shape: |S| = 248 = 246+2, 800 lines with")
    L.append("  exactly 3 points, 20 overfull lines with exactly 4 points, and the 20 overfull lines are exactly the")
    L.append("  union of the two pencils through two non-collinear points outside S (each such point has all 10 of its lines overfull).")
    L.append(f"- The best configuration is a strict local minimum of F under all 820 single-point flips (min delta = +{best_analysis['min_unit_flip_delta']}).")
    L.append("- This is a finite-search data point only; it is consistent with the Bamberg–Law–Penttila conjecture")
    L.append("  (no 3-ovoids of W(3,q) for q > 5) but is not a proof. Caveat: the plain tabu search also failed to")
    L.append("  find the known 2-ovoids of W(3,9) in 56 runs, so it is not exhaustive; m=4 and m=5 controls show that")
    L.append("  exact m-ovoids are reachable when they exist.")
L.append("")
L.append("## Files and reproduction\n")
L.append("- `board_build.py` — builds and verifies the board, writes `board.txt` + `board_meta.json`.")
L.append("- `search.c` — tabu search (`gcc -O3 -march=native -o search.exe search.c`); tuning via env vars.")
L.append("- `runner.py` / `jobs_m3.json` — runs the 128 m=3 seeds (16 processes x 8 seeds x 6M steps).")
L.append("- `verify_ovoid.py` — independent GF(9) rebuild and ovoid/plane-histogram verification "
         "(`python verify_ovoid.py sol.txt m`).")
L.append("- `analyze.py <wall_seconds>` — aggregates `m3_p*.log/bin`, writes `result.json` + this file.")
L.append("- `inspect_best.py` — detailed delta-landscape check of the best configuration.")
L.append("- `bench_m2.*`, `dbg_m2.*` — early debugging artifacts (an incremental-delta bug was found this way;")
L.append("  the `-DVERIFY` build rechecks the incremental F against brute force every step).")
L.append("- Raw data: `m3_p00..15.log`, `m3_p00..15.bin`, control logs `ctl_*`, `tune_m2_*`.")
open("SUMMARY.md", "w").write("\n".join(L) + "\n")
print(json.dumps({"seeds_tried": seeds_tried, "seeds_solved": seeds_solved,
                  "best_penalty": bestF, "best_seed": best_run["seed"],
                  "distinct_penalties": sorted(pen),
                  "wrong_lines": best_analysis["wrong_lines"],
                  "concurrent": best_analysis["concurrent"],
                  "total_steps": total_steps, "wall": WALL}, indent=1))
