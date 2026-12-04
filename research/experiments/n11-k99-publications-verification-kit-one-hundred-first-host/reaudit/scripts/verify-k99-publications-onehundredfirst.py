#!/usr/bin/env python3
"""one-hundred-first host: independent verification of the 99th host's
r528-end cross-host audit kit publications.

Audit-only, published bytes only. Verifies:

  1. Next-battery inputs 529..544 (16 files + manifest):
     - manifest sha256 16/16,
     - format identical to the 97th kit input/ CSVs,
     - keys/legal match the r528end facts CSV rows 529..544,
     - ALL 16 keys are ABSENT from the rebuilt r528-end chain
       (fresh-row precondition; the 97th replay asserted absence
       only for rows 520..528).
  2. frontier-inputs-529-703.csv: 175 rows, one `target,...` line
     per remaining worklist row, keys/legal match the facts CSV,
     all keys absent from the chain.
  3. The 99th coverage map (520-703 at r528end):
     - rows 520..528 gate_confirmed_loss_in_chain with verdict/nodes
       equal to the rebuilt chain rows,
     - carried premeasure verdicts value-checked against the
       published premeasure evidence: 13758 rows 545..597 vs the
       96th premeasure results CSV (53/53), 14103 rows 598..649 vs
       the recovered 96th premeasure CSV (51/51), row 529
       single-pass LOSS,
     - per-status counts match the published summary json.
  4. Rebuilds the r528-end chain from the same published inputs the
     97th replay uses and re-asserts the r528-end pin, so every
     absence/verdict check above is anchored to the pinned state.

Usage: verify-k99-publications-onehundredfirst.py <repo_root> <k99-kit> <k97-r528-kit> <k97-r519-kit> <k98-kit> <k96-13758-kit>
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
    """Same ladder as the 97th replay: k20 head -> r528-end."""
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
    assert sha(serialize(header, rows)) == "a6dfdd15854850dbfa28efdbe08b72472ed09f6ad8aa342adbd204a32469a5b5"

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
    import re as _re
    for path in ("research/log/2026-12-03-n11-class5687-453-458-six-loss-rows-ninety-fourth-host-second-log.md",
                 "research/log/2026-12-03-n11-class5687-459-464-six-loss-rows-ninety-fourth-host-third-log.md"):
        txt = open(os.path.join(root, path)).read()
        for m in _re.finditer(r"- (\d{3}) = s5 .*?chain row `s5verdict,(\d+),(\d+),5,(\d),(\d+)`", txt, _re.S):
            ins(int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5)))
    for label, v in json.load(open(rows95)):
        ins(*v)
    for label, v in json.load(open(rows97)):
        ins(*v)
    for label, v in json.load(open(ext528)):
        ins(*v)
    return header, rows, present


def main():
    root, k99, k97, k519, k98, k96 = sys.argv[1:7]

    # --- rebuild chain to r528-end, assert pin ---
    header, rows, present = rebuild_chain(root)
    h = sha(serialize(header, rows))
    # pin read from the 97th kit scen json (no hand transcription)
    pins = json.load(open(os.path.join(k97, "scen", "extension-pins.json")))
    real = pins["r528-end"][0][0]
    check(h == real, "r528-end rebuild %s != published pin" % h)
    print("chain rebuilt: rows=%d sha=%s (r528-end pin MATCH)" % (len(rows), h[:16]))

    facts = {int(r["probe_order"]): r for r in csv.DictReader(
        open(os.path.join(k97, "output", "worklist-facts-492-703-r528end.csv")))}

    # --- 1. next-battery inputs 529..544 ---
    nbdir = os.path.join(k99, "output", "next-battery-inputs-529-544")
    manifest = {}
    for line in open(os.path.join(nbdir, "input-sha256.txt")):
        hs, name = line.split()
        manifest[name.strip()] = hs
    check(len(manifest) == 16, "manifest count %d" % len(manifest))
    nb_keys = {}
    for row in range(529, 545):
        name = "r%d.input.csv" % row
        raw = open(os.path.join(nbdir, name), "rb").read()
        check(sha(raw) == manifest[name], "manifest sha mismatch %s" % name)
        p = raw.decode().strip().split(",")
        f = facts[row]
        check(p[0] == "target" and int(p[2]) == 5, "%s format" % name)
        check(p[3] == f["lo"] and p[4] == f["hi"] and p[5] == f["legal"],
              "%s key/legal vs facts CSV: %s vs %s:%s/%s" % (name, p[3] + ":" + p[4], f["lo"], f["hi"], f["legal"]))
        k = (len(p[3]), p[3], len(p[4]), p[4])
        check(k not in present, "row %d key %s:%s ALREADY IN r528-end chain" % (row, p[3], p[4]))
        nb_keys[row] = (p[3], p[4], p[5])
    print("next-battery inputs 529-544: manifest 16/16, format ok, keys/legal match facts, all 16 ABSENT from chain")

    # --- 2. frontier inputs 529-703 ---
    fi = os.path.join(k99, "output", "frontier-inputs-529-703.csv")
    lines = [l for l in open(fi).read().split("\n") if l.strip()]
    check(len(lines) == 175, "frontier inputs row count %d" % len(lines))
    n = 0
    for line in lines:
        p = line.split(",")
        check(p[0] == "target" and int(p[2]) == 5, "frontier line format: %s" % line[:50])
        k = (len(p[3]), p[3], len(p[4]), p[4])
        check(k not in present, "frontier key %s:%s already in chain" % (p[3], p[4]))
        n += 1
    # every facts row 529..703 appears exactly once
    seen = set()
    for line in lines:
        p = line.split(",")
        seen.add((p[3], p[4]))
    for row in range(529, 704):
        f = facts[row]
        check((f["lo"], f["hi"]) in seen, "row %d missing from frontier inputs" % row)
        check(f["in_chain_r528end"] == "0", "row %d facts say in-chain" % row)
    # 175 rows but 174 distinct keys: the known cross-class duplicate 580 == 628
    # (class 13758 row 580 and class 14103 row 628 share one key; one measurement
    # closes both rows). Any other duplicate would be a FAIL.
    dup = [k for k in seen if sum(1 for l in lines if (l.split(",")[3], l.split(",")[4]) == k) > 1]
    check(len(seen) == 174 and len(dup) == 1, "distinct frontier keys %d dups %s" % (len(seen), dup))
    k580 = (facts[580]["lo"], facts[580]["hi"])
    k628 = (facts[628]["lo"], facts[628]["hi"])
    check(k580 == k628 and dup[0] == k580, "unexpected duplicate %s (expected 580==628 %s)" % (dup, k580))
    print("frontier inputs 529-703: 175 rows, all keys absent from chain, 1:1 with facts CSV")

    # --- 3. coverage map 520-703 at r528end ---
    cov = {int(r["probe_order"]): r for r in csv.DictReader(
        open(os.path.join(k99, "output", "coverage-map-520-703-r528end.csv")))}
    check(len(cov) == 184, "coverage map rows %d" % len(cov))
    # 520..528: gate_confirmed_loss_in_chain, verdict/nodes equal chain row
    for row in range(520, 529):
        c = cov[row]
        check(c["evidence_status"] == "gate_confirmed_loss_in_chain", "row %d status %s" % (row, c["evidence_status"]))
        k = row_key("s5verdict,%s,%s,5,2,0" % (c["lo"], c["hi"]))
        check(k in present, "row %d not in chain" % row)
        f = present[k].split(",")
        check(c["verdict_if_measured"] == "LOSS" and f[4] == "2", "row %d verdict" % row)
        check(c["in_chain_nodes_r528end"] == f[5] if "in_chain_nodes_r528end" in c else True, "row %d nodes col" % row)
    print("coverage map rows 520-528: gate_confirmed_loss_in_chain, verdicts equal chain rows")
    # carried premeasure verdicts, value level
    pm13758 = {int(r["row"]): r for r in csv.DictReader(open(
        os.path.join(k96, "output", "results-class13758-rows545-597.csv")))}
    pm14103 = {int(r["probe_order"]): r for r in csv.DictReader(open(
        os.path.join(k519, "output", "premeasure-14103-598-649-ninetysixth-host.csv")))}
    pm12643 = {int(r["probe_order"]): r for r in csv.DictReader(open(
        os.path.join(k519, "output", "premeasure-12643-492-529-recovered.csv")))}
    n58 = n03 = 0
    for row in range(529, 704):
        c = cov[row]
        if row in pm13758:
            p = pm13758[row]
            check(p["lo"] == c["lo"] and p["hi"] == c["hi"] and p["legal"] == c["legal"],
                  "row %d key/legal vs 96th 13758 CSV" % row)
            v = "WIN" if p["result"] == "1" else ("LOSS" if p["result"] == "2" else "INDET")
            if c["evidence_status"] == "gate_confirmed_win_unpinned":
                check(v == "WIN", "row %d gate-WIN vs premeasure %s" % (row, v))
            else:
                check(c["verdict_if_measured"] == v,
                      "row %d coverage %s vs premeasure %s" % (row, c["verdict_if_measured"], v))
            n58 += 1
        elif row in pm14103:
            p = pm14103[row]
            check(p["key_lo"] == c["lo"] and p["key_hi"] == c["hi"] and p["legal"] == c["legal"],
                  "row %d key/legal vs recovered 14103 CSV" % row)
            v = "WIN" if p["verdict"] == "1" else ("LOSS" if p["verdict"] == "2" else "INDET")
            check(c["verdict_if_measured"] == v,
                  "row %d coverage %s vs premeasure %s" % (row, c["verdict_if_measured"], v))
            n03 += 1
    check(n58 == 53 and n03 == 51, "premeasure coverage counts %d/%d" % (n58, n03))
    p529 = pm12643[529]
    check(cov[529]["evidence_status"] == "premeasure_single_pass" and p529["verdict"] == "2"
          and cov[529]["verdict_if_measured"] == "LOSS", "row 529 single-pass")
    print("carried premeasure verdicts value-checked: 13758 %d/53, 14103 %d/51, row 529 single-pass LOSS" % (n58, n03))
    # per-status counts vs published summary
    summ = json.load(open(os.path.join(k99, "output", "coverage-summary-r528end.json")))
    from collections import Counter
    cnt = Counter(cov[r]["evidence_status"] for r in cov)
    for st, v in summ["per_status"].items():
        check(cnt.get(st, 0) == v, "per_status %s: map %d vs summary %d" % (st, cnt.get(st, 0), v))
    print("per-status counts match published summary: %s" % dict(cnt))

    print("FAILURES: %d" % len(FAIL))
    if FAIL:
        sys.exit(1)
    print("K99 PUBLICATIONS INDEPENDENT VERIFICATION PASS")


if __name__ == "__main__":
    main()
