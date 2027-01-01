#!/usr/bin/env python3
"""xcheck_verify_31764_896422.py -- machine verification of the 1120z
third-party remeasure xcheck of the published n11-31764 battery key
896422 (done 10:31:43Z; published at ck32 17ba434f, 1030z long-term
lane, post-reset r10 remeasure): the battery's STANDARD @15M archetype
(gate pp1-pp4 @15M deciding tier result=2; third A/B @15M
pair-identical result=2 clean, no escalation). This xcheck re-measures,
fresh-cold from an independent lane: the legal probe, the FULL gate
deciding tier (g1-g4 @15M) and the third deciding tier (X/Y @15M).
896422 was originally measured by runner r9 but its raws were lost
when an environment reset killed the r9 in-flight raws; the ck32
post-reset remeasure (r10) re-measured it fresh-cold and published
the rows. This xcheck is the independent third-party confirmation
of those published rows.

Fail-closed, stdlib only. Checks:
  G1  legal derived == published legal (102), row field-exact vs
      published excluding wall_s (host speed differs)
  G2  gate g1-g4 @15M: 4 rows, result=2, 4/4 node-exact 8847962
      (matches the published pp1-pp4 node-for-node)
  G3  third X/Y @15M deciding tier: pair-identical result=2
      expansion=10288932 ttHits=5448167 ttOverwrites=6094628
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

KID = "896422"
LO, HI = "1152921573326324736", "134250496"

# G1 legal (field-exact excluding wall_s at index 8)
with open(os.path.join(OUT, "legal-%s.txt" % KID)) as f:
    xline = f.readline().rstrip("\n")
with open(os.path.join(PUB, "legal-%s.txt" % KID)) as f:
    pline = f.readline().rstrip("\n")
xf = xline.split(",")
pf = pline.split(",")
derived = xf[4] if len(xf) > 4 else None
if derived != "102" or xf[:8] + xf[9:] != pf[:8] + pf[9:]:
    fail("G1 legal derived=%s xrow!=published row (ex-wall_s)" % derived)
    print("  xcheck=%s" % xline)
    print("  pub   =%s" % pline)
else:
    print("PASS G1 legal %s derived=102 (row field-exact vs published, wall_s excluded)" % KID)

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
    if gnodes != {"8847962"}:
        fail("G2 gate nodes %s != 8847962 (published pp1-pp4)" % sorted(gnodes)); ok = False
    if gres != {"2"}:
        fail("G2 gate result %s != 2 (LOSS)" % sorted(gres)); ok = False
    if glegal != {"102"}:
        fail("G2 gate legal %s" % sorted(glegal)); ok = False
    if gkey != {(LO, HI)}:
        fail("G2 gate key %s" % sorted(gkey)); ok = False
    if gcap != {"15000000"} or gbud != {"15000000"}:
        fail("G2 gate cap/budget %s/%s" % (sorted(gcap), sorted(gbud))); ok = False
    if ok:
        print("PASS G2 gate g1-g4 @15M 4/4 node-exact 8847962 result=2 LOSS")

# G3 third deciding tier @15M
t15 = [r for r in rows(os.path.join(OUT, "xcheck-third.txt"), "third", KID) if r[1] == "15000000"]
if sorted(r[2] for r in t15) != ["X", "Y"]:
    fail("G3 third@15M tags=%s" % [r[2] for r in t15])
else:
    pair = [(r[8], r[9], r[10]) for r in t15]
    if pair[0] != pair[1]:
        fail("G3 third@15M not pair-identical %s" % pair)
    elif pair[0] != ("2", "10288932", "5448167"):
        fail("G3 third@15M %s != published (2,10288932,5448167)" % (pair[0],))
    else:
        print("PASS G3 third X/Y @15M pair-identical result=2 LOSS expansion=10288932 ttHits=5448167")
    ttov = {r[16].split("=")[1] for r in t15 if r[16].startswith("ttOverwrites=")}
    quads = {r[15].split("=")[1] for r in t15 if r[15].startswith("quads=")}
    stat = {r[14] for r in t15}
    if ttov != {"6094628"}:
        fail("G3 third@15M ttOverwrites %s != 6094628" % sorted(ttov))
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
    if pnodes != {"8847962"}:
        fail("G4 published pp1-pp4 not 4/4 node-exact %s" % sorted(pnodes))
    else:
        print("PASS G4 published pp1-pp4 4/4 node-exact 8847962")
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
if not dline.startswith("KEY_DONE 896422 capres=15000000 res15=2 "):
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
