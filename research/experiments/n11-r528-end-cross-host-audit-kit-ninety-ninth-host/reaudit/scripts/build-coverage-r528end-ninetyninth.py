#!/usr/bin/env python3
"""ninety-ninth host: build the r528end coverage map + next-battery inputs.

Inputs:
  <facts_r528end>  : worklist-facts-492-703-r528end.csv (97th host r528 kit)
  <map_r519end>    : coverage-map-520-703-r519end.csv (98th host audit kit)
  <summary_r519end>: coverage-summary-r519end.json (98th host audit kit)
  <outdir>         : output dir for the new artifacts

Steps:
  1. Cross-kit consistency: for every row 520..703 the static fields
     (s5_index, lo, hi, legal, serving_class) must agree between the
     r528end facts CSV and the 98th host r519end coverage map.
  2. Rows 520..528 move premeasure_pair -> gate_confirmed_loss_in_chain
     (97th host gate 4/4 + fresh third pair + recovered premeasure pair,
     cross-host audited by this host). Everything else keeps its r519end
     evidence status. Verdicts stay premeasure-only where unpinned.
  3. Emit coverage-map-520-703-r528end.csv + coverage-summary-r528end.json.
  4. Emit next-battery input CSVs for the frontier rows 529..544
     (class 12643, 16 rows: 529 single-pass re-pair + 530..544 fresh)
     in the published exact-replay input format
     `target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0` + a sha256 manifest.
"""
import csv
import hashlib
import json
import os
import sys

FAIL = []


def check(cond, msg):
    if not cond:
        FAIL.append(msg)
        print("FAIL:", msg)


def main():
    facts_p, map_p, summ_p, outdir = sys.argv[1:5]
    os.makedirs(outdir, exist_ok=True)

    facts = {int(r["probe_order"]): r for r in csv.DictReader(open(facts_p))}
    old = list(csv.DictReader(open(map_p)))
    oldmap = {int(r["probe_order"]): r for r in old}
    summary = json.load(open(summ_p))

    # 1. static-field consistency 520..703
    n = 0
    for r in range(520, 704):
        check(r in facts, "row %d missing from facts CSV" % r)
        check(r in oldmap, "row %d missing from r519end map" % r)
        f, m = facts[r], oldmap[r]
        for col in ("s5_index", "lo", "hi", "legal", "serving_class"):
            check(f[col] == m[col], "row %d %s: facts %s vs map %s" % (r, col, f[col], m[col]))
        n += 1
    print("1 static fields 520..703: %d rows agree between r528end facts and r519end map" % n)

    # in-chain flags in facts CSV must match the map transition
    for r in range(520, 529):
        check(facts[r]["in_chain_r528end"] == "1", "row %d should be in chain" % r)
    check(facts[529]["in_chain_r528end"] == "0", "row 529 should be frontier")

    # 2. build the new map
    GATE_CONFIRMED = set(range(520, 529))
    rows = []
    for r in range(520, 704):
        m = oldmap[r]
        st = m["evidence_status"]
        vd = m["verdict_if_measured"]
        if r in GATE_CONFIRMED:
            check(st == "premeasure_pair", "row %d unexpected old status %s" % (r, st))
            check(vd == "LOSS", "row %d unexpected old verdict %s" % (r, vd))
            st = "gate_confirmed_loss_in_chain"
            vd = "LOSS"
            # chain verdict/nodes must equal the gate values
            check(facts[r]["in_chain_verdict_r528end"] == "2", "row %d chain verdict" % r)
        rows.append({
            "probe_order": r,
            "s5_index": m["s5_index"],
            "lo": m["lo"],
            "hi": m["hi"],
            "legal": m["legal"],
            "serving_class": m["serving_class"],
            "evidence_status": st,
            "verdict_if_measured": vd,
        })
    map_out = os.path.join(outdir, "coverage-map-520-703-r528end.csv")
    with open(map_out, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print("2 coverage-map-520-703-r528end.csv: %d rows" % len(rows))

    # 3. summary
    per_class = {}
    per_status = {}
    for row in rows:
        c = row["serving_class"]
        per_class.setdefault(c, {"rows": 0})
        per_class[c]["rows"] += 1
        per_class[c][row["evidence_status"]] = per_class[c].get(row["evidence_status"], 0) + 1
        per_status[row["evidence_status"]] = per_status.get(row["evidence_status"], 0) + 1
    tally = {}
    for row in rows:
        if row["evidence_status"] in ("premeasure_pair", "premeasure_single_pass",
                                      "gate_confirmed_win_unpinned"):
            if row["verdict_if_measured"]:
                tally[row["verdict_if_measured"]] = tally.get(row["verdict_if_measured"], 0) + 1
    remaining = {}
    for r in range(529, 704):
        c = facts[r]["serving_class"]
        remaining[c] = remaining.get(c, 0) + 1
    summary_out = {
        "chain_rows": 7744,
        "chain_state": "r528-end",
        "frontier": 529,
        "frontier_key": "%s:%s" % (facts[529]["lo"], facts[529]["hi"]),
        "frontier_legal": int(facts[529]["legal"]),
        "remaining_rows_529_703_per_class": dict(sorted(remaining.items(), key=lambda kv: int(kv[0]))),
        "per_class": {c: per_class[c] for c in sorted(per_class, key=int)},
        "per_status": dict(sorted(per_status.items())),
        "verdict_tally_unpinned_measured": dict(sorted(tally.items())),
        "note": (
            "Rows 520..528 are gate-confirmed LOSS(2) by the 97th host and are "
            "in the chain (adoption-pending scratch, chain owner adjudicates). "
            "Their status moved from premeasure_pair to gate_confirmed_loss_in_chain. "
            "All other statuses are carried over unchanged from the 98th host's "
            "r519end coverage map. Standard 11x11 empty board: UNKNOWN."
        ),
    }
    with open(os.path.join(outdir, "coverage-summary-r528end.json"), "w") as fh:
        json.dump(summary_out, fh, indent=1)
        fh.write("\n")
    print("3 coverage-summary-r528end.json: per_status=%s" % summary_out["per_status"])
    print("  remaining 529..703 per class: %s" % summary_out["remaining_rows_529_703_per_class"])

    # 4. next-battery inputs 529..544
    indir = os.path.join(outdir, "next-battery-inputs-529-544")
    os.makedirs(indir, exist_ok=True)
    manifest = []
    for r in range(529, 545):
        f = facts[r]
        check(f["serving_class"] == "12643", "row %d not class 12643" % r)
        line = "target,0,5,%s,%s,%s,0,0,0,0,0\n" % (f["lo"], f["hi"], f["legal"])
        name = "r%d.input.csv" % r
        with open(os.path.join(indir, name), "w", newline="") as fh:
            fh.write(line)
        manifest.append("%s  %s" % (hashlib.sha256(line.encode()).hexdigest(), name))
    with open(os.path.join(indir, "input-sha256.txt"), "w", newline="") as fh:
        fh.write("\n".join(manifest) + "\n")
    print("4 next-battery inputs: 16 rows (529 re-pair + 530..544 fresh), manifest written")

    print("FAILURES: %d" % len(FAIL))
    if FAIL:
        sys.exit(1)
    print("COVERAGE MAP + NEXT-BATTERY KIT BUILD PASS")


if __name__ == "__main__":
    main()
