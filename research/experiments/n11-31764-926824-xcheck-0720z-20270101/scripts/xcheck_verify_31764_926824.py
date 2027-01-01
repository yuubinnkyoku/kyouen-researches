#!/usr/bin/env python3
"""xcheck_verify_31764_926824.py -- machine verification of the 0720z
third-party remeasure xcheck of one published n11-31764 battery key
(926824, ck22 49ba6e10, standard @15M archetype, OWNER-PRODUCED
rows: gate pp1-pp4 and third A/B were all written by the dead
0030z owner's runner r4 (KEY_DONE 05:09:05Z, unpublished at the
owner's death ~05:13Z) and first published by the 0620z takeover
lane after bridge + audit; this fresh-cold remeasure independently
validates the bridge/audit chain for owner-produced rows).

Fail-closed, stdlib only. Checks:
  G1  legal derived == published legal (112)
  G2  gate x1-x4 @15M: 4 rows, result=2, 4/4 node-exact 7841201
  G3  third X/Y @15M: pair-identical result=2
      expansion=9458647 ttHits=4592493 ttOverwrites=5264347 clean
  G4  published cross-comparison: every xcheck row field-exact vs the
      published battery rows (gate pp1-pp4 / third A,B) excluding tag
      and wall_s; published third A/B pair-identical
  G5  no WIN rows anywhere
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


KID = "926824"
LO, HI = "1152921504606848256", "134250496"

# G1 legal
with open(os.path.join(OUT, "legal-%s.txt" % KID)) as f:
    first = f.readline().rstrip("\n").split(",")
derived = first[4] if len(first) > 4 else None
with open(os.path.join(PUB, "legal-%s.txt" % KID)) as f:
    pline = f.readline().rstrip("\n").split(",")
pub_legal = pline[4] if len(pline) > 4 else None
if derived != "112" or pub_legal != "112" or derived != pub_legal:
    fail("G1 legal derived=%s published=%s expected=112" % (derived, pub_legal))
else:
    print("PASS G1 legal %s=112 (derived == published)" % KID)

# G2 gate
grows = rows(os.path.join(OUT, "xcheck-gate.txt"), "replay", KID)
gtags = sorted(r[2] for r in grows)
if gtags != ["x1", "x2", "x3", "x4"]:
    fail("G2 gate tags=%s" % gtags)
else:
    gnodes = {r[10] for r in grows}
    gres = {r[9] for r in grows}
    glegal = {r[6] for r in grows}
    gkey = {(r[12], r[13]) for r in grows}
    gcap = {r[1] for r in grows}
    ok = True
    if gnodes != {"7841201"}:
        fail("G2 gate nodes %s != 7841201 (published pp1-pp4)" % sorted(gnodes)); ok = False
    if gres != {"2"}:
        fail("G2 gate result %s" % sorted(gres)); ok = False
    if glegal != {"112"}:
        fail("G2 gate legal %s" % sorted(glegal)); ok = False
    if gkey != {(LO, HI)}:
        fail("G2 gate key %s" % sorted(gkey)); ok = False
    if gcap != {"15000000"}:
        fail("G2 gate cap %s" % sorted(gcap)); ok = False
    if ok:
        print("PASS G2 gate 4/4 node-exact 7841201 result=2 @15M")

# G3 third @15M
trows = rows(os.path.join(OUT, "xcheck-third.txt"), "third", KID)
t15 = [r for r in trows if r[1] == "15000000"]
if sorted(r[2] for r in t15) != ["X", "Y"]:
    fail("G3 third@15M tags=%s" % [r[2] for r in t15])
else:
    pair = [(r[8], r[9], r[10]) for r in t15]
    if pair[0] != pair[1]:
        fail("G3 third@15M not pair-identical %s" % pair)
    elif pair[0] != ("2", "9458647", "4592493"):
        fail("G3 third@15M %s != published (2,9458647,4592493)" % (pair[0],))
    else:
        print("PASS G3 third@15M pair-identical result=2 9458647/4592493")
    ttov = {r[16].split("=")[1] for r in t15 if r[16].startswith("ttOverwrites=")}
    stat = {r[14] for r in t15}
    if ttov != {"5264347"}:
        fail("G3 third@15M ttOverwrites %s != 5264347" % sorted(ttov))
    if stat != {"clean"}:
        fail("G3 third@15M status %s" % sorted(stat))

# G4 published cross-comparison (field-exact, tag + wall_s excluded)
pgrows = rows(os.path.join(PUB, "gate-%s.txt" % KID), "replay", KID)
ptrows = rows(os.path.join(PUB, "third-%s.txt" % KID), "third", KID)
if sorted(r[2] for r in pgrows) != ["pp1", "pp2", "pp3", "pp4"]:
    fail("G4 published gate tags=%s" % [r[2] for r in pgrows])
else:
    strip = lambda r, i: r[:i] + r[i + 1:]
    xm = [strip(strip(r, 2), 10) for r in sorted(grows, key=lambda r: r[2])]
    pm = [strip(strip(r, 2), 10) for r in sorted(pgrows, key=lambda r: r[2])]
    if xm != pm:
        fail("G4 gate cross-comparison xcheck vs published MISMATCH")
        for a, b in zip(xm, pm):
            if a != b:
                fail("G4 gate row diff xcheck=%s published=%s" % (a, b))
    else:
        print("PASS G4 gate 4 rows field-exact vs published pp1-pp4 (tag,wall_s excluded)")
if sorted(r[2] for r in ptrows) != ["A", "B"]:
    fail("G4 published third tags=%s" % [r[2] for r in ptrows])
else:
    ppair = [(r[8], r[9], r[10]) for r in ptrows]
    if ppair[0] != ppair[1]:
        fail("G4 published third A/B not pair-identical %s" % ppair)
    else:
        print("PASS G4 published third A/B pair-identical")
    xm = [strip(strip(r, 2), 10) for r in sorted(t15, key=lambda r: r[2])]
    pm = [strip(strip(r, 2), 10) for r in sorted(ptrows, key=lambda r: r[2])]
    if xm != pm:
        fail("G4 third cross-comparison xcheck vs published MISMATCH")
        for a, b in zip(xm, pm):
            if a != b:
                fail("G4 third row diff xcheck=%s published=%s" % (a, b))
    else:
        print("PASS G4 third 2 rows field-exact vs published A/B (tag,wall_s excluded)")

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
