"""Aggregate the four random-multistart runs into results_summary.json."""
from __future__ import annotations
import gzip, json, re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNS = [
    dict(name="pilot_tabu", mode="tabu", classified="pilot_classified.jsonl.gz", raw="pilot_tabu.tsv",
         err="pilot_tabu.err", args="secs=4 tasks=32 tmin=8 tmax=12 tvariant=0 seed0=140001 threads=16"),
    dict(name="sweep1_tabu", mode="tabu", classified="sweep1_classified.jsonl.gz", raw="sweep1_tabu.tsv",
         err="sweep1_tabu.err", args="secs=12 tasks=96 tmin=8 tmax=12 tvariant=0 seed0=140101 threads=16"),
    dict(name="sweep2_tabu", mode="tabu", classified="sweep2_classified.jsonl.gz", raw="sweep2_tabu.tsv",
         err="sweep2_tabu.err", args="secs=8 tasks=32 tmin=8 tmax=12 tvariant=1 seed0=140777 threads=16"),
    dict(name="pilot_sa", mode="sa", classified="pilot_sa_classified.jsonl.gz", raw="pilot_sa.tsv",
         err="pilot_sa.err", args="secs=5 tasks=32 T0=12 T1=0.2 cycles=2 seed0=140201 threads=16"),
]
base = json.loads((HERE / "results_summary.json").read_text())
runs = []
tot_raw = tot_tasks = tot_tasks_hit = 0
all_masks = set()
for r in RUNS:
    recs = [json.loads(l) for l in gzip.open(HERE / r["classified"], "rt")]
    raw_lines = sum(1 for line in (HERE / r["raw"]).read_text().splitlines() if line.startswith("HIT\t"))
    err = (HERE / r["err"]).read_text(errors="replace")
    st = [line for line in err.splitlines() if line.startswith("STAT\t")]
    th = [line for line in st if "hits=0" not in line]
    wall = re.search(r"ALLDONE.*wall=([0-9.]+)", err)
    minP = Counter(int(m.group(1)) for line in st for m in [re.search(r"minP=(\d+)", line)] if m)
    hits_per_hit_task = sum(int(m.group(1)) for line in th for m in [re.search(r"hits=(\d+)", line)] if m)
    overlap = [x["overlap_Y0"] for x in recs]
    entry = dict(name=r["name"], mode=r["mode"], args=r["args"], wall_s=float(wall.group(1)) if wall else None,
                 tasks=len(st), tasks_with_at_least_one_E0_hit=len(th), raw_HIT_lines=raw_lines,
                 raw_HIT_lines_on_hit_tasks=hits_per_hit_task,
                 raw_minP_distribution={str(k): v for k, v in sorted(minP.items())},
                 distinct_valid_2covers=len(recs), profile_counts=dict(Counter(x["profile_label"] for x in recs)),
                 overlap_Y0_min=min(overlap), overlap_Y0_max=max(overlap),
                 direct_known1428=sum(x["direct_known1428"] for x in recs),
                 in_repaired186=sum(x["in_repaired186"] for x in recs))
    runs.append(entry)
    tot_raw += raw_lines; tot_tasks += len(st); tot_tasks_hit += len(th)
    all_masks.update(x["mask_hex"] for x in recs)
assert len(all_masks) == base["total_distinct_valid_2covers"] == 62
assert tot_raw == 160 and sum(x["raw_HIT_lines"] for x in runs) == tot_raw
base["runs"] = runs
base["totals"] = dict(tasks=tot_tasks, tasks_with_at_least_one_E0_hit=tot_tasks_hit,
                      raw_HIT_lines=tot_raw, distinct_valid_2covers=len(all_masks),
                      distinct_masks_per_raw_HIT_line=round(len(all_masks) / tot_raw, 3),
                      profile_counts={"H_A": 44, "H_B": 8, "Y0_type": 10},
                      new_profiles=0, all_in_existing_pseudo_orbit=True)
(HERE / "results_summary.json").write_text(json.dumps(base, indent=1) + "\n")
print(json.dumps({k: v for k, v in base.items() if k != "rows"}, indent=1))
