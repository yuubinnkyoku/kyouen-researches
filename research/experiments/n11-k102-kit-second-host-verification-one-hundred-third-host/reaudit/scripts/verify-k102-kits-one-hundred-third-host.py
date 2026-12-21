#!/usr/bin/env python3
"""one-hundred-third host (audit-only): independent second-host
verification of the 102nd host's next-battery input kits (class 13758
gate battery, 50 rows; class 14103 battery 598-650, 53 rows).

Written independently of the 102nd host's build-and-verify script (which
was also replayed unchanged on this host; see audit-logs.txt section A).
Published bytes only; no measurements; no verdict is consumed.

Sections
  B. independent chain rebuild k20 head -> r528-end with a FULL pin
     ladder (r519-end from the 97th pins file, then r520-end .. r528-end
     after each extension row) - a stronger assertion than the 102nd
     script's single end pin;
  C. per-row kit verification re-derived from evidence: format, manifest
     sha256 + s5 index, facts-CSV agreement, chain absence, premeasure
     key/legal/verdict agreement, coverage-map value agreement,
     byte-identity with the 99th frontier-inputs lines, notes
     regeneration, cross-class duplicate 580==628;
  D. negative control (in-chain row 520 detected; facts in_chain flag vs
     rebuilt-chain membership on rows 492..528) and coverage-summary
     recount;
  E. value-level raws-vs-CSV checks the 102nd script does not perform:
     13758 passA/passB raws vs results CSV (verdict/nodes/key/legal,
     pair node-identity), 14103 A/B raws vs recovered CSV (51/51,
     escalation structure), and the 30M advisory numbers quoted in the
     102nd README/log prose (572 near-cap, 597 30M, the 7 escalated
     14103 rows, 608 largest third WIN).

Usage: verify-k102-kits-one-hundred-third-host.py <repo_root>

Standard 11x11 empty board: UNKNOWN. All rows adoption-pending scratch.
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


def sha256(b):
    return hashlib.sha256(b).hexdigest()


# ---------------------------------------------------------------- chain
def parse_cache(path):
    raw = open(path, "rb").read().decode()
    lines = raw.split("\n")
    assert lines[-1] == "", "cache must end with newline"
    return lines[0], lines[1:-1]


def rkey(row):
    p = row.split(",")
    return (len(p[1]), p[1], len(p[2]), p[2])


def chain_bytes(header, rows):
    ordered = sorted(rows, key=rkey)
    return ("\n".join([header] + ordered) + "\n").encode()


class Chain:
    def __init__(self, header, rows):
        self.header = header
        self.rows = list(rows)
        self.index = {}
        for r in self.rows:
            k = rkey(r)
            assert k not in self.index, "duplicate key in source"
            self.index[k] = r

    def insert(self, lo, hi, result, nodes):
        row = "s5verdict,%d,%d,5,%d,%d" % (lo, hi, result, nodes)
        k = rkey(row)
        if k in self.index:
            assert self.index[k] == row, "CONFLICT %s" % row
            return False
        self.index[k] = row
        self.rows.append(row)
        return True

    def digest(self):
        return sha256(chain_bytes(self.header, self.rows))


def rebuild(root):
    head = os.path.join(root, "research/experiments/n11-k20-415108-15m-adoption-20261129/output/merged/merged-exact-s5-chain-plus-k20-415108-15m-20261129.cache")
    header, rows = parse_cache(head)
    ch = Chain(header, rows)
    check(ch.digest() == "a6dfdd15854850dbfa28efdbe08b72472ed09f6ad8aa342adbd204a32469a5b5",
          "k20 head digest mismatch")

    def jload(p):
        return json.load(open(os.path.join(root, p)))

    for item in jload("research/experiments/n11-k314-end-refresh-worklist-fifty-fifth-host/scen/chain-k314-end-increment-rows.json"):
        ch.insert(*item[1])
    for item in jload("research/experiments/n11-r438-end-chain-increment-kit-ninetieth-host/scen/chain-r438-end-increment-rows.json"):
        ch.insert(*item[1])
    for label, v in jload("research/experiments/n11-r445-end-chain-extension-kit-ninety-first-host/scen/chain-r445-end-extension-rows.json"):
        ch.insert(*v)
    for label, v in jload("research/experiments/n11-r452-end-chain-extension-kit-ninety-fourth-host/scen/chain-r452-end-extension-rows.json"):
        ch.insert(*v)
    for lp in ("research/log/2026-12-03-n11-class5687-453-458-six-loss-rows-ninety-fourth-host-second-log.md",
               "research/log/2026-12-03-n11-class5687-459-464-six-loss-rows-ninety-fourth-host-third-log.md"):
        txt = open(os.path.join(root, lp)).read()
        for m in re.finditer(r"- (\d{3}) = s5 .*?chain row `s5verdict,(\d+),(\d+),5,(\d),(\d+)`", txt, re.S):
            ch.insert(int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5)))
    for label, v in jload("research/experiments/n11-r491-end-chain-extension-kit-ninety-fifth-host/scen/chain-r491-end-extension-rows.json"):
        ch.insert(*v)
    for label, v in jload("research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/scen/chain-r519-end-extension-rows.json"):
        ch.insert(*v)

    pins519 = jload("research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/scen/extension-pins.json")
    check(ch.digest() == pins519["r519-end"][0][0],
          "r519-end digest %s != published pin" % ch.digest())
    n519 = len(ch.rows)

    pins528 = jload("research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/scen/extension-pins.json")
    for label, v in jload("research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/scen/chain-r528-end-extension-rows.json"):
        ch.insert(*v)
        tag = label if isinstance(label, str) else "r%d" % v[0]
        expect = pins528.get(tag + "-end")
        if expect is None:
            FAIL.append("no pin for %s" % tag)
        else:
            check(ch.digest() == expect[0][0], "%s pin mismatch" % tag)
    check(ch.digest() == pins528["r528-end"][0][0], "final r528-end pin mismatch")
    return ch, n519


# ---------------------------------------------------------------- main
def main():
    root = sys.argv[1]
    kit = os.path.join(root, "research/experiments/n11-next-battery-input-kits-one-hundred-second-host")

    print("--- Section B: independent chain rebuild with full pin ladder ---")
    ch, n519 = rebuild(root)
    print("k20 head -> r519-end: %d rows (pin MATCH) -> r528-end: %d rows, sha256 %s (all 9 per-row pins MATCH)"
          % (n519, len(ch.rows), ch.digest()[:16]))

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
    check(len(frontier) == 175, "frontier rows %d" % len(frontier))
    frontier_by_row = {529 + i: l for i, l in enumerate(frontier)}

    print("--- Section C: per-row kit verification (independent re-derivation) ---")
    # row sets from premeasure evidence
    check(len(pm13758) == 53, "13758 CSV rows %d" % len(pm13758))
    win13758 = sorted(r for r in pm13758 if pm13758[r]["result"] == "1")
    check(win13758 == [574, 582, 585], "13758 WIN set %s" % win13758)
    set13758 = sorted(r for r in pm13758 if pm13758[r]["result"] == "2")
    check(len(set13758) == 50, "13758 LOSS count %d" % len(set13758))
    check(sorted(pm13758) == list(range(545, 598)), "13758 rows not 545..597")
    check(len(pm14103) == 51, "14103 CSV rows %d" % len(pm14103))
    win14103 = sorted(r for r in pm14103 if pm14103[r]["verdict"] == "1")
    check(win14103 == [598, 599, 601, 608, 617, 618, 622, 635, 636, 638, 649],
          "14103 WIN set %s" % win14103)
    loss14103 = sorted(r for r in pm14103 if pm14103[r]["verdict"] == "2")
    check(len(loss14103) == 40, "14103 LOSS count %d" % len(loss14103))
    check(648 not in pm14103 and 650 not in pm14103, "648/650 unexpectedly premeasured")
    set14103 = list(range(598, 651))

    fmt = re.compile(r"^target,0,5,(\d+),(\d+),(\d+),0,0,0,0,0\n$")
    manifest_re = re.compile(r"^r(\d+)\.input\.csv sha256=([0-9a-f]{64}) s5=(\d+) lo=(\d+) hi=(\d+) legal=(\d+)\n$")

    def verify_dir(sub, rowset, premeasure, pm_lo, pm_hi, pm_verdict, manifest_name, notes_name):
        d = os.path.join(kit, "input", sub)
        man_path = os.path.join(d, manifest_name)
        man = {}
        order = []
        for line in open(man_path):
            m = manifest_re.match(line)
            check(m is not None, "manifest line malformed: %r" % line)
            if m:
                man[int(m.group(1))] = m.groups()
                order.append(int(m.group(1)))
        check(order == rowset, "%s manifest row order/set differs from derived row set" % sub)
        notes_path = os.path.join(d, notes_name)
        notes_lines = open(notes_path).read().splitlines(keepends=True)
        check(len(notes_lines) == len(rowset), "%s notes line count" % sub)
        for i, row in enumerate(rowset):
            f = facts[row]
            name = "r%d.input.csv" % row
            raw = open(os.path.join(d, name), "rb").read()
            m = fmt.match(raw.decode())
            check(m is not None, "%s/%s malformed" % (sub, name))
            lo, hi, legal = m.group(1), m.group(2), m.group(3)
            check(lo == f["lo"] and hi == f["hi"] and legal == f["legal"],
                  "%s/%s key/legal vs facts" % (sub, name))
            check(f["serving_class"] == ("13758" if "13758" in sub else "14103"),
                  "%s/%s serving class %s" % (sub, name, f["serving_class"]))
            check(f["in_chain_r528end"] == "0", "%s/%s facts in_chain" % (sub, name))
            check(rkey("s5verdict,%s,%s,5,2,0" % (lo, hi)) not in ch.index,
                  "%s/%s key already in r528-end chain" % (sub, name))
            ent = man.get(row)
            check(ent is not None, "%s/%s missing from manifest" % (sub, name))
            if ent:
                check(ent[1] == sha256(raw), "%s/%s manifest sha256" % (sub, name))
                check(ent[2] == f["s5_index"], "%s/%s manifest s5 index" % (sub, name))
                check(ent[3] == lo and ent[4] == hi and ent[5] == legal,
                      "%s/%s manifest key/legal" % (sub, name))
            expect_line = "target,0,5,%s,%s,%s,0,0,0,0,0\n" % (lo, hi, legal)
            check(frontier_by_row.get(row) == expect_line.rstrip("\n"),
                  "%s/%s not byte-identical to 99th frontier-inputs line" % (sub, name))
            if row in premeasure:
                p = premeasure[row]
                check(p[pm_lo] == lo and p[pm_hi] == hi and p["legal"] == legal,
                      "%s/%s key/legal vs premeasure" % (sub, name))
                v = p[pm_verdict]
                c = cov[row]
                exp = "WIN" if v == "1" else ("LOSS" if v == "2" else "INDET")
                check(c["verdict_if_measured"] == exp,
                      "%s/%s coverage %s vs premeasure %s" % (sub, name, c["verdict_if_measured"], exp))
                check(c["lo"] == lo and c["hi"] == hi and c["legal"] == legal,
                      "%s/%s coverage key/legal" % (sub, name))
            else:
                check(cov[row]["evidence_status"] == "none",
                      "%s/%s fresh row coverage status %s" % (sub, name, cov[row]["evidence_status"]))
        print("%s: %d rows verified (format, manifest sha256+s5, facts, chain-absent, premeasure, coverage, frontier-identity)"
              % (sub, len(rowset)))
        return notes_lines

    n13758 = verify_dir("13758-loss-gate-battery", set13758, pm13758, "lo", "hi", "result",
                        "input-manifest-13758-loss-gate-battery.txt", "premeasure-notes-13758-loss-gate-battery.txt")
    n14103 = verify_dir("14103-battery-598-650", set14103, pm14103, "key_lo", "key_hi", "verdict",
                        "input-manifest-14103-598-650.txt", "premeasure-notes-14103-598-650.txt")

    # notes regeneration (independent of the 102nd notes_fn)
    for i, row in enumerate(set13758):
        p = pm13758[row]
        check(n13758[i] == "%d result=%s nodes=%s cap=%s\n" % (row, p["result"], p["third_expansions"], p["cap"]),
              "13758 notes line %d" % row)
    for i, row in enumerate(set14103):
        if row in pm14103:
            p = pm14103[row]
            esc = " escalated30M" if p["escalated_from_15M_INDET"].strip() else ""
            check(n14103[i] == "%d verdict=%s nodes=%s cap=%s%s\n" % (row, p["verdict"], p["nodes"], p["final_cap"], esc),
                  "14103 notes line %d" % row)
        else:
            check(n14103[i] == "%d fresh (no premeasure)\n" % row, "14103 notes line %d" % row)
    print("premeasure notes: 50 + 53 lines regenerated byte-identically")

    # cross-class duplicate 580 == 628
    f580, f628 = facts[580], facts[628]
    check(f580["lo"] == f628["lo"] and f580["hi"] == f628["hi"] and f580["legal"] == f628["legal"],
          "cross-class duplicate 580==628 keys differ")
    b580 = open(os.path.join(kit, "input/13758-loss-gate-battery/r580.input.csv"), "rb").read()
    b628 = open(os.path.join(kit, "input/14103-battery-598-650/r628.input.csv"), "rb").read()
    check(b580 == b628, "580/628 input bytes differ")
    check(sha256(b580) == sha256(b628), "580/628 sha256 differ")
    print("cross-class duplicate 580==628 byte-identical (%s)" % sha256(b580)[:16])

    print("--- Section D: negative control + coverage summary recount ---")
    f520 = facts[520]
    check(rkey("s5verdict,%s,%s,5,2,0" % (f520["lo"], f520["hi"])) in ch.index,
          "negative control: in-chain row 520 NOT found in rebuilt chain")
    kit_in_chain = [r for r in set13758 + set14103
                    if rkey("s5verdict,%s,%s,5,2,0" % (facts[r]["lo"], facts[r]["hi"])) in ch.index]
    check(kit_in_chain == [], "kit rows unexpectedly in chain: %s" % kit_in_chain)
    flag_mismatch = []
    for r in range(492, 529):
        inchain = rkey("s5verdict,%s,%s,5,2,0" % (facts[r]["lo"], facts[r]["hi"])) in ch.index
        if (facts[r]["in_chain_r528end"] == "1") != inchain:
            flag_mismatch.append(r)
    check(flag_mismatch == [], "facts in_chain flag mismatches: %s" % flag_mismatch)
    print("negative control PASS (row 520 detected, kit rows absent, facts flag agrees on rows 492..528)")

    summary = json.load(open(os.path.join(
        root, "research/experiments/n11-r528-end-cross-host-audit-kit-ninety-ninth-host/output/coverage-summary-r528end.json")))
    per_status = {}
    for r, c in cov.items():
        per_status[c["evidence_status"]] = per_status.get(c["evidence_status"], 0) + 1
    check(per_status == summary["per_status"], "per-status recount %s vs summary %s" % (per_status, summary["per_status"]))
    tally = {}
    for r, c in cov.items():
        if c["evidence_status"] in ("premeasure_pair", "premeasure_single_pass", "gate_confirmed_win_unpinned"):
            tally[c["verdict_if_measured"]] = tally.get(c["verdict_if_measured"], 0) + 1
    check(tally == summary["verdict_tally_unpinned_measured"],
          "verdict tally recount %s vs summary %s" % (tally, summary["verdict_tally_unpinned_measured"]))
    per_class = {}
    for r, c in cov.items():
        d = per_class.setdefault(c["serving_class"], {})
        d[c["evidence_status"]] = d.get(c["evidence_status"], 0) + 1
        d["rows"] = d.get("rows", 0) + 1
    for cls, d in per_class.items():
        check(d == summary["per_class"][cls], "per-class %s recount %s" % (cls, d))
    print("coverage summary recounted: per-status/per-class/tally all agree (9/3/101/1/70, LOSS 91, WIN 14)")

    print("--- Section E: value-level raws-vs-CSV + 30M advisories ---")
    # 13758: passA/passB raws vs results CSV
    def parse_13758_raw(path):
        out = {}
        for line in open(path):
            f = line.rstrip("\n").split(",")
            row = int(f[1])
            out.setdefault(row, []).append({
                "verdict": f[5], "nodes": int(f[6]), "key_lo": f[9], "key_hi": f[10],
                "status": f[11], "ttov": f[13].split("=")[1] if f[13].startswith("ttOverwrites=") else None,
            })
        return out

    rawA = parse_13758_raw(os.path.join(root, "research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/raw-passA-13758.txt"))
    rawB = parse_13758_raw(os.path.join(root, "research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/raw-passB-13758.txt"))
    check(sorted(rawA) == list(range(545, 598)), "passA rows %s" % sorted(rawA)[:5])
    check(sorted(rawB) == list(range(545, 598)), "passB rows")
    bad = 0
    for row, p in pm13758.items():
        a = [e for e in rawA[row] if e["status"] == "clean"]
        b = [e for e in rawB[row] if e["status"] == "clean"]
        if len(a) != 1 or len(b) != 1:
            bad += 1; print("FAIL: 13758 row %d clean-entry counts A=%d B=%d" % (row, len(a), len(b))); continue
        a, b = a[0], b[0]
        ok = (a["verdict"] == p["result"] and str(a["nodes"]) == p["third_expansions"]
              and a["key_lo"] == p["lo"] and a["key_hi"] == p["hi"]
              and b["verdict"] == p["result"] and str(b["nodes"]) == p["third_expansions"]
              and a["nodes"] == b["nodes"] and a["ttov"] == p["tt_overwrites"])
        capA = [e for e in rawA[row] if e["status"] == "runlimit:cap"]
        expect_cap = "30000000" if capA else "15000000"
        ok = ok and p["cap"] == expect_cap and p["pair_node_identical"] == "OK"
        if not ok:
            bad += 1; print("FAIL: 13758 row %d raw-vs-CSV" % row)
    check(bad == 0, "13758 raws-vs-CSV failures: %d" % bad)
    print("13758 raws-vs-CSV: 53/53 rows agree (passA/passB node-identical, cap field consistent, ttOverwrites agree)")

    # 14103: A/B raws vs recovered CSV
    raw14103 = {}
    for line in open(os.path.join(root, "research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/premeasure-14103-raws.txt")):
        f = line.rstrip("\n").split(",")
        label = f[1]
        row = int(f[2])
        raw14103.setdefault(row, []).append({
            "label": label, "verdict": f[6], "nodes": int(f[7]), "ttov_field": f[8],
            "legal": f[4], "key_lo": f[10], "key_hi": f[11], "status": f[12],
            "ttov": f[14].split("=")[1] if len(f) > 14 and f[14].startswith("ttOverwrites=") else None,
        })
    check(sorted(raw14103) == sorted(pm14103), "14103 raw row set != CSV row set")
    bad = 0
    for row, p in pm14103.items():
        entries = raw14103[row]
        clean = [e for e in entries if e["status"] == "clean"]
        capped = [e for e in entries if e["status"] == "runlimit:cap"]
        b = [e for e in clean if e["label"].endswith(".B")]
        a30 = [e for e in clean if ".A.30000000" in e["label"]]
        a15 = [e for e in clean if ".A.15000000" in e["label"]]
        ref = b[0] if b else a30[0]
        ok = (ref["verdict"] == p["verdict"] and str(ref["nodes"]) == p["nodes"]
              and ref["key_lo"] == p["key_lo"] and ref["key_hi"] == p["key_hi"]
              and ref["legal"] == p["legal"] and ref["ttov"] == p["ttOverwrites"].split("=")[1]
              and ref["ttov_field"] == p["ttov"])
        # pair structure
        if capped:
            ok = ok and p["escalated_from_15M_INDET"].strip() != "" and p["final_cap"] == "30000000"
            ok = ok and len(a30) == 1 and a30[0]["nodes"] == ref["nodes"]
        else:
            ok = ok and p["escalated_from_15M_INDET"].strip() == "" and p["final_cap"] == "15000000"
        if b and a15:
            ok = ok and b[0]["nodes"] == a15[0]["nodes"] and p["pair_status"] == "identical"
        if not ok:
            bad += 1; print("FAIL: 14103 row %d raw-vs-CSV" % row)
    check(bad == 0, "14103 raws-vs-CSV failures: %d" % bad)
    print("14103 raws-vs-CSV: 51/51 rows agree (verdict/nodes/key/legal/ttOverwrites, escalation structure consistent)")

    # 30M advisories quoted in the 102nd README/log prose
    check(pm13758[572]["third_expansions"] == "14975367" and pm13758[572]["cap"] == "15000000",
          "advisory 572: expected 14,975,367 nodes @15M near cap")
    check(pm13758[597]["cap"] == "30000000" and pm13758[597]["result"] == "2",
          "advisory 597: expected 30M escalation, LOSS")
    esc_rows = sorted(r for r in pm14103 if pm14103[r]["escalated_from_15M_INDET"].strip())
    check(esc_rows == [606, 608, 611, 616, 617, 618, 644],
          "advisory 14103 escalation set %s" % esc_rows)
    maxrow = max(pm14103, key=lambda r: int(pm14103[r]["nodes"]))
    check(maxrow == 608 and pm14103[608]["nodes"] == "28316904" and pm14103[608]["verdict"] == "1",
          "advisory 608: expected largest third 28,316,904 nodes WIN, got row %d" % maxrow)
    print("30M advisories verified: 572 near-cap 14,975,367 @15M; 597 30M LOSS; 14103 escalated set {606,608,611,616,617,618,644}; 608 largest third 28,316,904 WIN")

    print("FAILURES: %d" % len(FAIL))
    if FAIL:
        sys.exit(1)
    print("K102 KITS SECOND-HOST INDEPENDENT VERIFICATION PASS")


if __name__ == "__main__":
    main()
