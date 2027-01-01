#!/usr/bin/env python3
"""xcheck_verify_31764_905001.py -- machine verification of the 1120z
third-party remeasure xcheck of the published n11-31764 battery key
905001 (done 01:34:12Z, r2-era; raw rows published in the battery
output/raw): the battery's STANDARD @15M archetype (gate pp1-pp4 @15M
deciding tier result=2; third A/B @15M pair-identical result=2 clean,
no escalation). This xcheck re-measures, fresh-cold from an
independent lane: the legal probe, the FULL gate deciding tier
(g1-g4 @15M) and the third deciding tier (X/Y @15M). FIRST IN-BAND
CROSS-BATTERY xcheck: the key is dual-service {30688,31764} and the
same deciding-tier rows were also measured by battery 30688 and
published in its kit (prior/xkit-30688-prior-*; 30688 ck5 a0b480d3).
This verify therefore checks the fresh 31764-line remeasure against
BOTH the published 31764 rows (G4) and the 30688 prior rows (G6),
field-exact excluding tag and wall_s -- the 901584 G6 precedent
(out-of-band prior 30409) extended to an in-band prior for the first
time. The atypical key_hi 70368744177664 is checked in every row.

Fail-closed, stdlib only. Checks:
  G1  legal derived == published legal (106), row field-exact vs
      published excluding wall_s (host speed differs)
  G2  gate g1-g4 @15M: 4 rows, result=2, 4/4 node-exact 10026449
      (matches the published pp1-pp4 node-for-node)
  G3  third X/Y @15M deciding tier: pair-identical result=2
      expansion=11901876 ttHits=6012781 ttOverwrites=7707572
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
  G6  cross-battery prior comparison: xcheck rows field-exact vs the
      30688 prior rows (gate pp1-pp4 / third A,B) excluding tag and
      wall_s -- the fresh 31764-line remeasure, the published 31764
      rows and the 30688 prior rows all agree field-for-field
Exit 0 iff all gates pass; exit 1 with a FAIL line otherwise.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output")
PUB = os.path.join(ROOT, "published")
PRI = os.path.join(ROOT, "prior")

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

KID = "905001"
LO, HI = "1152923704166974464", "70368744177664"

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
    if gnodes != {"10026449"}:
        fail("G2 gate nodes %s != 10026449 (published pp1-pp4)" % sorted(gnodes)); ok = False
    if gres != {"2"}:
        fail("G2 gate result %s != 2 (LOSS)" % sorted(gres)); ok = False
    if glegal != {"106"}:
        fail("G2 gate legal %s" % sorted(glegal)); ok = False
    if gkey != {(LO, HI)}:
        fail("G2 gate key %s" % sorted(gkey)); ok = False
    if gcap != {"15000000"} or gbud != {"15000000"}:
        fail("G2 gate cap/budget %s/%s" % (sorted(gcap), sorted(gbud))); ok = False
    if ok:
        print("PASS G2 gate g1-g4 @15M 4/4 node-exact 10026449 result=2 LOSS")

# G3 third deciding tier @15M
t15 = [r for r in rows(os.path.join(OUT, "xcheck-third.txt"), "third", KID) if r[1] == "15000000"]
if sorted(r[2] for r in t15) != ["X", "Y"]:
    fail("G3 third@15M tags=%s" % [r[2] for r in t15])
else:
    pair = [(r[8], r[9], r[10]) for r in t15]
    if pair[0] != pair[1]:
        fail("G3 third@15M not pair-identical %s" % pair)
    elif pair[0] != ("2", "11901876", "6012781"):
        fail("G3 third@15M %s != published (2,11901876,6012781)" % (pair[0],))
    else:
        print("PASS G3 third X/Y @15M pair-identical result=2 LOSS expansion=11901876 ttHits=6012781")
    ttov = {r[16].split("=")[1] for r in t15 if r[16].startswith("ttOverwrites=")}
    quads = {r[15].split("=")[1] for r in t15 if r[15].startswith("quads=")}
    stat = {r[14] for r in t15}
    if ttov != {"7707572"}:
        fail("G3 third@15M ttOverwrites %s != 7707572" % sorted(ttov))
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
    if pnodes != {"10026449"}:
        fail("G4 published pp1-pp4 not 4/4 node-exact %s" % sorted(pnodes))
    else:
        print("PASS G4 published pp1-pp4 4/4 node-exact 10026449")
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
if not dline.startswith("KEY_DONE 905001 capres=15000000 res15=2 "):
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

# G6 cross-battery prior comparison vs battery 30688 rows
qg = rows(os.path.join(PRI, "xkit-30688-prior-gate-%s.txt" % KID), "replay", KID)
qg15 = [r for r in qg if r[1] == "15000000"]
qt = rows(os.path.join(PRI, "xkit-30688-prior-third-%s.txt" % KID), "third", KID)
qt15 = [r for r in qt if r[1] == "15000000"]
if sorted(r[2] for r in qg15) != ["pp1", "pp2", "pp3", "pp4"]:
    fail("G6 prior gate@15M tags=%s" % [r[2] for r in qg15])
else:
    xm = [strip(strip(r, 2), 10) for r in sorted(g15, key=lambda r: r[2])]
    qm = [strip(strip(r, 2), 10) for r in sorted(qg15, key=lambda r: r[2])]
    if xm != qm:
        fail("G6 gate cross-battery xcheck(31764-line) vs prior(30688) MISMATCH")
        for a, b in zip(xm, qm):
            if a != b:
                fail("G6 gate row diff xcheck=%s prior30688=%s" % (a, b))
    else:
        print("PASS G6 gate 4 rows field-exact vs 30688 prior pp1-pp4 (tag,wall_s excluded)")
if sorted(r[2] for r in qt15) != ["A", "B"]:
    fail("G6 prior third@15M tags=%s" % [r[2] for r in qt15])
else:
    xm = [strip(strip(r, 2), 10) for r in sorted(t15, key=lambda r: r[2])]
    qm = [strip(strip(r, 2), 10) for r in sorted(qt15, key=lambda r: r[2])]
    if xm != qm:
        fail("G6 third cross-battery xcheck(31764-line) vs prior(30688) MISMATCH")
        for a, b in zip(xm, qm):
            if a != b:
                fail("G6 third row diff xcheck=%s prior30688=%s" % (a, b))
    else:
        print("PASS G6 third 2 rows field-exact vs 30688 prior A/B (tag,wall_s excluded)")
    qpair = [(r[8], r[9], r[10]) for r in qt15]
    if qpair[0] == qpair[1] == ("2", "11901876", "6012781"):
        print("PASS G6 prior 30688 third A/B pair-identical (2,11901876,6012781) -- cross-battery agreement")
    else:
        fail("G6 prior 30688 third A/B pair %s" % (qpair,))

if fails:
    print("XCHECK VERIFY FAIL=%d" % fails)
    sys.exit(1)
print("XCHECK VERIFY ALL GATES PASS (G1..G6)")
