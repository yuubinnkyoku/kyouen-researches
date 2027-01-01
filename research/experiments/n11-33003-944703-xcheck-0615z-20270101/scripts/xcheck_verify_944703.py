#!/usr/bin/env python3
"""xcheck_verify_944703.py -- machine verification of the 0615z
third-party (cross-lane) DECIDING-TIERS remeasure xcheck of the
published n11-33003 battery deep key 944703 (legal 108), the battery's
only third-unresolved-at-30M key (ck7 73c2f244 + third60 addendum
41243b40). Following the 0430z 408915 precedent, only the deciding
tiers are re-measured; the INDET upstream rows (gate pp @15M cap-hit,
third A/B/A30/B30 @30M cap-hit) are NOT re-measured (disclosed).

Fail-closed, stdlib only. Checks:
  G1  legal probe: derived 108, quads 95,670
  G2  gate y1-y4 @30M: 4 rows, node-exact 28,390,455 result=2
      == published b1-b4 deciding-tier rows
  G4  third X60/Y60 @60M: 2 rows, pair-identical (except tag/wall)
  G5  third node-exact == published A60/B60: nodes 34,370,474,
      second counter 16,505,594, ttOverwrites=30,176,170, memoPower=22,
      status=clean, quads=95,670
  G6  k18cal START+END pins (engine calibration)
  G7  LOSS(2) reproduced on all 6 resolving rows (y1-y4 + X60/Y60)
  N1-N6 negative self-tests (fail-closed evidence)
Exit 0 iff all gates pass; exit 1 with a FAIL line otherwise.

Published canonical values were fetched from main this session
(research/experiments/n11-33003-battery-0245z-20270101/output/raw/
gate-944703.txt [b1-b4 rows] and third60-944703.txt [A60/B60 rows]).
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "raw")

PUB = {
    "kid": "944703",
    "lo": "1152925902653620224",
    "hi": "68786585600",
    "legal": "108",
    "quads": "95670",
    "batt30": {"result": "2", "nodes": "28390455", "budget": "30000000"},
    "third60": {"result": "2", "nodes": "34370474", "nodes2": "16505594",
                "tt_overwrites": "30176170", "memo_power": "22", "status": "clean"},
    "k18": {"gate_nodes": "2794769", "gate_result": "2",
            "third_nodes": ("3206199", "1825665"), "third_result": "2",
            "tt_overwrites": "66792"},
}

fails = 0
QUIET = False


def fail(msg):
    global fails
    if QUIET:
        return
    fails += 1
    print("FAIL " + msg)


def ok(msg):
    print("PASS " + msg)


def read_rows(path, kind):
    rows = []
    with open(path) as f:
        for line in f:
            fl = line.rstrip("\n").split(",")
            if len(fl) > 3 and fl[3] == kind:
                rows.append(fl)
    return rows


def check_gate_set(rows, tags, pub, label):
    if sorted(r[2] for r in rows) != sorted(tags):
        fail("%s tags=%s != %s" % (label, sorted(r[2] for r in rows), sorted(tags)))
        return False
    good = True
    for r in rows:
        if r[4] != "0" or r[5] != "5":
            fail("%s id/stones %s/%s" % (label, r[4], r[5])); good = False
        if r[6] != PUB["legal"]:
            fail("%s legal %s" % (label, r[6])); good = False
        if r[7] != "0":
            fail("%s is_or %s" % (label, r[7])); good = False
        if r[8] != pub["budget"]:
            fail("%s budget %s" % (label, r[8])); good = False
        if r[9] != pub["result"]:
            fail("%s result %s != %s" % (label, r[9], pub["result"])); good = False
        if r[10] != pub["nodes"]:
            fail("%s nodes %s != %s" % (label, r[10], pub["nodes"])); good = False
        if r[12] != PUB["lo"] or r[13] != PUB["hi"]:
            fail("%s key %s:%s" % (label, r[12], r[13])); good = False
    if len({r[10] for r in rows}) != 1:
        fail("%s nodes not exact" % label); good = False
    return good


def check_third_pair(rows, pub, label):
    if sorted(r[2] for r in rows) != ["X60", "Y60"]:
        fail("%s tags=%s" % (label, sorted(r[2] for r in rows)))
        return False
    good = True
    for r in rows:
        if r[4] != PUB["kid"] or r[5] != "5":
            fail("%s id/stones" % label); good = False
        if r[6] != PUB["legal"] or r[7] != PUB["legal"]:
            fail("%s legal fields" % label); good = False
        if r[8] != pub["result"]:
            fail("%s result %s != %s" % (label, r[8], pub["result"])); good = False
        if r[9] != pub["nodes"]:
            fail("%s nodes %s != %s" % (label, r[9], pub["nodes"])); good = False
        if r[10] != pub["nodes2"]:
            fail("%s second counter %s != %s" % (label, r[10], pub["nodes2"])); good = False
        if r[12] != PUB["lo"] or r[13] != PUB["hi"]:
            fail("%s key" % label); good = False
        if r[14] != pub["status"]:
            fail("%s status %s" % (label, r[14])); good = False
        if r[15] != "quads=" + PUB["quads"]:
            fail("%s quads %s" % (label, r[15])); good = False
        if r[16] != "ttOverwrites=" + pub["tt_overwrites"]:
            fail("%s ttOverwrites %s" % (label, r[16])); good = False
        if r[17] != "memoPower=" + pub["memo_power"]:
            fail("%s memoPower %s" % (label, r[17])); good = False
    a, b = rows[0], rows[1]
    if [a[i] for i in range(len(a)) if i not in (2, 11)] != \
       [b[i] for i in range(len(b)) if i not in (2, 11)]:
        fail("%s X60/Y60 not pair-identical" % label); good = False
    return good


# G1 legal
with open(os.path.join(OUT, "legal-944703.txt")) as f:
    first = f.readline().rstrip("\n").split(",")
derived = first[4] if len(first) > 4 else None
quads = [f for f in first if f.startswith("quads=")]
if derived != PUB["legal"]:
    fail("G1 legal derived=%s expected=%s" % (derived, PUB["legal"]))
else:
    ok("G1 legal 944703 derived=%s quads=%s" % (derived, quads[0] if quads else "?"))
    if not quads or quads[0] != "quads=" + PUB["quads"]:
        fail("G1 quads %s" % quads)

# G2 gate @30M deciding tier
b30 = [r for r in read_rows(os.path.join(OUT, "xcheck-gate.txt"), "replay")
       if r[0] == PUB["kid"] and r[1] == "30000000" and r[2] in {"y1", "y2", "y3", "y4"}]
if check_gate_set(b30, ["y1", "y2", "y3", "y4"], PUB["batt30"], "G2 batt30"):
    ok("G2 gate y1-y4 @30M 4/4 node-exact 28,390,455 result=2 == published b1-b4 deciding tier")

# G4/G5 third @60M deciding tier
t60 = [r for r in read_rows(os.path.join(OUT, "xcheck-third.txt"), "third")
       if r[0] == PUB["kid"] and r[1] == "60000000"]
if check_third_pair(t60, PUB["third60"], "G4/G5 third60"):
    ok("G4 third X60/Y60 @60M pair-identical LOSS(2) 34,370,474/16,505,594 clean")
    ok("G5 third node-exact == published A60/B60 (ttOverwrites=30,176,170 memoPower=22 quads=95,670)")

# G6 k18cal
k18g = read_rows(os.path.join(OUT, "raw-k18cal-gate.txt"), "replay")
k18t = read_rows(os.path.join(OUT, "raw-k18cal-third.txt"), "third")
k18_good = len(k18g) == 4 and len(k18t) == 2
for r in k18g:
    if r[9] != PUB["k18"]["gate_result"] or r[10] != PUB["k18"]["gate_nodes"]:
        fail("G6 k18cal gate row %s" % r); k18_good = False
for r in k18t:
    if r[8] != PUB["k18"]["third_result"] or r[9] != PUB["k18"]["third_nodes"][0] \
            or r[10] != PUB["k18"]["third_nodes"][1] \
            or r[16] != "ttOverwrites=" + PUB["k18"]["tt_overwrites"]:
        fail("G6 k18cal third row %s" % r); k18_good = False
if k18_good:
    ok("G6 k18cal START+END pins reproduced (gate 2,794,769 result=2 x4; third 3,206,199/1,825,665 ttOv=66,792)")

# G7 LOSS(2) on all resolving rows
resolving = [r[9] for r in b30] + [r[8] for r in t60]
if len(resolving) == 6 and set(resolving) == {"2"}:
    ok("G7 LOSS(2) reproduced on all 6 resolving rows (y1-y4 gate battery + X60/Y60 third)")
else:
    fail("G7 resolving results %s" % resolving)

# N1-N6 negative self-tests
QUIET = True
n1 = check_gate_set([r[:] for r in b30], ["y1", "y2", "y3", "y4"],
                    dict(PUB["batt30"], nodes="28390456"), "neg") is False
n2 = check_gate_set([r[:] for r in b30], ["y1", "y2", "y3", "y4"],
                    dict(PUB["batt30"], result="1"), "neg") is False
n3 = check_gate_set([r[:] for r in b30], ["y1", "y2", "y3"], PUB["batt30"], "neg") is False
n4 = check_third_pair([r[:] for r in t60], dict(PUB["third60"], nodes="34370475"), "neg") is False
tam = t60[0][:]
tam[16] = "ttOverwrites=30176171"
n5 = check_third_pair([tam, t60[1][:]], PUB["third60"], "neg") is False
n6 = check_gate_set([], [], PUB["batt30"], "neg") is False
QUIET = False
for cond, name in [(n1, "N1 battery node-tamper detected"), (n2, "N2 battery result-tamper detected"),
                   (n3, "N3 missing-tag set detected"), (n4, "N4 third node-tamper detected"),
                   (n5, "N5 third ttOv-tamper detected"), (n6, "N6 empty-row set detected")]:
    if cond:
        ok(name)
    else:
        fail(name)

print()
if fails:
    print("FAILURES: %d" % fails)
    sys.exit(1)
print("ALL GATES PASS (G1-G7 + N1-N6)")
sys.exit(0)
