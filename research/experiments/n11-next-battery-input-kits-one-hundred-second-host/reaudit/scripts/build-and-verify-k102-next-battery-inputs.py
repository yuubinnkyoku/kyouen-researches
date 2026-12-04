#!/usr/bin/env python3
"""one-hundred-second host: ready-to-run next-battery input kits for the
two r528-end frontier segments that still had no published battery
inputs - class 13758 rows 545..597 (gate battery for the 50
premeasure-LOSS rows) and class 14103 rows 598..650 (full segment
battery: 11 premeasure WIN candidates first, then 40 premeasure LOSS
rows, then the two fresh rows 648/650 that have no premeasure).

Audit-only host, published bytes only. This script

  1. rebuilds the s5 chain from the k20 head cache through the
     published increment/extension rows to r528-end and asserts the
     published r528-end pin (extension-pins.json, no hand
     transcription), so every freshness check below is anchored to
     the pinned chain state;
  2. re-derives the two row sets from the published premeasure
     evidence (96th 13758 results CSV, recovered 14103 premeasure
     CSV) and cross-checks keys/legal/verdicts against the r528end
     facts CSV and the 99th coverage map;
  3. --build writes the input files (format identical to the 97th
     kit input/ CSVs and the 100th host battery kit:
     `target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0`) plus sha256 manifests
     (100th-host manifest format);
  4. always verifies: every published input file byte-identical to
     the regeneration, manifest sha256, format, facts-CSV
     agreement, chain absence, and byte-identity with the
     corresponding 99th frontier-inputs lines (rows 545..650).

Usage:
  build-and-verify-k102-next-battery-inputs.py <repo_root> <kit_dir> [--build]

Standard 11x11 empty board: UNKNOWN. Nothing here adopts a verdict;
all rows are adoption-pending scratch.
"""
import csv
import hashlib
import json
import os
import re
import sys

FAIL = []


def check(cond, msg):
    if not cond:
        FAIL.append(msg)
        print("FAIL:", msg)
    return cond


def sha(b):
    return hashlib.sha256(b).hexdigest()


def load_cache(path):
    lines = open(path, "rb").read().decode().split("\n")
    assert lines[-1] == ""
    return lines[0], lines[:-1][1:]


def row_key(row):
    p = row.split(",")
    return (len(p[1]), p[1], len(p[2]), p[2])


def serialize(header, rows):
    return ("\n".join([header] + sorted(rows, key=row_key)) + "\n").encode()


def rebuild_chain(root):
    """Same ladder as the 97th replay / 101st verification: k20 head -> r528-end."""
    head = os.path.join(root, "research/experiments/n11-k20-415108-15m-adoption-20261129/output/merged/merged-exact-s5-chain-plus-k20-415108-15m-20261129.cache")
    inc55 = os.path.join(root, "research/experiments/n11-k314-end-refresh-worklist-fifty-fifth-host/scen/chain-k314-end-increment-rows.json")
    inc90 = os.path.join(root, "research/experiments/n11-r438-end-chain-increment-kit-ninetieth-host/scen/chain-r438-end-increment-rows.json")
    rows91 = os.path.join(root, "research/experiments/n11-r445-end-chain-extension-kit-ninety-first-host/scen/chain-r445-end-extension-rows.json")
    rows94 = os.path.join(root, "research/experiments/n11-r452-end-chain-extension-kit-ninety-fourth-host/scen/chain-r452-end-extension-rows.json")
    rows95 = os.path.join(root, "research/experiments/n11-r491-end-chain-extension-kit-ninety-fifth-host/scen/chain-r491-end-extension-rows.json")
    rows97 = os.path.join(root, "research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/scen/chain-r519-end-extension-rows.json")
    ext528 = os.path.join(root, "research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/scen/chain-r528-end-extension-rows.json")

    header, rows = load_cache(head)
    present = {row_key(r): r for r in rows}
    assert sha(serialize(header, rows)) == "a6dfdd15854850dbfa28efdbe08b72472ed09f6ad8aa342adbd204a32469a5b5", "k20 head sha mismatch"

    def ins(lo, hi, result, nodes):
        row = "s5verdict,%d,%d,5,%d,%d" % (lo, hi, result, nodes)
        k = row_key(row)
        if k in present:
            assert present[k] == row, "CONFLICT %s" % row
            return
        present[k] = row
        rows.append(row)

    for item in json.load(open(inc55)):
        ins(*item[1])
    for item in json.load(open(inc90)):
        ins(*item[1])
    for label, v in json.load(open(rows91)):
        ins(*v)
    for label, v in json.load(open(rows94)):
        ins(*v)
    for path in ("research/log/2026-12-03-n11-class5687-453-458-six-loss-rows-ninety-fourth-host-second-log.md",
                 "research/log/2026-12-03-n11-class5687-459-464-six-loss-rows-ninety-fourth-host-third-log.md"):
        txt = open(os.path.join(root, path)).read()
        for m in re.finditer(r"- (\d{3}) = s5 .*?chain row `s5verdict,(\d+),(\d+),5,(\d),(\d+)`", txt, re.S):
            ins(int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5)))
    for label, v in json.load(open(rows95)):
        ins(*v)
    for label, v in json.load(open(rows97)):
        ins(*v)
    for label, v in json.load(open(ext528)):
        ins(*v)
    return header, rows, present


def input_line(lo, hi, legal):
    return "target,0,5,%s,%s,%s,0,0,0,0,0\n" % (lo, hi, legal)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    build = "--build" in sys.argv
    root, kit = args[0], args[1]

    # --- 1. chain rebuild to r528-end, pin assertion ---
    header, rows, present = rebuild_chain(root)
    h = sha(serialize(header, rows))
    pins = json.load(open(os.path.join(
        root, "research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/scen/extension-pins.json")))
    check(h == pins["r528-end"][0][0], "r528-end rebuild %s != published pin" % h)
    print("chain rebuilt: rows=%d sha=%s (r528-end pin MATCH)" % (len(rows), h[:16]))

    # --- published evidence ---
    facts = {int(r["probe_order"]): r for r in csv.DictReader(open(os.path.join(
        root, "research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output/worklist-facts-492-703-r528end.csv")))}
    pm13758 = {int(r["row"]): r for r in csv.DictReader(open(os.path.join(
        root, "research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv")))}
    pm14103 = {int(r["probe_order"]): r for r in csv.DictReader(open(os.path.join(
        root, "research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/premeasure-14103-598-649-ninetysixth-host.csv")))}
    cov = {int(r["probe_order"]): r for r in csv.DictReader(open(os.path.join(
        root, "research/experiments/n11-r528-end-cross-host-audit-kit-ninety-ninth-host/output/coverage-map-520-703-r528end.csv")))}
    frontier = [l for l in open(os.path.join(
        root, "research/experiments/n11-r528-end-cross-host-audit-kit-ninety-ninth-host/output/frontier-inputs-529-703.csv")).read().split("\n") if l.strip()]
    check(len(frontier) == 175, "frontier inputs row count %d" % len(frontier))
    frontier_by_row = {529 + i: l for i, l in enumerate(frontier)}

    # --- 2. derive row sets from premeasure evidence ---
    # 13758: 53 rows 545..597, WIN set must be exactly {574, 582, 585}
    # (gate-confirmed by the 97th host), gate battery = the 50 LOSS rows.
    check(len(pm13758) == 53, "96th 13758 CSV rows %d" % len(pm13758))
    win13758 = sorted(r for r in pm13758 if pm13758[r]["result"] == "1")
    check(win13758 == [574, 582, 585], "13758 WIN set %s" % win13758)
    set13758 = sorted(r for r in pm13758 if pm13758[r]["result"] == "2")
    check(len(set13758) == 50, "13758 LOSS set size %d" % len(set13758))
    check(sorted(set13758 + win13758) == list(range(545, 598)), "13758 CSV rows not 545..597")

    # 14103: 51 premeasure rows in 598..650 (648/650 absent), WIN set must be
    # exactly the 11 rows listed by the 101st-host verification.
    check(len(pm14103) == 51, "recovered 14103 CSV rows %d" % len(pm14103))
    win14103 = sorted(r for r in pm14103 if pm14103[r]["verdict"] == "1")
    check(win14103 == [598, 599, 601, 608, 617, 618, 622, 635, 636, 638, 649],
          "14103 WIN set %s" % win14103)
    loss14103 = sorted(r for r in pm14103 if pm14103[r]["verdict"] == "2")
    check(len(loss14103) == 40, "14103 LOSS set size %d" % len(loss14103))
    check(648 not in pm14103 and 650 not in pm14103, "648/650 unexpectedly in premeasure CSV")
    set14103 = list(range(598, 651))
    check(sorted(list(pm14103.keys()) + [648, 650]) == set14103, "14103 coverage not 598..650")

    # --- 3. per-row checks: facts CSV, coverage map, chain absence, premeasure agreement ---
    def check_row(row, serving_class, premeasure, pm_key_fields, pm_verdict_field):
        f = facts[row]
        check(f["serving_class"] == serving_class, "row %d serving_class %s" % (row, f["serving_class"]))
        check(f["in_chain_r528end"] == "0", "row %d facts say in-chain" % row)
        k = (len(f["lo"]), f["lo"], len(f["hi"]), f["hi"])
        check(k not in present, "row %d key %s:%s ALREADY IN r528-end chain" % (row, f["lo"], f["hi"]))
        if premeasure is not None and row in premeasure:
            p = premeasure[row]
            klo, khi, kl = pm_key_fields(p)
            check(klo == f["lo"] and khi == f["hi"] and kl == f["legal"],
                  "row %d key/legal vs premeasure CSV" % row)
            v = pm_verdict_field(p)
            c = cov[row]
            expect = "WIN" if v == "1" else ("LOSS" if v == "2" else "INDET")
            check(c["verdict_if_measured"] == expect,
                  "row %d coverage %s vs premeasure %s" % (row, c["verdict_if_measured"], expect))
            check(c["lo"] == f["lo"] and c["hi"] == f["hi"] and c["legal"] == f["legal"],
                  "row %d coverage key/legal vs facts" % row)
        else:
            check(cov[row]["evidence_status"] == "none", "row %d coverage status %s" % (row, cov[row]["evidence_status"]))
        # input line byte-identity with the 99th frontier-inputs line
        line = input_line(f["lo"], f["hi"], f["legal"])
        check(line == frontier_by_row[row] + "\n",
              "row %d input line != frontier-inputs line" % row)
        return line

    lines13758 = {}
    for row in set13758:
        lines13758[row] = check_row(row, "13758", pm13758,
                                    lambda p: (p["lo"], p["hi"], p["legal"]),
                                    lambda p: p["result"])
    for row in win13758:
        # WIN rows are NOT in the gate-battery kit (already gate-confirmed);
        # still assert their facts/coverage agreement for the record.
        f = facts[row]
        check(cov[row]["evidence_status"] == "gate_confirmed_win_unpinned",
              "row %d coverage status %s" % (row, cov[row]["evidence_status"]))
        p = pm13758[row]
        check(p["result"] == "1" and p["lo"] == f["lo"] and p["hi"] == f["hi"] and p["legal"] == f["legal"],
              "row %d WIN premeasure agreement" % row)

    lines14103 = {}
    for row in set14103:
        lines14103[row] = check_row(row, "14103", pm14103,
                                    lambda p: (p["key_lo"], p["key_hi"], p["legal"]),
                                    lambda p: p["verdict"])

    # known cross-class duplicate: 13758 row 580 == 14103 row 628
    check(facts[580]["lo"] == facts[628]["lo"] and facts[580]["hi"] == facts[628]["hi"],
          "cross-class duplicate 580==628 violated")
    check(lines13758[580].strip() == lines14103[628].strip(), "580/628 input lines differ")
    print("row sets: 13758 gate battery %d rows (WIN %s excluded, already gate-confirmed); 14103 battery %d rows (11 WIN / 40 LOSS / 2 fresh)"
          % (len(set13758), win13758, len(set14103)))

    # --- 4. write / verify kit files ---
    def notes_13758(row):
        p = pm13758[row]
        return "%d result=%s nodes=%s cap=%s\n" % (row, p["result"], p["third_expansions"], p["cap"])

    def notes_14103(row):
        if row in pm14103:
            p = pm14103[row]
            esc = " escalated30M" if p.get("escalated_from_15M_INDET", "").strip() else ""
            return "%d verdict=%s nodes=%s cap=%s%s\n" % (row, p["verdict"], p["nodes"], p["final_cap"], esc)
        return "%d fresh (no premeasure)\n" % row

    kits = [
        ("input/13758-loss-gate-battery", set13758, lines13758,
         "input-manifest-13758-loss-gate-battery.txt",
         "premeasure-notes-13758-loss-gate-battery.txt", notes_13758),
        ("input/14103-battery-598-650", set14103, lines14103,
         "input-manifest-14103-598-650.txt",
         "premeasure-notes-14103-598-650.txt", notes_14103),
    ]
    for sub, rowset, lines, manifest_name, notes_name, notes_fn in kits:
        d = os.path.join(kit, sub)
        if build:
            os.makedirs(d, exist_ok=True)
        man = []
        for row in rowset:
            name = "r%d.input.csv" % row
            content = lines[row]
            f = facts[row]
            man.append("%s sha256=%s s5=%s lo=%s hi=%s legal=%s\n" % (
                name, sha(content.encode()), f["s5_index"], f["lo"], f["hi"], f["legal"]))
            path = os.path.join(d, name)
            if build:
                open(path, "w").write(content)
            raw = open(path, "rb").read()
            check(raw == content.encode(), "%s/%s bytes differ from regeneration" % (sub, name))
            check(sha(raw) == man[-1].split("sha256=")[1].split()[0], "%s/%s manifest sha mismatch" % (sub, name))
        mpath = os.path.join(d, manifest_name)
        mcontent = "".join(man)
        if build:
            open(mpath, "w").write(mcontent)
        check(open(mpath).read() == mcontent, "%s manifest bytes differ" % sub)
        npath = os.path.join(d, notes_name)
        ncontent = "".join(notes_fn(row) for row in rowset)
        if build:
            open(npath, "w").write(ncontent)
        check(open(npath).read() == ncontent, "%s notes bytes differ" % sub)
        print("%s: %d input files + manifest + premeasure notes verified (sha256, format, facts, chain-absent, frontier-identity)"
              % (sub, len(rowset)))

    print("FAILURES: %d" % len(FAIL))
    if FAIL:
        sys.exit(1)
    print("K102 NEXT-BATTERY INPUT KITS BUILD+VERIFY PASS")


if __name__ == "__main__":
    main()
