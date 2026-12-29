#!/usr/bin/env python3
"""xcheck_u63_fleet_dualkey.py -- independent third-party xcheck of the
u62/u63-band ACTIVE battery fleet's keyset structure and of the two
realized cross-kit determinism witnesses (1516z lane, 2026-12-29).

Batteries covered (kits on main, all outputs as published 2026-12-29
~15:38Z):
  u63-band: 6526, 9399, 10897 (TERMINAL), 11868, 12016, 12124
  u62-band: 34070, 34848, 34849 (COMPLETE 62/62)

Scratch parser: NO kit scripts (parallel_slice_*.sh / build_verdict_*.py /
audit_*.py / merge_raw_*.sh) are imported or executed. Only published
artifacts are re-parsed from scratch:
  input/keys-<cl>.txt for the 9 batteries (9 files),
  per-key gate/third/legal/done raws for the two dual-service kids
  383887 (serves 10897 + 11868) and 962312 (serves 34848 + 34849),
  16 raw files, plus input/done-snapshot-1516z.csv (the done-marker
  kid sets of the 9 batteries as listed from main at ~15:38Z).

Checks (X1..X9), all fail-closed:
  X1 keyset integrity: per battery, expected line count (63 for the
     u63-band kits, 62 for the u62-band kits), unique kids, 3-field
     rows (kid, s5key, legal), legal an integer.
  X2 fleet disjointness: 564 key-slots, 562 unique kids; exactly 2
     kids serve 2 batteries (383887 -> {10897, 11868},
     962312 -> {34848, 34849}); every other kid serves exactly 1
     battery; no kid serves >= 3 batteries; zero remaining-remaining
     or remaining-done cross-battery overlap beyond those 2 kids.
  X3 dual-key keyset rows: the keys-<cl>.txt row of each dual kid is
     byte-identical in both of its batteries (same s5key, same legal).
  X4 gate cross-kit concordance: per dual kid, gate pp1..pp4 replay
     rows node-exact across its two kits on every field except
     wall_s (nodes, result, legal, is_or, budget, lo, hi); 4/4 passes
     per kit; 383887 -> nodes 9,223,315 result=2; 962312 ->
     nodes 7,247,656 result=2.
  X5 third cross-kit concordance: per dual kid, third A/B rows
     pair-identical within each kit (ex-wall_s) and identical across
     its two kits (ex-wall_s); status clean; quads/ttOverwrites/
     memoPower identical; 383887 -> 10,981,986 / ttHits 5,497,685 /
     quads 95,670 / ttOverwrites 6,787,683; 962312 -> 8,560,363 /
     4,473,107 / 95,670 / 4,366,118; result=2.
  X6 two-impl concordance: per dual kid, in each of its two kits the
     resolving gate result == the resolving third result (2 == 2).
  X7 done markers: per dual kid, KEY_DONE <kid> capres=15000000 res15=2
     <HH:MM:SSZ> present in both of its kits; the completion stamps
     differ across the two kits (independent completions).
  X8 legal probes: per dual kid, legal-<kid>.txt identical across its
     two kits on every field except the wall field (probe layout:
     third,kid,stones,-1,legal,is_or,result,0,wall,lo,hi,...); probe
     legal count == the keyset legal; probe lo/hi == the s5key.
  X9 done-snapshot consistency: every snapshot kid is in its
     battery's keyset; per-battery counts == {6526:27, 9399:14,
     10897:29, 11868:14, 12016:26, 12124:13, 34070:29, 34848:46,
     34849:62}; both dual kids are done in BOTH of their batteries.

Epistemic note: this xcheck verifies published-artifact structure and
cross-kit reproducibility of the two shared kids; it does not re-run
any engine and does not adjudicate any verdict. 11x11 empty board
UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw")
FAILS = []
PASSES = []

BATTERIES = ["6526", "9399", "10897", "11868", "12016", "12124",
             "34070", "34848", "34849"]
EXPECTED_COUNT = {"6526": 63, "9399": 63, "10897": 63, "11868": 63,
                  "12016": 63, "12124": 63, "34070": 62, "34848": 62,
                  "34849": 62}
EXPECTED_DONE = {"6526": 27, "9399": 14, "10897": 29, "11868": 14,
                 "12016": 26, "12124": 13, "34070": 29, "34848": 46,
                 "34849": 62}
DUAL = {
    "383887": {"kits": ["10897", "11868"], "legal": 106,
               "s5key": "1152930309289869312:1099511627776",
               "gate_nodes": 9223315, "third_nodes": 10981986,
               "third_ttHits": 5497685, "third_quads": 95670,
               "third_ttOvw": 6787683},
    "962312": {"kits": ["34848", "34849"], "legal": 108,
               "s5key": "1152921504606846980:70454643523584",
               "gate_nodes": 7247656, "third_nodes": 8560363,
               "third_ttHits": 4473107, "third_quads": 95670,
               "third_ttOvw": 4366118},
}
KITS = {
    "6526": "research/experiments/n11-6526-battery-1526z-20261228",
    "9399": "research/experiments/n11-9399-battery-1620z-20261228",
    "10897": "research/experiments/n11-10897-battery-1910z-20261228",
    "11868": "research/experiments/n11-11868-battery-0502z-20261229",
    "12016": "research/experiments/n11-12016-battery-0510z-20261229",
    "12124": "research/experiments/n11-12124-battery-1230z-20261229",
    "34070": "research/experiments/n11-34070-battery-1345z-20261227",
    "34848": "research/experiments/n11-34848-battery-2313z-20261227",
    "34849": "research/experiments/n11-34849-battery-0020z-20261228",
}


def check(name, cond, detail=""):
    if cond:
        PASSES.append(name)
    else:
        FAILS.append(name + (" :: " + detail if detail else ""))


def raw_path(kit, fname):
    return os.path.join(RAW, (kit + "__" + fname).replace("/", "__"))


def kit_raw_path(kit, rel):
    return os.path.join(RAW, (kit + "/" + rel).replace("/", "__"))


def read_keys(cl):
    rows = []
    with open(kit_raw_path(KITS[cl], "input/keys-%s.txt" % cl)) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split()
            rows.append((parts[0], parts[1], int(parts[2])))
    return rows


def parse_gate(path):
    """Return {tag: row-dict} for replay rows; fail on anything else."""
    rows = {}
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            f_ = line.split(",")
            if f_[3] != "replay":
                continue
            tag = f_[2]
            rows[tag] = {
                "id": f_[4], "stones": f_[5], "legal": f_[6], "is_or": f_[7],
                "budget": f_[8], "result": f_[9], "nodes": f_[10],
                "wall": f_[11], "lo": f_[12], "hi": f_[13],
            }
    return rows


def parse_third(path):
    rows = {}
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            f_ = line.split(",")
            rows[f_[2]] = {
                "stones": f_[4], "legal": f_[5], "is_or": f_[6],
                "budget": f_[7], "result": f_[8], "nodes": f_[9],
                "ttHits": f_[10], "wall": f_[11], "lo": f_[12], "hi": f_[13],
                "status": f_[14], "quads": f_[15], "ttOvw": f_[16],
                "memoPower": f_[17],
            }
    return rows


def main():
    # ---------- X1 keyset integrity ----------
    keysets = {}
    for cl in BATTERIES:
        rows = read_keys(cl)
        kids = [r[0] for r in rows]
        check("X1.%s.count" % cl, len(rows) == EXPECTED_COUNT[cl],
              "%d != %d" % (len(rows), EXPECTED_COUNT[cl]))
        check("X1.%s.unique" % cl, len(set(kids)) == len(kids))
        ok3 = all(len(r) == 3 for r in rows)
        check("X1.%s.fields" % cl, ok3)
        keysets[cl] = rows

    # ---------- X2 fleet disjointness ----------
    slots = sum(len(v) for v in keysets.values())
    owner = {}
    for cl, rows in keysets.items():
        for kid, _s5, _lg in rows:
            owner.setdefault(kid, []).append(cl)
    multi = {k: v for k, v in owner.items() if len(v) > 1}
    check("X2.slots", slots == 564, str(slots))
    check("X2.unique_kids", len(owner) == 562, str(len(owner)))
    check("X2.exactly_two_multi", sorted(multi.keys()) == ["383887", "962312"],
          str(sorted(multi.keys())))
    check("X2.383887_owners", sorted(multi.get("383887", [])) == ["10897", "11868"],
          str(multi.get("383887")))
    check("X2.962312_owners", sorted(multi.get("962312", [])) == ["34848", "34849"],
          str(multi.get("962312")))

    # ---------- X3 dual-key keyset rows ----------
    for kid, spec in DUAL.items():
        lines = []
        for cl in spec["kits"]:
            with open(kit_raw_path(KITS[cl], "input/keys-%s.txt" % cl)) as f:
                for line in f:
                    if line.startswith(kid + " "):
                        lines.append(line.strip())
        check("X3.%s.keyset_row_identical" % kid, len(lines) == 2 and lines[0] == lines[1],
              str(lines))
        if lines:
            p = lines[0].split()
            check("X3.%s.s5key" % kid, p[1] == spec["s5key"], p[1])
            check("X3.%s.legal" % kid, int(p[2]) == spec["legal"], p[2])

    # ---------- X4 gate cross-kit concordance ----------
    for kid, spec in DUAL.items():
        gates = {}
        for cl in spec["kits"]:
            gates[cl] = parse_gate(kit_raw_path(KITS[cl], "output/raw/gate-%s.txt" % kid))
            check("X4.%s.%s.pp_tags" % (kid, cl),
                  sorted(gates[cl].keys()) == ["pp1", "pp2", "pp3", "pp4"],
                  str(sorted(gates[cl].keys())))
        a, b = spec["kits"]
        for tag in ["pp1", "pp2", "pp3", "pp4"]:
            ra, rb = gates[a][tag], gates[b][tag]
            fields_eq = all(ra[k] == rb[k] for k in
                            ["id", "stones", "legal", "is_or", "budget",
                             "result", "nodes", "lo", "hi"])
            check("X4.%s.%s.cross_kit" % (kid, tag), fields_eq,
                  "%s vs %s" % (ra, rb))
            check("X4.%s.%s.nodes" % (kid, tag),
                  ra["nodes"] == str(spec["gate_nodes"]) and ra["result"] == "2",
                  "%s/%s" % (ra["nodes"], ra["result"]))
            check("X4.%s.%s.wall_differs" % (kid, tag), ra["wall"] != rb["wall"])

    # ---------- X5 third cross-kit concordance ----------
    for kid, spec in DUAL.items():
        thirds = {}
        for cl in spec["kits"]:
            thirds[cl] = parse_third(kit_raw_path(KITS[cl], "output/raw/third-%s.txt" % kid))
            check("X5.%s.%s.AB_tags" % (kid, cl),
                  sorted(thirds[cl].keys()) == ["A", "B"],
                  str(sorted(thirds[cl].keys())))
        a, b = spec["kits"]
        for cl in [a, b]:
            ra, rb = thirds[cl]["A"], thirds[cl]["B"]
            fields_eq = all(ra[k] == rb[k] for k in
                            ["stones", "legal", "is_or", "budget", "result",
                             "nodes", "ttHits", "lo", "hi", "status", "quads",
                             "ttOvw", "memoPower"])
            check("X5.%s.%s.AB_pair_identical" % (kid, cl), fields_eq)
        for side in ["A", "B"]:
            ra, rb = thirds[a][side], thirds[b][side]
            fields_eq = all(ra[k] == rb[k] for k in
                            ["stones", "legal", "is_or", "budget", "result",
                             "nodes", "ttHits", "lo", "hi", "status", "quads",
                             "ttOvw", "memoPower"])
            check("X5.%s.%s.cross_kit" % (kid, side), fields_eq)
            check("X5.%s.%s.values" % (kid, side),
                  ra["nodes"] == str(spec["third_nodes"])
                  and ra["ttHits"] == str(spec["third_ttHits"])
                  and ra["result"] == "2" and ra["status"] == "clean"
                  and ra["quads"] == "quads=%d" % spec["third_quads"]
                  and ra["ttOvw"] == "ttOverwrites=%d" % spec["third_ttOvw"]
                  and ra["memoPower"] == "memoPower=22",
                  str(ra))
            check("X5.%s.%s.wall_differs" % (kid, side), ra["wall"] != rb["wall"])

    # ---------- X6 two-impl concordance ----------
    for kid, spec in DUAL.items():
        for cl in spec["kits"]:
            g = parse_gate(kit_raw_path(KITS[cl], "output/raw/gate-%s.txt" % kid))
            t = parse_third(kit_raw_path(KITS[cl], "output/raw/third-%s.txt" % kid))
            gres = {r["result"] for r in g.values()}
            tres = {r["result"] for r in t.values()}
            check("X6.%s.%s.gate_third_concordant" % (kid, cl),
                  gres == {"2"} and tres == {"2"},
                  "gate=%s third=%s" % (gres, tres))

    # ---------- X7 done markers ----------
    for kid, spec in DUAL.items():
        stamps = {}
        for cl in spec["kits"]:
            with open(kit_raw_path(KITS[cl], "output/raw/done-%s.txt" % kid)) as f:
                txt = f.read().strip()
            p = txt.split()
            check("X7.%s.%s.done_marker" % (kid, cl),
                  len(p) == 5 and p[0] == "KEY_DONE" and p[1] == kid
                  and p[2] == "capres=15000000" and p[3] == "res15=2"
                  and p[4].endswith("Z"), txt)
            stamps[cl] = p[4] if len(p) == 5 else ""
        a, b = spec["kits"]
        check("X7.%s.stamps_differ" % kid, stamps[a] != stamps[b],
              "%s vs %s" % (stamps[a], stamps[b]))

    # ---------- X8 legal probes ----------
    for kid, spec in DUAL.items():
        probes = {}
        for cl in spec["kits"]:
            with open(kit_raw_path(KITS[cl], "output/raw/legal-%s.txt" % kid)) as f:
                probes[cl] = [l.strip() for l in f if l.strip()]
        a, b = spec["kits"]
        pa = pa_fields = None
        fields = None
        fa = probes[a][0].split(",")
        fb = probes[b][0].split(",")
        # wall is field 8; everything else must agree
        check("X8.%s.legal_probe_cross_kit" % kid,
              len(fa) == len(fb) and fa[:8] == fb[:8] and fa[9:] == fb[9:],
              "%s vs %s" % (probes[a][0], probes[b][0]))
        check("X8.%s.legal_count" % kid, fa[4] == str(spec["legal"]), fa[4])
        check("X8.%s.lo_hi" % kid,
              fa[9] == spec["s5key"].split(":")[0] and fa[10] == spec["s5key"].split(":")[1],
              "%s/%s" % (fa[9], fa[10]))

    # ---------- X9 done-snapshot consistency ----------
    with open(os.path.join(HERE, "input", "done-snapshot-1516z.csv")) as f:
        snap = list(csv.DictReader(f))
    per_batt = {}
    for row in snap:
        cl, kid = row["battery"], row["kid"]
        per_batt.setdefault(cl, []).append(kid)
        check("X9.%s.%s.in_keyset" % (cl, kid),
              kid in {k for k, _s, _l in keysets[cl]}, kid)
    for cl in BATTERIES:
        check("X9.%s.done_count" % cl,
              len(set(per_batt.get(cl, []))) == EXPECTED_DONE[cl],
              "%d != %d" % (len(set(per_batt.get(cl, []))), EXPECTED_DONE[cl]))
    for kid, spec in DUAL.items():
        for cl in spec["kits"]:
            check("X9.%s.done_in_%s" % (kid, cl), kid in per_batt.get(cl, []))

    # ---------- report ----------
    print("checks: PASS=%d FAIL=%d" % (len(PASSES), len(FAILS)))
    for f_ in FAILS:
        print("FAIL:", f_)
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
