#!/usr/bin/env python3
"""Test every enumerated invariant m4 cover (and every complement) for a split.

For a 200-line m4 cover T, ask whether T = H disjoint-union Z with |H|=|Z|=100
and every point on exactly 2 lines of H and 2 of Z. Two independent solvers:
HiGHS 0/1 (200 binaries, 400 equalities sum=2) and a direct exactly-2-of-4
CaDiCaL195 CNF (200 vars, 4000 clauses). Any witness is verified as 100+100
distinct lines, load 2 everywhere, disjoint; saved as a candidate JSON.
"""
from __future__ import annotations

import argparse
import json
import multiprocessing as mp
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import numpy as np

import census_lib as L

OUT = L.HERE / "output"
CAND = OUT / "candidates"
_G = {}


def _init_worker():
    _G["geom_lines"] = L.geometry()[1]


def _job(args):
    cell, mask_hex, enumerated_idx, timeout = args
    geom_lines = _G["geom_lines"]
    T = L.mask_to_lines(int(mask_hex, 16))
    t0 = time.time()
    res = L.split_test(T, geom_lines, highs_time_limit=timeout)
    return dict(cell=cell, mask_hex=mask_hex, enumerated_idx=enumerated_idx,
                sha256=L.lines_sha256(T), wall_s=round(time.time() - t0, 4),
                **res)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cells", required=True)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--highs-time-limit", type=float, default=60.0)
    ap.add_argument("--tag", default="c", help="input <cell>_<tag>_covers.tsv, output <cell>_<tag>_splits.json")
    args = ap.parse_args()
    CAND.mkdir(parents=True, exist_ok=True)
    for cell in args.cells.split(","):
        t0 = time.time()
        rows = []
        for line in (OUT / ("%s_%s_covers.tsv" % (cell, args.tag))).read_text().splitlines()[1:]:
            parts = line.split("\t")
            rows.append(dict(idx=int(parts[0]), mask_hex=parts[1],
                             sha256=parts[2], complement_idx=int(parts[7])))
        jobs = []
        seen = set()
        for r in rows:
            assert r["mask_hex"] not in seen
            seen.add(r["mask_hex"])
            jobs.append((cell, r["mask_hex"], r["idx"], args.highs_time_limit))
        extra = 0
        for r in rows:
            d = "%0100x" % (L.ALL_LINE_MASK ^ int(r["mask_hex"], 16))
            if d not in seen:
                seen.add(d)
                extra += 1
                jobs.append((cell, d, -1, args.highs_time_limit))
        # closure assertion: every tested mask's complement is tested too
        for j in jobs:
            d = "%0100x" % (L.ALL_LINE_MASK ^ int(j[1], 16))
            assert d in seen
        results = {}
        print("[%s] testing %d covers (%d enumerated C + %d extra complements)"
              % (cell, len(jobs), len(rows), extra), flush=True)
        with ProcessPoolExecutor(max_workers=args.workers,
                                 mp_context=mp.get_context("spawn"),
                                 initializer=_init_worker) as ex:
            futs = [ex.submit(_job, j) for j in jobs]
            done = 0
            for fut in as_completed(futs):
                r = fut.result()
                done += 1
                results[r["mask_hex"]] = r
                if r["highs"]["status"] == "optimal" or r["cadical195_direct"]["sat"]:
                    wit = r.get("witness")
                    assert wit is not None and wit["verified"], "unverified split witness!"
                    cand = dict(
                        kind="split_witness", cell=cell,
                        C_mask_hex=r["mask_hex"], C_sha256=r["sha256"],
                        C_lines=L.mask_to_lines(int(r["mask_hex"], 16)),
                        highs=r["highs"], cadical195_direct=r["cadical195_direct"],
                        witness=wit, verified=True,
                        note="100+100 disjoint 2-covers H,Z splitting an enumerated g-invariant m=4 cover C")
                    path = CAND / ("split_%s_%s.json" % (cell, r["sha256"][:16]))
                    path.write_text(json.dumps(cand, indent=1) + "\n")
                    print("!!! SPLIT FOUND %s mask=%s witness verified -> %s"
                          % (cell, r["mask_hex"], path), flush=True)
                if done % 100 == 0 or done == len(jobs):
                    nsat = sum(1 for x in results.values()
                               if x["highs"]["status"] == "optimal" or x["cadical195_direct"]["sat"])
                    print("[%s] %d/%d done, sat_so_far=%d, elapsed=%.1fs"
                          % (cell, done, len(jobs), nsat, time.time() - t0), flush=True)
        # Ordered output by idx then extra.
        ordered = []
        for j in jobs:
            r = results[j[1]]
            ordered.append(r)
        highs_status = {}
        cad_status = {"sat": 0, "unsat": 0}
        n_sat = 0
        n_incons = 0
        witnesses = []
        max_hi = 0.0
        max_cad = 0.0
        for r in ordered:
            st = r["highs"]["status"]
            highs_status[st] = highs_status.get(st, 0) + 1
            cad_status["sat" if r["cadical195_direct"]["sat"] else "unsat"] += 1
            hsat = st == "optimal"
            csat = r["cadical195_direct"]["sat"]
            if hsat or csat:
                n_sat += 1
                witnesses.append(dict(mask_hex=r["mask_hex"], sha256=r["sha256"],
                                      highs_status=st, cadical_sat=csat))
            if hsat != csat and st in ("optimal", "infeasible"):
                n_incons += 1
            max_hi = max(max_hi, r["highs"]["seconds"])
            max_cad = max(max_cad, r["cadical195_direct"]["seconds"])
        summary = dict(
            cell=cell, n_tested=len(ordered),
            n_enumerated_C=len(rows), n_extra_complements=extra,
            all_tested_complements_also_tested=True,
            highs_status_counts=highs_status,
            cadical_status_counts=cad_status,
            n_splits_found=n_sat, n_solver_disagreements=n_incons,
            max_highs_seconds=max_hi, max_cadical_seconds=max_cad,
            split_witnesses=witnesses,
            candidates=[("output/candidates/split_%s_%s.json" % (cell, w["sha256"][:16]))
                        for w in witnesses],
            wall_s=round(time.time() - t0, 2),
            results=ordered,
        )
        path = OUT / ("%s_%s_splits.json" % (cell, args.tag))
        path.write_text(json.dumps(summary, indent=1) + "\n")
        print("[%s] DONE tested=%d highs=%s cadical=%s splits=%d disagreements=%d "
              "max_hi=%.3fs max_cad=%.3fs wall=%.1fs -> %s"
              % (cell, len(ordered), highs_status, cad_status, n_sat, n_incons,
                 max_hi, max_cad, time.time() - t0, path), flush=True)


if __name__ == "__main__":
    main()
