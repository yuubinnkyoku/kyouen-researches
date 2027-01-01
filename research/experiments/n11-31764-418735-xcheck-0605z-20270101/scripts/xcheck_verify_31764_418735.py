#!/usr/bin/env python3
"""xcheck_verify_31764_418735.py -- machine verification of the 0605z
third-party remeasure xcheck of one published n11-31764 battery key
(418735, ck20 8c1878e7, third-escalation archetype: both the 15M INDET
tier and the 30M deciding tier re-measured).

Fail-closed, stdlib only. Checks:
  G1  legal derived == published legal (111)
  G2  gate x1-x4 @15M: 4 rows, result=2, 4/4 node-exact 13207777
  G3  third X/Y @15M: pair-identical result=0 (RUNLIMIT cap)
      expansion=15000001 ttHits=7445419 ttOverwrites=10805686
  G4  third X30/Y30 @30M: pair-identical result=2
      expansion=15951586 ttHits=7940160 ttOverwrites=11757282 clean
  G5  no WIN rows anywhere
Exit 0 iff all gates pass; exit 1 with a FAIL line otherwise.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output")

fails = 0


def fail(msg):
    global fails
    fails += 1
    print("FAIL " + msg)


def gate_rows(kid):
    rows = []
    with open(os.path.join(OUT, "xcheck-gate.txt")) as f:
        for line in f:
            fl = line.rstrip("\n").split(",")
            if len(fl) >= 4 and fl[0] == kid and fl[3] == "replay":
                rows.append(fl)
    return rows


def third_rows(kid):
    rows = []
    with open(os.path.join(OUT, "xcheck-third.txt")) as f:
        for line in f:
            fl = line.rstrip("\n").split(",")
            if len(fl) >= 4 and fl[0] == kid and fl[3] == "third":
                rows.append(fl)
    return rows


KID = "418735"

# G1 legal
with open(os.path.join(OUT, "legal-%s.txt" % KID)) as f:
    first = f.readline().rstrip("\n").split(",")
derived = first[4] if len(first) > 4 else None
if derived != "111":
    fail("G1 legal derived=%s expected=111" % derived)
else:
    print("PASS G1 legal %s=111" % KID)

# G2 gate
grows = gate_rows(KID)
gtags = sorted(r[2] for r in grows)
if gtags != ["x1", "x2", "x3", "x4"]:
    fail("G2 gate tags=%s" % gtags)
else:
    # r = [kid, cap, tag, 'replay', id, stones, legal, is_or, budget,
    #      result, nodes, wall_s, lo, hi]
    gnodes = {r[10] for r in grows}
    gres = {r[9] for r in grows}
    glegal = {r[6] for r in grows}
    gkey = {(r[12], r[13]) for r in grows}
    if gnodes != {"13207777"}:
        fail("G2 gate nodes %s != 13207777 (published pp1-pp4)" % sorted(gnodes))
    elif gres != {"2"}:
        fail("G2 gate result %s" % sorted(gres))
    elif glegal != {"111"}:
        fail("G2 gate legal %s" % sorted(glegal))
    elif gkey != {("1152921504606848032", "134250496")}:
        fail("G2 gate key %s" % sorted(gkey))
    else:
        print("PASS G2 gate 4/4 node-exact 13207777 result=2 @15M")

# G3/G4 third
trows = third_rows(KID)
t15 = [r for r in trows if r[1] == "15000000"]
t30 = [r for r in trows if r[1] == "30000000"]
if sorted(r[2] for r in t15) != ["X", "Y"]:
    fail("G3 third@15M tags=%s" % [r[2] for r in t15])
else:
    pair = [(r[8], r[9], r[10]) for r in t15]
    if pair[0] != pair[1]:
        fail("G3 third@15M not pair-identical %s" % pair)
    elif pair[0] != ("0", "15000001", "7445419"):
        fail("G3 third@15M %s != published (0,15000001,7445419)" % (pair[0],))
    else:
        print("PASS G3 third@15M pair-identical result=0 INDET expansion=15000001 ttHits=7445419")
    ttov = {r[16].split("=")[1] for r in t15 if r[16].startswith("ttOverwrites=")}
    stat = {r[14] for r in t15}
    if ttov != {"10805686"}:
        fail("G3 third@15M ttOverwrites %s != 10805686" % sorted(ttov))
    if stat != {"runlimit:cap"}:
        fail("G3 third@15M status %s" % sorted(stat))
if sorted(r[2] for r in t30) != ["X30", "Y30"]:
    fail("G4 third@30M tags=%s" % [r[2] for r in t30])
else:
    pair = [(r[8], r[9], r[10]) for r in t30]
    if pair[0] != pair[1]:
        fail("G4 third@30M not pair-identical %s" % pair)
    elif pair[0] != ("2", "15951586", "7940160"):
        fail("G4 third@30M %s != published (2,15951586,7940160)" % (pair[0],))
    else:
        print("PASS G4 third@30M pair-identical result=2 15951586/7940160")
    ttov = {r[16].split("=")[1] for r in t30 if r[16].startswith("ttOverwrites=")}
    stat = {r[14] for r in t30}
    if ttov != {"11757282"}:
        fail("G4 third@30M ttOverwrites %s != 11757282" % sorted(ttov))
    if stat != {"clean"}:
        fail("G4 third@30M status %s" % sorted(stat))

# G5 no WIN rows
for r in grows:
    if r[9] == "1":
        fail("G5 WIN gate row")
for r in trows:
    if r[8] == "1":
        fail("G5 WIN third row")
if not fails:
    print("PASS G5 no WIN rows")

if fails:
    print("XCHECK VERIFY FAIL=%d" % fails)
    sys.exit(1)
print("XCHECK VERIFY ALL GATES PASS (G1..G5)")
