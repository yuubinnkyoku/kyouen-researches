#!/usr/bin/env python3
"""audit_28750_closure.py -- WIN-aware closure audit of the class-28750
battery (16246-lineage variant of audit_28750.py).

Differences from the staged audit_28750.py (which assumes an all-LOSS
battery): WIN rows (result=1) are expected here -- the battery went
STOP_AT_WIN terminal 3/61 on 873840 -- so WIN-gate-row / WIN-third-row
are not problems; instead every done key must have gate 4/4 fresh-cold
node-exact uniform rows, third A/B pair-identical with third result ==
gate result, legal derived == expected on every row, and the terminal /
post-stop structure must match the stop-first-win marker.

Also checks the k18cal START/END brackets against the lane pins
(gate 2,794,769 node-exact on every pass; third nodes 3,206,199
ttOverwrites=66,792, clean).
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "output", "raw")
KEYS = os.path.join(ROOT, "input", "keys-28750.txt")

expected_legal = {}
order = []
with open(KEYS) as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        kid, key, legal = line.split()
        expected_legal[kid] = legal
        order.append(kid)

fails = 0
passes = 0
done_keys = []
for kid in order:
    dm = os.path.join(RAW, "done-%s.txt" % kid)
    if not os.path.exists(dm):
        continue
    done_keys.append(kid)
    problems = []
    with open(dm) as f:
        dtxt = f.read()
    capres = None
    res15 = None
    for tok in dtxt.split():
        if tok.startswith("capres="):
            capres = int(tok.split("=")[1])
        if tok.startswith("res15="):
            res15 = int(tok.split("=")[1])
    if capres is None or res15 is None:
        problems.append("done-marker-unparsable")

    gate_rows = []
    with open(os.path.join(RAW, "gate-%s.txt" % kid)) as f:
        for line in f:
            fl = line.rstrip("\n").split(",")
            if len(fl) >= 4 and fl[3] == "replay":
                gate_rows.append((int(fl[1]), fl[2], fl[4:]))
    pp_rows = [r for r in gate_rows if r[1].startswith("pp")]
    b_rows = [r for r in gate_rows if r[1].startswith("b")]
    if len(pp_rows) != 4:
        problems.append("pp-rows=%d" % len(pp_rows))
    res15_set = sorted({r[2][5] for r in pp_rows if r[0] == 15000000})
    if len(res15_set) != 1 or int(res15_set[0]) != res15:
        problems.append("res15-mismatch(%s vs done %s)" % (res15_set, res15))
    if res15 == 0:
        if len(b_rows) != 4:
            problems.append("battery-rows=%d" % len(b_rows))
        cap_rows = [r for r in gate_rows if r[0] == 30000000]
    else:
        cap_rows = [r for r in gate_rows if r[0] == capres]
    if len(cap_rows) < 4:
        problems.append("cap-rows=%d" % len(cap_rows))
    nodes = {r[2][6] for r in cap_rows}
    results = {r[2][5] for r in cap_rows}
    if len(nodes) != 1:
        problems.append("nodes-not-exact(%s)" % sorted(nodes))
    if len(results) != 1:
        problems.append("results-not-uniform(%s)" % sorted(results))
    resfin = int(next(iter(results))) if results else None
    for r in gate_rows:
        if r[2][2] != expected_legal[kid]:
            problems.append("gate-legal-mismatch(cap=%d,tag=%s,%s!=%s)" % (r[0], r[1], r[2][2], expected_legal[kid]))
            break
    # WIN-aware: result=1 rows are allowed (STOP_AT_WIN battery); the
    # uniformity + node-exactness + third-agreement checks below carry
    # the correctness burden.

    third_rows = []
    with open(os.path.join(RAW, "third-%s.txt" % kid)) as f:
        for line in f:
            fl = line.rstrip("\n").split(",")
            if len(fl) >= 4 and fl[3] == "third":
                third_rows.append((int(fl[1]), fl[2], fl[4:]))
    a_rows = [r for r in third_rows if r[1] in ("A", "B") and r[0] == capres]
    if len(a_rows) != 2:
        problems.append("third-AB-rows=%d" % len(a_rows))
    if len(a_rows) == 2:
        f0 = a_rows[0][2][:7] + a_rows[0][2][8:]
        f1 = a_rows[1][2][:7] + a_rows[1][2][8:]
        if f0 != f1:
            problems.append("third-AB-not-pair-identical")
        if a_rows[0][2][4] != str(resfin):
            problems.append("third-result-vs-gate(%s vs %s)" % (a_rows[0][2][4], resfin))
        if a_rows[0][2][2] != expected_legal[kid] or a_rows[0][2][3] != expected_legal[kid]:
            problems.append("third-legal-mismatch")
    if a_rows and a_rows[0][2][4] == "0":
        esc = [r for r in third_rows if r[1] in ("A30", "B30")]
        if len(esc) != 2:
            problems.append("A30B30-rows=%d" % len(esc))

    if problems:
        fails += 1
        print("FAIL %s: %s" % (kid, "; ".join(problems)))
    else:
        passes += 1
        print("PASS %s capres=%d res15=%s result=%s nodes=%s" % (kid, capres, res15, resfin, next(iter(nodes)) if nodes else "?"))

# terminal structure checks
stop_path = os.path.join(RAW, "stop-first-win.txt")
stop_lines = [l.strip() for l in open(stop_path) if l.strip()]
if not stop_lines:
    print("FAIL terminal: no stop-first-win marker")
    fails += 1
else:
    m = re.match(r"STOP_FIRST_WIN (\d+) (\d\d:\d\d:\d\dZ)", stop_lines[0])
    if not m or m.group(1) != "873840":
        print("FAIL terminal: first stop marker is %r (expected 873840)" % stop_lines[0])
        fails += 1
    else:
        print("PASS terminal: STOP_FIRST_WIN %s at %s (terminal 3/61)" % (m.group(1), m.group(2)))
        passes += 1
    post = [re.match(r"STOP_FIRST_WIN (\d+)", l).group(1) for l in stop_lines[1:]]
    if sorted(post) != ["873751"]:
        print("FAIL terminal: post-stop stop markers %r (expected [873751]; 395857 completed LOSS post-stop)" % post)
        fails += 1
    else:
        print("PASS terminal: post-stop completion 873751 (WIN, disclosed); 395857 completed LOSS post-stop without a marker")
        passes += 1

# k18cal bracket pins
gate_cal = [l.rstrip("\n").split(",") for l in open(os.path.join(RAW, "raw-k18cal-gate.txt"))
           if ",replay," in l]
if len(gate_cal) != 4 or any(r[9] != "2" or r[10] != "2794769" for r in gate_cal):
    print("FAIL k18cal gate: %d rows, not 4x node-exact 2794769 result=2" % len(gate_cal))
    fails += 1
else:
    print("PASS k18cal gate: 4/4 passes (START pp1/pp2 + END pp1/pp2) node-exact 2,794,769 result=2")
    passes += 1
third_cal = [l.rstrip("\n") for l in open(os.path.join(RAW, "raw-k18cal-third.txt"))
             if l.startswith("k18cal,") and ",third," in l]
ok3 = len(third_cal) == 2 and all(
    ",2,3206199,1825665," in l and "ttOverwrites=66792" in l and l.endswith("clean,quads=95670,ttOverwrites=66792,memoPower=22")
    for l in third_cal)
if not ok3:
    print("FAIL k18cal third: %r" % third_cal)
    fails += 1
else:
    print("PASS k18cal third: 2/2 (START + END) nodes 3,206,199 ttHits 1,825,665 ttOverwrites=66,792 clean")
    passes += 1

print("AUDIT done-keys=%d PASS=%d FAIL=%d" % (len(done_keys), passes, fails))
remaining = [k for k in order if k not in set(done_keys)]
print("REMAINING %d keys (battery terminal, not measured)" % len(remaining))
sys.exit(1 if fails else 0)
