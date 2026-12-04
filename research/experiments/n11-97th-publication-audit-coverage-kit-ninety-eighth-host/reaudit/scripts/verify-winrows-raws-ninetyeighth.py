#!/usr/bin/env python3
"""ninety-eighth host (audit-only): raw-level audit of the 97th host's
second log (class-13758 WIN rows 574/582/585 gate battery).

Audited files (published bytes, repo-relative):

  - 97th WIN kit output/k18cal.pp1..4.out (calibration passes)
  - 97th WIN kit output/r574.pp1..4.out, r582.pp1..4.out, r585.pp1..4.out
  - 97th WIN kit output/574.tr0.out, 574.tr1.out, 582.tr*, 585.tr*
  - 97th WIN kit output/results-class13758-winrows-574-582-585.csv
  - 96th kit output/results-class13758-rows545-597.csv (premeasure)
  - 97th kit output/worklist-facts-492-703-r519end.csv

Checks:

  1. k18 calibration: 4 passes node-exact (2,794,769, result 2,
     legal 88, budget 15M) - the published calibration value.
  2. gate: each WIN row has 4 passes node-exact with WIN(1) at the
     published budget and node count (574 @30M 15,412,011;
     582 @15M 6,807,508; 585 @15M 3,172,022).
  3. third: each row has a node-identical clean pair with the
     published node count and ttOverwrites.
  4. two-host agreement: the third pair values are node-identical to
     the 96th host's premeasure (third_expansions / tt_overwrites)
     and both implementations say WIN.
  5. keys/legals match the worklist facts CSV rows 574/582/585.

Usage: python3 <this script> [repo_root]
"""
import csv
import os
import sys

KIT97WIN = "research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host"
KIT96 = "research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host"
KIT97 = "research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host"

EXPECT = {
    574: dict(budget="30000000", nodes="15412011", third="18493080", ttov="14298776", legal="84"),
    582: dict(budget="15000000", nodes="6807508", third="7907274", ttov="3713297", legal="78"),
    585: dict(budget="15000000", nodes="3172022", third="3628170", ttov="160768", legal="82"),
}


def parse_pp(line):
    # replay,<id>,<stones>,<legal>,<is_or>,<budget>,<result>,<nodes>,<wall_s>,<lo>,<hi>
    p = line.strip().split(",")
    return dict(legal=p[3], budget=p[5], result=p[6], nodes=p[7], wall=p[8], lo=p[9], hi=p[10])


def parse_tr(line):
    # third,<row>,<stones>,<legal1>,<legal2>,<result>,<nodes>,<ttHits>,<wall>,<lo>,<hi>,<reason>,quads=...,ttOverwrites=...,...
    p = line.strip().split(",")
    ttov = [f for f in p if f.startswith("ttOverwrites=")][0].split("=")[1]
    return dict(row=p[1], result=p[5], nodes=p[6], ttov=ttov, lo=p[9], hi=p[10], reason=p[11])


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    wbase = os.path.join(root, KIT97WIN, "output")

    # 1. calibration
    for i in range(1, 5):
        r = None
        for line in open(os.path.join(wbase, "k18cal.pp%d.out" % i)):
            if line.startswith("replay,"):
                r = parse_pp(line)
        assert r and (r["nodes"], r["result"], r["legal"], r["budget"]) == ("2794769", "2", "88", "15000000"), (i, r)
    print("k18 calibration: 4/4 node-exact 2,794,769 result 2 legal 88 @15M (published value)")

    summary = {int(r["row"]): r for r in csv.DictReader(
        open(os.path.join(wbase, "results-class13758-winrows-574-582-585.csv")))}
    pm96 = {int(r["row"]): r for r in csv.DictReader(
        open(os.path.join(root, KIT96, "output/results-class13758-rows545-597.csv")))}
    facts = {int(r["probe_order"]): r for r in csv.DictReader(
        open(os.path.join(root, KIT97, "output/worklist-facts-492-703-r519end.csv")))}

    for o, e in EXPECT.items():
        # 2. gate 4/4
        walls = []
        for i in range(1, 5):
            r = None
            for line in open(os.path.join(wbase, "r%d.pp%d.out" % (o, i))):
                if line.startswith("replay,"):
                    r = parse_pp(line)
            assert r and (r["nodes"], r["result"], r["budget"], r["legal"]) == (e["nodes"], "1", e["budget"], e["legal"]), (o, i, r)
            walls.append(r["wall"])
        # 3. third pair
        pair = []
        for t in ("tr0", "tr1"):
            r = None
            for line in open(os.path.join(wbase, "%d.%s.out" % (o, t))):
                if line.startswith("third,"):
                    r = parse_tr(line)
            assert r and r["reason"] == "clean" and r["result"] == "1", (o, t, r)
            pair.append(r)
        assert pair[0]["nodes"] == pair[1]["nodes"] == e["third"], (o, pair)
        assert pair[0]["ttov"] == pair[1]["ttov"] == e["ttov"], (o, pair)
        # 4. 96th premeasure agreement
        p = pm96[o]
        assert p["result"] == "1" and p["third_expansions"] == e["third"] and p["tt_overwrites"] == e["ttov"], (o, p)
        # summary CSV agreement
        s = summary[o]
        assert (s["gate_nodes_4of4"], s["third_nodes_pair"], s["third_ttov_pair"], s["verdict"]) == (e["nodes"], e["third"], e["ttov"], "1"), (o, s)
        # 5. facts agreement
        f = facts[o]
        assert (f["lo"], f["hi"], f["legal"]) == (pair[0]["lo"], pair[0]["hi"], e["legal"]), (o, f)
        print("r%d: gate 4/4 WIN(1) %s @%sM walls %s-%s; third pair %s/%s clean ttOv %s; 96th premeasure node-identical; key/legal match facts"
              % (o, e["nodes"], int(e["budget"]) // 1000000, walls[0], walls[3], e["third"], e["third"], e["ttov"]))
    print("ALL WIN-ROW RAW CHECKS PASS (two-host, two-implementation agreement at raw level).")


if __name__ == "__main__":
    main()
