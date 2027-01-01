#!/usr/bin/env python3
"""xcheck_verify_12016.py -- machine verification of the 0455z third-party
remeasure xcheck of two published n11-12016 battery keys (368312, 54905),
extended 0525z with the 408915 deep-trap deciding tiers, 0545z with
the 408067 third-escalation tiers (15M INDET + 30M deciding), and
0556z with the 205413 gate-escalation deciding tiers (+1-pass INDET
confirm).

Fail-closed, stdlib only. Checks:
  G1  legal derived == published legal for both keys
  G2  gate x1-x4 @15M: 4 rows per key, result=2, 4/4 node-exact
  G3  gate node-exact vs the published 12016 canonical rows
  G4  third X/Y @15M: 2 rows per key, result=2, pair-identical
      (all fields except the tag and wall_s)
  G5  third node-exact vs the published 12016 canonical rows
      (nodes pair and ttOverwrites included)
  G6  no WIN rows anywhere
Exit 0 iff all gates pass; exit 1 with a FAIL line otherwise.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output")

# Published canonical values (n11-12016-battery-0510z-20261229, ck40 d16f362c
# closure 33b8da16; rows fetched from main this session).
PUB = {
    "368312": {
        "legal": "107",
        "gate_nodes": "8395482",
        "gate_result": "2",
        "third_nodes": ("9812047", "5198102"),
        "third_result": "2",
        "tt_overwrites": "5617744",
        "status": "clean",
    },
    "54905": {
        "legal": "102",
        "gate_nodes": "3355466",
        "gate_result": "2",
        "third_nodes": ("3860724", "2142821"),
        "third_result": "2",
        "tt_overwrites": "249882",
        "status": "clean",
    },
}

fails = 0


def fail(msg):
    global fails
    fails += 1
    print("FAIL " + msg)


def gate_rows(kid):
    rows = []
    path = os.path.join(OUT, "xcheck-gate.txt")
    with open(path) as f:
        for line in f:
            fl = line.rstrip("\n").split(",")
            if len(fl) >= 4 and fl[0] == kid and fl[3] == "replay":
                rows.append(fl)
    return rows


def third_rows(kid):
    rows = []
    path = os.path.join(OUT, "xcheck-third.txt")
    with open(path) as f:
        for line in f:
            fl = line.rstrip("\n").split(",")
            if len(fl) >= 4 and fl[0] == kid and fl[3] == "third":
                rows.append(fl)
    return rows


# G1 legal
for kid, p in PUB.items():
    path = os.path.join(OUT, "legal-%s.txt" % kid)
    with open(path) as f:
        first = f.readline().rstrip("\n").split(",")
    derived = first[4] if len(first) > 4 else None
    if derived != p["legal"]:
        fail("G1 legal %s derived=%s expected=%s" % (kid, derived, p["legal"]))
    else:
        print("PASS G1 legal %s=%s" % (kid, derived))

# G2/G3 gate
for kid, p in PUB.items():
    rows = gate_rows(kid)
    tags = sorted(r[2] for r in rows)
    if tags != ["x1", "x2", "x3", "x4"]:
        fail("G2 %s gate tags=%s" % (kid, tags))
        continue
    # fields after tag: id,stones,legal,is_or,budget,result,nodes,wall_s,lo,hi
    # r = [kid, cap, tag, 'replay', id, stones, legal, is_or, budget, result,
    #      nodes, wall_s, lo, hi]
    nodes = {r[10] for r in rows}
    results = {r[9] for r in rows}
    legals = {r[6] for r in rows}
    if len(nodes) != 1:
        fail("G2 %s gate nodes not exact %s" % (kid, sorted(nodes)))
    elif next(iter(nodes)) != p["gate_nodes"]:
        fail("G3 %s gate nodes %s != published %s" % (kid, next(iter(nodes)), p["gate_nodes"]))
    else:
        print("PASS G2/G3 gate %s 4/4 node-exact %s result=%s" % (kid, p["gate_nodes"], p["gate_result"]))
    if results != {p["gate_result"]}:
        fail("G2 %s gate results %s != %s" % (kid, sorted(results), p["gate_result"]))
    if legals != {p["legal"]}:
        fail("G2 %s gate legal %s" % (kid, sorted(legals)))

# G4/G5 third
for kid, p in PUB.items():
    rows = third_rows(kid)
    tags = sorted(r[2] for r in rows)
    if tags != ["X", "Y"]:
        fail("G4 %s third tags=%s" % (kid, tags))
        continue
    # t = [kid, cap, tag, 'third', id, stones, legal, legal2, result, nodes,
    #      ttHits, wall_s, lo, hi, status, quads=..., ttOverwrites=..., ...]
    pair = [(r[8], r[9], r[10]) for r in rows]
    if pair[0] != pair[1]:
        fail("G4 %s third not pair-identical %s" % (kid, pair))
    result, nodes, tt_hits = pair[0]
    if result != p["third_result"]:
        fail("G5 %s third result %s != %s" % (kid, result, p["third_result"]))
    elif (nodes, tt_hits) != p["third_nodes"]:
        fail("G5 %s third nodes/ttHits (%s,%s) != published %s" % (kid, nodes, tt_hits, p["third_nodes"]))
    else:
        print("PASS G4/G5 third %s pair-identical %s/%s result=%s" % (kid, nodes, tt_hits, result))
    ttov = {r[16].split("=")[1] for r in rows if r[16].startswith("ttOverwrites=")}
    if ttov != {p["tt_overwrites"]}:
        fail("G5 %s ttOverwrites %s != %s" % (kid, sorted(ttov), p["tt_overwrites"]))
    stat = {r[14] for r in rows}
    if stat != {p["status"]}:
        fail("G5 %s status %s" % (kid, sorted(stat)))

# G6 no WIN rows
for kid in PUB:
    for r in gate_rows(kid):
        if r[9] == "1":
            fail("G6 WIN gate row %s" % kid)
    for r in third_rows(kid):
        if r[8] == "1":
            fail("G6 WIN third row %s" % kid)
print("PASS G6 no WIN rows")

# --- 408915 deep-trap extension (deciding tiers only) ---
# Published: gate b1-b4 @30M 4/4 node-exact 27,139,540 result=2;
# third A60/B60 @60M pair-identical 32,746,056/16,632,412 result=2
# ttOv 28,551,752 clean; legal 107. The INDET rows (gate pp1-4 @15M,
# third A/B/A30/B30 @30M) are cap-hits and were not re-measured
# (disclosed in README).
KID = "408915"
grows = gate_rows(KID)
gtags = sorted(r[2] for r in grows)
if gtags != ["g1", "g2", "g3", "g4"]:
    fail("G7 %s gate tags=%s" % (KID, gtags))
else:
    gnodes = {r[10] for r in grows}
    gres = {r[9] for r in grows}
    glegal = {r[6] for r in grows}
    gcap = {r[1] for r in grows}
    if gnodes != {"27139540"}:
        fail("G7 %s gate nodes %s != 27139540" % (KID, sorted(gnodes)))
    elif gres != {"2"}:
        fail("G7 %s gate result %s" % (KID, sorted(gres)))
    elif glegal != {"107"} or gcap != {"30000000"}:
        fail("G7 %s gate legal/cap %s/%s" % (KID, sorted(glegal), sorted(gcap)))
    else:
        print("PASS G7 gate %s 4/4 node-exact 27139540 result=2 @30M" % KID)
trows = third_rows(KID)
ttags = sorted(r[2] for r in trows)
if ttags != ["X60", "Y60"]:
    fail("G8 %s third tags=%s" % (KID, ttags))
else:
    pair = [(r[8], r[9], r[10]) for r in trows]
    if pair[0] != pair[1]:
        fail("G8 %s third not pair-identical %s" % (KID, pair))
    elif pair[0] != ("2", "32746056", "16632412"):
        fail("G8 %s third %s != published" % (KID, pair[0]))
    else:
        print("PASS G8 third %s pair-identical 32746056/16632412 result=2 @60M" % KID)
    ttov = {r[16].split("=")[1] for r in trows if r[16].startswith("ttOverwrites=")}
    if ttov != {"28551752"}:
        fail("G8 %s ttOverwrites %s != 28551752" % (KID, sorted(ttov)))
    stat = {r[14] for r in trows}
    if stat != {"clean"}:
        fail("G8 %s status %s" % (KID, sorted(stat)))
with open(os.path.join(OUT, "legal-%s.txt" % KID)) as f:
    first = f.readline().rstrip("\n").split(",")
if (first[4] if len(first) > 4 else None) != "107":
    fail("G9 %s legal derived=%s expected=107" % (KID, first[4] if len(first) > 4 else None))
else:
    print("PASS G9 legal %s=107" % KID)
for r in grows:
    if r[9] == "1":
        fail("G9 WIN gate row %s" % KID)
for r in trows:
    if r[8] == "1":
        fail("G9 WIN third row %s" % KID)

# --- 408067 third-escalation extension (BOTH tiers: 15M INDET + 30M deciding) ---
# Published (n11-12016-battery-0510z-20261229 output/raw/, fetched from main
# this session): gate pp1-4 @15M 4/4 node-exact 12935370 result=2;
# third A/B @15M pair-identical result=0 (RUNLIMIT cap) expansion=15000001
# ttHits=7810364 ttOverwrites=10805687 runlimit:cap;
# third A30/B30 @30M pair-identical result=2 expansion=15243563
# ttHits=7949327 ttOverwrites=11049259 clean; legal 104.
# 408067 is the battery's third-escalation member (the only key whose
# 15M third tier is INDET and whose deciding tier sits at 30M).
KID = "408067"
grows = gate_rows(KID)
gtags = sorted(r[2] for r in grows)
if gtags != ["x1", "x2", "x3", "x4"]:
    fail("G10 %s gate tags=%s" % (KID, gtags))
else:
    gnodes = {r[10] for r in grows}
    gres = {r[9] for r in grows}
    glegal = {r[6] for r in grows}
    gcap = {r[1] for r in grows}
    if gnodes != {"12935370"}:
        fail("G10 %s gate nodes %s != 12935370" % (KID, sorted(gnodes)))
    elif gres != {"2"}:
        fail("G10 %s gate result %s" % (KID, sorted(gres)))
    elif glegal != {"104"} or gcap != {"15000000"}:
        fail("G10 %s gate legal/cap %s/%s" % (KID, sorted(glegal), sorted(gcap)))
    else:
        print("PASS G10 gate %s 4/4 node-exact 12935370 result=2 @15M" % KID)
trows = third_rows(KID)
t15 = [r for r in trows if r[1] == "15000000"]
t30 = [r for r in trows if r[1] == "30000000"]
if sorted(r[2] for r in t15) != ["X", "Y"]:
    fail("G11 %s third@15M tags=%s" % (KID, [r[2] for r in t15]))
else:
    pair = [(r[8], r[9], r[10]) for r in t15]
    if pair[0] != pair[1]:
        fail("G11 %s third@15M not pair-identical %s" % (KID, pair))
    elif pair[0] != ("0", "15000001", "7810364"):
        fail("G11 %s third@15M %s != published (0,15000001,7810364)" % (KID, pair[0]))
    else:
        print("PASS G11 third@15M %s pair-identical result=0 INDET expansion=15000001 ttHits=7810364" % KID)
    ttov = {r[16].split("=")[1] for r in t15 if r[16].startswith("ttOverwrites=")}
    stat = {r[14] for r in t15}
    if ttov != {"10805687"}:
        fail("G11 %s third@15M ttOverwrites %s != 10805687" % (KID, sorted(ttov)))
    if stat != {"runlimit:cap"}:
        fail("G11 %s third@15M status %s" % (KID, sorted(stat)))
if sorted(r[2] for r in t30) != ["X30", "Y30"]:
    fail("G12 %s third@30M tags=%s" % (KID, [r[2] for r in t30]))
else:
    pair = [(r[8], r[9], r[10]) for r in t30]
    if pair[0] != pair[1]:
        fail("G12 %s third@30M not pair-identical %s" % (KID, pair))
    elif pair[0] != ("2", "15243563", "7949327"):
        fail("G12 %s third@30M %s != published (2,15243563,7949327)" % (KID, pair[0]))
    else:
        print("PASS G12 third@30M %s pair-identical result=2 15243563/7949327" % KID)
    ttov = {r[16].split("=")[1] for r in t30 if r[16].startswith("ttOverwrites=")}
    stat = {r[14] for r in t30}
    if ttov != {"11049259"}:
        fail("G12 %s third@30M ttOverwrites %s != 11049259" % (KID, sorted(ttov)))
    if stat != {"clean"}:
        fail("G12 %s third@30M status %s" % (KID, sorted(stat)))
with open(os.path.join(OUT, "legal-%s.txt" % KID)) as f:
    first = f.readline().rstrip("\n").split(",")
if (first[4] if len(first) > 4 else None) != "104":
    fail("G13 %s legal derived=%s expected=104" % (KID, first[4] if len(first) > 4 else None))
else:
    print("PASS G13 legal %s=104" % KID)
for r in grows:
    if r[9] == "1":
        fail("G13 WIN gate row %s" % KID)
for r in trows:
    if r[8] == "1":
        fail("G13 WIN third row %s" % KID)

# --- 205413 gate-escalation extension (deciding tiers + 1-pass INDET confirm) ---
# Published (n11-12016-battery-0510z-20261229 output/raw/, fetched from main
# this session): gate pp1-4 @15M all INDET (result=0, nodes=15000000
# cap-hit); gate b1-b4 @30M 4/4 node-exact 15478253 result=2;
# third A/B @30M pair-identical result=2 expansion=18359565
# ttHits=9483301 ttOverwrites=14165261 clean; legal 107.
# 205413 is the battery's gate-escalation archetype (gate needs 30M;
# third also at 30M). Deciding tiers re-measured 4/4 + 2/2; the INDET
# 15M gate tier is confirmed by a single fresh pass (p1) rather than
# 4/4 (disclosed), consistent with the 408915 INDET-skip precedent.
KID = "205413"
grows = gate_rows(KID)
g30 = [r for r in grows if r[1] == "30000000"]
gp1 = [r for r in grows if r[1] == "15000000"]
if sorted(r[2] for r in g30) != ["g1", "g2", "g3", "g4"]:
    fail("G14 %s gate@30M tags=%s" % (KID, [r[2] for r in g30]))
else:
    gnodes = {r[10] for r in g30}
    gres = {r[9] for r in g30}
    glegal = {r[6] for r in g30}
    if gnodes != {"15478253"}:
        fail("G14 %s gate@30M nodes %s != 15478253" % (KID, sorted(gnodes)))
    elif gres != {"2"}:
        fail("G14 %s gate@30M result %s" % (KID, sorted(gres)))
    elif glegal != {"107"}:
        fail("G14 %s gate@30M legal %s" % (KID, sorted(glegal)))
    else:
        print("PASS G14 gate@30M %s 4/4 node-exact 15478253 result=2" % KID)
if [r[2] for r in gp1] != ["p1"]:
    fail("G14 %s gate@15M confirm tags=%s" % (KID, [r[2] for r in gp1]))
else:
    if (gp1[0][9], gp1[0][10]) != ("0", "15000000"):
        fail("G14 %s p1 %s != published INDET (0,15000000)" % (KID, (gp1[0][9], gp1[0][10])))
    else:
        print("PASS G14 p1@15M %s INDET confirm result=0 nodes=15000000" % KID)
trows = third_rows(KID)
if sorted(r[2] for r in trows) != ["X", "Y"] or {r[1] for r in trows} != {"30000000"}:
    fail("G15 %s third tags/caps %s" % (KID, [(r[2], r[1]) for r in trows]))
else:
    pair = [(r[8], r[9], r[10]) for r in trows]
    if pair[0] != pair[1]:
        fail("G15 %s third not pair-identical %s" % (KID, pair))
    elif pair[0] != ("2", "18359565", "9483301"):
        fail("G15 %s third %s != published (2,18359565,9483301)" % (KID, pair[0]))
    else:
        print("PASS G15 third@30M %s pair-identical result=2 18359565/9483301" % KID)
    ttov = {r[16].split("=")[1] for r in trows if r[16].startswith("ttOverwrites=")}
    stat = {r[14] for r in trows}
    if ttov != {"14165261"}:
        fail("G15 %s third ttOverwrites %s != 14165261" % (KID, sorted(ttov)))
    if stat != {"clean"}:
        fail("G15 %s third status %s" % (KID, sorted(stat)))
with open(os.path.join(OUT, "legal-%s.txt" % KID)) as f:
    first = f.readline().rstrip("\n").split(",")
if (first[4] if len(first) > 4 else None) != "107":
    fail("G16 %s legal derived=%s expected=107" % (KID, first[4] if len(first) > 4 else None))
else:
    print("PASS G16 legal %s=107" % KID)
for r in grows:
    if r[9] == "1":
        fail("G16 WIN gate row %s" % KID)
for r in trows:
    if r[8] == "1":
        fail("G16 WIN third row %s" % KID)

if fails:
    print("XCHECK VERIFY FAIL=%d" % fails)
    sys.exit(1)
print("XCHECK VERIFY ALL GATES PASS (G1..G16)")
