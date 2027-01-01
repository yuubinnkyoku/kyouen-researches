#!/usr/bin/env python3
"""xcheck_verify_31764_926836.py -- machine verification of the 1120z
third-party remeasure xcheck of the published n11-31764 battery key
926836 (done 00:54:52Z, r1-era, published at ck4 cc4f7a77; raw rows
in the battery output/raw): the battery's STANDARD @15M archetype
(gate pp1-pp4 @15M deciding tier result=2; third A/B @15M
pair-identical result=2 clean, no escalation). This xcheck re-measures,
fresh-cold from an independent lane: the legal probe, the FULL gate
deciding tier (g1-g4 @15M) and the third deciding tier (X/Y @15M).
926836 is the battery's {31764,31765} fresh-cold no-kit dual: the
31765 side has no published kit rows, so this is a standard G1..G5
xcheck of the 31764 published rows; with this kit every dual-service
key of the battery has third-party xcheck coverage.

Fail-closed, stdlib only. Checks:
  G1  legal derived == published legal (106), row field-exact vs
      published excluding wall_s (host speed differs)
  G2  gate g1-g4 @15M: 4 rows, result=2, 4/4 node-exact 11248800
      (matches the published pp1-pp4 node-for-node)
  G3  third X/Y @15M deciding tier: pair-identical result=2
      expansion=13495205 ttHits=6590293 ttOverwrites=9300901
      quads=95670 clean
  G4  published cross-comparison: every xcheck row field-exact vs the
      published battery rows (gate pp1-pp4 / third A,B) excluding tag
      and wall_s; published pp1-pp4 4/4 node-exact; published A/B
      pair-identical; published done row capres=15000000 res15=2
      consistent with the gate deciding tier
  G5  LOSS consistency: all deciding-tier rows (gate @15M and third
      @15M) report result=2; no WIN(1) row anywhere in the xcheck
      output (a mixed WIN/LOSS reading would be a hard conflict for
      the chain owner)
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

KID = "926836"
LO, HI = "1152921504607896576", "134250496"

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
    print("PASS G1 legal %s derived=106 (row field-exact vs published, wall_s excluded)" % KID)

# G2 gate deciding tier @15M
g15 = [r for r in rows(os.path.join(OUT, "xcheck-gate.txt"), "replay", KID) if r[1] == "15000000"]
gtags = sorted(r[2] for r in g15)
if gtags != ["g1", "g2", "g3", "g4"]:
    fail("G2 gate tags=%s" % gtags)
else:
    gnodes = {r[10] for r in g15}
    gres = {r[9] for r in g15}
    glegal = {r[6] for r in g15}
    gkey = {(r[12], r[13]) for r in g15}
    gcap = {r[1] for r in g15}
    gbud = {r[8] for r in g15}
    ok = True
    if gnodes != {"11248800"}:
        fail("G2 gate nodes %s != 11248800 (published pp1-pp4)" % sorted(gnodes)); ok = False
    if gres != {"2"}:
        fail("G2 gate result %s != 2 (LOSS)" % sorted(gres)); ok = False
    if glegal != {"106"}:
        fail("G2 gate legal %s" % sorted(glegal)); ok = False
    if gkey != {(LO, HI)}:
        fail("G2 gate key %s" % sorted(gkey)); ok = False
    if gcap != {"15000000"} or gbud != {"15000000"}:
        fail("G2 gate cap/budget %s/%s" % (sorted(gcap), sorted(gbud))); ok = False
    if ok:
        print("PASS G2 gate g1-g4 @15M 4/4 node-exact 11248800 result=2 LOSS")

# G3 third deciding tier @15M
t15 = [r for r in rows(os.path.join(OUT, "xcheck-third.txt"), "third", KID) if r[1] == "15000000"]
if sorted(r[2] for r in t15) != ["X", "Y"]:
    fail("G3 third@15M tags=%s" % [r[2] for r in t15])
else:
    pair = [(r[8], r[9], r[10]) for r in t15]
    if pair[0] != pair[1]:
        fail("G3 third@15M not pair-identical %s" % pair)
    elif pair[0] != ("2", "13495205", "6590293"):
        fail("G3 third@15M %s != published (2,13495205,6590293)" % (pair[0],))
    else:
        print("PASS G3 third X/Y @15M pair-identical result=2 LOSS expansion=13495205 ttHits=6590293")
    ttov = {r[16].split("=")[1] for r in t15 if r[16].startswith("ttOverwrites=")}
    quads = {r[15].split("=")[1] for r in t15 if r[15].startswith("quads=")}
    stat = {r[14] for r in t15}
    if ttov != {"9300901"}:
        fail("G3 third@15M ttOverwrites %s != 9300901" % sorted(ttov))
    if quads != {"95670"}:
        fail("G3 third@15M quads %s != 95670" % sorted(quads))
    if stat != {"clean"}:
        fail("G3 third@15M status %s != clean" % sorted(stat))

# G4 published cross-comparison (tag + wall_s excluded)
strip = lambda r, i: r[:i] + r[i + 1:]
pg = rows(os.path.join(PUB, "gate-%s.txt" % KID), "replay", KID)
pg15 = [r for r in pg if r[1] == "15000000"]
pt = rows(os.path.join(PUB, "third-%s.txt" % KID), "third", KID)
pt15 = [r for r in pt if r[1] == "15000000"]
if sorted(r[2] for r in pg15) != ["pp1", "pp2", "pp3", "pp4"]:
    fail("G4 published gate@15M tags=%s" % [r[2] for r in pg15])
else:
    pnodes = {r[10] for r in pg15}
    if pnodes != {"11248800"}:
        fail("G4 published pp1-pp4 not 4/4 node-exact %s" % sorted(pnodes))
    else:
        print("PASS G4 published pp1-pp4 4/4 node-exact 11248800")
    xm = [strip(strip(r, 2), 10) for r in sorted(g15, key=lambda r: r[2])]
    pm = [strip(strip(r, 2), 10) for r in sorted(pg15, key=lambda r: r[2])]
    if xm != pm:
        fail("G4 gate cross-comparison xcheck vs published MISMATCH")
        for a, b in zip(xm, pm):
            if a != b:
                fail("G4 gate row diff xcheck=%s published=%s" % (a, b))
    else:
        print("PASS G4 gate 4 rows field-exact vs published pp1-pp4 (tag,wall_s excluded)")
if sorted(r[2] for r in pt15) != ["A", "B"]:
    fail("G4 published third@15M tags=%s" % [r[2] for r in pt15])
else:
    ppair = [(r[8], r[9], r[10]) for r in pt15]
    if ppair[0] != ppair[1]:
        fail("G4 published third A/B not pair-identical %s" % ppair)
    else:
        print("PASS G4 published third A/B pair-identical")
    xm = [strip(strip(r, 2), 10) for r in sorted(t15, key=lambda r: r[2])]
    pm = [strip(strip(r, 2), 10) for r in sorted(pt15, key=lambda r: r[2])]
    if xm != pm:
        fail("G4 third@15M cross-comparison xcheck vs published MISMATCH")
        for a, b in zip(xm, pm):
            if a != b:
                fail("G4 third@15M row diff xcheck=%s published=%s" % (a, b))
    else:
        print("PASS G4 third 2 rows field-exact vs published A/B (tag,wall_s excluded)")
with open(os.path.join(PUB, "done-%s.txt" % KID)) as f:
    dline = f.readline().rstrip("\n")
if not dline.startswith("KEY_DONE 926836 capres=15000000 res15=2 "):
    fail("G4 published done row unexpected: %s" % dline)
else:
    print("PASS G4 published done row capres=15000000 res15=2 consistent with gate deciding tier")

# G5 LOSS consistency across both implementations
gres_all = {r[9] for r in g15}
tres_all = {r[8] for r in t15}
if gres_all == {"2"} and tres_all == {"2"}:
    print("PASS G5 two-impl LOSS agreement: gate 4/4 result=2, third X/Y result=2")
else:
    fail("G5 LOSS consistency gate=%s third=%s (mixed readings would be a hard conflict)" % (sorted(gres_all), sorted(tres_all)))
for r in g15:
    if r[9] == "1":
        fail("G5 WIN gate row in deciding tier")
for r in t15:
    if r[8] == "1":
        fail("G5 WIN third row in deciding tier")

if fails:
    print("XCHECK VERIFY FAIL=%d" % fails)
    sys.exit(1)
print("XCHECK VERIFY ALL GATES PASS (G1..G5)")
