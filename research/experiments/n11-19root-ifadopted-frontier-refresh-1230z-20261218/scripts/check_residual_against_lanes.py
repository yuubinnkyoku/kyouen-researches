#!/usr/bin/env python3
"""Addendum-2: verify the 5 residual children are absent from the published
completed-lane rows of their classes.

Inputs (staged in input-lane-check/, fetched from public main):
- lane-11779.csv  = n11-11779-lane-completion-0330z-20261212/output/results-gate-11779.csv
- lane-19299.csv  = n11-19299-lane-completion-0758z-20261213/output/results-gate-19299.csv
- lane-20417.csv  = n11-20417-lane-completion-0815z-20261213/output/results-gate-20417.csv
- lane-23482.csv  = n11-probe-worklist-dupkey-census-20261207/input/csv-23482.txt
                   (probe-worklist extract for class 23482; the class's lane
                   rows are the worklist rows)

Every residual child key must be absent from its class's lane rows; the
lane row counts must equal the class-health rows_total (59/58/58/53).
This confirms the residual children were never part of the completed
lanes: closing them needs direct measurement of the published keys (or
recovery of the missing cache source), not a census-lane rerun.
"""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
KIT = HERE.parent
IN = KIT / "input-lane-check"
OUT = KIT / "output" / "residual-children-lane-check.csv"

LANES = {
    11779: "lane-11779.csv",
    19299: "lane-19299.csv",
    20417: "lane-20417.csv",
    23482: "lane-23482.csv",
}
EXPECTED_ROWS = {11779: 59, 19299: 58, 20417: 58, 23482: 53}

residual = list(csv.DictReader((KIT / "output" / "residual-children-nearfree.csv").open()))

lane_keys = {}
lane_rows = {}
for ci, fname in LANES.items():
    with (IN / fname).open() as fh:
        rows = list(csv.DictReader(fh))
    lane_rows[ci] = len(rows)
    lane_keys[ci] = {r["key"] for r in rows}

bad = []
out_rows = []
for r in residual:
    ci = int(r["class_index"])
    key = r["child_key"]
    present = key in lane_keys[ci]
    out_rows.append({
        "class_index": ci,
        "child_key": key,
        "lane_source": LANES[ci],
        "lane_rows": lane_rows[ci],
        "expected_class_health_rows": EXPECTED_ROWS[ci],
        "lane_rows_match_class_health": lane_rows[ci] == EXPECTED_ROWS[ci],
        "child_in_lane_rows": present,
    })
    if present:
        bad.append(key)
    if lane_rows[ci] != EXPECTED_ROWS[ci]:
        bad.append(f"class {ci} lane rows {lane_rows[ci]} != class-health {EXPECTED_ROWS[ci]}")

with OUT.open("w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(out_rows[0].keys()))
    w.writeheader()
    w.writerows(out_rows)

print("lane rows:", lane_rows)
print("residual children found in lane rows:", bad if bad else "none")
print("wrote", OUT)
assert not bad, bad
