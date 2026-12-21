#!/usr/bin/env python3
"""Addendum: extract the residual unknown cost children of the 4 near-free
classes (11779, 19299, 20417, 23482) under the ifadopted projection.

These classes are all_loss_full in the 1015z class-health (every worklist
row measured LOSS) yet the fail-closed graph view still sees 1-2 unknown
children: the class worklists were built against a cache source newer than
the 20261121 merged cache, and the children excluded from those worklists
as "already known" are absent from every public fail-closed source (merged
cache + update8 receipts + ledger). This script publishes the canonical
S5 keys of exactly those children so a future session can measure them
directly or recover them from the missing source.

Verdicts are NOT consumed; the ledger is used only as the conditional
(ifadopted) source, exactly as in ifadopted_frontier_refresh.py.
"""
import csv
import gzip
import json
from pathlib import Path

REPO = Path(__file__).resolve().parent
while not (REPO / "research" / "experiments").is_dir():
    if REPO == REPO.parent:
        raise SystemExit("repo checkout root not found")
    REPO = REPO.parent

GRAPH = REPO / "research/experiments/n11-joint-s5-proof-planning-20261012/output/dependency-graph.json.gz"
CACHE = REPO / "research/experiments/n11-s4bd-fresh-corpus-regen-20261121/output/merged-exact-s5-after-js-probe-13-plus-freshregen-20261121.cache"
UPDATE8 = REPO / "research/experiments/n11-night-plan-update8-20261016/output/repaired-joint-plan-update8.json"
LEDGER = REPO / "research/experiments/n11-public-verdict-ledger-refresh-1015z-20261218/output/ledger-measured-rows.csv"
OUT = Path(__file__).resolve().parent.parent / "output" / "residual-children-nearfree.csv"

TARGETS = [11779, 19299, 20417, 23482]
# serving group (first, third) from closure-candidates-viable-ifadopted.csv
SERVES = {11779: (16, 69), 19299: (37, 30), 20417: (37, 80), 23482: (26, 40)}

with gzip.open(GRAPH, "rt", encoding="utf-8") as stream:
    g = json.load(stream)
s5_masks = g["s5_masks"]
s4_masks = g["s4_masks"]
s4_cost = g["s4_cost"]
s4_status = g["s4_status"]
mask_to_index = {(lo, hi): i for i, (lo, hi) in enumerate(s5_masks)}

cache = {}
with CACHE.open(encoding="utf-8-sig", newline="") as stream:
    for row in csv.reader(stream):
        if not row or row[0].lstrip().startswith("#"):
            continue
        lo, hi, _stones, verdict, _nodes = map(int, row[1:])
        cache[(lo, hi)] = verdict

update8 = json.loads(UPDATE8.read_text(encoding="utf-8"))
receipt_verdicts = {int(k): int(v) for k, v in update8["resolved_s5_verdicts"].items()}

ledger_decisive = {}
with LEDGER.open(newline="") as stream:
    for row in csv.DictReader(stream):
        v = int(row["verdict"])
        if v == 0:
            continue
        ledger_decisive[(int(row["lo"]), int(row["hi"]))] = v

rows = []
for ci in TARGETS:
    assert s4_status[ci] == 1, f"class {ci} base status {s4_status[ci]} (want unknown)"
    cost = s4_cost[ci]
    known = 0
    for j in cost:
        lo, hi = s5_masks[j]
        in_cache = (lo, hi) in cache
        in_receipt = j in receipt_verdicts
        in_ledger = (lo, hi) in ledger_decisive
        if in_cache or in_receipt or in_ledger:
            known += 1
            continue
        rows.append({
            "class_index": ci,
            "serves_first": SERVES[ci][0],
            "serves_third": SERVES[ci][1],
            "cost_children_total": len(cost),
            "child_s5_index": j,
            "child_lo": lo,
            "child_hi": hi,
            "child_key": f"{lo}:{hi}",
            "in_merged_cache": in_cache,
            "in_update8_receipts": in_receipt,
            "in_ledger_decisive": in_ledger,
        })
    print(f"class {ci}: cost children {len(cost)}, known under ifadopted {known}, residual {len(cost)-known}")

with OUT.open("w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
    # normalize to LF like the other kit CSVs
print(f"wrote {OUT} rows={len(rows)}")
