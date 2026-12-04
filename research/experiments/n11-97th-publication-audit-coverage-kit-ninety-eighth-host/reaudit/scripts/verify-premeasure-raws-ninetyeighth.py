#!/usr/bin/env python3
"""ninety-eighth host (audit-only): raw-vs-CSV consistency audit of the
three published third-impl premeasure evidence sets for the 520..703
segment (all recovered or published by the 96th/97th hosts).

Audited files (published bytes, repo-relative):

  - 96th kit: output/raw-passA-13758.txt, output/raw-passB-13758.txt,
    output/calibration-k18.txt, output/results-class13758-rows545-597.csv
  - 97th kit: output/premeasure-12643-raws.txt,
    output/premeasure-12643-492-529-recovered.csv,
    output/premeasure-12643-batch.log
  - 97th kit: output/premeasure-14103-raws.txt,
    output/premeasure-14103-598-649-ninetysixth-host.csv
  - 97th kit: output/worklist-facts-492-703-r519end.csv

Raw line formats:

  - 96th passes:  third,<row>,<stones>,<l1>,<l2>,<result>,<nodes>,<ttHits>,<wall>,<lo>,<hi>,<reason>,quads=..,ttOverwrites=..,..
  - 12643 raws:   third,pm.<row>.<pass>,<row>,...
  - 14103 raws:    third,pm96.<row>.<pass>[.<cap>],<row>,...

Checks:

  1. 96th 13758: k18 calibration pair node-identical (3,206,199 /
     1,825,665 / ttOv 66,792); per row the A/B final passes are
     node-identical (nodes, ttHits, ttOverwrites); rows 574 and 597
     have an extra 15M runlimit:cap INDET line in pass A before the
     30M clean line; every row matches the results CSV (key, legal,
     result, third_expansions, tt_overwrites, cap).
  2. 12643 premeasure: 24 rows; 23 A/B pairs node-identical; row 504
     has four cap-INDET lines (A, A15, B, B15) all node-identical;
     row 529 is single-pass (A only); every row matches the
     recovered CSV (verdict, nodes, ttov, ttOverwrites, reason,
     pair_status); keys/legals match the facts CSV; the batch log's
     PAIR_MATCH lines agree with the CSV.
  3. 14103 premeasure: 51 rows; 44 rows have B + A.15000000 pairs
     node-identical; the 7 escalated rows (606, 608, 611, 616, 617,
     618, 644) have B clean + A.15000000 runlimit:cap + A.30000000
     clean, with the 30M A pass node-identical to B; every row
     matches the recovered CSV (key, legal, verdict, nodes, ttov,
     ttOverwrites, final_cap, escalation flag).

Usage: python3 <this script> [repo_root]
"""
import csv
import os
import sys

KIT96 = "research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host"
KIT97 = "research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host"


def parse_third(line):
    p = line.strip().split(",")
    ttov = [f for f in p if f.startswith("ttOverwrites=")][0].split("=")[1]
    return dict(result=p[5], nodes=p[6], tthits=p[7], lo=p[9], hi=p[10],
                reason=p[11], ttov=ttov, legal=p[3])


def parse_tagged(line):
    p = line.strip().split(",")
    ttov = [f for f in p if f.startswith("ttOverwrites=")][0].split("=")[1]
    return dict(tag=p[1], row=p[2], legal=p[4], result=p[6], nodes=p[7],
                tthits=p[8], lo=p[10], hi=p[11], reason=p[12], ttov=ttov)


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    b96 = os.path.join(root, KIT96, "output")
    b97 = os.path.join(root, KIT97, "output")

    facts = {int(r["probe_order"]): r for r in csv.DictReader(open(os.path.join(b97, "worklist-facts-492-703-r519end.csv")))}

    # ---- 1. 96th 13758 premeasure ----
    cal = [parse_third(l) for l in open(os.path.join(b96, "calibration-k18.txt")) if l.startswith("third,")]
    assert len(cal) == 2 and cal[0]["nodes"] == cal[1]["nodes"] == "3206199", cal
    assert cal[0]["tthits"] == cal[1]["tthits"] == "1825665" and cal[0]["ttov"] == cal[1]["ttov"] == "66792", cal
    assert cal[0]["result"] == "2" and cal[0]["reason"] == "clean", cal
    print("96th k18 calibration: pair node-identical 3,206,199 / 1,825,665 / ttOv 66,792 / result 2")

    passA, passB = {}, {}
    for line in open(os.path.join(b96, "raw-passA-13758.txt")):
        if line.startswith("third,"):
            r = parse_third(line)
            passA.setdefault(int(line.split(",")[1]), []).append(r)
    for line in open(os.path.join(b96, "raw-passB-13758.txt")):
        if line.startswith("third,"):
            r = parse_third(line)
            passB.setdefault(int(line.split(",")[1]), []).append(r)
    assert sorted(passA) == list(range(545, 598)) and sorted(passB) == list(range(545, 598)), "13758 rows"
    res96 = {int(r["row"]): r for r in csv.DictReader(open(os.path.join(b96, "results-class13758-rows545-597.csv")))}
    escalated96 = []
    for o in range(545, 598):
        a, b = passA[o], passB[o]
        r = res96[o]
        if len(a) == 2:
            assert a[0]["reason"] == "runlimit:cap" and a[0]["nodes"] == "15000001" and a[0]["result"] == "0", (o, a[0])
            escalated96.append(o)
        else:
            assert len(a) == 1, (o, len(a))
        af = a[-1]
        assert af["nodes"] == b[0]["nodes"] and af["tthits"] == b[0]["tthits"] and af["ttov"] == b[0]["ttov"], (o, "pair mismatch")
        assert af["reason"] == "clean" and af["result"] == r["result"], (o, af)
        assert (af["lo"], af["hi"], af["legal"]) == (r["lo"], r["hi"], r["legal"]), (o, "key")
        assert r["third_expansions"] == af["nodes"] and r["tt_overwrites"] == af["ttov"], (o, "csv")
        assert r["cap"] == ("30000000" if o in escalated96 else "15000000"), (o, r["cap"])
        f = facts[o]
        assert (f["lo"], f["hi"], f["legal"]) == (af["lo"], af["hi"], af["legal"]), (o, "facts")
    assert escalated96 == [574, 597], escalated96
    print("96th 13758 premeasure: 53 rows, A/B final passes node-identical, CSV matches, escalations exactly {574, 597}")

    # ---- 2. 12643 premeasure raws ----
    raws = {}
    for line in open(os.path.join(b97, "premeasure-12643-raws.txt")):
        if line.startswith("third,"):
            r = parse_tagged(line)
            raws.setdefault(int(r["row"]), []).append(r)
    assert len(raws) == 24 and sorted(raws) == list(range(492, 505)) + list(range(519, 530)), sorted(raws)
    pm = {int(r["probe_order"]): r for r in csv.DictReader(open(os.path.join(b97, "premeasure-12643-492-529-recovered.csv")))}
    for o, lines in raws.items():
        c = pm[o]
        f = facts[o]
        if o == 504:
            assert len(lines) == 4 and all(x["reason"] == "runlimit:cap" and x["nodes"] == "15000001" and x["result"] == "0" for x in lines), lines
            assert len({(x["nodes"], x["tthits"], x["ttov"]) for x in lines}) == 1, lines
        elif o == 529:
            assert len(lines) == 1 and lines[0]["reason"] == "clean", lines
        else:
            assert len(lines) == 2, (o, len(lines))
            a, b = lines
            assert (a["nodes"], a["tthits"], a["ttov"]) == (b["nodes"], b["tthits"], b["ttov"]), (o, "pair")
        head = lines[0]
        assert (head["lo"], head["hi"], head["legal"]) == (f["lo"], f["hi"], f["legal"]), (o, "facts key")
        assert head["result"] == c["verdict"] and head["nodes"] == c["nodes"], (o, "csv verdict/nodes")
        assert head["tthits"] == c["ttov"] and head["ttov"] == c["ttOverwrites"].split("=")[1], (o, "csv tt columns")
        assert head["reason"] == c["reason"], (o, "csv reason")
    assert pm[529]["pair_status"] == "single-pass" and all(pm[o]["pair_status"] == "pair-identical" for o in pm if o != 529), "csv pair_status"
    # batch log agreement
    import re as _re
    n_log = 0
    for line in open(os.path.join(b97, "premeasure-12643-batch.log")):
        m = _re.search(r"row (\d+) PAIR_MATCH cap=(\d+) exp=(\d+) verdict=(\d+)", line)
        if m:
            o = int(m.group(1))
            assert pm[o]["nodes"] == m.group(3) and pm[o]["verdict"] == m.group(4), (o, line)
            n_log += 1
    assert n_log == 22, n_log  # 24 rows - 504 (cap INDET) - 529 (single-pass)
    print("12643 premeasure raws: 24 rows (22 clean pairs + 504 cap-INDET quad + 529 single-pass), CSV matches, batch log 22/22 PAIR_MATCH agree")

    # ---- 3. 14103 premeasure raws ----
    raws41 = {}
    for line in open(os.path.join(b97, "premeasure-14103-raws.txt")):
        if line.startswith("third,"):
            r = parse_tagged(line)
            raws41.setdefault(int(r["row"]), []).append(r)
    expected41 = [o for o in range(598, 650) if o != 648]
    assert sorted(raws41) == expected41, "14103 rows"
    pm41 = {int(r["probe_order"]): r for r in csv.DictReader(open(os.path.join(b97, "premeasure-14103-598-649-ninetysixth-host.csv")))}
    escalated41 = []
    for o, lines in raws41.items():
        c = pm41[o]
        f = facts[o]
        tags = sorted(x["tag"] for x in lines)
        if len(lines) == 2:
            assert len({(x["nodes"], x["tthits"], x["ttov"]) for x in lines}) == 1, (o, lines)
            assert all(x["reason"] == "clean" for x in lines), (o, tags)
            assert c["escalated_from_15M_INDET"] == "" and c["final_cap"] == "15000000", (o, c)
        else:
            assert len(lines) == 3, (o, tags)
            bycap = {x["tag"].split(".")[-1]: x for x in lines}
            a15 = [x for x in lines if x["tag"].endswith(".15000000")][0]
            a30 = [x for x in lines if x["tag"].endswith(".30000000")][0]
            bb = [x for x in lines if x["tag"].endswith(".B")][0]
            assert a15["reason"] == "runlimit:cap" and a15["nodes"] == "15000001" and a15["result"] == "0", (o, a15["tag"])
            assert (a30["nodes"], a30["tthits"], a30["ttov"]) == (bb["nodes"], bb["tthits"], bb["ttov"]), (o, "30M pair")
            assert a30["reason"] == "clean" and a30["result"] == c["verdict"], (o, a30)
            assert c["escalated_from_15M_INDET"] == "yes" and c["final_cap"] == "30000000", (o, c)
            escalated41.append(o)
        head = lines[0]
        assert (head["lo"], head["hi"], head["legal"]) == (f["lo"], f["hi"], f["legal"]) == (c["key_lo"], c["key_hi"], c["legal"]), (o, "keys")
        final = lines[-1] if len(lines) == 2 else a30
        assert final["result"] == c["verdict"] and final["nodes"] == c["nodes"], (o, "csv verdict/nodes")
        assert final["tthits"] == c["ttov"] and final["ttov"] == c["ttOverwrites"].split("=")[1], (o, "csv tt columns")
    assert escalated41 == [606, 608, 611, 616, 617, 618, 644], escalated41
    print("14103 premeasure raws: 51 rows (44 pairs @15M + 7 escalations with 15M INDET + 30M clean A/B node-identical), CSV matches")
    print("ALL PREMEASURE RAW-CONSISTENCY CHECKS PASS.")


if __name__ == "__main__":
    main()
