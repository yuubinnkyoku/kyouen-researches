#!/usr/bin/env python3
"""xcheck_verify_31764_918433.py -- machine verification of the 0610z
third-party remeasure xcheck of one published n11-31764 battery key
(918433, ck17 314fb7ac, 30M-battery archetype: gate INDET at 15M,
deciding tier at 30M, third at 30M).

Fail-closed, stdlib only. Checks:
  G1  legal derived == published legal (110)
  G2  gate g1-g4 @30M: 4 rows, result=2, 4/4 node-exact 24307699
  G3  gate p1 @15M: single-pass INDET confirm (result=0,
      nodes=15000000) == published pp1-pp4 cap-hit rows
  G4  third X/Y @30M: pair-identical result=2
      expansion=29605966 ttHits=14451870 ttOverwrites=25411662 clean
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


KID = "918433"

# G1 legal
with open(os.path.join(OUT, "legal-%s.txt" % KID)) as f:
    first = f.readline().rstrip("\n").split(",")
derived = first[4] if len(first) > 4 else None
if derived != "110":
    fail("G1 legal derived=%s expected=110" % derived)
else:
    print("PASS G1 legal %s=110" % KID)

grows = gate_rows(KID)
g30 = [r for r in grows if r[1] == "30000000"]
gp1 = [r for r in grows if r[1] == "15000000"]

# G2 gate deciding tier
if sorted(r[2] for r in g30) != ["g1", "g2", "g3", "g4"]:
    fail("G2 gate@30M tags=%s" % [r[2] for r in g30])
else:
    gnodes = {r[10] for r in g30}
    gres = {r[9] for r in g30}
    glegal = {r[6] for r in g30}
    gkey = {(r[12], r[13]) for r in g30}
    if gnodes != {"24307699"}:
        fail("G2 gate@30M nodes %s != 24307699 (published b1-b4)" % sorted(gnodes))
    elif gres != {"2"}:
        fail("G2 gate@30M result %s" % sorted(gres))
    elif glegal != {"110"}:
        fail("G2 gate@30M legal %s" % sorted(glegal))
    elif gkey != {("1152921504606848000", "134266880")}:
        fail("G2 gate@30M key %s" % sorted(gkey))
    else:
        print("PASS G2 gate@30M 4/4 node-exact 24307699 result=2")

# G3 gate INDET confirm
if [r[2] for r in gp1] != ["p1"]:
    fail("G3 gate@15M confirm tags=%s" % [r[2] for r in gp1])
else:
    if (gp1[0][9], gp1[0][10]) != ("0", "15000000"):
        fail("G3 p1 %s != published INDET (0,15000000)" % ((gp1[0][9], gp1[0][10]),))
    else:
        print("PASS G3 p1@15M INDET confirm result=0 nodes=15000000")

# G4 third
trows = third_rows(KID)
if sorted(r[2] for r in trows) != ["X", "Y"] or {r[1] for r in trows} != {"30000000"}:
    fail("G4 third tags/caps %s" % [(r[2], r[1]) for r in trows])
else:
    pair = [(r[8], r[9], r[10]) for r in trows]
    if pair[0] != pair[1]:
        fail("G4 third not pair-identical %s" % pair)
    elif pair[0] != ("2", "29605966", "14451870"):
        fail("G4 third %s != published (2,29605966,14451870)" % (pair[0],))
    else:
        print("PASS G4 third@30M pair-identical result=2 29605966/14451870")
    ttov = {r[16].split("=")[1] for r in trows if r[16].startswith("ttOverwrites=")}
    stat = {r[14] for r in trows}
    if ttov != {"25411662"}:
        fail("G4 third ttOverwrites %s != 25411662" % sorted(ttov))
    if stat != {"clean"}:
        fail("G4 third status %s" % sorted(stat))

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
