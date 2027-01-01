#!/usr/bin/env python3
"""
xcheck_verify_31764_179642.py -- machine verification of the 1520z
third-party remeasure xcheck of the published n11-31764 battery key
179642 (done 14:45:30Z, r12-drive takeover3, published at ck38 b68a4917;
raw rows in the battery output/raw): the battery's @30M ESCALATION
archetype (15M pp1-pp4 INDET result=0 -> 30M b1-b4 all LOSS(2)
node-exact 15814680; third A/B @30M LOSS(2) clean pair-identical
18952758/9423711 ttOv 14758454; done row capres=30000000 res15=0).
This xcheck re-measures, fresh-cold from an independent lane: the
legal probe, the FULL gate deciding tier (g1-g4 @30M), the third
deciding tier (X/Y @30M) and one 15M INDET-tier reproduction (g0
@15M, expected result=0 nodes=15000000, matching the published pp1-pp4
INDET rows and the done row's res15=0).
179642 is a single-service {31764} key (serves_count=1, no dual).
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

KID = "179642"
LO, HI = "1729382256910271488", "134250496"

# G1 legal (field-exact excluding wall_s at index 8)
with open(os.path.join(OUT, "legal-%s.txt" % KID)) as f:
    xline = f.readline().rstrip("\n")
with open(os.path.join(PUB, "legal-%s.txt" % KID)) as f:
    pline = f.readline().rstrip("\n")
xf = xline.split(",")
pf = pline.split(",")
derived = xf[4] if len(xf) > 4 else None
if derived != "105" or xf[:8] + xf[9:] != pf[:8] + pf[9:]:
    fail("G1 legal derived=%s xrow!=published row (ex-wall_s)" % derived)
    print("  xcheck=%s" % xline)
    print("  pub   =%s" % pline)
else:
    print("PASS G1 legal %s derived=105 (row field-exact vs published, wall_s excluded)" % KID)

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
    if gnodes != {"15814680"}:
        fail("G2 gate nodes %s != 15814680 (published b1-b4)" % sorted(gnodes)); ok = False
    if gres != {"2"}:
        fail("G2 gate result %s != 2 (LOSS)" % sorted(gres)); ok = False
    if glegal != {"105"}:
        fail("G2 gate legal %s" % sorted(glegal)); ok = False
    if gkey != {(LO, HI)}:
        fail("G2 gate key %s" % sorted(gkey)); ok = False
    if gcap != {"30000000"} or gbud != {"30000000"}:
        fail("G2 gate cap/budget %s/%s" % (sorted(gcap), sorted(gbud))); ok = False
    if ok:
        print("PASS G2 gate g1-g4 @30M 4/4 node-exact 15814680 result=2 LOSS")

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
    elif pair[0] != ("2", "18952758", "9423711"):
        fail("G3 third@30M %s != published (2,18952758,9423711)" % (pair[0],))
    else:
        print("PASS G3 third X/Y @30M pair-identical result=2 LOSS expansion=18952758 ttHits=9423711")
    ttov = {r[16].split("=")[1] for r in t30 if r[16].startswith("ttOverwrites=")}
    quads = {r[15].split("=")[1] for r in t30 if r[15].startswith("quads=")}
    stat = {r[14] for r in t30}
    if ttov != {"14758454"}:
        fail("G3 third@30M ttOverwrites %s != 14758454" % sorted(ttov))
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
    if pnodes != {"15814680"}:
        fail("G4 published b1-b4 not 4/4 node-exact %s" % sorted(pnodes))
    else:
        print("PASS G4 published b1-b4 4/4 node-exact 15814680")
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
if not dline.startswith("KEY_DONE 179642 capres=30000000 res15=0 "):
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
