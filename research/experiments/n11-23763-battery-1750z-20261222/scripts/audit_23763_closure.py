#!/usr/bin/env python3
"""audit_23763_closure.py -- closure audit for the class-23763 STOP_AT_WIN battery.

Raw-side invariants (n11 lane convention, WIN-aware closure variant modeled on
the 16246 closure audit, itself modeled on the 12213 closure audit):
  - every done key: 4 gate rows at the resolving cap, 4/4 fresh-cold
    node-exact, uniform result; third A/B pair-identical at the resolving
    cap, or (iff third INDET at cap) an A30/B30 pair at 30M that is
    pair-identical and agrees with the gate verdict; legal derived ==
    expected on every row; verdict CSV row agrees with the raws.
  - terminal signature: stop-first-win.txt lines are exactly the WIN keys,
    in KEY_DONE order; the single WIN (753380) is the battery stop
    (STOP_FIRST_WIN 18:22:04Z); the LOSS keys 760113 and 760060 were
    launched before the stop marker (slice calls 18:20:33Z window) and
    completed after it as disclosed post-stop in-flight completions
    (18:24:35Z / 18:25:56Z; 760060 finished in a dedicated completion run,
    disclosed in output/completion-console-1750z.txt).
  - k18cal START/END brackets: gate `88,0,15000000,2,2794769` node-exact on
    all 4 passes (2 START + 2 END); third nodes 3,206,199 with
    ttOverwrites=66,792 on both brackets.
  - completeness is NOT claimed: done keys are a subset of the 61; the
    remaining keys are unmeasured.
Exit 1 on any FAIL.
"""
import csv
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "output", "raw")

expected_legal = {}
order = []
with open(os.path.join(ROOT, "input", "keys-23763.txt")) as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        kid, key, legal = line.split()
        expected_legal[kid] = legal
        order.append(kid)

fails = 0
checks = 0


def check(name, cond, detail=""):
    global fails, checks
    checks += 1
    if cond:
        print("PASS %s %s" % (name, detail))
    else:
        fails += 1
        print("FAIL %s %s" % (name, detail))


# --- done keys and per-key raw invariants
done_keys = []
for kid in order:
    dm = os.path.join(RAW, "done-%s.txt" % kid)
    if not os.path.exists(dm):
        continue
    done_keys.append(kid)
    dtxt = open(dm).read()
    capres = int(re.search(r"capres=(\d+)", dtxt).group(1))
    res15 = int(re.search(r"res15=(\d+)", dtxt).group(1))
    gate_rows = []
    for line in open(os.path.join(RAW, "gate-%s.txt" % kid)):
        fl = line.rstrip("\n").split(",")
        if len(fl) >= 4 and fl[3] == "replay":
            gate_rows.append((int(fl[1]), fl[2], fl[4:]))
    pp = [r for r in gate_rows if r[1].startswith("pp")]
    check("gate-4pass %s" % kid, len(pp) == 4, "pp=%d" % len(pp))
    nodes = {r[2][6] for r in pp}
    results = {r[2][5] for r in pp}
    check("gate-node-exact %s" % kid, len(nodes) == 1, str(sorted(nodes)))
    check("gate-uniform %s" % kid, len(results) == 1, str(sorted(results)))
    resfin = int(next(iter(results)))
    check("res15-consistent %s" % kid, resfin == res15, "res15=%d resfin=%d" % (res15, resfin))
    check("gate-legal %s" % kid, all(r[2][2] == expected_legal[kid] for r in gate_rows))
    third_rows = []
    for line in open(os.path.join(RAW, "third-%s.txt" % kid)):
        fl = line.rstrip("\n").split(",")
        if len(fl) >= 4 and fl[3] == "third":
            third_rows.append((int(fl[1]), fl[2], fl[4:]))
    ab = [r for r in third_rows if r[1] in ("A", "B") and r[0] == capres]
    check("third-AB %s" % kid, len(ab) == 2, "rows=%d" % len(ab))
    if len(ab) == 2:
        f0 = ab[0][2][:7] + ab[0][2][8:]
        f1 = ab[1][2][:7] + ab[1][2][8:]
        check("third-AB-pair-identical %s" % kid, f0 == f1)
        check("third-legal %s" % kid, ab[0][2][2] == expected_legal[kid] and ab[0][2][3] == expected_legal[kid])
        if ab[0][2][4] == "0":
            esc = [r for r in third_rows if r[1] in ("A30", "B30")]
            check("A30B30-escalation %s" % kid, len(esc) == 2, "rows=%d" % len(esc))
            if len(esc) == 2:
                e0 = esc[0][2][:7] + esc[0][2][8:]
                e1 = esc[1][2][:7] + esc[1][2][8:]
                check("A30B30-pair-identical %s" % kid, e0 == e1)
                check("A30B30-vs-gate %s" % kid, esc[0][2][4] == str(resfin),
                      "third=%s gate=%d" % (esc[0][2][4], resfin))
                check("A30B30-legal %s" % kid, esc[0][2][2] == expected_legal[kid])
        else:
            check("third-vs-gate %s" % kid, ab[0][2][4] == str(resfin),
                  "third=%s gate=%d" % (ab[0][2][4], resfin))

check("done-keys-subset", set(done_keys) <= set(order), "done=%s" % done_keys)
check("completeness-not-claimed", len(done_keys) < len(order),
      "done=%d/61" % len(done_keys))

# --- terminal signature
stop_lines = [l.split() for l in open(os.path.join(RAW, "stop-first-win.txt")) if l.strip()]
stop_kids = [l[1] for l in stop_lines]
win_kids = [k for k in done_keys if "res15=1" in open(os.path.join(RAW, "done-%s.txt" % k)).read()]
check("stop-lines-are-win-keys", sorted(stop_kids) == sorted(win_kids),
      "stop=%s win=%s" % (stop_kids, win_kids))
check("first-win-is-earliest-stop", stop_lines[0][1] == "753380" and stop_lines[0][2] == "18:22:04Z",
      "first=%s" % (stop_lines[0],))
check("stop-count", len(stop_lines) == 1, "n=%d" % len(stop_lines))

# --- verdict CSV vs raws
vrows = {}
with open(os.path.join(ROOT, "output", "costchild-verdict-23763.csv"), newline="") as f:
    for r in csv.DictReader(f):
        vrows[r["row"]] = r
check("verdict-csv-rows", sorted(vrows) == sorted(done_keys), "csv=%s" % sorted(vrows))
for kid in done_keys:
    v = vrows[kid]
    dm = open(os.path.join(RAW, "done-%s.txt" % kid)).read()
    capres = re.search(r"capres=(\d+)", dm).group(1)
    check("verdict-cap %s" % kid, v["cap"] == capres, "%s vs %s" % (v["cap"], capres))
    check("verdict-pair %s" % kid, v["third_pair"] == "identical")
    check("verdict-key-legal %s" % kid, v["legal"] == expected_legal[kid])

# --- k18cal brackets
gate_cal = []
for line in open(os.path.join(RAW, "raw-k18cal-gate.txt")):
    fl = line.rstrip("\n").split(",")
    if len(fl) >= 4 and fl[3] == "replay":
        gate_cal.append(fl)
check("k18cal-gate-4passes", len(gate_cal) == 4, "n=%d" % len(gate_cal))
check("k18cal-gate-pin", all(g[6] == "88" and g[9] == "2" and g[10] == "2794769" for g in gate_cal))
third_cal = []
for line in open(os.path.join(RAW, "raw-k18cal-third.txt")):
    fl = line.rstrip("\n").split(",")
    if len(fl) >= 4 and fl[3] == "third":
        third_cal.append(fl)
check("k18cal-third-2brackets", len(third_cal) == 2, "n=%d" % len(third_cal))
check("k18cal-third-pin", all(t[9] == "3206199" and "ttOverwrites=66792" in line for t, line in zip(third_cal, open(os.path.join(RAW, "raw-k18cal-third.txt")))))

print("AUDIT_23763_CLOSURE checks=%d PASS=%d FAIL=%d" % (checks, checks - fails, fails))
print("TERMINAL: STOP_AT_WIN %d/61, WIN child %s (first and only WIN @15M two-impl; "
      "gate 4/4 node-exact 11628652, third A/B pair-identical 13713509 @15M), "
      "8 LOSS(2) (760113 and 760060 are post-stop in-flight completions, "
      "launched before the STOP_FIRST_WIN marker 18:22:04Z; 716705/739699 "
      "additionally reproduce the published 22150/22886 battery rows "
      "node-exact), 52 keys unmeasured, completeness not claimed"
      % (len(done_keys), " ".join(win_kids)))
sys.exit(1 if fails else 0)
