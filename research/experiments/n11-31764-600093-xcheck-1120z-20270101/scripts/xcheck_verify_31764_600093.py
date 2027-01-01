#!/usr/bin/env python3
"""xcheck_verify_31764_600093.py -- machine verification of the 1120z
third-party remeasure xcheck of the published n11-31764 battery key
600093 (done 10:52:07Z, r10 post-reset chain, ck34; raw rows published
in the battery output/raw): the battery's THIRD-ESCALATION archetype
(gate pp1-pp4 @15M deciding tier result=2; third A/B @15M pair-identical
INDET runlimit:cap -> escalation A30/B30 @30M pair-identical result=2
clean). This xcheck re-measures, fresh-cold from an independent lane:
the legal probe, the FULL gate deciding tier (g1-g4 @15M), the upstream
third tier (X/Y @15M, mechanical cap-hit INDET expected) and the
ESCALATED third deciding tier (X30/Y30 @30M). First r10-produced
escalation-archetype key xcheck (the prior escalation xchecks 418735 /
774395 / 926803 / 916578 / 600093-predecessors were r4/r8-lineage).

Fail-closed, stdlib only. Checks:
  G1  legal derived == published legal (111), row field-exact vs
      published excluding wall_s (host speed differs)
  G2  gate g1-g4 @15M: 4 rows, result=2, 4/4 node-exact 13941334
      (matches the published pp1-pp4 node-for-node)
  G3a third X/Y @15M upstream tier: pair-identical result=0 INDET
      expansion=15000001 ttHits=7543116 ttOverwrites=10805685
      quads=95670 status=runlimit:cap (mechanical cap-hit)
  G3b third X30/Y30 @30M deciding tier: pair-identical result=2
      expansion=16603007 ttHits=8376149 ttOverwrites=12408703
      quads=95670 clean
  G4  published cross-comparison: every xcheck row field-exact vs the
      published battery rows (gate pp1-pp4 / third A,B @15M /
      third A30,B30 @30M) excluding tag and wall_s; published pp1-pp4
      4/4 node-exact; published A/B and A30/B30 pair-identical;
      published done row capres=15000000 res15=2 consistent with the
      gate deciding tier
  G5  LOSS consistency: the deciding tiers (gate @15M and third @30M)
      report result=2; the upstream third tier reports result=0
      (INDET cap-hit, not a verdict); no WIN(1) row anywhere in the
      xcheck output (a mixed WIN/LOSS reading would be a hard
      conflict for the chain owner)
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

KID = "600093"
LO, HI = "1152921642045801472", "134250496"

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
    if gnodes != {"13941334"}:
        fail("G2 gate nodes %s != 13941334 (published pp1-pp4)" % sorted(gnodes)); ok = False
    if gres != {"2"}:
        fail("G2 gate result %s != 2 (LOSS)" % sorted(gres)); ok = False
    if glegal != {"111"}:
        fail("G2 gate legal %s" % sorted(glegal)); ok = False
    if gkey != {(LO, HI)}:
        fail("G2 gate key %s" % sorted(gkey)); ok = False
    if gcap != {"15000000"} or gbud != {"15000000"}:
        fail("G2 gate cap/budget %s/%s" % (sorted(gcap), sorted(gbud))); ok = False
    if ok:
        print("PASS G2 gate g1-g4 @15M 4/4 node-exact 13941334 result=2 LOSS")

# G3a third upstream tier @15M (INDET cap-hit)
t15 = [r for r in rows(os.path.join(OUT, "xcheck-third.txt"), "third", KID) if r[1] == "15000000"]
if sorted(r[2] for r in t15) != ["X", "Y"]:
    fail("G3a third@15M tags=%s" % [r[2] for r in t15])
else:
    pair = [(r[8], r[9], r[10]) for r in t15]
    if pair[0] != pair[1]:
        fail("G3a third@15M not pair-identical %s" % pair)
    elif pair[0] != ("0", "15000001", "7543116"):
        fail("G3a third@15M %s != published (0,15000001,7543116)" % (pair[0],))
    else:
        print("PASS G3a third X/Y @15M pair-identical result=0 INDET expansion=15000001 ttHits=7543116")
    ttov = {r[16].split("=")[1] for r in t15 if r[16].startswith("ttOverwrites=")}
    quads = {r[15].split("=")[1] for r in t15 if r[15].startswith("quads=")}
    stat = {r[14] for r in t15}
    if ttov != {"10805685"}:
        fail("G3a third@15M ttOverwrites %s != 10805685" % sorted(ttov))
    if quads != {"95670"}:
        fail("G3a third@15M quads %s != 95670" % sorted(quads))
    if stat != {"runlimit:cap"}:
        fail("G3a third@15M status %s != runlimit:cap" % sorted(stat))

# G3b third escalated deciding tier @30M
t30 = [r for r in rows(os.path.join(OUT, "xcheck-third.txt"), "third", KID) if r[1] == "30000000"]
if sorted(r[2] for r in t30) != ["X30", "Y30"]:
    fail("G3b third@30M tags=%s" % [r[2] for r in t30])
else:
    pair = [(r[8], r[9], r[10]) for r in t30]
    if pair[0] != pair[1]:
        fail("G3b third@30M not pair-identical %s" % pair)
    elif pair[0] != ("2", "16603007", "8376149"):
        fail("G3b third@30M %s != published (2,16603007,8376149)" % (pair[0],))
    else:
        print("PASS G3b third X30/Y30 @30M pair-identical result=2 LOSS expansion=16603007 ttHits=8376149")
    ttov = {r[16].split("=")[1] for r in t30 if r[16].startswith("ttOverwrites=")}
    quads = {r[15].split("=")[1] for r in t30 if r[15].startswith("quads=")}
    stat = {r[14] for r in t30}
    if ttov != {"12408703"}:
        fail("G3b third@30M ttOverwrites %s != 12408703" % sorted(ttov))
    if quads != {"95670"}:
        fail("G3b third@30M quads %s != 95670" % sorted(quads))
    if stat != {"clean"}:
        fail("G3b third@30M status %s != clean" % sorted(stat))

# G4 published cross-comparison (tag + wall_s excluded)
strip = lambda r, i: r[:i] + r[i + 1:]
pg = rows(os.path.join(PUB, "gate-%s.txt" % KID), "replay", KID)
pg15 = [r for r in pg if r[1] == "15000000"]
pt = rows(os.path.join(PUB, "third-%s.txt" % KID), "third", KID)
pt15 = [r for r in pt if r[1] == "15000000"]
pt30 = [r for r in pt if r[1] == "30000000"]
if sorted(r[2] for r in pg15) != ["pp1", "pp2", "pp3", "pp4"]:
    fail("G4 published gate@15M tags=%s" % [r[2] for r in pg15])
else:
    pnodes = {r[10] for r in pg15}
    if pnodes != {"13941334"}:
        fail("G4 published pp1-pp4 not 4/4 node-exact %s" % sorted(pnodes))
    else:
        print("PASS G4 published pp1-pp4 4/4 node-exact 13941334")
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
        print("PASS G4 third@15M 2 rows field-exact vs published A/B (tag,wall_s excluded)")
if sorted(r[2] for r in pt30) != ["A30", "B30"]:
    fail("G4 published third@30M tags=%s" % [r[2] for r in pt30])
else:
    ppair = [(r[8], r[9], r[10]) for r in pt30]
    if ppair[0] != ppair[1]:
        fail("G4 published third A30/B30 not pair-identical %s" % ppair)
    else:
        print("PASS G4 published third A30/B30 pair-identical")
    xm = [strip(strip(r, 2), 10) for r in sorted(t30, key=lambda r: r[2])]
    pm = [strip(strip(r, 2), 10) for r in sorted(pt30, key=lambda r: r[2])]
    if xm != pm:
        fail("G4 third@30M cross-comparison xcheck vs published MISMATCH")
        for a, b in zip(xm, pm):
            if a != b:
                fail("G4 third@30M row diff xcheck=%s published=%s" % (a, b))
    else:
        print("PASS G4 third@30M 2 rows field-exact vs published A30/B30 (tag,wall_s excluded)")
with open(os.path.join(PUB, "done-%s.txt" % KID)) as f:
    dline = f.readline().rstrip("\n")
if not dline.startswith("KEY_DONE 600093 capres=15000000 res15=2 "):
    fail("G4 published done row unexpected: %s" % dline)
else:
    print("PASS G4 published done row capres=15000000 res15=2 consistent with gate deciding tier")

# G5 LOSS consistency across both implementations and both third tiers
gres_all = {r[9] for r in g15}
t30res = {r[8] for r in t30}
t15res = {r[8] for r in t15}
if gres_all == {"2"} and t30res == {"2"}:
    print("PASS G5 two-impl LOSS agreement: gate 4/4 result=2, third X30/Y30 result=2")
else:
    fail("G5 LOSS consistency gate=%s third30=%s (mixed readings would be a hard conflict)" % (sorted(gres_all), sorted(t30res)))
if t15res != {"0"}:
    fail("G5 upstream third@15M result %s != 0 (expected mechanical INDET cap-hit)" % sorted(t15res))
else:
    print("PASS G5 upstream third X/Y @15M result=0 INDET cap-hit (not a verdict)")
for r in g15:
    if r[9] == "1":
        fail("G5 WIN gate row in deciding tier")
for r in t15 + t30:
    if r[8] == "1":
        fail("G5 WIN third row in xcheck output")

if fails:
    print("XCHECK VERIFY FAIL=%d" % fails)
    sys.exit(1)
print("XCHECK VERIFY ALL GATES PASS (G1..G5)")
