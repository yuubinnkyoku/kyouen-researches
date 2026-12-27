#!/usr/bin/env python3
"""Independent audit of every CP-SAT-emitted model in scratch/c4-cpsat-round40."""
import json, time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TRACKED = ROOT / "research/experiments/w37-c4-anchor-round37-20261227"
st = json.loads((TRACKED / "anchor_stats.json").read_text())
lines = [tuple(int(x) for x in L) for L in st["lines"]]
C4 = [int(x) for x in st["C4"]]
cand = [int(x) for x in st["cand"]]
cand_set = set(cand)
d = [int(x) for x in st["d"]]
Y0 = int(st["Y0"], 16)
anchor_mask = sum(1 << l for l in C4)


def audit_hex(h):
    """Return (ok, reason, fullmask, selected_residual)."""
    if len(h) != 100 or any(c not in "0123456789abcdef" for c in h):
        return False, "bad hex representation", None, None
    m = int(h, 16)
    if m.bit_count() != 100:
        return False, f"bitcount {m.bit_count()} != 100", m, None
    if m & anchor_mask != anchor_mask:
        return False, "anchor not contained", m, None
    sel = [l for l in range(400) if (m >> l) & 1]
    res = [l for l in sel if l not in C4]
    if len(res) != 96 or not all(l in cand_set for l in res):
        return False, "residual not 96 candidates", m, None
    loads = [0] * 400
    for l in sel:
        for p in lines[l]:
            loads[p] += 1
    if loads != [2] * 400:
        bad = [(p, loads[p]) for p in range(400) if loads[p] != 2]
        return False, f"loads not all 2: {bad[:5]}", m, None
    # Residual demand check, independent of full load check.
    inc = [0] * 400
    for l in res:
        for p in lines[l]:
            inc[p] += 1
    if inc != d:
        return False, "residual point demands mismatch", m, None
    return True, "ok", m, res


tsv_files = sorted(HERE.glob("enum_*.tsv"))
excluded = {"enum_multi8_check.tsv"}
all_models = {}
origin = defaultdict(list)
per_file = []
invalid_rows = []
for f in tsv_files:
    if f.name in excluded:
        continue
    rows = []
    seen_local = set()
    for line in f.read_text(encoding="ascii").splitlines():
        if not line.strip():
            continue
        cols = line.split("\t")
        if len(cols) != 3:
            invalid_rows.append((f.name, "column count", line[:80]))
            continue
        idx, elapsed, h = int(cols[0]), float(cols[1]), cols[2].strip()
        ok, why, m, res = audit_hex(h)
        if not ok:
            invalid_rows.append((f.name, idx, why))
            continue
        if h in seen_local:
            invalid_rows.append((f.name, idx, "duplicate within one single-worker run"))
        seen_local.add(h)
        all_models[h] = m
        origin[h].append((f.name, elapsed))
        rows.append((idx, elapsed, h))
    per_file.append(dict(
        file=f.name, rows=len(rows), unique_in_file=len(seen_local),
        first_s=rows[0][1] if rows else None, last_s=rows[-1][1] if rows else None,
        invalid_rows=sum(1 for x in invalid_rows if x[0] == f.name),
    ))

# Explicitly audit the multi-worker artifact and show why it is excluded.
multi = []
for line in (HERE / "enum_multi8_check.tsv").read_text(encoding="ascii").splitlines():
    cols = line.split("\t")
    h = cols[2].strip()
    ok, why, m, res = audit_hex(h)
    multi.append(dict(index=int(cols[0]), elapsed_s=float(cols[1]), valid=ok, reason=why, hex=h))
multi_unique = len({x["hex"] for x in multi})

# Summary JSONs: all single-worker enum runs (exclude multi-worker control).
summaries = []
for f in sorted(HERE.glob("enum_*.summary.json")):
    if f.name == "enum_multi8_check.summary.json":
        continue
    s = json.loads(f.read_text())
    summaries.append(s)
included_tags = {x["tag"] for x in summaries}
# Add summary metrics by matching tag to filename.
by_file = {x["file"]: x for x in per_file}
for s in summaries:
    fn = f"enum_{s['tag']}.tsv"
    if fn in by_file:
        by_file[fn]["status"] = s["status"]
        by_file[fn]["time_limit_s"] = s["time_limit"]
        by_file[fn]["wall_s"] = s["wall_s"]
        by_file[fn]["workers"] = s["workers"]
        by_file[fn]["hint"] = s["hint"]
        by_file[fn]["search"] = s["search"] or "AUTO"
        by_file[fn]["rate_unique_per_s"] = round(s["unique"] / s["elapsed_solve_s"], 4) if s["elapsed_solve_s"] else None

Y0_HEX = f"{Y0:0100x}"
union_lines = sorted(all_models)
union_hex = sorted(all_models.keys())
(HERE / "union_models.tsv").write_text(
    "model\tfirst_origin\tfirst_elapsed_s\tn_emissions\n" +
    "\n".join(f"{h}\t{origin[h][0][0]}\t{origin[h][0][1]:.3f}\t{len(origin[h])}" for h in union_hex) + "\n",
    encoding="ascii",
)
wall_sum = sum(s["wall_s"] for s in summaries)
solve_sum = sum(s["elapsed_solve_s"] for s in summaries)
fleet_files = sorted(HERE.glob("enum_fleet_*.tsv"))
completed_tags = {s["tag"] for s in summaries}
fleet_tags = sorted(f.name[len("enum_"):-len(".tsv")] for f in fleet_files if f.name[len("enum_"):-len(".tsv")] not in completed_tags)
FLEET_APPROX_S = 850.0  # launched ~06:21:04, stopped ~06:35:14; killed without summary
fleet_s = len(fleet_tags) * FLEET_APPROX_S
fleet_first = sorted(h for h in union_hex if origin[h][0][0].startswith("enum_fleet_"))
fleet_rows = sum(x["rows"] for x in per_file if x["file"].startswith("enum_fleet_"))
completed_first = sorted(h for h in union_hex if not origin[h][0][0].startswith("enum_fleet_"))
combined_s = solve_sum + fleet_s
res = dict(
    audit_time_local=time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    included_single_worker_runs=len(summaries),
    excluded_files=sorted(excluded),
    files=per_file,
    all_single_worker_emitted_rows_valid=len(invalid_rows) == 0,
    invalid_rows=invalid_rows,
    total_valid_emissions=sum(x["rows"] for x in per_file),
    unique_valid_models=len(union_hex),
    y0_present=Y0_HEX in all_models,
    y0_emissions=len(origin.get(Y0_HEX, [])),
    non_y0_unique=len(union_hex) - (1 if Y0_HEX in all_models else 0),
    expected_known=37296,
    completion_observed=False,
    any_exceeds_expected=bool(len(union_hex) > 37296),
    sum_single_worker_time_limits_s=sum(s["time_limit"] for s in summaries),
    sum_single_worker_solve_s=round(solve_sum, 3),
    sum_single_worker_wall_s=round(wall_sum, 3),
    fleet_tags_killed_without_summary=fleet_tags,
    fleet_duration_approx_each_s=FLEET_APPROX_S,
    fleet_total_compute_approx_s=fleet_s,
    fleet_valid_emissions=fleet_rows,
    fleet_unique_models=[len(fleet_first), len([h for h in fleet_first if h != Y0_HEX])],
    completed_runs_unique_models=[len(completed_first), len([h for h in completed_first if h != Y0_HEX])],
    completed_runs_unique_rate_per_s=round(len(completed_first) / solve_sum, 5) if solve_sum else None,
    completed_runs_non_y0_unique_rate_per_s=round(len([h for h in completed_first if h != Y0_HEX]) / solve_sum, 5) if solve_sum else None,
    combined_single_worker_compute_approx_s=round(combined_s, 3),
    aggregate_unique_rate_per_s_including_fleet_approx=round(len(union_hex) / combined_s, 5),
    aggregate_non_y0_rate_per_s_including_fleet_approx=round((len(union_hex) - (1 if Y0_HEX in all_models else 0)) / combined_s, 5),
    fleet_approx_unique_rate_new_per_s=round(len(fleet_first) / fleet_s, 5),
    multiworker_control=dict(file="enum_multi8_check.tsv", rows=len(multi), unique=multi_unique,
                             all_rows_valid=all(x["valid"] for x in multi), sample=multi[:2],
                             verdict="unsound for counting: repeated identical model, status FEASIBLE with zero reported branches"),
)
(HERE / "union_audit.json").write_text(json.dumps(res, indent=1) + "\n")
print(json.dumps({k: v for k, v in res.items() if k not in ("files", "multiworker_control")}, indent=1))
print("PER-FILE:")
for x in per_file:
    print(x)
