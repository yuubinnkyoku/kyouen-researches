#!/usr/bin/env python3
"""xcheck_verify_31764_527608.py -- machine verification of the 1330z-cont
third-party remeasure xcheck of the published n11-31764 battery key
527608 (done 13:35:03Z, r11-drive takeover2, published at ck37 d755d437;
raw rows in the battery output/raw): the battery's @30M ESCALATION
archetype (15M pp1-pp4 INDET result=0 -> 30M b1-b4 all LOSS(2)
node-exact 17177209; third A/B @30M LOSS(2) clean pair-identical
20400931/9937606 ttOv 16206627; done row capres=30000000 res15=0).
This xcheck re-measures, fresh-cold from an independent lane: the
legal probe, the FULL gate deciding tier (g1-g4 @30M), the third
deciding tier (X/Y @30M) and one 15M INDET-tier reproduction (g0
@15M, expected result=0 nodes=15000000, matching the published pp1-pp4
INDET rows and the done row's res15=0).
527608 is a single-service {31764} key (serves_count=1, no dual), so
this is a standard G1..G5 xcheck of the 31764 published rows; it is
the SECOND third-party xcheck of a takeover2 (r11) produced key
(after 120886/642262) and the FIRST of a @30M escalation key.

Fail-closed, stdlib only. Checks:
  G1  legal derived == published legal (111), row field-exact vs
      published excluding wall_s (host speed differs)
  G2  gate g1-g4 @30M: 4 rows, result=2, 4/4 node-exact 17177209
      (matches the published b1-b4 node-for-node)
  G2b 15M INDET tier: g0 @15M result=0 nodes=15000000 (matches the
      published pp1-pp4 INDET rows; res15=0 in the done row)
  G3  third X/Y @30M deciding tier: pair-identical result=2
      expansion=20400931 ttHits=9937606 ttOverwrites=16206627
      quads=95670 clean
  G4  published cross-comparison: every xcheck @30M row field-exact
      vs the published battery rows (gate b1-b4 / third A,B)
      excluding tag and wall_s; published b1-b4 4/4 node-exact;
      published A/B pair-identical; published done row
      capres=30000000 res15=0 consistent with the escalation
  G5  LOSS consistency: all @30M deciding-tier rows report result=2;
      the 15M tier row reports result=0 (INDET); no WIN(1) row
      anywhere in the xcheck output (a mixed WIN/LOSS reading would
      be a hard conflict for the chain owner)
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

KID = "527608"
LO, HI = "1153202979583558656", "134250496"

# G1 legal (field-exact excluding wall_s at index 8)
with open(os.path.join(OUT, "legal-%s.txt" % KID)) as f:
    xline = f.readline().rstrip("\n")
with open(os.path.join(PUB, "legal-%s.txt" % KID)) as f:
    pline = f.readline().rstrip("\n")
xf = xline.split(",")
pf = pline.split(",")
derived = xf[4] if len(xf) > 4 else None
if derived != "111" or xf[:8] + xf[9:] != pf[:8] + pf[9:]:
    fail("G1 legal derived=%s xrow!=published row (ex-wall_s)" % derived)
    print("  xcheck=%s" % xline)
    print("  pub   =%s" % pline)
else:
    print("PASS G1 legal %s derived=111 (row field-exact vs published, wall_s excluded)" % KID)

# G2 gate deciding tier @30M
g30 = [r for r in rows(os.path.join(OUT, "xcheck-gate.txt"), "replay", KID) if r[1] == "30000000" and r[2] != "g0"]
gtags = sorted(r[2] for r in g30)
if gtags != ["g1", "g2", "g3", "g4"]:
    fail("G2 gate tags=%s" % gtags)
else:
    gnodes = {r[10] for r in g30}
    gres = {r[9] for r in g30}
    glegal = {r[6] for r in g30}
    gkey = {(r[12], r[13]) for r in g30}
    gcap = {r[1] for r in g30}
    gbud = {r[8] for r in g30}
    ok = True
    if gnodes != {"17177209"}:
        fail("G2 gate nodes %s != 17177209 (published b1-b4)" % sorted(gnodes)); ok = False
    if gres != {"2"}:
        fail("G2 gate result %s != 2 (LOSS)" % sorted(gres)); ok = False
    if glegal != {"111"}:
        fail("G2 gate legal %s" % sorted(glegal)); ok = False
    if gkey != {(LO, HI)}:
        fail("G2 gate key %s" % sorted(gkey)); ok = False
    if gcap != {"30000000"} or gbud != {"30000000"}:
        fail("G2 gate cap/budget %s/%s" % (sorted(gcap), sorted(gbud))); ok = False
    if ok:
        print("PASS G2 gate g1-g4 @30M 4/4 node-exact 17177209 result=2 LOSS")

# G2b 15M INDET tier reproduction (g0)
g15 = [r for r in rows(os.path.join(OUT, "xcheck-gate.txt"), "replay", KID) if r[1] == "15000000"]
if len(g15) != 1 or g15[0][2] != "g0":
    fail("G2b 15M tier rows=%s (expected exactly one g0 row)" % [r[2] for r in g15])
else:
    r0 = g15[0]
    if r0[9] != "0" or r0[10] != "15000000":
        fail("G2b g0 @15M result=%s nodes=%s != published INDET (0, 15000000)" % (r0[9], r0[10]))
    else:
        print("PASS G2b g0 @15M INDET reproduced result=0 nodes=15000000 (matches pp1-pp4, res15=0)")

# G3 third deciding tier @30M
t30 = [r for r in rows(os.path.join(OUT, "xcheck-third.txt"), "third", KID) if r[1] == "30000000"]
if sorted(r[2] for r in t30) != ["X", "Y"]:
    fail("G3 third@30M tags=%s" % [r[2] for r in t30])
else:
    pair = [(r[8], r[9], r[10]) for r in t30]
    if pair[0] != pair[1]:
        fail("G3 third@30M not pair-identical %s" % pair)
    elif pair[0] != ("2", "20400931", "9937606"):
        fail("G3 third@30M %s != published (2,20400931,9937606)" % (pair[0],))
    else:
        print("PASS G3 third X/Y @30M pair-identical result=2 LOSS expansion=20400931 ttHits=9937606")
    ttov = {r[16].split("=")[1] for r in t30 if r[16].startswith("ttOverwrites=")}
    quads = {r[15].split("=")[1] for r in t30 if r[15].startswith("quads=")}
    stat = {r[14] for r in t30}
    if ttov != {"16206627"}:
        fail("G3 third@30M ttOverwrites %s != 16206627" % sorted(ttov))
    if quads != {"95670"}:
        fail("G3 third@30M quads %s != 95670" % sorted(quads))
    if stat != {"clean"}:
        fail("G3 third@30M status %s != clean" % sorted(stat))

# G4 published cross-comparison (tag + wall_s excluded)
strip = lambda r, i: r[:i] + r[i + 1:]
pg = rows(os.path.join(PUB, "gate-%s.txt" % KID), "replay", KID)
pg30 = [r for r in pg if r[1] == "30000000"]
pt = rows(os.path.join(PUB, "third-%s.txt" % KID), "third", KID)
pt30 = [r for r in pt if r[1] == "30000000"]
if sorted(r[2] for r in pg30) != ["b1", "b2", "b3", "b4"]:
    fail("G4 published gate@30M tags=%s" % [r[2] for r in pg30])
else:
    pnodes = {r[10] for r in pg30}
    if pnodes != {"17177209"}:
        fail("G4 published b1-b4 not 4/4 node-exact %s" % sorted(pnodes))
    else:
        print("PASS G4 published b1-b4 4/4 node-exact 17177209")
    xm = [strip(strip(r, 2), 10) for r in sorted(g30, key=lambda r: r[2])]
    pm = [strip(strip(r, 2), 10) for r in sorted(pg30, key=lambda r: r[2])]
    if xm != pm:
        fail("G4 gate cross-comparison xcheck vs published MISMATCH")
        for a, b in zip(xm, pm):
            if a != b:
                fail("G4 gate row diff xcheck=%s published=%s" % (a, b))
    else:
        print("PASS G4 gate 4 rows field-exact vs published b1-b4 (tag,wall_s excluded)")
if sorted(r[2] for r in pt30) != ["A", "B"]:
    fail("G4 published third@30M tags=%s" % [r[2] for r in pt30])
else:
    ppair = [(r[8], r[9], r[10]) for r in pt30]
    if ppair[0] != ppair[1]:
        fail("G4 published third A/B not pair-identical %s" % ppair)
    else:
        print("PASS G4 published third A/B pair-identical")
    xm = [strip(strip(r, 2), 10) for r in sorted(t30, key=lambda r: r[2])]
    pm = [strip(strip(r, 2), 10) for r in sorted(pt30, key=lambda r: r[2])]
    if xm != pm:
        fail("G4 third@30M cross-comparison xcheck vs published MISMATCH")
        for a, b in zip(xm, pm):
            if a != b:
                fail("G4 third@30M row diff xcheck=%s published=%s" % (a, b))
    else:
        print("PASS G4 third 2 rows field-exact vs published A/B (tag,wall_s excluded)")
with open(os.path.join(PUB, "done-%s.txt" % KID)) as f:
    dline = f.readline().rstrip("\n")
if not dline.startswith("KEY_DONE 527608 capres=30000000 res15=0 "):
    fail("G4 published done row unexpected: %s" % dline)
else:
    print("PASS G4 published done row capres=30000000 res15=0 consistent with 15M INDET -> 30M deciding tier")

# G5 LOSS consistency across both implementations
gres_all = {r[9] for r in g30}
tres_all = {r[8] for r in t30}
if gres_all == {"2"} and tres_all == {"2"}:
    print("PASS G5 two-impl LOSS agreement: gate 4/4 result=2, third X/Y result=2")
else:
    fail("G5 LOSS consistency gate=%s third=%s (mixed readings would be a hard conflict)" % (sorted(gres_all), sorted(tres_all)))
for r in g30:
    if r[9] == "1":
        fail("G5 WIN gate row in deciding tier")
for r in t30:
    if r[8] == "1":
        fail("G5 WIN third row in deciding tier")
for r in g15:
    if r[9] == "1":
        fail("G5 WIN row in the 15M INDET tier (published tier is INDET, a WIN would be a hard conflict)")

if fails:
    print("XCHECK VERIFY FAIL=%d" % fails)
    sys.exit(1)
print("XCHECK VERIFY ALL GATES PASS (G1..G5)")
