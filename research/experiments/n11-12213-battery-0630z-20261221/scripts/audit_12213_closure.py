#!/usr/bin/env python3
"""audit_12213_closure.py -- closure audit for the 12213 battery (1450z
takeover closure of the 0630z 2026-12-21 kit, STOP_AT_WIN terminal).

Raw-side invariants (n11 lane convention, adapted from audit_9809.py to the
consolidated raw-gate-passes.txt / raw-third.txt format of this kit):
  done marker exists  ===  4 gate rows @15M (pp1..pp4, node-exact, uniform
  result == res15), plus 4 battery rows @30M (b1..b4) iff res15==0; 2 third
  rows at the resolving cap (A/B pair-identical excluding wall_s; A30/B30
  iff third INDET at cap); legal derived == expected on every row; gate
  verdict == third verdict at the resolving cap.
  Terminal signature: exactly 1 WIN key (45072, the stop-first-win key);
  56 LOSS keys; 2 keys unmeasured (STOP_AT_WIN terminal, completeness not
  claimed).
  Repair disclosure: the gate rows for 343083/414237/414246 are fresh-cold
  re-measurements from 2026-12-22 1450z (the published consolidated raws
  lacked them; the third rows were published); the pp4 pass of 364744 is
  a fresh-cold re-measurement (its published pp4 block was truncated to 1
  comment line by the 2026-12-21 ~13:2xZ env reset; pp1-pp3 were
  complete); all disclosed in the closure claim and marked by comment
  lines in raw-gate-passes.txt.
Prints one line per key and a final PASS/FAIL count; exit 1 on any FAIL
(the single WIN key prints its terminal signature line and counts as the
expected terminal case, not a FAIL).
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "output", "raw")
KEYS = os.path.join(ROOT, "input", "keys-12213.txt")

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

gate = {}  # (kid, cap, tag) -> fields after tag
with open(os.path.join(RAW, "raw-gate-passes.txt")) as f:
    for line in f:
        line = line.rstrip("\n")
        fl = line.split(",")
        if len(fl) >= 4 and fl[3] == "replay":
            gate[(fl[0], int(fl[1]), fl[2])] = fl[4:]

third = {}  # (kid, cap, tag) -> fields after tag
with open(os.path.join(RAW, "raw-third.txt")) as f:
    for line in f:
        line = line.rstrip("\n")
        fl = line.split(",")
        if len(fl) >= 4 and fl[3] == "third":
            # keep the "third" literal at fl[3] so downstream indices match
            # build_verdict_12213.py's parts[3:] convention: tA[5]=result,
            # tA[6]=nodes, tA[8]=wallS (stripped in the pair check).
            third[(fl[0], int(fl[1]), fl[2])] = fl[3:]

fails = 0
passes = 0
win_keys = []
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

    pp_rows = [(cap, tag, fields) for (k, cap, tag), fields in gate.items()
               if k == kid and tag.startswith("pp") and cap == 15000000]
    if len(pp_rows) != 4:
        problems.append("pp-rows=%d" % len(pp_rows))
    pp_nodes = {r[2][6] for r in pp_rows}
    pp_results = {r[2][5] for r in pp_rows}
    if len(pp_nodes) != 1:
        problems.append("pp-nodes-not-exact(%s)" % sorted(pp_nodes))
    if len(pp_results) != 1 or int(next(iter(pp_results))) != res15:
        problems.append("res15-mismatch(%s vs done %s)" % (sorted(pp_results), res15))
    for r in pp_rows:
        if r[2][2] != expected_legal[kid]:
            problems.append("gate-legal-mismatch(pp,%s!=%s)" % (r[2][2], expected_legal[kid]))
            break

    if res15 == 0:
        b_rows = [(cap, tag, fields) for (k, cap, tag), fields in gate.items()
                  if k == kid and tag.startswith("b") and cap == 30000000]
        if len(b_rows) != 4:
            problems.append("battery-rows=%d" % len(b_rows))
        cap_rows = b_rows
    else:
        cap_rows = pp_rows
    if cap_rows:
        nodes = {r[2][6] for r in cap_rows}
        results = {r[2][5] for r in cap_rows}
        if len(nodes) != 1:
            problems.append("cap-nodes-not-exact(%s)" % sorted(nodes))
        if len(results) != 1:
            problems.append("cap-results-not-uniform(%s)" % sorted(results))
        resfin = int(next(iter(results))) if results else None
    else:
        resfin = None
        problems.append("no-cap-rows")

    tA = third.get((kid, capres, "A"))
    tB = third.get((kid, capres, "B"))
    tcap = capres
    if tA is None or (tA is not None and tA[5] == "0"):
        tA30 = third.get((kid, 30000000, "A30"))
        tB30 = third.get((kid, 30000000, "B30"))
        if tA30 is not None:
            tA, tB, tcap = tA30, tB30, 30000000
    if tA is None or tB is None:
        problems.append("third-pair-missing")
    else:
        f0 = tA[:8] + tA[9:]
        f1 = tB[:8] + tB[9:]
        if f0 != f1:
            problems.append("third-AB-not-pair-identical")
        if tA[5] != str(resfin):
            problems.append("third-result-vs-gate(%s vs %s)" % (tA[5], resfin))
        if tA[3] != expected_legal[kid] or tA[4] != expected_legal[kid]:
            problems.append("third-legal-mismatch")
        if resfin == 1 and tA[5] != "1":
            problems.append("WIN-third-mismatch")

    if problems:
        fails += 1
        print("FAIL %s: %s" % (kid, "; ".join(problems)))
    else:
        passes += 1
        if resfin == 1:
            win_keys.append(kid)
            print("PASS-TERMINAL-WIN %s capres=%d nodes=%s third=%s/%s @%d (stop-first-win signature)"
                  % (kid, capres, next(iter(nodes)), tA[6], tB[6], tcap))
        else:
            print("PASS %s capres=%d res15=%s result=%s nodes=%s" % (
                kid, capres, res15, resfin, next(iter(nodes))))

with open(os.path.join(RAW, "stop-first-win.txt")) as f:
    sw = f.read().strip()
sw_kid = re.search(r"STOP_FIRST_WIN (\d+)", sw).group(1)

print("AUDIT done-keys=%d PASS=%d FAIL=%d" % (len(done_keys), passes, fails))
remaining = [k for k in order if k not in set(done_keys)]
print("REMAINING %d keys: %s" % (len(remaining), " ".join(remaining)))
print("WIN keys: %s (stop-first-win.txt: %s)" % (win_keys, sw_kid))
terminal_ok = (win_keys == [sw_kid] == ["45072"])
print("TERMINAL-SIGNATURE %s" % ("OK (exactly 1 WIN = stop-first-win key 45072)" if terminal_ok else "BAD"))
sys.exit(1 if (fails or not terminal_ok) else 0)
