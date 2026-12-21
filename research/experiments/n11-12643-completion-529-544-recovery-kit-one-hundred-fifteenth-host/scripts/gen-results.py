#!/usr/bin/env python3
"""Generate consolidated raws + results CSV for the r544-end kit (rows 529..544).

Reads the per-pass gate raws (raws/rXXX.ppN.out; row 530 also pp5..pp8),
the third-pair raws (traws/XXX.tr0.out / .tr1.out), and the worklist
facts CSV; writes:
  output/gate-raws-529-544.txt
  output/third-raws-529-544.txt
  output/results-class12643-529-544.csv
Verifies per row: gate 4/4 node-exactness, third pair node-identical and
clean, and gate-vs-third verdict agreement (two-impl agree).
"""
import csv
import re
import sys

GATE = "raws"
THIRD = "traws"
FACTS = "/home/user/knowledge/kyouen-research/_n97-lane-kit/extkit/output/worklist-facts-492-703-r528end.csv"
OUT = sys.argv[1] if len(sys.argv) > 1 else "output"

facts = {}
for rec in csv.DictReader(open(FACTS)):
    po = int(rec["probe_order"])
    if 529 <= po <= 544:
        facts[po] = rec


def gate_lines(r, passes):
    out = []
    for p in passes:
        txt = open("%s/r%d.%s.out" % (GATE, r, p)).read()
        m = re.search(r"^replay,.*$", txt, re.M)
        assert m, (r, p)
        out.append((p, m.group(0)))
    return out


def parse_gate(line):
    f = line.split(",")
    # replay,id,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
    return {"legal": int(f[3]), "budget": int(f[5]), "result": int(f[6]),
            "nodes": int(f[7]), "wall": int(f[8]), "lo": f[9], "hi": f[10]}


def parse_third(path):
    txt = open(path).read()
    m = re.search(r"^third,.*$", txt, re.M)
    assert m, path
    f = m.group(0).split(",")
    # third,row,stones,legal,legal2,result,nodes,expansion,wall,lo,hi,clean,...
    tt = re.search(r"ttOverwrites=(\d+)", m.group(0)).group(1)
    return {"result": int(f[5]), "nodes": int(f[6]), "clean": f[11], "ttov": int(tt)}


gate_all = []
third_all = []
res_rows = []
for r in range(529, 545):
    rec = facts[r]
    passes = ["pp1", "pp2", "pp3", "pp4"] + (["pp5", "pp6", "pp7", "pp8"] if r == 530 else [])
    gl = gate_lines(r, passes)
    gate_all.extend(l for _, l in gl)
    if r == 530:
        f15 = [parse_gate(l) for p, l in gl if p in ("pp1", "pp2", "pp3", "pp4")]
        assert all(x["result"] == 0 and x["nodes"] == 15000000 and x["budget"] == 15000000 for x in f15)
        dec = [parse_gate(l) for p, l in gl if p in ("pp5", "pp6", "pp7", "pp8")]
        assert len({(x["legal"], x["budget"], x["result"], x["nodes"]) for x in dec}) == 1
        g = dec[0]
        reason = "15M gate 4/4 INDET -> 30M escalation 4/4 decisive; clean pair @30M"
    else:
        gg = [parse_gate(l) for _, l in gl]
        assert len({(x["legal"], x["budget"], x["result"], x["nodes"]) for x in gg}) == 1
        g = gg[0]
        reason = "clean pair @15M two-impl agree"
    assert g["lo"] == rec["lo"] and g["hi"] == rec["hi"] and g["legal"] == int(rec["legal"]), r

    t0 = parse_third("%s/%d.tr0.out" % (THIRD, r))
    t1 = parse_third("%s/%d.tr1.out" % (THIRD, r))
    third_all.append(open("%s/%d.tr0.out" % (THIRD, r)).read().rstrip("\n"))
    third_all.append(open("%s/%d.tr1.out" % (THIRD, r)).read().rstrip("\n"))
    assert t0["nodes"] == t1["nodes"] and t0["ttov"] == t1["ttov"], r
    assert t0["clean"] == "clean" and t1["clean"] == "clean", r
    assert t0["result"] == g["result"], "VERDICT DISAGREE at r%d" % r

    walls = sorted(x["wall"] for x in ([parse_gate(l) for p, l in gl if p in ("pp5", "pp6", "pp7", "pp8")] if r == 530 else [parse_gate(l) for _, l in gl]))
    wr = "%d-%d" % (walls[0], walls[-1])
    res_rows.append([r, g["lo"], g["hi"], g["legal"], g["budget"], g["result"], g["nodes"], wr,
                     t0["nodes"], t0["ttov"], reason, "this host (97th) gate battery + third pair"])

open(OUT + "/gate-raws-529-544.txt", "w").write("\n".join(gate_all) + "\n")
open(OUT + "/third-raws-529-544.txt", "w").write("\n".join(third_all) + "\n")
with open(OUT + "/results-class12643-529-544.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["row", "key_lo", "key_hi", "legal", "gate_budget", "verdict", "gate_nodes_4of4",
                "gate_wall_s_range", "third_nodes_pair", "third_ttov_pair", "third_reason", "source"])
    w.writerows(res_rows)
print("gate lines:", len(gate_all), "third lines:", len(third_all), "rows:", len(res_rows))
for row in res_rows:
    print("r%d verdict=%d gate=%d third=%d" % (row[0], row[5], row[6], row[8]))
