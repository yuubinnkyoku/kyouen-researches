"""Independently verify positive Sp-walk membership evidence for all hits.

Reads spwalk TSV output: for each starting hit cover (in order of all_hits_hex.txt),
the terminal 100 lines printed must form a mask that is literally in known1428.
Also recomputes final merged profile/membership summary and writes results_summary.json.
"""
from __future__ import annotations
import gzip, json, re
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
known_hex = [h for h in (HERE / "known1428_hex.txt").read_text().split()]
known = {int(h, 16) for h in known_hex}
assert len(known) == 1428
covers_hex = [h for h in (HERE / "all_hits_hex.txt").read_text().split()]
assert len(covers_hex) == len(set(covers_hex)) > 0
NC = len(covers_hex)

rows = []
for line in (HERE / "spwalk_all_hits.tsv").read_text().splitlines():
    if not line.startswith("SPWALK"):
        continue
    parts = line.split("\t")
    ci, hit, budget, ms = int(parts[1]), int(parts[2]), int(parts[3]), float(parts[4])
    lens = [int(x) for x in parts[5].split()]
    assert len(lens) == 100 and len(set(lens)) == 100
    term_mask = sum(1 << l for l in lens)
    rows.append(dict(ci=ci, start=covers_hex[ci], hit_step=hit, max_steps=budget, elapsed_ms=ms,
                     terminal_mask=format(term_mask, "0100x"), terminal_in_known1428=(term_mask in known)))
assert len(rows) == NC and sorted(r["ci"] for r in rows) == list(range(NC))
assert all(r["hit_step"] > 0 and r["terminal_in_known1428"] for r in rows)
steps = sorted(r["hit_step"] for r in rows)
term_distinct = len({r["terminal_mask"] for r in rows})

# merged hits summary
recs = []
for f in ["sweep1_classified.jsonl.gz", "sweep2_classified.jsonl.gz", "pilot_classified.jsonl.gz", "pilot_sa_classified.jsonl.gz"]:
    recs.extend(json.loads(l) for l in gzip.open(HERE / f, "rt"))
assert len({r["mask_hex"] for r in recs}) == NC
assert all(r["valid_2cover"] and r["direct_known1428"] is False and r["in_repaired186"] is False for r in recs)
by_start = {r["mask_hex"]: r for r in recs}
assert set(by_start) == set(covers_hex)
for r in rows:
    r["profile_label"] = by_start[r["start"]]["profile_label"]
    r["overlap_Y0"] = by_start[r["start"]]["overlap_Y0"]
    r["mode"] = by_start[r["start"]]["sources"][0][0] if isinstance(by_start[r["start"]]["sources"][0], list) else None

labs = Counter(r["profile_label"] for r in recs)
summary = dict(
    total_distinct_valid_2covers=NC,
    profile_counts=dict(labs),
    direct_known1428=0, in_repaired186=0,
    outside_known1428_and_repaired186=NC,
    spwalk_hits=sum(r["hit_step"] > 0 for r in rows),
    spwalk_terminal_states_literally_in_known1428=sum(r["terminal_in_known1428"] for r in rows),
    spwalk_max_steps_budget=20000000,
    spwalk_hit_step_min=min(steps), spwalk_hit_step_median=steps[len(steps)//2],
    spwalk_hit_step_max=max(steps), spwalk_hit_step_mean=round(sum(steps)/len(steps), 1),
    distinct_known1428_terminals=term_distinct,
    overlap_Y0_range=[min(r["overlap_Y0"] for r in recs), max(r["overlap_Y0"] for r in recs)],
    new_profiles=sum(r["profile_label"] is None for r in recs),
    rows=rows,
)
(HERE / "results_summary.json").write_text(json.dumps(summary, indent=1) + "\n")
print(json.dumps({k: v for k, v in summary.items() if k != "rows"}, indent=1))
