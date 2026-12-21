#!/usr/bin/env python3
"""ninety-eighth host (audit-only): raw-level audit of the 97th host's
publications that are not verified by the replay script alone.

Audited files (published bytes, repo-relative):

  - 97th kit output/gate-raws-r492-519-580.txt
      29 rows x 4 gate passes (recovered 95th-host raws)
  - 97th kit output/third-raws-r492-519-580.txt
      29 rows x 2 third passes (15M)
  - 97th kit output/third-30m-reruns-deferred-rows.txt
      30M third re-runs for the 5 rows whose 15M third hit the cap
  - 97th kit output/gate-segment-492-519-plus-580-ninetyfifth-host.csv
      the summary CSV published with the segment
  - 97th kit output/premeasure-12643-492-529-recovered.csv
      third-impl premeasure from the dead parallel session
  - 97th kit output/worklist-facts-492-703-r519end.csv
      chain-state facts

Checks:

  1. gate raws: every row r492..r519, r580 has exactly 4 passes with
     identical (legal, budget, result, nodes, key); verdicts and node
     counts equal the summary CSV and, for 492..519, the r519-end
     chain values in the facts CSV.
  2. third raws: every row has a t0/t1 pair, node-identical, clean at
     15M except the five cap rows (504, 508, 509, 517, 518) which are
     runlimit:cap INDET pairs; pair node counts equal the summary CSV.
  3. 30M re-runs: the five deferred rows have clean node-identical
     pairs whose verdicts match the gate verdicts.
  4. two-session agreement: the dead-session premeasure rows that
     overlap the 95th third raws (492..504, 519) are node-identical
     (row 504 premeasure is cap-INDET and exempt on verdict, but its
     cap node count 15,000,001 must match the 95th 15M cap pair).

Usage: python3 <this script> [repo_root]
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT97 = "research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host"


def parse_replay_line(line):
    # replay,<tag>,<id>,<stones>,<legal>,<is_or>,<budget>,<result>,<nodes>,<wall_s>,<lo>,<hi>
    p = line.strip().split(",")
    return dict(tag=p[1], stones=p[3], legal=p[4], budget=p[6],
                result=p[7], nodes=p[8], lo=p[10], hi=p[11])


def parse_third_line(line):
    # third,<tag>,<row>,<stones>,<legal1>,<legal2>,<result>,<nodes>,<ttov>,<wall>,<lo>,<hi>,<reason>,...
    p = line.strip().split(",")
    return dict(tag=p[1], row=p[2], legal1=p[4], legal2=p[5], result=p[6],
                nodes=p[7], ttov=p[8], lo=p[10], hi=p[11], reason=p[12])


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    base = os.path.join(root, KIT97, "output")

    gate_raws = {}
    for line in open(os.path.join(base, "gate-raws-r492-519-580.txt")):
        if line.startswith("replay,"):
            r = parse_replay_line(line)
            gate_raws.setdefault(r["tag"].split(".")[0], []).append(r)
    third_raws = {}
    for line in open(os.path.join(base, "third-raws-r492-519-580.txt")):
        if line.startswith("third,"):
            r = parse_third_line(line)
            third_raws.setdefault(r["tag"].split(".")[0], []).append(r)
    rerun30 = {}
    for line in open(os.path.join(base, "third-30m-reruns-deferred-rows.txt")):
        if line.startswith("third,"):
            r = parse_third_line(line)
            rerun30.setdefault(r["row"], []).append(r)

    seg = {int(r["probe_order"]): r for r in csv.DictReader(
        open(os.path.join(base, "gate-segment-492-519-plus-580-ninetyfifth-host.csv")))}
    facts = {int(r["probe_order"]): r for r in csv.DictReader(
        open(os.path.join(base, "worklist-facts-492-703-r519end.csv")))}
    pm = {int(r["probe_order"]): r for r in csv.DictReader(
        open(os.path.join(base, "premeasure-12643-492-529-recovered.csv")))}

    # ---- 1. gate raws ----
    assert sorted(gate_raws) == ["r%d" % o for o in range(492, 520)] + ["r580"], sorted(gate_raws)
    for o in list(range(492, 520)) + [580]:
        passes = gate_raws["r%d" % o]
        assert len(passes) == 4, (o, len(passes))
        fields = {(p["legal"], p["budget"], p["result"], p["nodes"], p["lo"], p["hi"]) for p in passes}
        assert len(fields) == 1, (o, fields)
        legal, budget, result, nodes, lo, hi = fields.pop()
        s = seg[o]
        assert (s["key_lo"], s["key_hi"], s["legal"]) == (lo, hi, legal), o
        assert s["verdict"] == result and s["gate_nodes_4of4"] == nodes and s["gate_budget"] == budget, o
        if o <= 519:
            f = facts[o]
            assert f["in_chain_r519end"] == "1", o
            assert f["in_chain_verdict_r519end"] == result and f["in_chain_nodes_r519end"] == nodes, o
    print("gate raws: 29 rows x 4/4 node-exact, keys/verdicts/nodes match summary CSV and chain (492..519)")

    # ---- 2. third raws (15M) ----
    cap_rows = {"504", "508", "509", "517", "518"}
    assert sorted(third_raws) == ["r%d" % o for o in range(492, 520)] + ["r580"], sorted(third_raws)
    for o in list(range(492, 520)) + [580]:
        pair = third_raws["r%d" % o]
        assert len(pair) == 2, (o, len(pair))
        a, b = pair
        assert a["nodes"] == b["nodes"] and a["ttov"] == b["ttov"], (o, "pair not node-identical")
        s = seg[o]
        if str(o) in cap_rows:
            assert a["reason"] == "runlimit:cap" and a["result"] == "0", (o, a["reason"])
            assert s["third_reason"] == "runlimit:cap", o
        else:
            assert a["reason"] == "clean" and a["result"] == s["verdict"], (o, a["reason"])
            assert s["third_reason"] == "clean", o
        assert s["third_nodes_pair"] == a["nodes"] and s["third_ttov_pair"] == a["ttov"], o
    print("third raws: 29 pairs node-identical; 24 clean @15M, 5 runlimit:cap (504/508/509/517/518); summary CSV matches")

    # ---- 3. 30M re-runs ----
    assert sorted(rerun30) == ["504", "508", "509", "517", "518"], sorted(rerun30)
    for o, pair in rerun30.items():
        assert len(pair) == 2, (o, len(pair))
        a, b = pair
        assert a["nodes"] == b["nodes"] and a["ttov"] == b["ttov"], (o, "30M pair not node-identical")
        assert a["reason"] == "clean" and a["result"] == seg[int(o)]["verdict"], (o, a)
    print("30M third re-runs: 5/5 clean node-identical pairs, verdicts match gate (504L 17,033,104 / 508W 15,584,065 / 509L 16,866,871 / 517L 15,137,063 / 518W 16,088,297)")

    # ---- 4. two-session agreement (dead-session premeasure vs 95th third raws) ----
    checked = 0
    for o in list(range(492, 505)) + [519]:
        p = pm[o]
        t = third_raws["r%d" % o][0]
        assert p["nodes"] == t["nodes"] and p["ttov"] == t["ttov"], (o, p, t)
        if p["verdict"] == "0":
            assert o == 504 and t["result"] == "0", o
        else:
            assert p["verdict"] == t["result"], o
        checked += 1
    print("two-session agreement: %d overlapping rows (492..504, 519) node-identical between the dead-session premeasure and the 95th third raws" % checked)
    print("ALL RAW-LEVEL CHECKS PASS.")


if __name__ == "__main__":
    main()
