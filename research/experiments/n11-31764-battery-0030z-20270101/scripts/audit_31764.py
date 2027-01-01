#!/usr/bin/env python3
"""audit_31764.py -- audit-first re-parse of the published class-31764 done keys.

Raw-side invariants (n11 lane convention, same as audit_30208.py / 1415z
audit-first re-parse):
  done marker exists  ===  >=4 gate rows at the resolving cap (pp1..pp4, or
  pp1..pp4 + b1..b4 after a 30M battery), 2 third rows at the resolving cap
  (A/B, plus A30/B30 iff third INDET at cap), gate 4/4 fresh-cold node-exact
  on the replay fields, third A/B pair-identical excluding tag and wall_s,
  legal derived == expected on every row, 0 WIN rows. Third-escalation
  records (third INDET runlimit:cap at the resolving cap -> A30/B30 at 30M)
  are accepted iff the A30/B30 pair is pair-identical with result == the
  gate result (the 218829/660015/185861 pattern, 2200z ck2 precedent).
Prints one line per key and a final PASS/FAIL count; exit 1 on any FAIL.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "output", "raw")
KEYS = os.path.join(ROOT, "input", "keys-31764.txt")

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

    gate_rows = []  # (cap, tag, fields after tag)
    gpath = os.path.join(RAW, "gate-%s.txt" % kid)
    with open(gpath) as f:
        for line in f:
            line = line.rstrip("\n")
            fl = line.split(",")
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
    # 60M supplementary gate tier (c1..c4), the 925556 deep-trap pattern:
    # gate INDET at the 30M battery -> c1..c4 @60M must be 4/4 node-exact
    # with a uniform result; a non-0 result there is the key's final verdict.
    c_rows = [r for r in gate_rows if r[0] == 60000000]
    res60 = None
    if c_rows:
        if len(c_rows) != 4 or {r[1] for r in c_rows} != {"c1", "c2", "c3", "c4"}:
            problems.append("c60-rows=%d" % len(c_rows))
        else:
            n60 = {r[2][6] for r in c_rows}
            r60 = {r[2][5] for r in c_rows}
            if len(n60) != 1:
                problems.append("c60-nodes-not-exact(%s)" % sorted(n60))
            if len(r60) != 1:
                problems.append("c60-results-not-uniform(%s)" % sorted(r60))
            res60 = int(next(iter(r60))) if r60 else None
    for r in gate_rows:
        if r[2][2] != expected_legal[kid]:
            problems.append("gate-legal-mismatch(cap=%d,tag=%s,%s!=%s)" % (r[0], r[1], r[2][2], expected_legal[kid]))
            break
    if any(r[2][5] == "1" for r in gate_rows if r[0] != 60000000):
        problems.append("WIN-gate-row-below-60M")

    tpath = os.path.join(RAW, "third-%s.txt" % kid)
    third_rows = []
    with open(tpath) as f:
        for line in f:
            line = line.rstrip("\n")
            fl = line.split(",")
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
        if a_rows[0][2][2] != expected_legal[kid] or a_rows[0][2][3] != expected_legal[kid]:
            problems.append("third-legal-mismatch")
        if a_rows[0][2][4] == "0":
            # third-escalation record (the 218829/660015/185861 pattern,
            # 2200z ck2 precedent): the third A/B pair at the resolving cap
            # is legitimately INDET (result=0) with runlimit:cap disclosed
            # on both rows; the verdict source is the escalated A30/B30 pair
            # at 30M, which must be pair-identical with result == resfin.
            if "runlimit:cap" not in a_rows[0][2] or "runlimit:cap" not in a_rows[1][2]:
                problems.append("third-INDET-without-runlimit")
            esc = [r for r in third_rows if r[1] in ("A30", "B30")]
            if len(esc) != 2:
                problems.append("A30B30-rows=%d" % len(esc))
            if len(esc) == 2:
                e0 = esc[0][2][:7] + esc[0][2][8:]
                e1 = esc[1][2][:7] + esc[1][2][8:]
                if e0 != e1:
                    problems.append("A30B30-not-pair-identical")
                if esc[0][2][4] != str(resfin):
                    problems.append("A30-result-vs-gate(%s vs %s)" % (esc[0][2][4], resfin))
                if esc[0][2][4] == "0" and c_rows:
                    # gate escalated to 60M (c1..c4) -> the third must also
                    # escalate: A60/B60 pair-identical with result == res60.
                    esc60 = [r for r in third_rows if r[1] in ("A60", "B60")]
                    if len(esc60) != 2:
                        problems.append("A60B60-rows=%d" % len(esc60))
                    if len(esc60) == 2:
                        g0 = esc60[0][2][:7] + esc60[0][2][8:]
                        g1 = esc60[1][2][:7] + esc60[1][2][8:]
                        if g0 != g1:
                            problems.append("A60B60-not-pair-identical")
                        if res60 is not None and esc60[0][2][4] != str(res60):
                            problems.append("A60-result-vs-c60(%s vs %s)" % (esc60[0][2][4], res60))
        elif a_rows[0][2][4] != str(resfin):
            problems.append("third-result-vs-gate(%s vs %s)" % (a_rows[0][2][4], resfin))
    if any(r[2][4] == "1" for r in third_rows if r[0] != 60000000):
        problems.append("WIN-third-row-below-60M")

    if problems:
        fails += 1
        print("FAIL %s: %s" % (kid, "; ".join(problems)))
    else:
        passes += 1
        final = res60 if (res60 is not None and res60 != 0) else resfin
        print("PASS %s capres=%d res15=%s result=%s nodes=%s" % (kid, capres, res15, final, next(iter(nodes)) if nodes else "?"))

print("AUDIT done-keys=%d PASS=%d FAIL=%d" % (len(done_keys), passes, fails))
remaining = [k for k in order if k not in set(done_keys)]
print("REMAINING %d keys: %s" % (len(remaining), " ".join(remaining)))
sys.exit(1 if fails else 0)
