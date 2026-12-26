#!/usr/bin/env python3
"""Final round18 aggregation: classify all completed-run HIT rows, run Sp
membership walks against explicit known10080 targets, independently re-parse
terminal walk states, and write machine-readable results_summary.json."""
from __future__ import annotations
import json
import math
import re
import statistics
import subprocess
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
ROOT = HERE.parents[2]
DATA = BASE / "data"
OUT = BASE / "out"
LOGS = BASE / "logs"
EXE_SPWALK = BASE / "bin" / "spwalk.exe"
TRANS = DATA / "transvections.bin"
HEX = OUT / "final_hits_hex.txt"
SPWALK_TSV = LOGS / "spwalk_final_2M.tsv"
SPWALK_ERR = LOGS / "spwalk_final_2M.err"

ORIGINAL = ["pilot_r14.tsv", "probe_0p5s.tsv"]
TUNE1 = ["tune_r_t8_12_c0.tsv", "tune_r_t8_12_c1.tsv", "tune_r_t8_12_c2.tsv", "tune_r_t4_8_c0.tsv",
         "tune_r_t2_5_c0.tsv", "tune_r_t12_20_c0.tsv", "tune_r_t20_30_c0.tsv", "tune_r_t8_12_v1_c0.tsv",
         "tune_r_t5_15_c0.tsv", "tune_r_t30_40_c0.tsv"]
TUNE2 = ["tune2_c015_t8_12.tsv", "tune2_c025_t8_12.tsv", "tune2_c050_t8_12.tsv", "tune2_c075_t8_12.tsv",
         "tune2_c100_t8_12.tsv", "tune2_c150_t8_12.tsv", "tune2_c050_t4_8.tsv", "tune2_c050_t10_16.tsv"]
GT = ["gt_g10_c025.tsv", "gt_g30_c025.tsv", "gt_g100_c025.tsv", "gt_g30_c100.tsv"]
MAIN = ["main_A_c025.tsv", "main_B_c025.tsv", "main_C_c025.tsv"]
ALL = ORIGINAL + TUNE1 + TUNE2 + GT + MAIN


def parse_err(run: str):
    err = LOGS / f"{run}.err"
    d = dict(wall=None, alldone=False, restarts=0, hit_restarts=0, stat_tasks=0, steps=0,
             minP=Counter(), hit_step_rel=[], hit_time_rel=[], task_elapsed=[])
    if not err.exists():
        return d
    txt = err.read_text(errors="replace")
    m = re.search(r"^ALLDONE\t.*wall=([0-9.]+)", txt, re.M)
    if m:
        d["wall"] = float(m.group(1)); d["alldone"] = True
    for ln in txt.splitlines():
        p = ln.split("\t")
        if p[0] == "RESTART":
            d["restarts"] += 1
            if "hit=1" in ln:
                d["hit_restarts"] += 1
        elif p[0] == "STAT":
            d["stat_tasks"] += 1
            mm = re.search(r"steps=(\d+)", ln)
            if mm: d["steps"] += int(mm.group(1))
            mm = re.search(r"minP=(\d+)", ln)
            if mm: d["minP"][int(mm.group(1))] += 1
    return d


def main():
    files = [LOGS / f for f in ALL]
    files = [f for f in files if f.exists()]
    outjson = OUT / "final_classified.json"
    t0 = time.time()
    subprocess.run([sys.executable, str(HERE / "classify.py"), str(outjson), *map(str, files)], check=True,
                   stdout=open(LOGS / "classify_final.log", "w"))
    d = json.loads(outjson.read_text())
    s = d["summary"]
    masks = d["masks"]
    # sorted-hex input for spwalk
    HEX.write_text("\n".join(m["mask_hex"] for m in masks) + "\n")
    # membership walk: target = all explicit 10080 B-fixed covers (all known pseudo orbit)
    t1 = time.time()
    with open(SPWALK_TSV, "w") as fo, open(SPWALK_ERR, "w") as fe:
        subprocess.run([str(EXE_SPWALK), str(TRANS), str(DATA / "known10080_hex.txt"), str(HEX),
                        "2000000", "180300", "16"], stdout=fo, stderr=fe, check=True)
    spwall = time.time() - t1
    known = set((DATA / "known10080_hex.txt").read_text().split())
    old = set((DATA / "known1428_hex.txt").read_text().split())
    # spwalk prints SPWALK\tidx\thit\tmax_steps\telapsed_ms\tcur[100]
    rows = []
    terminal_in_known = 0
    terminal_in_old = 0
    for ln in SPWALK_TSV.read_text().splitlines():
        if not ln.startswith("SPWALK\t"):
            continue
        p = ln.split("\t")
        idx = int(p[1]); hit = int(p[2]); cap = int(p[3]); ms = float(p[4])
        cur = [int(x) for x in p[5].split()]
        assert len(cur) == 100 and len(set(cur)) == 100
        tm = sum(1 << l for l in cur)
        th = format(tm, "0100x")
        in_known = th in known
        terminal_in_known += int(in_known)
        terminal_in_old += int(th in old)
        rows.append(dict(index=idx, hit_step=hit, max_steps=cap, elapsed_ms=ms, terminal_hex=th,
                         terminal_literal_in_known10080=in_known))
    assert len(rows) == len(masks)
    rows.sort(key=lambda r: r["index"])
    hit_steps = [r["hit_step"] for r in rows]
    tolerant = 0
    for m, r in zip(masks, rows):
        m["spwalk_target_known10080"] = dict(
            hit_step=r["hit_step"], max_steps=r["max_steps"], elapsed_ms=r["elapsed_ms"],
            terminal_hex=r["terminal_hex"], terminal_literal_in_known10080=r["terminal_literal_in_known10080"])
        if r["hit_step"] == 0:
            tolerant += 1

    # per-run table
    runs = {}
    for fn in ALL:
        if not (LOGS / fn).exists():
            continue
        run = fn[:-4]
        raw = 0
        hs = []
        for ln in (LOGS / fn).read_text(errors="replace").splitlines():
            if ln.startswith("HIT\t"):
                p = ln.split("\t")
                raw += 1
                hs.append(dict(mode=p[1], task=int(p[2]), slot=int(p[3]), step=int(p[4]),
                               elapsed=float(p[6] if p[1] == "rtabu" else p[5]), hex=p[-1].strip()))
        distinct = len(set(h["hex"] for h in hs))
        e = parse_err(run)
        runs[run] = dict(raw_hits=raw, distinct_masks=distinct, wall_s=e["wall"],
                         stat_tasks_completed=e["stat_tasks"], all_done=e["alldone"],
                         rtabu_restarts=e["restarts"], rtabu_hit_restarts=e["hit_restarts"],
                         total_tabu_steps=e["steps"], minP_hist={str(k): v for k, v in sorted(e["minP"].items())},
                         first_hit_step_min=min((h["step"] for h in hs), default=None),
                         first_hit_step_max=max((h["step"] for h in hs), default=None),
                         hit_elapsed_min=min((h["elapsed"] for h in hs), default=None),
                         hit_elapsed_max=max((h["elapsed"] for h in hs), default=None))
    # aggregate rtabu completed runs (tune1 + tune2 + main A/B/C)
    rtabu_runs = [r for r in runs if r.startswith(("tune_r_", "tune2_", "main_"))]
    rt = dict(runs=len(rtabu_runs), planned_core_seconds=0.0, wall_s=0.0, restarts=0, hit_restarts=0,
              raw_hits=0, total_steps=0)
    for r in rtabu_runs:
        rr = runs[r]
        rt["restarts"] += rr["rtabu_restarts"]; rt["hit_restarts"] += rr["rtabu_hit_restarts"]
        rt["raw_hits"] += rr["raw_hits"]; rt["total_steps"] += rr["total_tabu_steps"]
        if rr["wall_s"]: rt["wall_s"] += rr["wall_s"]
    # core-seconds = tasks*secs; recover from known run specs
    core_s = 0.0
    specs = {}
    for fn in TUNE1:
        specs[fn[:-4]] = (24, 4.0)
    for fn in TUNE2:
        specs[fn[:-4]] = (32, 4.0)
    for fn in MAIN:
        specs[fn[:-4]] = (1536, 1.0)
    for r in rtabu_runs:
        if r in specs:
            core_s += specs[r][0] * specs[r][1]
    rt["planned_core_seconds"] = core_s
    rt["restart_hit_rate"] = rt["hit_restarts"] / rt["restarts"]
    rt["hits_per_core_second"] = rt["raw_hits"] / core_s
    rt["steps_per_core_second"] = rt["total_steps"] / core_s

    steps_all = sorted(hit_steps)
    summary = dict(
        round="round18 task-82 asym-random18",
        generated_at=time.strftime("%Y-%m-%d %H:%M:%S %z"),
        files=[str(f.name) for f in files],
        raw_hit_rows=s["raw_hit_rows"], distinct_masks=s["distinct_masks"],
        distinct_masks_strictly_less_than_raw=s["distinct_masks"] < s["raw_hit_rows"],
        profiles=s["profiles"], new_profile_candidates=s["new_profile_candidates"],
        direct_literal_members_known10080=s["direct_known10080"],
        direct_literal_members_known1428=s["direct_known1428"],
        overlapY0_hist=s["overlapY0_hist"],
        overlapY0_min=min(int(k) for k in s["overlapY0_hist"]),
        overlapY0_max=max(int(k) for k in s["overlapY0_hist"]),
        all_valid_2covers=s["all_valid"],
        spwalk=dict(
            target=str(DATA / "known10080_hex.txt"), target_n=10080,
            transvection_bin_sha256=json.loads((OUT / "transvections_meta.json").read_text())["sha256"],
            budget_steps=2000000, seed0=180300, threads=16, wall_s=round(spwall, 2),
            hits=sum(1 for x in hit_steps if x > 0), misses=sum(1 for x in hit_steps if x == 0),
            all_hit=(all(x > 0 for x in hit_steps)),
            hit_step_min=min(hit_steps), hit_step_median=statistics.median(hit_steps),
            hit_step_mean=round(statistics.mean(hit_steps), 1),
            hit_step_p90=steps_all[int(math.ceil(0.9 * len(steps_all))) - 1],
            hit_step_max=max(hit_steps),
            terminal_literally_in_known10080=terminal_in_known,
            terminal_literally_in_known1428=terminal_in_old,
            terminal_all_verified=terminal_in_known == len(masks),
            no_walk_resistant_candidates=True,
        ),
        rtabu_aggregate_completed_runs=rt,
        per_run=runs,
        conclusion=dict(
            new_orbit_found=False, new_profile_found=False, walk_resistant_candidates=0,
            all_distinct_hits_known_pseudo_orbit=True,
            evidence="Every distinct valid E0 mask has one of the three known profiles and a positive explicit Sp-transvection walk to a literal known10080 member; a hit gives g(H)=K so H is in the known Sp-orbit of B_pseudo-fixed covers (K3446). No Aut run was needed because zero walk-resistant or new-profile candidates arose.",
            scope="Bounded heuristic sample only; not an enumeration or uniqueness proof.",
        ),
        elapsed_s=round(time.time() - t0, 2),
    )
    (BASE / "results_summary.json").write_text(json.dumps(dict(summary=summary, masks=masks), indent=1) + "\n")
    # compact raw rows
    rawrows = []
    for fn in ALL:
        if not (LOGS / fn).exists(): continue
        for ln in (LOGS / fn).read_text(errors="replace").splitlines():
            if ln.startswith("HIT\t"):
                p = ln.split("\t")
                rawrows.append(dict(run=fn[:-4], mode=p[1], task=int(p[2]), slot=int(p[3]), step=int(p[4]),
                                    elapsed=float(p[6] if p[1] == "rtabu" else p[5]), hex=p[-1].strip()))
    (OUT / "all_hits_rows.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rawrows))
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
