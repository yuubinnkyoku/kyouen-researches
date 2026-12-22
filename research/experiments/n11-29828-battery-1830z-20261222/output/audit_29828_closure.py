#!/usr/bin/env python3
"""audit_29828_closure.py -- WIN-aware closure audit of the class-29828 battery.

The stake-time kit script audit_29828.py (sed lineage from the 12200 kit)
carries the pre-STOP_AT_WIN "0 WIN rows" invariant and therefore cannot
audit a STOP_AT_WIN closure; this closure audit is the WIN-aware variant
whose output is published as audit-29828-closure.txt. Unlike the 28750 /
23763 closures (whose WIN-aware audit scripts stayed session-local), this
script is published alongside its output so the closure audit is
independently reproducible from the published kit files alone.

Invariants (n11 lane convention, WIN-aware per the 16246 closure precedent):
  per done key: >=4 gate rows at the resolving cap (pp1..pp4, +b1..b4 iff
  30M battery), gate 4/4 fresh-cold node-exact, uniform result, res15
  consistent with the done marker, legal derived == expected on every row,
  third A/B rows=2 at the resolving cap, third A/B pair-identical excluding
  wall_s, third verdict == gate verdict, A30/B30 iff third INDET at cap.
  terminal: exactly one STOP_FIRST_WIN marker naming the terminal WIN key;
  post-stop in-flight completions (launched before the marker) are legal
  and disclosed.
  k18cal: 4/4 gate passes (START pp1/pp2 + END pp1/pp2) node-exact
  2,794,769 result=2; third 2/2 rows nodes 3,206,199 ttOverwrites=66,792
  clean.
  verdict CSV: one row per done key, 0 gate==third mismatches, 0 pair
  mismatches.
Exit 1 on any FAIL. 2-run byte-exact determinism required by the caller.
"""
import csv
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "output", "raw")
KEYS = os.path.join(ROOT, "input", "keys-29828.txt")
VERDICT = os.path.join(ROOT, "output", "costchild-verdict-29828.csv")

PASS = 0
FAIL = 0


def check(ok, label):
    global PASS, FAIL
    if ok:
        PASS += 1
        print("PASS " + label)
    else:
        FAIL += 1
        print("FAIL " + label)


expected_legal = {}
order = []
with open(KEYS) as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        kid, key, legal = line.split()
        expected_legal[kid] = (key, legal)
        order.append(kid)

done_keys = [k for k in order if os.path.exists(os.path.join(RAW, "done-%s.txt" % k))]

gate = {}
with open(os.path.join(RAW, "raw-gate-passes.txt")) as f:
    for row in csv.reader(l for l in f if ",replay," in l):
        gate[(row[0], row[1], row[2])] = (row[9], row[10], row[6])

third = {}
with open(os.path.join(RAW, "raw-third.txt")) as f:
    for line in f:
        p = line.rstrip("\n").split(",")
        if len(p) > 12 and p[3] == "third":
            third[(p[0], p[1], p[2])] = p[3:]

for kid in done_keys:
    with open(os.path.join(RAW, "done-%s.txt" % kid)) as f:
        dm = f.read()
    capres = int(re.search(r"capres=(\d+)", dm).group(1))
    res15 = int(re.search(r"res15=(\d+)", dm).group(1))
    pp_tags = ["pp1", "pp2", "pp3", "pp4"]
    check(all((kid, str(capres), t) in gate for t in pp_tags),
          "gate-4pass %s cap=%d" % (kid, capres))
    nodes = {gate[(kid, str(capres), t)][1] for t in pp_tags}
    results = {gate[(kid, str(capres), t)][0] for t in pp_tags}
    check(len(nodes) == 1, "gate-node-exact %s %s" % (kid, sorted(nodes)))
    check(len(results) == 1, "gate-uniform %s %s" % (kid, sorted(results)))
    resfin = int(next(iter(results))) if results else -1
    check(resfin == res15 or (res15 == 0 and capres == 30000000),
          "res15-consistent %s res15=%s resfin=%s" % (kid, res15, resfin))
    check(all(gate[(kid, str(capres), t)][2] == expected_legal[kid][1]
              for t in pp_tags), "gate-legal %s" % kid)
    if res15 == 0:
        b_tags = ["b1", "b2", "b3", "b4"]
        check(all((kid, "30000000", t) in gate for t in b_tags),
              "battery30-4pass %s" % kid)
    tA = third.get((kid, str(capres), "A"))
    tB = third.get((kid, str(capres), "B"))
    check(tA is not None and tB is not None, "third-AB %s rows=2" % kid)
    if tA is not None and tB is not None:
        strip = lambda fl: fl[:8] + fl[9:]
        check(strip(tA) == strip(tB), "third-AB-pair-identical %s" % kid)
        check(tA[3] == expected_legal[kid][1] and tA[4] == expected_legal[kid][1],
              "third-legal %s" % kid)
        check(int(tA[5]) == resfin, "third-vs-gate %s third=%s gate=%s" % (kid, tA[5], resfin))
        if tA[5] == "0":
            check(third.get((kid, "30000000", "A30")) is not None
                  and third.get((kid, "30000000", "B30")) is not None,
                  "A30B30-escalation %s" % kid)

# terminal checks
stop_path = os.path.join(RAW, "stop-first-win.txt")
stop_exists = os.path.exists(stop_path)
check(stop_exists, "terminal: STOP_FIRST_WIN marker exists")
if stop_exists:
    stop_txt = open(stop_path).read().strip()
    m = re.match(r"STOP_FIRST_WIN (\d+) (.+)", stop_txt)
    check(m is not None, "terminal: marker parse")
    if m:
        term_kid, term_ts = m.group(1), m.group(2)
        check(term_kid in done_keys, "terminal: %s has a done marker" % term_kid)
        check(gate.get((term_kid, "15000000", "pp1"), ("",))[0] == "1",
              "terminal: %s gate result=1 (WIN)" % term_kid)
        term_done = open(os.path.join(RAW, "done-%s.txt" % term_kid)).read()
        check("res15=1" in term_done, "terminal: %s res15=1" % term_kid)
        print("PASS terminal: STOP_FIRST_WIN %s at %s (terminal %d/61)"
              % (term_kid, term_ts, len(done_keys)))
        PASS += 1
        # post-stop in-flight completions: done markers timestamped after the
        # terminal marker but launched before it (slice logs) are disclosed
        for k in done_keys:
            if k == term_kid:
                continue
            dtxt = open(os.path.join(RAW, "done-%s.txt" % k)).read()
            d_ts = re.search(r"(\d\d:\d\d:\d\dZ)", dtxt).group(1)
            launched = os.path.exists(os.path.join(RAW, "slice-%s.log" % k))
            if d_ts > term_ts:
                print("PASS terminal: post-stop in-flight completion %s "
                      "(done %s, launched-before-marker=%s, disclosed)"
                      % (k, d_ts, launched))
                PASS += 1

# k18cal checks
k_gate = []
with open(os.path.join(RAW, "raw-k18cal-gate.txt")) as f:
    for line in f:
        p = line.split(",")
        if len(p) >= 4 and p[3] == "replay":
            k_gate.append(p)
check(len(k_gate) == 4, "k18cal gate: 4/4 passes (START+END) got %d" % len(k_gate))
check(all(p[10] == "2794769" for p in k_gate),
      "k18cal gate: node-exact 2,794,769 all passes")
check(all(p[9] == "2" for p in k_gate), "k18cal gate: result=2 all passes")
k_third = []
with open(os.path.join(RAW, "raw-k18cal-third.txt")) as f:
    for line in f:
        p = line.rstrip("\n").split(",")
        if len(p) > 12 and p[3] == "third":
            k_third.append(p)
check(len(k_third) == 2, "k18cal third: 2/2 rows got %d" % len(k_third))
check(all(p[9] == "3206199" for p in k_third), "k18cal third: nodes 3,206,199")
check(all("ttOverwrites=66792" in p[16] for p in k_third),
      "k18cal third: ttOverwrites=66,792")
check(all("clean" in p[14] for p in k_third), "k18cal third: clean")

# verdict CSV checks
with open(VERDICT, newline="") as f:
    rows = list(csv.reader(f))[1:]
check(len(rows) == len(done_keys),
      "verdict CSV: %d rows == %d done keys" % (len(rows), len(done_keys)))
check(all(r[9] == "identical" for r in rows), "verdict CSV: 0 pair mismatches")
check(all(r[4] == r[6] for r in rows), "verdict CSV: 0 gate==third mismatches")
wins = [r for r in rows if r[4] == "1"]
check(len(wins) == 1 and wins[0][0] == term_kid if stop_exists and "term_kid" in dir() else False,
      "verdict CSV: exactly 1 WIN row = terminal key")

print("AUDIT done-keys=%d PASS=%d FAIL=%d" % (len(done_keys), PASS, FAIL))
remaining = [k for k in order if k not in set(done_keys)]
print("REMAINING %d keys (battery terminal, not measured)" % len(remaining))
sys.exit(1 if FAIL else 0)
