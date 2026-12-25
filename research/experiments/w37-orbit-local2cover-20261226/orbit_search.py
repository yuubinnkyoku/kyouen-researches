#!/usr/bin/env python3
"""Random / adaptive symplectic-orbit search around a new 2-cover.

Start H = new tabu-discovered 2-cover (candidate from local search).
Apply random products of symplectic transvections T_v(x)=x+t<x,v>v.
Every image remains a 2-cover. Objective: minimize |g(H) cap Y0|.
This is a stochastic orbit search, NOT an exhaustion of the orbit.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import random
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane  # noqa: E402

CANDIDATE_DIR = ROOT / "scratch/local-2covers-round5/candidates"
Y0_PATH = ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"


def build_orbit_tools():
    geo = wplane.build(7)
    pts, raw = geo["pts"], geo["iso_lines"]
    lines = [tuple(sorted(L)) for L in raw]
    pidx = {tuple(p): i for i, p in enumerate(pts)}
    inv7 = [0, 1, 4, 5, 2, 3, 6]

    def canon(v):
        v = [int(x) % 7 for x in v]
        for x in v:
            if x:
                ip = inv7[x]
                return tuple((y * ip) % 7 for y in v)
        raise ValueError("zero")

    pair_to_line = {}
    for li, L in enumerate(lines):
        for a, b in itertools.combinations(L, 2):
            pair_to_line[(a, b)] = li
    allreps = []
    for a, b, c, d in itertools.product(range(7), repeat=4):
        v = (a, b, c, d)
        if not any(v):
            continue
        if canon(v) == v:
            allreps.append(v)
    assert len(allreps) == 400
    J = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [6, 0, 0, 0], [0, 6, 0, 0]], dtype=int)
    perms = []
    for v in allreps:
        for t in range(1, 7):
            # Jv = [v2,v3,-v0,-v1]; T x = x + t v (x^T Jv)
            jv = [v[2], v[3], (-v[0]) % 7, (-v[1]) % 7]
            M = np.eye(4, dtype=int)
            for i in range(4):
                for j in range(4):
                    M[i, j] = (M[i, j] + t * v[i] * jv[j]) % 7
            assert np.all((M.T @ J @ M) % 7 == J)
            out = []
            for L in lines:
                u = pidx[canon(M @ np.array(pts[L[0]], dtype=int))]
                w = pidx[canon(M @ np.array(pts[L[1]], dtype=int))]
                out.append(pair_to_line[(min(u, w), max(u, w))])
            assert len(set(out)) == 400
            perms.append(out)
    assert len(perms) == 2400
    return lines, perms


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--candidate", default="probe_tabu_0_candidate.json")
    ap.add_argument("--samples", type=int, default=200000)
    ap.add_argument("--walk", type=int, default=12)
    ap.add_argument("--seed", type=int, default=12345)
    ap.add_argument("--out", default=str(HERE / "output/orbit_random.json"))
    ap.add_argument("--hits-out", default=str(HERE / "output/orbit_hits.json"))
    ap.add_argument("--best-out", default=str(HERE / "output/best_orbit_candidate.json"))
    ap.add_argument("--hill-seconds", type=float, default=0.0)
    ap.add_argument("--seed-hits", default=None, help="optional orbit_hits.json for adaptive restarts")
    args = ap.parse_args()
    t0 = time.time()
    lines, perms = build_orbit_tools()
    cand_path = Path(args.candidate)
    if not cand_path.exists():
        cand_path = CANDIDATE_DIR / args.candidate
    _cand_data = json.loads(cand_path.read_text())
    H0 = sorted(_cand_data.get("solution", _cand_data.get("lines")))
    Y0 = set(json.loads(Y0_PATH.read_text())["solution"])
    Y0mask = sum(1 << li for li in Y0)
    rng = random.Random(args.seed)
    best = (-1, None)
    hist = Counter()
    hits = []
    seen_masks = set()
    for it in range(args.samples):
        S = H0
        for _ in range(args.walk):
            p = perms[rng.randrange(len(perms))]
            S = [p[l] for l in S]
        mask = sum(1 << l for l in S)
        ov = (mask & Y0mask).bit_count()
        hist[ov] += 1
        if best[0] < 0 or ov < best[0] or (ov == best[0] and mask not in seen_masks):
            best = (ov, sorted(S))
            (HERE / "output").mkdir(parents=True, exist_ok=True)
            json.dump({"overlapY0": ov, "lines": sorted(S), "iter": it,
                       "seconds_since_start": round(time.time() - t0, 3)},
                      open(args.best_out, "w"), indent=1)
            print("iter", it, "new best overlap", ov, "elapsed", round(time.time() - t0, 2), flush=True)
        if ov <= 10 and mask not in seen_masks:
            seen_masks.add(mask)
            rec = {"overlapY0": ov, "lines": sorted(S), "iter": it,
                   "sha256_csv": hashlib.sha256((",".join(map(str, sorted(S)))).encode()).hexdigest()}
            hits.append(rec)
            if ov <= 8:
                print("  hit ov", ov, "iter", it, "total_hits", len(hits), flush=True)
    random_summary = dict(candidate=args.candidate, samples=args.samples, walk=args.walk,
                          seed=args.seed, elapsed_s=round(time.time() - t0, 2),
                          overlap_histogram={str(k): v for k, v in sorted(hist.items())},
                          best_overlap=best[0], best_lines=best[1],
                          stochastic_not_exhaustive=True)
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(json.dumps(random_summary, indent=1) + "\n")
    Path(args.hits_out).write_text(json.dumps(hits, indent=1) + "\n")
    print("random done", random_summary["elapsed_s"], "best", best[0], "hits", len(hits), flush=True)

    if args.hill_seconds > 0:
        # Adaptive walk from current best and random low-overlap restarts.
        # Accept improvements or sideways equal-overlap moves; occasional anneal.
        deadline = time.time() + args.hill_seconds
        best_ov, best_S = best
        restarts = [best_S] + [h["lines"] for h in sorted(hits, key=lambda r: r["overlapY0"])[:8]]
        if args.seed_hits:
            extra = json.loads(Path(args.seed_hits).read_text())
            restarts += [h["lines"] for h in sorted(extra, key=lambda r: r["overlapY0"])[:16]]
        trail = []
        r = 0
        while time.time() < deadline:
            S = list(restarts[rng.randrange(len(restarts))])
            cur = (sum(1 << l for l in S) & Y0mask).bit_count()
            for step in range(50):
                if time.time() >= deadline:
                    break
                p = perms[rng.randrange(len(perms))]
                T = [p[l] for l in S]
                ov = (sum(1 << l for l in T) & Y0mask).bit_count()
                if ov <= cur:
                    S, cur = T, ov
                    if ov < best_ov:
                        best_ov, best_S = ov, sorted(S)
                        json.dump({"overlapY0": ov, "lines": sorted(S), "restart": r, "step": step},
                                  open(args.best_out, "w"), indent=1)
                        print("HILL new best overlap", ov, "elapsed", round(time.time() - t0, 2), flush=True)
                elif rng.random() < math.exp(-(ov - cur) / 1.0):
                    S, cur = T, ov
            restarts.append(sorted(S))
            r += 1
            if r % 10 == 0:
                trail.append({"restart": r, "best_overlap": best_ov, "elapsed": round(time.time() - t0, 2)})
        hill = dict(seconds=args.hill_seconds, restarts=r, best_overlap=best_ov,
                    best_lines=best_S, trail=trail, stochastic_not_exhaustive=True)
        (HERE / "output/orbit_hill.json").write_text(json.dumps(hill, indent=1) + "\n")
        print("hill done restarts", r, "best", best_ov, "elapsed", round(time.time() - t0, 2), flush=True)


if __name__ == "__main__":
    main()
