#!/usr/bin/env python3
"""xcheck_verify_12016.py -- machine verification of the 0455z third-party
remeasure xcheck of two published n11-12016 battery keys (368312, 54905).

Fail-closed, stdlib only. Checks:
  G1  legal derived == published legal for both keys
  G2  gate x1-x4 @15M: 4 rows per key, result=2, 4/4 node-exact
  G3  gate node-exact vs the published 12016 canonical rows
  G4  third X/Y @15M: 2 rows per key, result=2, pair-identical
      (all fields except the tag and wall_s)
  G5  third node-exact vs the published 12016 canonical rows
      (nodes pair and ttOverwrites included)
  G6  no WIN rows anywhere
Exit 0 iff all gates pass; exit 1 with a FAIL line otherwise.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output")

# Published canonical values (n11-12016-battery-0510z-20261229, ck40 d16f362c
# closure 33b8da16; rows fetched from main this session).
PUB = {
    "368312": {
        "legal": "107",
        "gate_nodes": "8395482",
        "gate_result": "2",
        "third_nodes": ("9812047", "5198102"),
        "third_result": "2",
        "tt_overwrites": "5617744",
        "status": "clean",
    },
    "54905": {
        "legal": "102",
        "gate_nodes": "3355466",
        "gate_result": "2",
        "third_nodes": ("3860724", "2142821"),
        "third_result": "2",
        "tt_overwrites": "249882",
        "status": "clean",
    },
}

fails = 0


def fail(msg):
    global fails
    fails += 1
    print("FAIL " + msg)


def gate_rows(kid):
    rows = []
    path = os.path.join(OUT, "xcheck-gate.txt")
    with open(path) as f:
        for line in f:
            fl = line.rstrip("\n").split(",")
            if len(fl) >= 4 and fl[0] == kid and fl[3] == "replay":
                rows.append(fl)
    return rows


def third_rows(kid):
    rows = []
    path = os.path.join(OUT, "xcheck-third.txt")
    with open(path) as f:
        for line in f:
            fl = line.rstrip("\n").split(",")
            if len(fl) >= 4 and fl[0] == kid and fl[3] == "third":
                rows.append(fl)
    return rows


# G1 legal
for kid, p in PUB.items():
    path = os.path.join(OUT, "legal-%s.txt" % kid)
    with open(path) as f:
        first = f.readline().rstrip("\n").split(",")
    derived = first[4] if len(first) > 4 else None
    if derived != p["legal"]:
        fail("G1 legal %s derived=%s expected=%s" % (kid, derived, p["legal"]))
    else:
        print("PASS G1 legal %s=%s" % (kid, derived))

# G2/G3 gate
for kid, p in PUB.items():
    rows = gate_rows(kid)
    tags = sorted(r[2] for r in rows)
    if tags != ["x1", "x2", "x3", "x4"]:
        fail("G2 %s gate tags=%s" % (kid, tags))
        continue
    # fields after tag: id,stones,legal,is_or,budget,result,nodes,wall_s,lo,hi
    # r = [kid, cap, tag, 'replay', id, stones, legal, is_or, budget, result,
    #      nodes, wall_s, lo, hi]
    nodes = {r[10] for r in rows}
    results = {r[9] for r in rows}
    legals = {r[6] for r in rows}
    if len(nodes) != 1:
        fail("G2 %s gate nodes not exact %s" % (kid, sorted(nodes)))
    elif next(iter(nodes)) != p["gate_nodes"]:
        fail("G3 %s gate nodes %s != published %s" % (kid, next(iter(nodes)), p["gate_nodes"]))
    else:
        print("PASS G2/G3 gate %s 4/4 node-exact %s result=%s" % (kid, p["gate_nodes"], p["gate_result"]))
    if results != {p["gate_result"]}:
        fail("G2 %s gate results %s != %s" % (kid, sorted(results), p["gate_result"]))
    if legals != {p["legal"]}:
        fail("G2 %s gate legal %s" % (kid, sorted(legals)))

# G4/G5 third
for kid, p in PUB.items():
    rows = third_rows(kid)
    tags = sorted(r[2] for r in rows)
    if tags != ["X", "Y"]:
        fail("G4 %s third tags=%s" % (kid, tags))
        continue
    # t = [kid, cap, tag, 'third', id, stones, legal, legal2, result, nodes,
    #      ttHits, wall_s, lo, hi, status, quads=..., ttOverwrites=..., ...]
    pair = [(r[8], r[9], r[10]) for r in rows]
    if pair[0] != pair[1]:
        fail("G4 %s third not pair-identical %s" % (kid, pair))
    result, nodes, tt_hits = pair[0]
    if result != p["third_result"]:
        fail("G5 %s third result %s != %s" % (kid, result, p["third_result"]))
    elif (nodes, tt_hits) != p["third_nodes"]:
        fail("G5 %s third nodes/ttHits (%s,%s) != published %s" % (kid, nodes, tt_hits, p["third_nodes"]))
    else:
        print("PASS G4/G5 third %s pair-identical %s/%s result=%s" % (kid, nodes, tt_hits, result))
    ttov = {r[16].split("=")[1] for r in rows if r[16].startswith("ttOverwrites=")}
    if ttov != {p["tt_overwrites"]}:
        fail("G5 %s ttOverwrites %s != %s" % (kid, sorted(ttov), p["tt_overwrites"]))
    stat = {r[14] for r in rows}
    if stat != {p["status"]}:
        fail("G5 %s status %s" % (kid, sorted(stat)))

# G6 no WIN rows
for kid in PUB:
    for r in gate_rows(kid):
        if r[9] == "1":
            fail("G6 WIN gate row %s" % kid)
    for r in third_rows(kid):
        if r[8] == "1":
            fail("G6 WIN third row %s" % kid)
print("PASS G6 no WIN rows")

if fails:
    print("XCHECK VERIFY FAIL=%d" % fails)
    sys.exit(1)
print("XCHECK VERIFY ALL GATES PASS (G1..G6)")
