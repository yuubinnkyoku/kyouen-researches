#!/usr/bin/env python3
"""xcheck_verify_30645_890598.py -- machine verification of the 2330z
third-party remeasure xcheck of one published n11-30645 battery key
(890598, done row: KEY_DONE 890598 capres=15000000 res15=2 16:26:40Z, standard @15M archetype:
gate 4/4 resolve at 15M, third at 15M, no escalation).

Fail-closed, stdlib only. Checks:
  G1  legal derived == published legal (113)
  G2  gate g1-g4 @15M: 4 rows, result=2, 4/4 node-exact 4270628,
      legal=113, key (1152921506754854912, 16842752)
  G3  third X/Y @15M: pair-identical result=2 expansion=4959410
      ttHits=2633652 ttOverwrites=888806 clean
  G4  no WIN rows anywhere
  G5  published-vs-xcheck field-exact: every replay field and every
      third field except tag and wall_s identical to the published
      battery rows (published/gate-890598.txt pp1-pp4, published/
      third-890598.txt A/B, published/legal-890598.txt)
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


def gate_rows(kid):
    rows = []
    with open(os.path.join(OUT, "xcheck-gate.txt")) as f:
        for line in f:
            fl = line.rstrip("\n").split(",")
            if len(fl) >= 4 and fl[0] == kid and fl[3] == "replay":
                rows.append(fl)
    return rows


def third_rows(kid):
    rows = []
    with open(os.path.join(OUT, "xcheck-third.txt")) as f:
        for line in f:
            fl = line.rstrip("\n").split(",")
            if len(fl) >= 4 and fl[0] == kid and fl[3] == "third":
                rows.append(fl)
    return rows


def pub_gate_rows(kid):
    rows = []
    with open(os.path.join(PUB, "gate-%s.txt" % kid)) as f:
        for line in f:
            fl = line.rstrip("\n").split(",")
            if len(fl) >= 4 and fl[0] == kid and fl[3] == "replay":
                rows.append(fl)
    return rows


def pub_third_rows(kid):
    rows = []
    with open(os.path.join(PUB, "third-%s.txt" % kid)) as f:
        for line in f:
            fl = line.rstrip("\n").split(",")
            if len(fl) >= 4 and fl[0] == kid and fl[3] == "third":
                rows.append(fl)
    return rows


KID = "890598"

# G1 legal
with open(os.path.join(OUT, "legal-%s.txt" % KID)) as f:
    first = f.readline().rstrip("\n").split(",")
derived = first[4] if len(first) > 4 else None
if derived != "113":
    fail("G1 legal derived=%s expected=113" % derived)
else:
    print("PASS G1 legal %s=113" % KID)

grows = gate_rows(KID)
g15 = [r for r in grows if r[1] == "15000000"]

# G2 gate deciding tier @15M
if sorted(r[2] for r in g15) != ["g1", "g2", "g3", "g4"]:
    fail("G2 gate@15M tags=%s" % [r[2] for r in g15])
else:
    gnodes = {r[10] for r in g15}
    gres = {r[9] for r in g15}
    glegal = {r[6] for r in g15}
    gkey = {(r[12], r[13]) for r in g15}
    if gnodes != {"4270628"}:
        fail("G2 gate@15M nodes %s != 4270628 (published pp1-pp4)" % sorted(gnodes))
    elif gres != {"2"}:
        fail("G2 gate@15M result %s" % sorted(gres))
    elif glegal != {"113"}:
        fail("G2 gate@15M legal %s" % sorted(glegal))
    elif gkey != {("1152921506754854912", "16842752")}:
        fail("G2 gate@15M key %s" % sorted(gkey))
    else:
        print("PASS G2 gate@15M 4/4 node-exact 4270628 result=2")

# G3 third
trows = third_rows(KID)
if sorted(r[2] for r in trows) != ["X", "Y"] or {r[1] for r in trows} != {"15000000"}:
    fail("G3 third tags/caps %s" % [(r[2], r[1]) for r in trows])
else:
    pair = [(r[8], r[9], r[10]) for r in trows]
    if pair[0] != pair[1]:
        fail("G3 third not pair-identical %s" % pair)
    elif pair[0] != ("2", "4959410", "2633652"):
        fail("G3 third %s != published (2,4959410,2633652)" % (pair[0],))
    else:
        print("PASS G3 third@15M pair-identical result=2 4959410/2633652")
    ttov = {r[16].split("=")[1] for r in trows if r[16].startswith("ttOverwrites=")}
    stat = {r[14] for r in trows}
    if ttov != {"888806"}:
        fail("G3 third ttOverwrites %s != 888806" % sorted(ttov))
    if stat != {"clean"}:
        fail("G3 third status %s" % sorted(stat))

# G4 no WIN rows
for r in grows:
    if r[9] == "1":
        fail("G4 WIN gate row")
for r in trows:
    if r[8] == "1":
        fail("G4 WIN third row")
if not fails:
    print("PASS G4 no WIN rows")

# G5 published-vs-xcheck field-exact (exclude tag idx2 and wall_s)
pg = pub_gate_rows(KID)
pt = pub_third_rows(KID)
if len(pg) != 4 or len(pt) != 2:
    fail("G5 published row counts gate=%d third=%d" % (len(pg), len(pt)))
else:
    ok = True
    # gate: compare fields 0,1,3..10,12,13 (skip 2=tag, 11=wall_s)
    idxs = [0, 1] + list(range(3, 11)) + [12, 13]
    for x, p in zip(sorted(g15, key=lambda r: r[2]), sorted(pg, key=lambda r: r[2])):
        if [x[i] for i in idxs] != [p[i] for i in idxs]:
            fail("G5 gate field mismatch %s vs %s" % (x, p))
            ok = False
    # third: compare fields 0,1,3..10,12..17 (skip 2=tag, 11=wall_s)
    tidxs = [0, 1] + list(range(3, 11)) + list(range(12, 18))
    for x, p in zip(sorted(trows, key=lambda r: r[2]), sorted(pt, key=lambda r: r[2])):
        if [x[i] for i in tidxs] != [p[i] for i in tidxs]:
            fail("G5 third field mismatch %s vs %s" % (x, p))
            ok = False
    if ok:
        print("PASS G5 published-vs-xcheck field-exact (gate 4/4, third 2/2, tag+wall_s excluded)")

if fails:
    print("XCHECK VERIFY FAIL=%d" % fails)
    sys.exit(1)
print("XCHECK VERIFY ALL GATES PASS (G1..G5)")
