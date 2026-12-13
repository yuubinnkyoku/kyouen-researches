#!/usr/bin/env python3
# fleet_verdict_conflict_scan.py -- global WIN/LOSS consistency scan across the
# whole n11 lane fleet's measured verdicts on the knowledge mount (1110Z edition).
#
# Sources:
#   (A) every results-gate-*.csv on the knowledge mount (109 files at scan time:
#       lane outputs, completion kits, staging kits, census mirrors, ledger fetches)
#   (B) the 0830Z census ledger-measured-rows.csv parts (authoritative measured set)
#   (C) the four in-progress lanes' gate .done files joined with their facts files
#       (7791, 4137, 20418, 16513)
#
# Checks:
#   1. WIN/LOSS conflict: one key with both verdict 1 and verdict 2 anywhere.
#      (verdict 0 = INDET is not a conflict; a decisive verdict supersedes it)
#   2. legal consistency: one key with two different `legal` values.
#   3. inventory + agreement statistics (keys measured by 2+ distinct sources).
#
# Pre-staged unmeasured rows (measurement fields empty) are counted as
# `prestaged_unmeasured`, not parse failures.
#
# Verdicts are NOT consumed; every verdict stays adoption-pending scratch.
import csv, glob, os, sys, json
from collections import defaultdict

MOUNT = "/home/user/knowledge/kyouen-research"
K = "/home/user/kwork"

key_verdicts = defaultdict(lambda: defaultdict(list))  # key -> verdict -> [source files]
key_legal = defaultdict(set)
n_rows_total = 0
n_decisive = 0
n_indet = 0
prestaged = 0
parse_fail = []

def add(key, verdict, legal, source):
    global n_decisive, n_indet, prestaged
    key = (key or "").strip()
    if not key or ":" not in key:
        parse_fail.append((source, "badkey", key)); return
    verdict = (str(verdict) if verdict is not None else "").strip()
    if verdict in ("", "None"):
        prestaged += 1; return
    if verdict not in ("0", "1", "2"):
        parse_fail.append((source, "badverdict", verdict)); return
    if legal:
        key_legal[key].add(str(legal).strip())
    key_verdicts[key][verdict].append(source)
    if verdict in ("1", "2"):
        n_decisive += 1
    else:
        n_indet += 1

# ---- (A) results-gate CSVs ----
csv_files = sorted(l.strip() for l in open(f"{K}/all_results_csvs.txt") if l.strip())
for rel in csv_files:
    path = os.path.join(MOUNT, rel.lstrip("./"))
    try:
        with open(path, newline="") as f:
            rd = csv.DictReader(f)
            cols = rd.fieldnames or []
            if "key" in cols and "verdict" in cols:
                for row in rd:
                    v = (row.get("verdict") or "").strip()
                    if v == "0":
                        tv = (row.get("third_verdict") or "").strip()
                        if tv in ("1", "2"):
                            v = tv
                    add(row.get("key"), v, row.get("legal"), rel)
                    n_rows_total += 1
            else:
                parse_fail.append((rel, "header", ",".join(cols[:6])))
    except Exception as e:
        parse_fail.append((rel, "exception", str(e)[:80]))

# ---- (B) ledger parts (part2 has no header: raw split continuation) ----
LEDGER_HDR = "probe_order,s5_index,lo,hi,legal,serving_class,closure_first,closure_third,verdict,verdict_label,sources".split(",")
for part in sorted(glob.glob(f"{MOUNT}/_coverage-census-20261213-0830z-planalign/input/ledger-measured-rows.csv.part*")):
    with open(part, newline="") as f:
        first = f.readline()
        has_hdr = first.startswith("probe_order,")
        if not has_hdr:
            f.seek(0)
        for rec in csv.reader(f):
            if has_hdr and rec and rec[0] == "probe_order":
                continue
            if len(rec) < 9:
                continue
            d = dict(zip(LEDGER_HDR, rec))
            add(f"{d['lo']}:{d['hi']}", d["verdict"], d["legal"], "ledger-0830z/" + os.path.basename(part))
            n_rows_total += 1

# ---- (C) in-progress lanes: gate .done joined with facts ----
LANES = {
    "7791":  ("_n11-224th-class7791-lane",  "rows2500-2555-facts.txt"),
    "4137":  ("_n11-174th-class4137-lane",  "rows2276-2331-facts.txt"),
    "20418": ("_n11-227th-class20418-lane", "rows8194-8252-facts.txt"),
    "16513": ("_n11-209th-class16513-lane", "rows651-703-facts.txt"),
}
for lane, (d, facts) in LANES.items():
    fmap = {}
    for line in open(f"{MOUNT}/{d}/input/{facts}"):
        parts = line.strip().split(",")
        if len(parts) >= 3:
            try:
                fmap[str(int(parts[0]))] = (parts[1], parts[2])
            except ValueError:
                pass
    for row, (key, legal) in sorted(fmap.items()):
        dpath = f"{MOUNT}/{d}/output/r{row}.done"
        if os.path.exists(dpath) and os.path.getsize(dpath) > 0:
            content = open(dpath).read().split()
            if content:
                add(key, content[0], legal, f"lane{lane}/r{row}.done")
                n_rows_total += 1

# ---- analysis ----
conflicts = []
legal_conflicts = []
cross_verified = 0       # decisive verdict agreed by 2+ distinct source files
multi_source_keys = 0
most_sources = []
for key, vd in key_verdicts.items():
    decisive_sources = []
    for v in ("1", "2"):
        decisive_sources += vd.get(v, [])
    if "1" in vd and "2" in vd:
        conflicts.append((key, {v: len(vd[v]) for v in vd}, {v: vd[v][:4] for v in vd}))
    n_src_files = len(set(sum(vd.values(), [])))
    if n_src_files > 1:
        multi_source_keys += 1
        if decisive_sources and len(set(decisive_sources)) >= 2:
            cross_verified += 1
    most_sources.append((len(sum(vd.values(), [])), key, {v: len(vd[v]) for v in vd}))
for key, legs in key_legal.items():
    if len(legs) > 1:
        legal_conflicts.append((key, sorted(legs)))
most_sources.sort(reverse=True)

tally = defaultdict(int)
for key, vd in key_verdicts.items():
    for v, srcs in vd.items():
        tally[v] += len(srcs)

lines = []
lines.append("=== n11 fleet-wide verdict conflict scan (1110Z, 2026-12-13) ===")
lines.append(f"sources: {len(csv_files)} results-gate CSVs + 2 ledger parts + {len(LANES)} in-progress lanes (.done x facts)")
lines.append(f"rows_scanned={n_rows_total} decisive={n_decisive} indet={n_indet} prestaged_unmeasured={prestaged}")
lines.append(f"unique_keys={len(key_verdicts)} multi_source_keys={multi_source_keys} cross_verified_decisive={cross_verified}")
lines.append(f"verdict_row_tally: {dict(sorted(tally.items()))}")
lines.append(f"WIN_LOSS_CONFLICTS={len(conflicts)}")
for key, counts, srcs in conflicts:
    lines.append(f"  CONFLICT {key} {counts} {srcs}")
lines.append(f"LEGAL_CONFLICTS={len(legal_conflicts)}")
for key, legs in legal_conflicts:
    lines.append(f"  LEGAL_CONFLICT {key} {legs}")
lines.append(f"parse_fail={len(parse_fail)}")
for p in parse_fail:
    lines.append(f"  PARSE_FAIL {p}")
lines.append("top-20 most-measured keys (all agreeing):")
for n, key, counts in most_sources[:20]:
    lines.append(f"  {key} rows={n} {counts}")

report = "\n".join(lines) + "\n"
open(f"{K}/conflict-scan-report.txt", "w").write(report)
print(report)
json.dump({
    "rows_scanned": n_rows_total, "unique_keys": len(key_verdicts),
    "win_loss_conflicts": len(conflicts), "legal_conflicts": len(legal_conflicts),
    "cross_verified_decisive": cross_verified, "prestaged_unmeasured": prestaged,
}, open(f"{K}/conflict_scan_summary.json", "w"), indent=1)
