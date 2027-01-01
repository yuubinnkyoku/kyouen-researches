#!/usr/bin/env python3
"""xcheck_verify_33003loss2.py -- machine verification of the 0635z
third-party (cross-lane) remeasure xcheck of three published n11-33003
battery LOSS keys (898353, 931026, 939227; ck2-ck7 of the 0245z battery).

Fail-closed, stdlib only. Checks (per key):
  G1  legal probe: derived legal == published, quads == 95,670
  G2  gate x1-x4 @15M: 4 rows, node-exact == published pp1-pp4
  G4  third X/Y @15M: 2 rows, pair-identical (all fields except tag/wall)
  G5  third node-exact == published A/B (nodes pair, ttOverwrites,
      memoPower, status, quads)
  G7  LOSS(2) reproduced on all 6 resolving rows per key (x1-x4 + X/Y)
  G6  k18cal START+END pins (engine calibration)
  N1-N6 negative self-tests (fail-closed evidence)
Exit 0 iff all gates pass; exit 1 with a FAIL line otherwise.

Published canonical values were fetched from main this session
(research/experiments/n11-33003-battery-0245z-20270101/output/raw/
{gate,third,legal}-{898353,931026,939227}.txt, battery commits through
ck7 0405z; done-* rows capres=15000000 res15=2).
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "raw")

PUB = {
    "898353": {
        "lo": "1152927002165248000",
        "hi": "67108864",
        "legal": "100",
        "gate15": {"result": "2", "nodes": "6582332", "budget": "15000000"},
        "third": {"result": "2", "nodes": "7622570", "nodes2": "4140180",
                  "tt_overwrites": "3428913", "memo_power": "22", "status": "clean"},
    },
    "931026": {
        "lo": "1152925902653621248",
        "hi": "67108864",
        "legal": "98",
        "gate15": {"result": "2", "nodes": "8576090", "budget": "15000000"},
        "third": {"result": "2", "nodes": "10217355", "nodes2": "5234365",
                  "tt_overwrites": "6023051", "memo_power": "22", "status": "clean"},
    },
    "939227": {
        "lo": "1152925902654668800",
        "hi": "67108864",
        "legal": "100",
        "gate15": {"result": "2", "nodes": "7119300", "budget": "15000000"},
        "third": {"result": "2", "nodes": "8471158", "nodes2": "4462066",
                  "tt_overwrites": "4276926", "memo_power": "22", "status": "clean"},
    },
}
QUADS = "95670"
K18 = {"gate_nodes": "2794769", "gate_result": "2",
       "third_nodes": ("3206199", "1825665"), "third_result": "2",
       "tt_overwrites": "66792"}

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


def gate_rows(kid):
    return [r for r in read_rows(os.path.join(OUT, "xcheck-gate.txt"), "replay")
            if r[0] == kid and r[1] == "15000000" and r[2] in {"x1", "x2", "x3", "x4"}]


def third_rows(kid):
    return [r for r in read_rows(os.path.join(OUT, "xcheck-third.txt"), "third")
            if r[0] == kid and r[1] == "15000000"]


def check_gate_set(rows, tags, pub, label):
    if sorted(r[2] for r in rows) != sorted(tags):
        fail("%s tags=%s != %s" % (label, sorted(r[2] for r in rows), sorted(tags)))
        return False
    good = True
    for r in rows:
        if r[4] != "0" or r[5] != "5":
            fail("%s id/stones %s/%s" % (label, r[4], r[5])); good = False
        if r[6] != pub["legal"]:
            fail("%s legal %s" % (label, r[6])); good = False
        if r[7] != "0":
            fail("%s is_or %s" % (label, r[7])); good = False
        if r[8] != pub["budget"]:
            fail("%s budget %s" % (label, r[8])); good = False
        if r[9] != pub["result"]:
            fail("%s result %s != %s" % (label, r[9], pub["result"])); good = False
        if r[10] != pub["nodes"]:
            fail("%s nodes %s != %s" % (label, r[10], pub["nodes"])); good = False
        if r[12] != pub["lo"] or r[13] != pub["hi"]:
            fail("%s key %s:%s" % (label, r[12], r[13])); good = False
    if len({r[10] for r in rows}) != 1:
        fail("%s nodes not exact" % label); good = False
    return good


def check_third_pair(rows, pub, label):
    if sorted(r[2] for r in rows) != ["X", "Y"]:
        fail("%s tags=%s" % (label, sorted(r[2] for r in rows)))
        return False
    good = True
    for r in rows:
        if r[4] != rows[0][4] or r[5] != "5":
            fail("%s id/stones" % label); good = False
        if r[6] != pub["legal"] or r[7] != pub["legal"]:
            fail("%s legal fields" % label); good = False
        if r[8] != pub["result"]:
            fail("%s result %s != %s" % (label, r[8], pub["result"])); good = False
        if r[9] != pub["nodes"]:
            fail("%s nodes %s != %s" % (label, r[9], pub["nodes"])); good = False
        if r[10] != pub["nodes2"]:
            fail("%s second counter %s != %s" % (label, r[10], pub["nodes2"])); good = False
        if r[12] != pub["lo"] or r[13] != pub["hi"]:
            fail("%s key" % label); good = False
        if r[14] != pub["status"]:
            fail("%s status %s" % (label, r[14])); good = False
        if r[15] != "quads=" + QUADS:
            fail("%s quads %s" % (label, r[15])); good = False
        if r[16] != "ttOverwrites=" + pub["tt_overwrites"]:
            fail("%s ttOverwrites %s" % (label, r[16])); good = False
        if r[17] != "memoPower=" + pub["memo_power"]:
            fail("%s memoPower %s" % (label, r[17])); good = False
    a, b = rows[0], rows[1]
    if [a[i] for i in range(len(a)) if i not in (2, 11)] != \
       [b[i] for i in range(len(b)) if i not in (2, 11)]:
        fail("%s X/Y not pair-identical" % label); good = False
    return good


for kid, p in PUB.items():
    # G1 legal
    with open(os.path.join(OUT, "legal-%s.txt" % kid)) as f:
        first = f.readline().rstrip("\n").split(",")
    derived = first[4] if len(first) > 4 else None
    quads = [f for f in first if f.startswith("quads=")]
    if derived != p["legal"]:
        fail("G1 %s legal derived=%s expected=%s" % (kid, derived, p["legal"]))
    else:
        ok("G1 legal %s derived=%s quads=%s" % (kid, derived, quads[0] if quads else "?"))
        if not quads or quads[0] != "quads=" + QUADS:
            fail("G1 %s quads %s" % (kid, quads))
    # G2 gate
    g = gate_rows(kid)
    gp = dict(p["gate15"]); gp["legal"] = p["legal"]; gp["lo"] = p["lo"]; gp["hi"] = p["hi"]
    if check_gate_set(g, ["x1", "x2", "x3", "x4"], gp, "G2 %s" % kid):
        ok("G2 gate %s x1-x4 @15M 4/4 node-exact %s result=2 == published pp1-pp4" % (kid, p["gate15"]["nodes"]))
    # G4/G5 third
    t = third_rows(kid)
    tp = dict(p["third"]); tp["legal"] = p["legal"]; tp["lo"] = p["lo"]; tp["hi"] = p["hi"]
    if check_third_pair(t, tp, "G4/G5 %s" % kid):
        ok("G4/G5 third %s X/Y @15M pair-identical LOSS(2) %s/%s ttOv=%s clean" % (
            kid, p["third"]["nodes"], p["third"]["nodes2"], p["third"]["tt_overwrites"]))
    # G7 LOSS(2) on all resolving rows
    resolving = [r[9] for r in g] + [r[8] for r in t]
    if len(resolving) == 6 and set(resolving) == {"2"}:
        ok("G7 %s LOSS(2) reproduced on all 6 resolving rows (x1-x4 + X/Y)" % kid)
    else:
        fail("G7 %s resolving results %s" % (kid, resolving))

# G6 k18cal
k18g = read_rows(os.path.join(OUT, "raw-k18cal-gate.txt"), "replay")
k18t = read_rows(os.path.join(OUT, "raw-k18cal-third.txt"), "third")
k18_good = len(k18g) == 4 and len(k18t) == 2
for r in k18g:
    if r[9] != K18["gate_result"] or r[10] != K18["gate_nodes"]:
        fail("G6 k18cal gate row %s" % r); k18_good = False
for r in k18t:
    if r[8] != K18["third_result"] or r[9] != K18["third_nodes"][0] \
            or r[10] != K18["third_nodes"][1] \
            or r[16] != "ttOverwrites=" + K18["tt_overwrites"]:
        fail("G6 k18cal third row %s" % r); k18_good = False
if k18_good:
    ok("G6 k18cal START+END pins reproduced (gate 2,794,769 result=2 x4; third 3,206,199/1,825,665 ttOv=66,792)")

# N1-N6 negative self-tests
QUIET = True
k0 = "898353"
g0 = gate_rows(k0); t0 = third_rows(k0)
gp0 = dict(PUB[k0]["gate15"]); gp0["legal"] = PUB[k0]["legal"]; gp0["lo"] = PUB[k0]["lo"]; gp0["hi"] = PUB[k0]["hi"]
tp0 = dict(PUB[k0]["third"]); tp0["legal"] = PUB[k0]["legal"]; tp0["lo"] = PUB[k0]["lo"]; tp0["hi"] = PUB[k0]["hi"]
n1 = check_gate_set([r[:] for r in g0], ["x1", "x2", "x3", "x4"], dict(gp0, nodes="6582333"), "neg") is False
n2 = check_gate_set([r[:] for r in g0], ["x1", "x2", "x3", "x4"], dict(gp0, result="1"), "neg") is False
n3 = check_gate_set([r[:] for r in g0], ["x1", "x2", "x3"], gp0, "neg") is False
n4 = check_third_pair([r[:] for r in t0], dict(tp0, nodes="7622571"), "neg") is False
tam = t0[0][:]; tam[16] = "ttOverwrites=3428914"
n5 = check_third_pair([tam, t0[1][:]], tp0, "neg") is False
n6 = check_gate_set([], [], gp0, "neg") is False
QUIET = False
for cond, name in [(n1, "N1 gate node-tamper detected"), (n2, "N2 gate result-tamper detected"),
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
print("ALL GATES PASS (G1/G2/G4/G5/G7 x3 keys + G6 + N1-N6)")
sys.exit(0)
