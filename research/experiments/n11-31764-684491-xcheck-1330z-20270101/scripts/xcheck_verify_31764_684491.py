#!/usr/bin/env python3
"""xcheck_verify_31764_684491.py -- machine verification of the 1330z-cont
third-party remeasure xcheck of the published n11-31764 battery key
684491 (done 09:45:08Z, published in the battery output/raw; CSV row
684491 legal=110 cap=15000000 verdict=2 nodes=12005300 third=2): the
standard @15M archetype (done row capres=15000000 res15=2, i.e. the
deciding tier IS the 15M tier; no escalation). This xcheck re-measures,
fresh-cold from an independent lane: the legal probe, the FULL gate
deciding tier (g1-g4 @15M) and the third deciding tier (X/Y @15M).

Fail-closed, stdlib only. Checks:
  G1  legal derived == published legal (110), row field-exact vs
      published excluding wall_s (host speed differs)
  G2  gate g1-g4 @15M: 4 rows, result=2, 4/4 node-exact 12005300
      (matches the published pp1-pp4 node-for-node)
  G3  third X/Y @15M deciding tier: pair-identical result=2
      expansion=14314803 ttHits=7176672 ttOverwrites=10120499
      quads=95670 clean
  G4  published cross-comparison: every xcheck row field-exact vs
      the published battery rows (gate pp1-pp4 / third A,B)
      excluding tag and wall_s; published pp1-pp4 4/4 node-exact;
      published A/B pair-identical; published done row
      capres=15000000 res15=2 consistent with the @15M archetype
  G5  LOSS consistency: all deciding-tier rows report result=2; no
      WIN(1) row anywhere in the xcheck output (a mixed WIN/LOSS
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

KID = "684491"
LO, HI = "1152921504875283456", "134250496"

# G1 legal (field-exact excluding wall_s at index 8)
with open(os.path.join(OUT, "legal-%s.txt" % KID)) as f:
    xline = f.readline().rstrip("\n")
with open(os.path.join(PUB, "legal-%s.txt" % KID)) as f:
    pline = f.readline().rstrip("\n")
xf = xline.split(",")
pf = pline.split(",")
derived = xf[4] if len(xf) > 4 else None
if derived != "110" or xf[:8] + xf[9:] != pf[:8] + pf[9:]:
    fail("G1 legal derived=%s xrow!=published row (ex-wall_s)" % derived)
    print("  xcheck=%s" % xline)
    print("  pub   =%s" % pline)
else:
    print("PASS G1 legal %s derived=110 (row field-exact vs published, wall_s excluded)" % KID)

# G2 gate deciding tier @15M
g15 = rows(os.path.join(OUT, "xcheck-gate.txt"), "replay", KID)
gtags = sorted(r[2] for r in g15)
if gtags != ["g1", "g2", "g3", "g4"] or len(g15) != 4:
    fail("G2 gate tags=%s" % gtags)
else:
    gnodes = {r[10] for r in g15}
    gres = {r[9] for r in g15}
    glegal = {r[6] for r in g15}
    gkey = {(r[12], r[13]) for r in g15}
    gcap = {r[1] for r in g15}
    gbud = {r[8] for r in g15}
    ok = True
    if gnodes != {"12005300"}:
        fail("G2 gate nodes %s != 12005300 (published pp1-pp4)" % sorted(gnodes)); ok = False
    if gres != {"2"}:
        fail("G2 gate result %s != 2 (LOSS)" % sorted(gres)); ok = False
    if glegal != {"110"}:
        fail("G2 gate legal %s" % sorted(glegal)); ok = False
    if gkey != {(LO, HI)}:
        fail("G2 gate key %s" % sorted(gkey)); ok = False
    if gcap != {"15000000"} or gbud != {"15000000"}:
        fail("G2 gate cap/budget %s/%s" % (sorted(gcap), sorted(gbud))); ok = False
    if ok:
        print("PASS G2 gate g1-g4 @15M 4/4 node-exact 12005300 result=2 LOSS")

# G3 third deciding tier X/Y pair-identity
t = rows(os.path.join(OUT, "xcheck-third.txt"), "third", KID)
ttags = sorted(r[2] for r in t)
if ttags != ["X", "Y"] or len(t) != 2:
    fail("G3 third tags=%s" % ttags)
else:
    a, b = t[0], t[1]
    if a[:2] + a[3:11] + a[12:] != b[:2] + b[3:11] + b[12:]:
        fail("G3 third X/Y not pair-identical (ex-wall_s)")
        print("  X=%s" % ",".join(a))
        print("  Y=%s" % ",".join(b))
    elif a[8] != "2" or a[9] != "14314803" or a[10] != "7176672" or a[14] != "clean":
        fail("G3 third fields result=%s expansion=%s ttHits=%s clean=%s" % (a[8], a[9], a[10], a[14]))
    elif "ttOverwrites=10120499" not in a[16] or "quads=95670" not in a[15]:
        fail("G3 third ttOv/quads mismatch: %s / %s" % (a[16], a[15]))
    else:
        print("PASS G3 third X/Y pair-identical result=2 expansion=14314803 ttHits=7176672 ttOv=10120499 quads=95670 clean")

# G4 published cross-comparison (gate pp1-pp4, third A/B, done row)
pg = rows(os.path.join(PUB, "gate-%s.txt" % KID), "replay", KID)
ptags = sorted(r[2] for r in pg)
if ptags != ["pp1", "pp2", "pp3", "pp4"] or len(pg) != 4:
    fail("G4 published gate tags=%s" % ptags)
else:
    ok = True
    pubset = {tuple(r[:2] + r[3:11] + r[12:]) for r in pg}
    xset = {tuple(r[:2] + r[3:11] + r[12:]) for r in g15}
    if pubset != xset:
        fail("G4 gate xcheck rows != published pp1-pp4 (ex-tag,wall_s)")
        ok = False
    pnodes = {r[10] for r in pg}
    if pnodes != {"12005300"}:
        fail("G4 published gate nodes %s" % sorted(pnodes)); ok = False
    pt = rows(os.path.join(PUB, "third-%s.txt" % KID), "third", KID)
    if sorted(r[2] for r in pt) != ["A", "B"] or len(pt) != 2:
        fail("G4 published third tags=%s" % sorted(r[2] for r in pt)); ok = False
    else:
        pa, pb = pt[0], pt[1]
        if pa[:2] + pa[3:11] + pa[12:] != pb[:2] + pb[3:11] + pb[12:]:
            fail("G4 published A/B not pair-identical"); ok = False
        pset = {tuple(r[:2] + r[3:11] + r[12:]) for r in pt}
        xtset = {tuple(r[:2] + r[3:11] + r[12:]) for r in t}
        if pset != xtset:
            fail("G4 third xcheck rows != published A/B (ex-tag,wall_s)")
            ok = False
    with open(os.path.join(PUB, "done-%s.txt" % KID)) as f:
        dline = f.readline().strip()
    if "capres=15000000" not in dline or "res15=2" not in dline:
        fail("G4 done row inconsistent: %s" % dline); ok = False
    if ok:
        print("PASS G4 published cross-comparison: gate pp1-pp4 4/4 node-exact, third A/B pair-identical, xcheck==published field-exact; done capres=15000000 res15=2 consistent")

# G5 LOSS consistency: no WIN(1) anywhere in xcheck output
win = []
for name in ("legal-%s.txt" % KID, "xcheck-gate.txt", "xcheck-third.txt"):
    with open(os.path.join(OUT, name)) as f:
        for line in f:
            fl = line.rstrip("\n").split(",")
            if len(fl) >= 10 and fl[3] in ("replay", "third") and fl[8] == "1":
                win.append((name, fl[2] if len(fl) > 2 else "?"))
if win:
    fail("G5 WIN(1) rows present: %s" % win)
else:
    print("PASS G5 no WIN(1) row in any xcheck output; all deciding-tier rows result=2 (LOSS)")

print("VERIFY_RESULT %s" % ("ALL_PASS" if fails == 0 else "FAILS=%d" % fails))
sys.exit(0 if fails == 0 else 1)
