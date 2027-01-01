#!/usr/bin/env python3
"""xcheck_verify_31764_916578.py -- machine verification of the 1030z
third-party remeasure xcheck of the published n11-31764 battery key
916578 (done 01:00:09Z; raw rows published in the battery
output/raw): the battery's third-escalation archetype (gate pp1-pp4
@15M deciding tier, result=2 at cap; third A/B @15M INDET -> A30/B30
@30M escalation), the fourth xcheck of this archetype (after 418735,
774395 and 926803). This xcheck re-measures, fresh-cold from an
independent lane: the legal probe, the FULL gate deciding tier
(g1-g4 @15M), the third INDET confirmation pair (X/Y @15M) and the
third deciding tier (X30/Y30 @30M).

Fail-closed, stdlib only. Checks:
  G1  legal derived == published legal (100), row field-exact vs
      published excluding wall_s (host speed differs)
  G2  third X/Y @15M: pair-identical INDET confirmation,
      result=0 budget=15000001 expansion=7386517
      ttOverwrites=10805687 status=runlimit:cap
  G3  gate g1-g4 @15M: 4 rows, result=2, 4/4 node-exact 13848101
      (matches the published pp1-pp4 node-for-node)
  G4  third X30/Y30 @30M: pair-identical result=2
      expansion=16465117 ttHits=8143598 ttOverwrites=12270813 clean
  G5  published cross-comparison: every xcheck row field-exact vs the
      published battery rows (gate pp1-pp4 / third A,B / third A30,B30)
      excluding tag and wall_s; published pp1-pp4 4/4 node-exact;
      published A/B pair-identical; published A30/B30 pair-identical;
      published done row capres=15000000 res15=2 consistent with the
      gate deciding tier
  G6  LOSS consistency: all deciding-tier rows (gate @15M and third
      @30M) report result=2; the third @15M confirmation rows report
      INDET (0); no WIN(1) row anywhere in the xcheck output (a mixed
      WIN/LOSS reading would be a hard conflict for the chain owner)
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

KID = "916578"
LO, HI = "1152921504606848000", "68853727232"

# G1 legal (field-exact excluding wall_s at index 8)
with open(os.path.join(OUT, "legal-%s.txt" % KID)) as f:
    xline = f.readline().rstrip("\n")
with open(os.path.join(PUB, "legal-%s.txt" % KID)) as f:
    pline = f.readline().rstrip("\n")
xf = xline.split(",")
pf = pline.split(",")
derived = xf[4] if len(xf) > 4 else None
if derived != "100" or xf[:8] + xf[9:] != pf[:8] + pf[9:]:
    fail("G1 legal derived=%s xrow!=published row (ex-wall_s)" % derived)
    print("  xcheck=%s" % xline)
    print("  pub   =%s" % pline)
else:
    print("PASS G1 legal %s=100 (row field-exact vs published, wall_s excluded)" % KID)

# G2 third X/Y @15M INDET confirmation
t15 = [r for r in rows(os.path.join(OUT, "xcheck-third.txt"), "third", KID) if r[1] == "15000000"]
if sorted(r[2] for r in t15) != ["X", "Y"]:
    fail("G2 third@15M tags=%s" % [r[2] for r in t15])
else:
    pair = [(r[8], r[9], r[10]) for r in t15]
    if pair[0] != pair[1]:
        fail("G2 third@15M not pair-identical %s" % pair)
    elif pair[0] != ("0", "15000001", "7386517"):
        fail("G2 third@15M %s != published INDET (0,15000001,7386517)" % (pair[0],))
    else:
        print("PASS G2 third X/Y @15M pair-identical INDET result=0 expansion=7386517")
    ttov = {r[16].split("=")[1] for r in t15 if r[16].startswith("ttOverwrites=")}
    stat = {r[14] for r in t15}
    if ttov != {"10805687"}:
        fail("G2 third@15M ttOverwrites %s != 10805687" % sorted(ttov))
    if stat != {"runlimit:cap"}:
        fail("G2 third@15M status %s != runlimit:cap" % sorted(stat))

# G3 gate deciding tier @15M
g15 = [r for r in rows(os.path.join(OUT, "xcheck-gate.txt"), "replay", KID) if r[1] == "15000000"]
gtags = sorted(r[2] for r in g15)
if gtags != ["g1", "g2", "g3", "g4"]:
    fail("G3 gate tags=%s" % gtags)
else:
    gnodes = {r[10] for r in g15}
    gres = {r[9] for r in g15}
    glegal = {r[6] for r in g15}
    gkey = {(r[12], r[13]) for r in g15}
    gcap = {r[1] for r in g15}
    ok = True
    if gnodes != {"13848101"}:
        fail("G3 gate nodes %s != 13848101 (published pp1-pp4)" % sorted(gnodes)); ok = False
    if gres != {"2"}:
        fail("G3 gate result %s != 2 (LOSS)" % sorted(gres)); ok = False
    if glegal != {"100"}:
        fail("G3 gate legal %s" % sorted(glegal)); ok = False
    if gkey != {(LO, HI)}:
        fail("G3 gate key %s" % sorted(gkey)); ok = False
    if gcap != {"15000000"}:
        fail("G3 gate cap %s" % sorted(gcap)); ok = False
    if ok:
        print("PASS G3 gate g1-g4 @15M 4/4 node-exact 13848101 result=2 LOSS")

# G4 third deciding tier @30M
t30 = [r for r in rows(os.path.join(OUT, "xcheck-third.txt"), "third", KID) if r[1] == "30000000"]
if sorted(r[2] for r in t30) != ["X30", "Y30"]:
    fail("G4 third@30M tags=%s" % [r[2] for r in t30])
else:
    pair = [(r[8], r[9], r[10]) for r in t30]
    if pair[0] != pair[1]:
        fail("G4 third@30M not pair-identical %s" % pair)
    elif pair[0] != ("2", "16465117", "8143598"):
        fail("G4 third@30M %s != published (2,16465117,8143598)" % (pair[0],))
    else:
        print("PASS G4 third X30/Y30 @30M pair-identical result=2 LOSS 16465117/8143598")
    ttov = {r[16].split("=")[1] for r in t30 if r[16].startswith("ttOverwrites=")}
    stat = {r[14] for r in t30}
    if ttov != {"12270813"}:
        fail("G4 third@30M ttOverwrites %s != 12270813" % sorted(ttov))
    if stat != {"clean"}:
        fail("G4 third@30M status %s" % sorted(stat))

# G5 published cross-comparison (tag + wall_s excluded)
strip = lambda r, i: r[:i] + r[i + 1:]
pg = rows(os.path.join(PUB, "gate-%s.txt" % KID), "replay", KID)
pg15 = [r for r in pg if r[1] == "15000000"]
pt = rows(os.path.join(PUB, "third-%s.txt" % KID), "third", KID)
pt15 = [r for r in pt if r[1] == "15000000"]
pt30 = [r for r in pt if r[1] == "30000000"]
if sorted(r[2] for r in pg15) != ["pp1", "pp2", "pp3", "pp4"]:
    fail("G5 published gate@15M tags=%s" % [r[2] for r in pg15])
else:
    pnodes = {r[10] for r in pg15}
    if pnodes != {"13848101"}:
        fail("G5 published pp1-pp4 not 4/4 node-exact %s" % sorted(pnodes))
    else:
        print("PASS G5 published pp1-pp4 4/4 node-exact 13848101")
    xm = [strip(strip(r, 2), 10) for r in sorted(g15, key=lambda r: r[2])]
    pm = [strip(strip(r, 2), 10) for r in sorted(pg15, key=lambda r: r[2])]
    if xm != pm:
        fail("G5 gate cross-comparison xcheck vs published MISMATCH")
        for a, b in zip(xm, pm):
            if a != b:
                fail("G5 gate row diff xcheck=%s published=%s" % (a, b))
    else:
        print("PASS G5 gate 4 rows field-exact vs published pp1-pp4 (tag,wall_s excluded)")
if sorted(r[2] for r in pt15) != ["A", "B"]:
    fail("G5 published third@15M tags=%s" % [r[2] for r in pt15])
else:
    ppair = [(r[8], r[9], r[10]) for r in pt15]
    if ppair[0] != ppair[1]:
        fail("G5 published third A/B not pair-identical %s" % ppair)
    else:
        print("PASS G5 published third A/B pair-identical")
    xm = [strip(strip(r, 2), 10) for r in sorted(t15, key=lambda r: r[2])]
    pm = [strip(strip(r, 2), 10) for r in sorted(pt15, key=lambda r: r[2])]
    if xm != pm:
        fail("G5 third@15M cross-comparison xcheck vs published MISMATCH")
        for a, b in zip(xm, pm):
            if a != b:
                fail("G5 third@15M row diff xcheck=%s published=%s" % (a, b))
    else:
        print("PASS G5 third 2 rows field-exact vs published A/B (tag,wall_s excluded)")
if sorted(r[2] for r in pt30) != ["A30", "B30"]:
    fail("G5 published third@30M tags=%s" % [r[2] for r in pt30])
else:
    ppair = [(r[8], r[9], r[10]) for r in pt30]
    if ppair[0] != ppair[1]:
        fail("G5 published third A30/B30 not pair-identical %s" % ppair)
    else:
        print("PASS G5 published third A30/B30 pair-identical")
    xm = [strip(strip(r, 2), 10) for r in sorted(t30, key=lambda r: r[2])]
    pm = [strip(strip(r, 2), 10) for r in sorted(pt30, key=lambda r: r[2])]
    if xm != pm:
        fail("G5 third@30M cross-comparison xcheck vs published MISMATCH")
        for a, b in zip(xm, pm):
            if a != b:
                fail("G5 third@30M row diff xcheck=%s published=%s" % (a, b))
    else:
        print("PASS G5 third 2 rows field-exact vs published A30/B30 (tag,wall_s excluded)")
with open(os.path.join(PUB, "done-%s.txt" % KID)) as f:
    dline = f.readline().rstrip("\n")
if not dline.startswith("KEY_DONE 916578 capres=15000000 res15=2 "):
    fail("G5 published done row unexpected: %s" % dline)
else:
    print("PASS G5 published done row capres=15000000 res15=2 consistent with gate deciding tier")

# G6 LOSS consistency across both implementations
gres_all = {r[9] for r in g15}
tres_all = {r[8] for r in t30}
if gres_all == {"2"} and tres_all == {"2"}:
    print("PASS G6 two-impl LOSS agreement: gate 4/4 result=2, third X30/Y30 result=2")
else:
    fail("G6 LOSS consistency gate=%s third@30M=%s (mixed readings would be a hard conflict)" % (sorted(gres_all), sorted(tres_all)))
for r in g15:
    if r[9] == "1":
        fail("G6 WIN gate row in deciding tier")
for r in t30:
    if r[8] == "1":
        fail("G6 WIN third row in deciding tier")
for r in t15:
    if r[8] != "0":
        fail("G6 third@15M confirmation row not INDET (result=%s)" % r[8])

if fails:
    print("XCHECK VERIFY FAIL=%d" % fails)
    sys.exit(1)
print("XCHECK VERIFY ALL GATES PASS (G1..G6)")
