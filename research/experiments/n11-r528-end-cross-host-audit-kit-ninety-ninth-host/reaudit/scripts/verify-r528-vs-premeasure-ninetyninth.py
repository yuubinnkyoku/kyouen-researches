#!/usr/bin/env python3
"""ninety-ninth host: cross-host corroboration audit.

Verifies the 97th host's r528-end kit claim that its fresh third-impl
pairs for class-12643 rows 520..528 are node-identical, on every field,
to the recovered concurrent-session premeasure pairs published in the
r519-end kit (the session that died 2026-12-03 23:12).

Inputs:
  <r528kit>  : the r528-end chain extension kit dir (output/third-raws-520-528.txt)
  <r519kit> : dir containing premeasure-12643-raws.txt and
               premeasure-12643-492-529-recovered.csv (from the r519-end kit)

Checks:
  1. premeasure raws: A/B pair node-identical per row (all fields except
     the pm label and wall), reason clean.
  2. r528 third raws vs premeasure raws: identical on
     (row, legal, legal2, result, nodes, ttHits, lo, hi, reason, tail)
     for all 9 rows x both passes.
  3. recovered premeasure CSV rows 520..528: verdict/nodes/ttHits/ttOv
     match the raws; pair_status pair-identical.
"""
import csv
import re
import sys

FAIL = []


def check(cond, msg):
    if not cond:
        FAIL.append(msg)
        print("FAIL:", msg)


PM_RE = re.compile(
    r"^third,pm\.(\d+)\.([AB]),(\d+),5,(\d+),(\d+),(\d+),(\d+),(\d+),([\d.]+),(\d+),(\d+),(\w+),(.*)$")


def parse_pm(path):
    rows = {}
    for line in open(path):
        line = line.strip()
        if not line:
            continue
        m = PM_RE.match(line)
        if not m:
            continue
        r, side = int(m.group(1)), m.group(2)
        rec = {
            "row": int(m.group(3)), "legal": int(m.group(4)), "legal2": int(m.group(5)),
            "result": int(m.group(6)), "nodes": int(m.group(7)), "ttHits": int(m.group(8)),
            "wall": float(m.group(9)), "lo": m.group(10), "hi": m.group(11),
            "reason": m.group(12), "tail": m.group(13),
        }
        check(rec["row"] == r, "pm label row %d != field %d" % (r, rec["row"]))
        rows.setdefault(r, {})[side] = rec
    return rows


T_RE = re.compile(
    r"^third,(\d+),5,(\d+),(\d+),(\d+),(\d+),(\d+),([\d.]+),(\d+),(\d+),(\w+),(.*)$")


def parse_third(path):
    rows = {}
    for line in open(path):
        line = line.strip()
        if not line:
            continue
        m = T_RE.match(line)
        check(m is not None, "unparsed third line: %s" % line)
        if not m:
            continue
        rec = {
            "row": int(m.group(1)), "legal": int(m.group(2)), "legal2": int(m.group(3)),
            "result": int(m.group(4)), "nodes": int(m.group(5)), "ttHits": int(m.group(6)),
            "wall": float(m.group(7)), "lo": m.group(8), "hi": m.group(9),
            "reason": m.group(10), "tail": m.group(11),
        }
        rows.setdefault(rec["row"], []).append(rec)
    return rows


def main():
    r528kit, r519kit = sys.argv[1], sys.argv[2]
    pm = parse_pm(r519kit + "/premeasure-12643-raws.txt")
    th = parse_third(r528kit + "/output/third-raws-520-528.txt")

    fields = ("row", "legal", "legal2", "result", "nodes", "ttHits", "lo", "hi", "reason", "tail")
    for r in range(520, 529):
        # 1. premeasure pair internal identity
        check(r in pm and "A" in pm[r] and "B" in pm[r], "pm row %d missing A/B" % r)
        a, b = pm[r]["A"], pm[r]["B"]
        for f in fields:
            check(a[f] == b[f], "pm row %d A/B differ on %s" % (r, f))
        check(a["reason"] == "clean", "pm row %d reason %s" % (r, a["reason"]))
        # 2. r528 third pair vs premeasure
        check(r in th and len(th[r]) == 2, "third row %d missing pair" % r)
        for t in th[r]:
            for f in fields:
                check(t[f] == a[f], "row %d third vs premeasure differ on %s: %s vs %s"
                      % (r, f, t[f], a[f]))
        # 3. tail ttOverwrites consistency
        ta = dict(kv.split("=") for kv in a["tail"].split(","))
        check(ta["quads"] == "95670" and ta["memoPower"] == "22", "pm row %d tail %s" % (r, a["tail"]))
    print("1 premeasure A/B pairs 520..528: node-identical, clean")
    print("2 r528 third pairs vs premeasure pairs: 9 rows x all fields node-identical")

    # recovered CSV
    n = 0
    for rec in csv.DictReader(open(r519kit + "/premeasure-12643-492-529-recovered.csv")):
        r = int(rec["probe_order"])
        if not (520 <= r <= 528):
            continue
        n += 1
        a = pm[r]["A"]
        check(int(rec["verdict"]) == a["result"], "csv row %d verdict" % r)
        check(int(rec["nodes"]) == a["nodes"], "csv row %d nodes" % r)
        check(int(rec["ttov"]) == a["ttHits"], "csv row %d ttov" % r)
        check(rec["ttOverwrites"] == "ttOverwrites=%s" % dict(
            kv.split("=") for kv in a["tail"].split(","))["ttOverwrites"], "csv row %d ttOv" % r)
        check(rec["pair_status"] == "pair-identical", "csv row %d pair_status" % r)
    check(n == 9, "recovered csv rows 520..528 count %d" % n)
    print("3 recovered premeasure CSV rows 520..528: all fields MATCH raws")

    print("FAILURES: %d" % len(FAIL))
    if FAIL:
        sys.exit(1)
    print("CROSS-HOST CORROBORATION AUDIT PASS")


if __name__ == "__main__":
    main()
