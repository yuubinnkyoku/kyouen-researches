#!/usr/bin/env python3
"""xcheck_verify_31764_887283.py -- machine verification of the 1000z
third-party remeasure xcheck of the published n11-31764 battery key
887283 (done 02:01:23Z; raw rows published in the battery
output/raw): the battery's GATE-ESCALATION archetype (res15=0 ->
gate b1-b4 @30M deciding tier, third A/B @30M), the second xcheck of
this archetype (after 495348, 0830z lane). This xcheck re-measures,
fresh-cold from an independent lane: the legal probe, one upstream
15M gate INDET confirmation pass (p1; the published pp1-pp4 are
mechanical cap-hit rows, 408915/205413 precedent, disclosed in the
README), the FULL deciding tier (gate g1-g4 @30M + third X/Y @30M).

Fail-closed, stdlib only. Checks:
  G1  legal derived == published legal (106), row field-exact vs
      published excluding wall_s (host speed differs)
  G2  gate p1 @15M: INDET confirmation, result=0 nodes=15000000
      (matches the published pp1-pp4 cap-hit rows node-for-node)
  G3  gate g1-g4 @30M: 4 rows, result=2, 4/4 node-exact 20798171
  G4  third X/Y @30M: pair-identical result=2
      expansion=25036951 ttHits=12365888 ttOverwrites=20842647 clean
  G5  published cross-comparison: every xcheck deciding-tier row
      field-exact vs the published battery rows (gate b1-b4 / third
      A,B) excluding tag and wall_s; published b1-b4 4/4 node-exact;
      published A/B pair-identical; published done row
      capres=30000000 res15=0 consistent with the gate escalation
  G6  LOSS consistency: all deciding-tier rows (gate and third)
      report result=2; the 15M confirmation row reports INDET (0);
      no WIN(1) row anywhere in the xcheck output (a mixed WIN/LOSS
      reading would be a hard conflict for the chain owner)
Exit 0 iff all gates pass; exit 1 with a FAIL line otherwise.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output")
PUB = os.path.join(ROOT, "published")

fails = 0

def fail(msg):
    global fails
    fails += 1
    print("FAIL " + msg)

def rows(path, kind, kid):
    out = []
    with open(path) as f:
        for line in f:
            fl = line.rstrip("\n").split(",")
            if len(fl) >= 4 and fl[0] == kid and fl[3] == kind:
                out.append(fl)
    return out

KID = "887283"
LO, HI = "1152922604118475776", "134250496"

# G1 legal (field-exact excluding wall_s at index 8)
with open(os.path.join(OUT, "legal-%s.txt" % KID)) as f:
    xline = f.readline().rstrip("\n")
with open(os.path.join(PUB, "legal-%s.txt" % KID)) as f:
    pline = f.readline().rstrip("\n")
xf = xline.split(",")
pf = pline.split(",")
derived = xf[4] if len(xf) > 4 else None
if derived != "106" or xf[:8] + xf[9:] != pf[:8] + pf[9:]:
    fail("G1 legal derived=%s xrow!=published row (ex-wall_s)" % derived)
    print("  xcheck=%s" % xline)
    print("  pub   =%s" % pline)
else:
    print("PASS G1 legal %s=106 (row field-exact vs published, wall_s excluded)" % KID)

# G2 gate p1 @15M INDET confirmation
g15 = [r for r in rows(os.path.join(OUT, "xcheck-gate.txt"), "replay", KID) if r[1] == "15000000"]
if sorted(r[2] for r in g15) != ["p1"]:
    fail("G2 15M tags=%s" % [r[2] for r in g15])
else:
    r = g15[0]
    if r[9] != "0" or r[10] != "15000000" or r[8] != "15000000":
        fail("G2 p1 @15M result=%s nodes=%s budget=%s != INDET cap-hit (0,15000000,15000000)" % (r[9], r[10], r[8]))
    else:
        print("PASS G2 gate p1 @15M INDET result=0 nodes=15000000 (cap-hit tier confirmed)")

# G3 gate deciding tier @30M
g30 = [r for r in rows(os.path.join(OUT, "xcheck-gate.txt"), "replay", KID) if r[1] == "30000000"]
gtags = sorted(r[2] for r in g30)
if gtags != ["g1", "g2", "g3", "g4"]:
    fail("G3 gate tags=%s" % gtags)
else:
    gnodes = {r[10] for r in g30}
    gres = {r[9] for r in g30}
    glegal = {r[6] for r in g30}
    gkey = {(r[12], r[13]) for r in g30}
    gcap = {r[1] for r in g30}
    ok = True
    if gnodes != {"20798171"}:
        fail("G3 gate nodes %s != 20798171 (published b1-b4)" % sorted(gnodes)); ok = False
    if gres != {"2"}:
        fail("G3 gate result %s != 2 (LOSS)" % sorted(gres)); ok = False
    if glegal != {"106"}:
        fail("G3 gate legal %s" % sorted(glegal)); ok = False
    if gkey != {(LO, HI)}:
        fail("G3 gate key %s" % sorted(gkey)); ok = False
    if gcap != {"30000000"}:
        fail("G3 gate cap %s" % sorted(gcap)); ok = False
    if ok:
        print("PASS G3 gate g1-g4 @30M 4/4 node-exact 20798171 result=2 LOSS")

# G4 third deciding tier @30M
t30 = [r for r in rows(os.path.join(OUT, "xcheck-third.txt"), "third", KID) if r[1] == "30000000"]
if sorted(r[2] for r in t30) != ["X", "Y"]:
    fail("G4 third@30M tags=%s" % [r[2] for r in t30])
else:
    pair = [(r[8], r[9], r[10]) for r in t30]
    if pair[0] != pair[1]:
        fail("G4 third@30M not pair-identical %s" % pair)
    elif pair[0] != ("2", "25036951", "12365888"):
        fail("G4 third@30M %s != published (2,25036951,12365888)" % (pair[0],))
    else:
        print("PASS G4 third X/Y @30M pair-identical result=2 LOSS 25036951/12365888")
    ttov = {r[16].split("=")[1] for r in t30 if r[16].startswith("ttOverwrites=")}
    stat = {r[14] for r in t30}
    if ttov != {"20842647"}:
        fail("G4 third@30M ttOverwrites %s != 20842647" % sorted(ttov))
    if stat != {"clean"}:
        fail("G4 third@30M status %s" % sorted(stat))

# G5 published cross-comparison (deciding tier, tag + wall_s excluded)
strip = lambda r, i: r[:i] + r[i + 1:]
pg = rows(os.path.join(PUB, "gate-%s.txt" % KID), "replay", KID)
pg30 = [r for r in pg if r[1] == "30000000"]
pt = rows(os.path.join(PUB, "third-%s.txt" % KID), "third", KID)
pt30 = [r for r in pt if r[1] == "30000000"]
if sorted(r[2] for r in pg30) != ["b1", "b2", "b3", "b4"]:
    fail("G5 published gate@30M tags=%s" % [r[2] for r in pg30])
else:
    pnodes = {r[10] for r in pg30}
    if pnodes != {"20798171"}:
        fail("G5 published b1-b4 not 4/4 node-exact %s" % sorted(pnodes))
    else:
        print("PASS G5 published b1-b4 4/4 node-exact 20798171")
    xm = [strip(strip(r, 2), 10) for r in sorted(g30, key=lambda r: r[2])]
    pm = [strip(strip(r, 2), 10) for r in sorted(pg30, key=lambda r: r[2])]
    if xm != pm:
        fail("G5 gate cross-comparison xcheck vs published MISMATCH")
        for a, b in zip(xm, pm):
            if a != b:
                fail("G5 gate row diff xcheck=%s published=%s" % (a, b))
    else:
        print("PASS G5 gate 4 rows field-exact vs published b1-b4 (tag,wall_s excluded)")
if sorted(r[2] for r in pt30) != ["A", "B"]:
    fail("G5 published third@30M tags=%s" % [r[2] for r in pt30])
else:
    ppair = [(r[8], r[9], r[10]) for r in pt30]
    if ppair[0] != ppair[1]:
        fail("G5 published third A/B not pair-identical %s" % ppair)
    else:
        print("PASS G5 published third A/B pair-identical")
    xm = [strip(strip(r, 2), 10) for r in sorted(t30, key=lambda r: r[2])]
    pm = [strip(strip(r, 2), 10) for r in sorted(pt30, key=lambda r: r[2])]
    if xm != pm:
        fail("G5 third cross-comparison xcheck vs published MISMATCH")
        for a, b in zip(xm, pm):
            if a != b:
                fail("G5 third row diff xcheck=%s published=%s" % (a, b))
    else:
        print("PASS G5 third 2 rows field-exact vs published A/B (tag,wall_s excluded)")
with open(os.path.join(PUB, "done-%s.txt" % KID)) as f:
    dline = f.readline().rstrip("\n")
if not dline.startswith("KEY_DONE 887283 capres=30000000 res15=0 "):
    fail("G5 published done row unexpected: %s" % dline)
else:
    print("PASS G5 published done row capres=30000000 res15=0 consistent with gate escalation")

# G6 LOSS consistency across both implementations
gres_all = {r[9] for r in g30}
tres_all = {r[8] for r in t30}
if gres_all == {"2"} and tres_all == {"2"}:
    print("PASS G6 two-impl LOSS agreement: gate 4/4 result=2, third pair result=2")
else:
    fail("G6 LOSS consistency gate=%s third=%s (mixed readings would be a hard conflict)" % (sorted(gres_all), sorted(tres_all)))
for r in g30:
    if r[9] == "1":
        fail("G6 WIN gate row in deciding tier")
for r in t30:
    if r[8] == "1":
        fail("G6 WIN third row in deciding tier")
for r in g15:
    if r[9] != "0":
        fail("G6 15M confirmation row not INDET (result=%s)" % r[9])

if fails:
    print("XCHECK VERIFY FAIL=%d" % fails)
    sys.exit(1)
print("XCHECK VERIFY ALL GATES PASS (G1..G6)")
