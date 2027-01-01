#!/usr/bin/env python3
"""xcheck_verify_31764_925556.py -- machine verification of the 0750z
third-party remeasure xcheck of the published n11-31764 battery key
925556 (ck25 833ccdc2): the battery's FIRST non-LOSS key, resolved
WIN(1) at the 60M deciding tier (deep-trap archetype: 15M/30M gate
and third tiers all INDET runlimit:cap; gate c1-c4 @60M result=1 and
third A60/B60 @60M result=1, two-impl agreement). This xcheck
re-measures the DECIDING TIER ONLY (legal probe + gate c1-c4 @60M +
third A60x/B60x @60M); the upstream 15M/30M INDET rows are mechanical
cap-hit rows and are NOT remeasured (408915 precedent, disclosed in
the README).

Fail-closed, stdlib only. Checks:
  G1  legal derived == published legal (105)
  G2  gate c1-c4 @60M: 4 rows, result=1, 4/4 node-exact 37618525
  G3  third A60x/B60x @60M: pair-identical result=1
      expansion=45416064 ttHits=22381499 ttOverwrites=41221760 clean
  G4  published cross-comparison: every xcheck row field-exact vs the
      published battery deciding-tier rows (gate c1-c4 / third A60,B60)
      excluding tag and wall_s; published A60/B60 pair-identical
  G5  WIN consistency: all deciding-tier rows (gate and third) report
      result=1; no LOSS(2) row anywhere in the xcheck output (a
      mixed WIN/LOSS reading would be a hard conflict for the chain
      owner)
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


KID = "925556"
LO, HI = "1152921504606848004", "134250496"

# G1 legal
with open(os.path.join(OUT, "legal-%s.txt" % KID)) as f:
    first = f.readline().rstrip("\n").split(",")
derived = first[4] if len(first) > 4 else None
with open(os.path.join(PUB, "legal-%s.txt" % KID)) as f:
    pline = f.readline().rstrip("\n").split(",")
pub_legal = pline[4] if len(pline) > 4 else None
if derived != "105" or pub_legal != "105" or derived != pub_legal:
    fail("G1 legal derived=%s published=%s expected=105" % (derived, pub_legal))
else:
    print("PASS G1 legal %s=105 (derived == published)" % KID)

# G2 gate deciding tier @60M
grows = rows(os.path.join(OUT, "xcheck-gate.txt"), "replay", KID)
gtags = sorted(r[2] for r in grows)
if gtags != ["c1", "c2", "c3", "c4"]:
    fail("G2 gate tags=%s" % gtags)
else:
    gnodes = {r[10] for r in grows}
    gres = {r[9] for r in grows}
    glegal = {r[6] for r in grows}
    gkey = {(r[12], r[13]) for r in grows}
    gcap = {r[1] for r in grows}
    ok = True
    if gnodes != {"37618525"}:
        fail("G2 gate nodes %s != 37618525 (published c1-c4)" % sorted(gnodes)); ok = False
    if gres != {"1"}:
        fail("G2 gate result %s != 1 (WIN)" % sorted(gres)); ok = False
    if glegal != {"105"}:
        fail("G2 gate legal %s" % sorted(glegal)); ok = False
    if gkey != {(LO, HI)}:
        fail("G2 gate key %s" % sorted(gkey)); ok = False
    if gcap != {"60000000"}:
        fail("G2 gate cap %s" % sorted(gcap)); ok = False
    if ok:
        print("PASS G2 gate c1-c4 @60M 4/4 node-exact 37618525 result=1 WIN")

# G3 third deciding tier @60M
trows = rows(os.path.join(OUT, "xcheck-third.txt"), "third", KID)
t60 = [r for r in trows if r[1] == "60000000"]
if sorted(r[2] for r in t60) != ["A60x", "B60x"]:
    fail("G3 third@60M tags=%s" % [r[2] for r in t60])
else:
    pair = [(r[8], r[9], r[10]) for r in t60]
    if pair[0] != pair[1]:
        fail("G3 third@60M not pair-identical %s" % pair)
    elif pair[0] != ("1", "45416064", "22381499"):
        fail("G3 third@60M %s != published (1,45416064,22381499)" % (pair[0],))
    else:
        print("PASS G3 third@60M pair-identical result=1 WIN 45416064/22381499")
    ttov = {r[16].split("=")[1] for r in t60 if r[16].startswith("ttOverwrites=")}
    stat = {r[14] for r in t60}
    if ttov != {"41221760"}:
        fail("G3 third@60M ttOverwrites %s != 41221760" % sorted(ttov))
    if stat != {"clean"}:
        fail("G3 third@60M status %s" % sorted(stat))

# G4 published cross-comparison (deciding tier, field-exact, tag + wall_s excluded)
strip = lambda r, i: r[:i] + r[i + 1:]
pg = rows(os.path.join(PUB, "gate-%s.txt" % KID), "replay", KID)
pg60 = [r for r in pg if r[1] == "60000000"]
pt = rows(os.path.join(PUB, "third-%s.txt" % KID), "third", KID)
pt60 = [r for r in pt if r[1] == "60000000"]
if sorted(r[2] for r in pg60) != ["c1", "c2", "c3", "c4"]:
    fail("G4 published gate@60M tags=%s" % [r[2] for r in pg60])
else:
    xm = [strip(strip(r, 2), 10) for r in sorted(grows, key=lambda r: r[2])]
    pm = [strip(strip(r, 2), 10) for r in sorted(pg60, key=lambda r: r[2])]
    if xm != pm:
        fail("G4 gate cross-comparison xcheck vs published MISMATCH")
        for a, b in zip(xm, pm):
            if a != b:
                fail("G4 gate row diff xcheck=%s published=%s" % (a, b))
    else:
        print("PASS G4 gate 4 rows field-exact vs published c1-c4 (tag,wall_s excluded)")
if sorted(r[2] for r in pt60) != ["A60", "B60"]:
    fail("G4 published third@60M tags=%s" % [r[2] for r in pt60])
else:
    ppair = [(r[8], r[9], r[10]) for r in pt60]
    if ppair[0] != ppair[1]:
        fail("G4 published third A60/B60 not pair-identical %s" % ppair)
    else:
        print("PASS G4 published third A60/B60 pair-identical")
    xm = [strip(strip(r, 2), 10) for r in sorted(t60, key=lambda r: r[2])]
    pm = [strip(strip(r, 2), 10) for r in sorted(pt60, key=lambda r: r[2])]
    if xm != pm:
        fail("G4 third cross-comparison xcheck vs published MISMATCH")
        for a, b in zip(xm, pm):
            if a != b:
                fail("G4 third row diff xcheck=%s published=%s" % (a, b))
    else:
        print("PASS G4 third 2 rows field-exact vs published A60/B60 (tag,wall_s excluded)")

# G5 WIN consistency across both implementations
gres_all = {r[9] for r in grows}
tres_all = {r[8] for r in t60}
if gres_all == {"1"} and tres_all == {"1"}:
    print("PASS G5 two-impl WIN agreement: gate 4/4 result=1, third pair result=1")
else:
    fail("G5 WIN consistency gate=%s third=%s (mixed readings would be a hard conflict)" % (sorted(gres_all), sorted(tres_all)))
for r in grows:
    if r[9] == "2":
        fail("G5 LOSS gate row in deciding tier")
for r in t60:
    if r[8] == "2":
        fail("G5 LOSS third row in deciding tier")

if fails:
    print("XCHECK VERIFY FAIL=%d" % fails)
    sys.exit(1)
print("XCHECK VERIFY ALL GATES PASS (G1..G5)")
