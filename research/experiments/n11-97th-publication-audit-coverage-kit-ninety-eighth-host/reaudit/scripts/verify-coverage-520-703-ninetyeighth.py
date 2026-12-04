#!/usr/bin/env python3
"""ninety-eighth host (audit-only): consolidated coverage audit of the
remaining probe-worklist segment rows 520..703 at the r519-end chain state.

Inputs (all published bytes, repo-relative):

  - 97th kit facts CSV  worklist-facts-492-703-r519end.csv
      (per-row key/legal/class + in_chain_r519end flags, 212 rows 492..703)
  - 97th kit gate segment CSV gate-segment-492-519-plus-580-ninetyfifth-host.csv
      (recovered 95th-host gate battery: rows 492..519 + cross-class 580)
  - 97th kit recovered 12643 third-impl premeasure
      premeasure-12643-492-529-recovered.csv (rows 492..504, 519..529)
  - 96th kit 13758 third-impl premeasure
      results-class13758-rows545-597.csv (rows 545..597)
  - 97th kit (2nd log) 13758 WIN-row gate battery
      results-class13758-winrows-574-582-585.csv (rows 574, 582, 585)
  - 97th kit recovered 14103 third-impl premeasure
      premeasure-14103-598-649-ninetysixth-host.csv (rows 598..649 minus 648)

Checks (all machine-verified, assert on any violation):

  1. facts CSV structure: 212 contiguous rows 492..703, class boundaries
     12643:492-544, 13758:545-597, 14103:598-650, 16513:651-703,
     in_chain flags exactly 1 for 492..519 and 0 for 520..703.
  2. gate segment rows 492..519: key/legal match the facts CSV; verdict
     and nodes match the in_chain values of the r519-end state; row 580
     key matches facts row 580 (cross-class duplicate of 14103 row 628).
  3. 12643 premeasure: 24 rows; for in-chain rows the verdicts agree with
     the chain (row 504 premeasure hit the 15M cap INDET and is exempt);
     rows 520..528 pair-identical clean; row 529 single-pass.
  4. 13758 premeasure: 53 rows 545..597, keys/legals match facts,
     50 LOSS + 3 WIN (574, 582, 585).
  5. 13758 WIN-row gate battery: keys/legals match facts and the 96th
     premeasure; verdicts WIN agree on both implementations.
  6. 14103 premeasure: 51 rows (598..649 minus 648), keys/legals match
     facts, 40 LOSS + 11 WIN.
  7. cross-class duplicate 580 == 628: same key; 95th-host gate LOSS and
     96th-host third-impl LOSS agree; third node counts identical.

Outputs (written next to this script's kit):

  - output/coverage-map-520-703-r519end.csv
      one row per worklist row 520..703 with evidence status and verdict
  - output/coverage-summary-r519end.json
      tallies per class and per status

Usage: python3 <this script> [repo_root]
"""
import csv
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(os.path.dirname(HERE))

KIT97 = "research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host"
KIT96 = "research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host"
KIT97WIN = "research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def read_csv(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    facts = read_csv(os.path.join(root, KIT97, "output/worklist-facts-492-703-r519end.csv"))
    gate = read_csv(os.path.join(root, KIT97, "output/gate-segment-492-519-plus-580-ninetyfifth-host.csv"))
    pm12643 = read_csv(os.path.join(root, KIT97, "output/premeasure-12643-492-529-recovered.csv"))
    pm14103 = read_csv(os.path.join(root, KIT97, "output/premeasure-14103-598-649-ninetysixth-host.csv"))
    pm13758 = read_csv(os.path.join(root, KIT96, "output/results-class13758-rows545-597.csv"))
    winrows = read_csv(os.path.join(root, KIT97WIN, "output/results-class13758-winrows-574-582-585.csv"))

    # ---- 1. facts CSV structure ----
    assert len(facts) == 212, len(facts)
    by_order = {int(r["probe_order"]): r for r in facts}
    assert sorted(by_order) == list(range(492, 704)), "probe_order not contiguous 492..703"
    bounds = {"12643": (492, 544), "13758": (545, 597), "14103": (598, 650), "16513": (651, 703)}
    for cls, (lo, hi) in bounds.items():
        for o in range(lo, hi + 1):
            assert by_order[o]["serving_class"] == cls, (o, cls)
    for o in range(492, 520):
        assert by_order[o]["in_chain_r519end"] == "1", o
    for o in range(520, 704):
        assert by_order[o]["in_chain_r519end"] == "0", o
    print("facts CSV: 212 rows 492..703, class bounds OK, in_chain flags OK")

    # ---- 2. gate segment rows 492..519 (+580) vs chain state ----
    gate_by_order = {int(r["probe_order"]): r for r in gate}
    assert len(gate) == 29 and len(gate_by_order) == 29, "gate segment should be 29 rows (492..519 + 580)"
    for o in range(492, 520):
        g, f = gate_by_order[o], by_order[o]
        assert (g["key_lo"], g["key_hi"], g["legal"]) == (f["lo"], f["hi"], f["legal"]), o
        assert g["verdict"] == f["in_chain_verdict_r519end"], o
        assert g["gate_nodes_4of4"] == f["in_chain_nodes_r519end"], o
    g580, f580 = gate_by_order[580], by_order[580]
    assert (g580["key_lo"], g580["key_hi"], g580["legal"]) == (f580["lo"], f580["hi"], f580["legal"])
    print("gate segment 492..519: 28 rows match chain verdict/nodes; row 580 key matches facts")

    # ---- 3. 12643 premeasure ----
    pm = {int(r["probe_order"]): r for r in pm12643}
    assert sorted(pm) == list(range(492, 505)) + list(range(519, 530)), sorted(pm)
    for o in list(range(492, 505)) + [519]:
        v = int(pm[o]["verdict"])
        if v == 0:
            # INDET at the premeasure cap; the gate battery resolved it.
            assert o == 504, "unexpected premeasure INDET row %d" % o
            assert by_order[o]["in_chain_verdict_r519end"] == "2"
        else:
            assert str(v) == by_order[o]["in_chain_verdict_r519end"], o
    for o in range(520, 529):
        assert pm[o]["pair_status"] == "pair-identical" and pm[o]["reason"] == "clean", o
    assert pm[529]["pair_status"] == "single-pass", 529
    print("12643 premeasure: 24 rows; in-chain rows agree with chain (504 cap-INDET exempt); 520..528 pair clean; 529 single-pass")

    # ---- 4. 13758 premeasure ----
    p58 = {int(r["row"]): r for r in pm13758}
    assert sorted(p58) == list(range(545, 598)), "13758 premeasure should cover 545..597"
    for o, r in p58.items():
        f = by_order[o]
        assert (r["lo"], r["hi"], r["legal"]) == (f["lo"], f["hi"], f["legal"]), o
        assert r["pair_node_identical"] == "OK", o
    wins58 = sorted(o for o, r in p58.items() if r["result"] == "1")
    assert wins58 == [574, 582, 585], wins58
    print("13758 premeasure: 53 rows, keys/legals match facts, 50 LOSS + 3 WIN (574/582/585)")

    # ---- 5. 13758 WIN-row gate battery ----
    assert [int(r["row"]) for r in winrows] == [574, 582, 585]
    for r in winrows:
        o = int(r["row"])
        f = by_order[o]
        assert (r["key_lo"], r["key_hi"], r["legal"]) == (f["lo"], f["hi"], f["legal"]), o
        assert r["verdict"] == "1" == p58[o]["result"], o
        assert r["third_nodes_pair"] == p58[o]["third_expansions"], o
    print("13758 WIN rows 574/582/585: gate WIN(1) 4/4 agrees with 96th premeasure WIN (two-impl, node-identical third)")

    # ---- 6. 14103 premeasure ----
    p41 = {int(r["probe_order"]): r for r in pm14103}
    expected = [o for o in range(598, 650) if o != 648]
    assert sorted(p41) == expected, "14103 premeasure should be 598..649 minus 648"
    for o, r in p41.items():
        f = by_order[o]
        assert (r["key_lo"], r["key_hi"], r["legal"]) == (f["lo"], f["hi"], f["legal"]), o
    wins41 = sorted(o for o, r in p41.items() if r["verdict"] == "1")
    assert len(wins41) == 11, wins41
    assert wins41 == [598, 599, 601, 608, 617, 618, 622, 635, 636, 638, 649], wins41
    esc41 = sorted(o for o, r in p41.items() if r["escalated_from_15M_INDET"] == "yes")
    assert esc41 == [606, 608, 611, 616, 617, 618, 644], esc41
    print("14103 premeasure: 51 rows, keys/legals match facts, 40 LOSS + 11 WIN, 7 escalations")

    # ---- 7. cross-class duplicate 580 == 628 ----
    f628 = by_order[628]
    assert (f580["lo"], f580["hi"], f580["legal"]) == (f628["lo"], f628["hi"], f628["legal"]), "580/628 key mismatch"
    assert g580["verdict"] == "2" == p41[628]["verdict"], "580 gate vs 628 premeasure verdict"
    assert g580["third_nodes_pair"] == p41[628]["nodes"], "580/628 third node mismatch"
    print("cross-class duplicate 580==628: same key, gate LOSS agrees with premeasure LOSS, third %s node-identical" % g580["third_nodes_pair"])

    # ---- coverage map 520..703 ----
    status = {}
    for o in range(520, 704):
        status[o] = "none"
    for o in range(520, 529):
        status[o] = "premeasure_pair"
    status[529] = "premeasure_single_pass"
    for o in range(545, 598):
        status[o] = "premeasure_pair"
    for o in expected:
        status[o] = "premeasure_pair"
    for o in (574, 582, 585):
        status[o] = "gate_confirmed_win_unpinned"

    verdicts = {}
    for o in range(520, 530):
        v = int(pm[o]["verdict"])
        verdicts[o] = "" if v == 0 else ("WIN" if v == 1 else "LOSS")
    for o, r in p58.items():
        verdicts[o] = "WIN" if r["result"] == "1" else "LOSS"
    for o, r in p41.items():
        verdicts[o] = "WIN" if r["verdict"] == "1" else "LOSS"

    out_rows = []
    for o in range(520, 704):
        f = by_order[o]
        out_rows.append({
            "probe_order": o,
            "s5_index": f["s5_index"],
            "lo": f["lo"],
            "hi": f["hi"],
            "legal": f["legal"],
            "serving_class": f["serving_class"],
            "evidence_status": status[o],
            "verdict_if_measured": verdicts.get(o, ""),
        })
    outdir = os.path.join(KIT, "output")
    os.makedirs(outdir, exist_ok=True)
    map_path = os.path.join(outdir, "coverage-map-520-703-r519end.csv")
    with open(map_path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(out_rows)

    summary = {
        "chain_state": "r519-end",
        "chain_rows": 7735,
        "frontier": 520,
        "segment_rows_520_703": 184,
        "per_class": {},
        "per_status": {},
        "verdict_tally_premeasure_only": {"WIN": 0, "LOSS": 0},
        "gate_confirmed_win_unpinned_rows": [574, 582, 585],
        "no_evidence_rows": sorted(o for o in range(520, 704) if status[o] == "none"),
    }
    for o in range(520, 704):
        cls = by_order[o]["serving_class"]
        summary["per_class"].setdefault(cls, {"rows": 0, "none": 0, "premeasure_pair": 0, "premeasure_single_pass": 0, "gate_confirmed_win_unpinned": 0})
        summary["per_class"][cls]["rows"] += 1
        summary["per_class"][cls][status[o]] += 1
        summary["per_status"][status[o]] = summary["per_status"].get(status[o], 0) + 1
        if status[o].startswith("premeasure") and o not in (574, 582, 585):
            v = verdicts.get(o, "")
            if v:
                summary["verdict_tally_premeasure_only"][v] += 1
    # rows 530..544 (15), 648/650 (2), 651..703 (53) have no evidence;
    # premeasure_pair = 9 (12643) + 50 (13758 LOSS) + 51 (14103);
    # premeasure-only verdicts = 100 LOSS (incl. single-pass 529) + 11 WIN (14103).
    assert summary["per_status"] == {
        "premeasure_pair": 110,
        "gate_confirmed_win_unpinned": 3,
        "premeasure_single_pass": 1,
        "none": 70,
    }, summary["per_status"]
    assert summary["verdict_tally_premeasure_only"] == {"WIN": 11, "LOSS": 100}, summary["verdict_tally_premeasure_only"]
    json_path = os.path.join(outdir, "coverage-summary-r519end.json")
    with open(json_path, "w") as f:
        json.dump(summary, f, indent=1, sort_keys=True)
        f.write("\n")

    print("coverage map: %d rows -> %s" % (len(out_rows), map_path))
    print("per status: %s" % summary["per_status"])
    print("premeasure-only verdict tally: %s" % summary["verdict_tally_premeasure_only"])
    print("no-evidence rows: %d (12643: 530..544, 14103: 648/650, 16513: 651..703)" % len(summary["no_evidence_rows"]))
    print("ALL CONSISTENCY CHECKS PASS.")


if __name__ == "__main__":
    main()
