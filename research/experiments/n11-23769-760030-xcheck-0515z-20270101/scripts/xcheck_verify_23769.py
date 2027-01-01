#!/usr/bin/env python3
"""xcheck_verify_23769.py -- machine verification of the 0515z third-party
(cross-lane) remeasure xcheck of the published n11-23769 battery ck29 WIN(1)
CANDIDATE 760030 {23769} rank33 legal 99.

Fail-closed, stdlib only. Checks:
  G1  legal probe: derived legal == 99, quads == 95670
  G2  gate x1-x4 @15M: 4 rows, result=0, nodes=15,000,000 (budget-exhausted
      INDET), budget/legal/key fields exact
  G3  battery y1-y4 @30M: 4 rows, result=1, node-exact 18,787,677
      == published b1-b4 canonical rows
  G4  third X/Y @30M: 2 rows, result=1, pair-identical (all fields except
      the tag and wall_s)
  G5  third node-exact vs the published ck29 A/B rows: nodes 22,132,747,
      second counter 11,369,809, ttOverwrites=17,938,443, memoPower=22,
      status=clean, quads=95,670
  G6  k18cal START+END brackets: 4 gate rows 2,794,769 result=2, 2 third
      rows 3,206,199/1,825,665 ttOverwrites=66,792 (engine calibration)
  G7  WIN(1) reproduced on all 6 resolving rows (y1-y4 + X/Y); the xcheck
      consumes no verdict and is NOT an adjudication
  N1-N6  negative self-tests: each gate's comparison must FAIL on
      deliberately corrupted rows (fail-closed evidence)
Exit 0 iff all gates pass; exit 1 with a FAIL line otherwise.

Published canonical values were fetched from main this session
(research/experiments/n11-23769-battery-1735z-20261231/output/raw/
{gate,third,legal,done}-760030.txt, ck29 commit 5262a948).
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "raw")

PUB = {
    "kid": "760030",
    "lo": "1152921504607928320",
    "hi": "268435472",
    "legal": "99",
    "quads": "95670",
    "gate15": {"result": "0", "nodes": "15000000", "budget": "15000000"},
    "batt30": {"result": "1", "nodes": "18787677", "budget": "30000000"},
    "third": {
        "result": "1",
        "nodes": "22132747",
        "nodes2": "11369809",
        "tt_overwrites": "17938443",
        "memo_power": "22",
        "status": "clean",
    },
    "k18": {
        "gate_nodes": "2794769",
        "gate_result": "2",
        "third_nodes": ("3206199", "1825665"),
        "third_result": "2",
        "tt_overwrites": "66792",
    },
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


def gate_rows(kid, cap, tags):
    rows = []
    path = os.path.join(OUT, "xcheck-gate.txt")
    for fl in read_rows(path, "replay"):
        if fl[0] == kid and fl[1] == cap and fl[2] in tags:
            rows.append(fl)
    return rows


def third_rows(kid, cap):
    rows = []
    path = os.path.join(OUT, "xcheck-third.txt")
    for fl in read_rows(path, "third"):
        if fl[0] == kid and fl[1] == cap:
            rows.append(fl)
    return rows


def check_gate_set(rows, tags, pub, label):
    """gate replay row: [kid,cap,tag,replay,id,stones,legal,is_or,budget,
    result,nodes,wall,lo,hi] -> indices 4..10,12,13 checked."""
    if sorted(r[2] for r in rows) != sorted(tags):
        fail("%s tags=%s != %s" % (label, sorted(r[2] for r in rows), sorted(tags)))
        return False
    good = True
    for r in rows:
        if r[4] != "0" or r[5] != "5":
            fail("%s id/stones %s/%s" % (label, r[4], r[5])); good = False
        if r[6] != PUB["legal"]:
            fail("%s legal %s != %s" % (label, r[6], PUB["legal"])); good = False
        if r[7] != "0":
            fail("%s is_or %s != 0" % (label, r[7])); good = False
        if r[8] != pub["budget"]:
            fail("%s budget %s != %s" % (label, r[8], pub["budget"])); good = False
        if r[9] != pub["result"]:
            fail("%s result %s != %s" % (label, r[9], pub["result"])); good = False
        if r[10] != pub["nodes"]:
            fail("%s nodes %s != %s" % (label, r[10], pub["nodes"])); good = False
        if r[12] != PUB["lo"] or r[13] != PUB["hi"]:
            fail("%s key %s:%s" % (label, r[12], r[13])); good = False
    nodes = {r[10] for r in rows}
    if len(nodes) != 1:
        fail("%s nodes not exact %s" % (label, sorted(nodes))); good = False
    return good


def check_third_pair(rows, pub, label):
    """third row: [kid,cap,tag,third,id,stones,legal,legal2,result,nodes,
    nodes2,wall,lo,hi,status,quads,ttOv,memoPower] -> checked 4..10,12..17
    except 11 (wall)."""
    if sorted(r[2] for r in rows) != ["X", "Y"]:
        fail("%s tags=%s" % (label, sorted(r[2] for r in rows)))
        return False
    good = True
    for r in rows:
        if r[4] != PUB["kid"] or r[5] != "5":
            fail("%s id/stones" % label); good = False
        if r[6] != PUB["legal"] or r[7] != PUB["legal"]:
            fail("%s legal fields %s/%s" % (label, r[6], r[7])); good = False
        if r[8] != pub["result"]:
            fail("%s result %s != %s" % (label, r[8], pub["result"])); good = False
        if r[9] != pub["nodes"]:
            fail("%s nodes %s != %s" % (label, r[9], pub["nodes"])); good = False
        if r[10] != pub["nodes2"]:
            fail("%s second counter %s != %s" % (label, r[10], pub["nodes2"])); good = False
        if r[12] != PUB["lo"] or r[13] != PUB["hi"]:
            fail("%s key" % label); good = False
        if r[14] != pub["status"]:
            fail("%s status %s != %s" % (label, r[14], pub["status"])); good = False
        if r[15] != "quads=" + PUB["quads"]:
            fail("%s quads %s" % (label, r[15])); good = False
        if r[16] != "ttOverwrites=" + pub["tt_overwrites"]:
            fail("%s ttOverwrites %s" % (label, r[16])); good = False
        if r[17] != "memoPower=" + pub["memo_power"]:
            fail("%s memoPower %s" % (label, r[17])); good = False
    # pair-identical except tag and wall_s
    a = [f for f in rows[0] if True][:]
    b = rows[1][:]
    if [a[i] for i in range(len(a)) if i not in (2, 11)] != \
       [b[i] for i in range(len(b)) if i not in (2, 11)]:
        fail("%s X/Y not pair-identical" % label); good = False
    return good


# G1 legal
with open(os.path.join(OUT, "legal-760030.txt")) as f:
    first = f.readline().rstrip("\n").split(",")
derived = first[4] if len(first) > 4 else None
quads = [f for f in first if f.startswith("quads=")]
if derived != PUB["legal"]:
    fail("G1 legal derived=%s expected=%s" % (derived, PUB["legal"]))
else:
    ok("G1 legal 760030 derived=%s quads=%s" % (derived, quads[0] if quads else "?"))
    if not quads or quads[0] != "quads=" + PUB["quads"]:
        fail("G1 quads %s" % quads)

# G2 gate @15M
g15 = gate_rows(PUB["kid"], "15000000", {"x1", "x2", "x3", "x4"})
if check_gate_set(g15, ["x1", "x2", "x3", "x4"], PUB["gate15"], "G2 gate15"):
    ok("G2 gate x1-x4 @15M 4/4 res=0 nodes=15,000,000 INDET (budget-exhausted)")

# G3 battery @30M
b30 = gate_rows(PUB["kid"], "30000000", {"y1", "y2", "y3", "y4"})
if check_gate_set(b30, ["y1", "y2", "y3", "y4"], PUB["batt30"], "G3 batt30"):
    ok("G3 battery y1-y4 @30M 4/4 node-exact 18,787,677 result=1 == published b1-b4")

# G4/G5 third @30M
t30 = third_rows(PUB["kid"], "30000000")
if check_third_pair(t30, PUB["third"], "G4/G5 third30"):
    ok("G4 third X/Y @30M pair-identical WIN(1) 22,132,747/11,369,809 clean")
    ok("G5 third node-exact == published A/B (ttOverwrites=17,938,443 memoPower=22 quads=95,670)")

# G6 k18cal
k18g = read_rows(os.path.join(OUT, "raw-k18cal-gate.txt"), "replay")
k18t = read_rows(os.path.join(OUT, "raw-k18cal-third.txt"), "third")
k18_good = True
if len(k18g) != 4:
    fail("G6 k18cal gate rows=%d != 4" % len(k18g)); k18_good = False
for r in k18g:
    if r[9] != PUB["k18"]["gate_result"] or r[10] != PUB["k18"]["gate_nodes"]:
        fail("G6 k18cal gate row %s" % r); k18_good = False
if len(k18t) != 2:
    fail("G6 k18cal third rows=%d != 2" % len(k18t)); k18_good = False
for r in k18t:
    if r[8] != PUB["k18"]["third_result"] or r[9] != PUB["k18"]["third_nodes"][0] \
            or r[10] != PUB["k18"]["third_nodes"][1] \
            or r[16] != "ttOverwrites=" + PUB["k18"]["tt_overwrites"]:
        fail("G6 k18cal third row %s" % r); k18_good = False
if k18_good:
    ok("G6 k18cal START+END pins reproduced (gate 2,794,769 result=2 x4; third 3,206,199/1,825,665 ttOv=66,792)")

# G7 WIN(1) on all resolving rows; not an adjudication
resolving = [r[9] for r in b30] + [r[8] for r in t30]
if len(resolving) == 6 and set(resolving) == {"1"}:
    ok("G7 WIN(1) reproduced on all 6 resolving rows (y1-y4 gate battery + X/Y third)")
else:
    fail("G7 resolving results %s" % resolving)

# N1-N6 negative self-tests (fail-closed evidence)
def neg(cond, name):
    if cond:
        ok(name)
    else:
        fail(name)

QUIET = True
n1 = check_gate_set([r[:] for r in b30], ["y1", "y2", "y3", "y4"],
                    dict(PUB["batt30"], nodes="18787678"), "neg") is False
n2 = check_gate_set([r[:] for r in g15], ["x1", "x2", "x3", "x4"],
                    dict(PUB["gate15"], result="2"), "neg") is False
n3 = check_gate_set([r[:] for r in b30], ["y1", "y2", "y3"], PUB["batt30"], "neg") is False
n4 = check_third_pair([r[:] for r in t30], dict(PUB["third"], nodes="22132748"), "neg") is False
tam = t30[0][:]
tam[16] = "ttOverwrites=17938444"
n5 = check_third_pair([tam, t30[1][:]], PUB["third"], "neg") is False
n6 = check_gate_set([], [], PUB["batt30"], "neg") is False
QUIET = False

neg(n1, "N1 battery node-tamper detected")
neg(n2, "N2 gate result-tamper detected")
neg(n3, "N3 missing-tag set detected")
neg(n4, "N4 third node-tamper detected")
neg(n5, "N5 third ttOv-tamper detected")
neg(n6, "N6 empty-row set detected")

print()
if fails:
    print("FAILURES: %d" % fails)
    sys.exit(1)
print("ALL GATES PASS (G1-G7 + N1-N6)")
sys.exit(0)
