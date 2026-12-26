"""Exact orbit-union feasibility solves for Sp(4,7) projective-order 5 / 7 reps."""
from __future__ import annotations

import argparse
import hashlib
import json
import time
from collections import Counter

import numpy as np

from common import (HERE, P, SL, orbit_sizes, partition_id, write_json)

KNOWN_PROFILES = SL.KNOWN_PROFILES
Y0_PATH = HERE.parents[1] / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"


def validate_witness(geo, lines, Y0):
    S = sorted(int(x) for x in lines)
    ok, ld_hist = geo.validate_2cover(S)
    prof = geo.profile(S) if ok else None
    label = "NEW"
    if prof is not None:
        for name, p in KNOWN_PROFILES.items():
            if prof == p:
                label = name
    mask = sum(1 << l for l in S)
    maskY = sum(1 << l for l in Y0)
    return dict(valid_2cover=bool(ok), loads_hist={str(k): v for k, v in ld_hist.items()},
                profile=prof, profile_label=label,
                overlapY0=(mask & maskY).bit_count(),
                sha256_csv=hashlib.sha256((",".join(map(str, S))).encode()).hexdigest(),
                mask_hex=format(mask, "0100x"), lines=S)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--names", default="", help="comma list of rep names; default all unique partitions")
    ap.add_argument("--time", type=float, default=30.0)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--seed", type=int, default=20261226)
    ap.add_argument("--tag", default="cpsat_probe")
    ap.add_argument("--max-solutions", type=int, default=1)
    ap.add_argument("--probe", default="classes_probe.json")
    args = ap.parse_args()
    probe = json.loads((HERE / args.probe).read_text())
    geo = SL.Geo()
    Y0 = json.loads(Y0_PATH.read_text())["solution"]
    names = [s for s in args.names.split(",") if s] or list(probe["reps"].keys())
    out = dict(tag=args.tag, solver="OR-Tools CP-SAT 9.15.6755", time_limit_s=args.time,
               workers=args.workers, seed=args.seed, started=time.strftime("%Y-%m-%d %H:%M:%S"),
               runs={})
    seen_pid = {}
    for name in names:
        rec = probe["reps"][name]
        pid = rec["partition_id"]
        if pid in seen_pid:
            print(f"skip {name}: same line-orbit partition as {seen_pid[pid]} ({pid})", flush=True)
            out["runs"][name] = dict(skipped_duplicate_partition_of=seen_pid[pid], partition_id=pid)
            continue
        seen_pid[pid] = name
        orbits = [list(o) for o in rec["orbits"]]
        assert len(orbits) == rec["n_orbits"]
        print(f"SOLVE {name} pid={pid} orbits={len(orbits)} sizes={orbit_sizes(orbits)} "
              f"time={args.time}s workers={args.workers}", flush=True)
        t0 = time.time()
        res = SL.solve_orbits_cpsat(geo, orbits, time_limit=args.time, workers=args.workers,
                                    seed=args.seed, mode="feasible",
                                    max_solutions=args.max_solutions, log=False)
        wall = time.time() - t0
        run = dict(name=name, partition_id=pid, n_orbits=len(orbits),
                   orbit_sizes=orbit_sizes(orbits),
                   matrix=rec["matrix"], linear_order=rec["linear_order"],
                   projective_order=rec["projective_order"],
                   proj_power_scalar=rec["proj_power_scalar"],
                   fixed_lines=rec["fixed_lines"], fixed_points=rec["fixed_points"])
        for k in ("status", "elapsed", "n_solutions_returned", "objective", "objective_bound",
                  "conflict_count", "branches"):
            if k in res:
                run[k] = res[k]
        run["wall_s"] = round(wall, 3)
        witnesses = []
        for S in res.get("solutions", []):
            w = validate_witness(geo, S, Y0)
            witnesses.append(w)
        run["witnesses"] = witnesses
        if witnesses:
            for w in witnesses:
                assert w["valid_2cover"], "solver returned invalid cover!"
        out["runs"][name] = run
        tag = ""
        if witnesses:
            w = witnesses[0]
            tag = f" VALID_COVER profile={w['profile_label']} ovY0={w['overlapY0']} sha={w['sha256_csv'][:12]}"
            (HERE / f"WITNESS_{name}.json").write_text(json.dumps(dict(
                rep=name, partition_id=pid, matrix=rec["matrix"],
                linear_order=rec["linear_order"], projective_order=rec["projective_order"],
                n_orbits=len(orbits), orbit_sizes=orbit_sizes(orbits), **w), indent=1) + "\n")
        print(f"  -> {run['status']} elapsed={run['elapsed']} wall={run['wall_s']} "
              f"sols={run['n_solutions_returned']} conflicts={run.get('conflict_count')} "
              f"branches={run.get('branches')}{tag}", flush=True)
    out["finished"] = time.strftime("%Y-%m-%d %H:%M:%S")
    write_json(HERE / f"{args.tag}.json", out)
    print("wrote", args.tag + ".json")


if __name__ == "__main__":
    main()
