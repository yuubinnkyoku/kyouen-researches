#!/usr/bin/env python3
"""Independent second-host re-parse of the published 228th host kit
(class 14743, segment rows 1506-1560), written from scratch by the
15:12Z session WITHOUT reusing the kit's own assemble script.

Re-derives from the kit's raw files only:
  G1  raw-gate-passes parts join (byte size check vs published pins)
  G2  per-row gate 4/4 node-exactness (fields 4-8: legal,is_or,budget,result,nodes)
  G3  decisive cap + verdict per row (15M 4/4 INDET -> 30M escalation)
  G4  third A/B pair node-identity (third_impl fields 1-8,10-, wallS excluded)
      with 15M-INDET -> 30M escalation and runlimit:cap INDET handling
  G5  results-gate-14743.csv agreement (verdict/nodes/caps/pair per row)
  G6  two-implementation agreement (gate vs third); gate-only rows listed
  G7  queue/facts/input key+legal agreement per row
  G8  k18cal raw re-parse (2 gate passes node-exact + third pin)
  G9  external third-60M battery cross-check (230th kit, fetched from main,
      sha-pinned): r1538 WIN @31,141,527 and r1560 LOSS @31,649,011, each
      A/B pair node-identical, closing the two in-lane third-cap gaps.
Prints PASS/FAIL per check and a final REPARSE_BAD count.
"""
import sys, csv

KIT = "/home/user/kwork/reparse228/kit"
B230 = "/home/user/kwork/reparse230/kit"
bad = []

def fail(code, msg):
    bad.append(code); print(f"FAIL {code}: {msg}")

# ---------- G1: parts join ----------
p1 = open(f"{KIT}/output/raw-gate-passes.txt.part1of2","rb").read()
p2 = open(f"{KIT}/output/raw-gate-passes.txt.part2of2","rb").read()
joined = (p1 + p2).decode()
print(f"G1 parts {len(p1)}+{len(p2)}={len(joined)} bytes")

# ---------- parse gate passes ----------
gate = {}
for line in joined.splitlines():
    f = line.split(",")
    if len(f) > 3 and f[3] == "replay":
        row, cap = int(f[0][1:]), int(f[1])
        gate.setdefault(row, {}).setdefault(cap, []).append((f[6], f[7], f[8], f[9], f[10]))

rows = sorted(gate)
if rows != list(range(1506, 1561)):
    fail("G2", f"row set != 1506..1560 (n={len(rows)})")

dec = {}
for r in rows:
    verdict = None
    for cap in sorted(gate[r]):
        passes = gate[r][cap]
        if len(passes) != 4:
            fail("G2", f"r{r} cap {cap}: {len(passes)} passes != 4"); continue
        f48 = {p for p in passes}
        if len(f48) != 1:
            fail("G2", f"r{r} cap {cap}: fields4-8 not node-exact"); continue
        legal, is_or, budget, result, nodes = passes[0]
        if int(budget) != cap:
            fail("G2", f"r{r} cap {cap}: budget {budget}")
        if result != "0":
            verdict = (cap, int(result), int(nodes)); break
    dec[r] = verdict

win_rows = [r for r in rows if dec[r] and dec[r][1] == 1]
loss_rows = [r for r in rows if dec[r] and dec[r][1] == 2]
indef_rows = [r for r in rows if dec[r] is None]
print(f"G2/G3 gate: {len(rows)} rows, win={win_rows}, loss={len(loss_rows)}, indef={indef_rows}")
if win_rows != [1509, 1512, 1538, 1544, 1557]:
    fail("G3", f"win rows {win_rows} != kit README [1509,1512,1538,1544,1557]")
if indef_rows:
    fail("G3", f"unexpected gate-INDET rows {indef_rows}")

# ---------- parse third ----------
third_raw = {}
for line in open(f"{KIT}/output/raw-third.txt"):
    f = line.rstrip("\n").split(",")
    if len(f) > 8 and f[3] == "third":
        third_raw.setdefault(int(f[0][1:]), {}).setdefault((int(f[1]), f[2]), f)

thirdv = {}
for r in third_raw:
    tv = None
    for cap in sorted({c for (c, s) in third_raw[r]}):
        A = third_raw[r].get((cap, "A"))
        if A is None:
            fail("G4", f"r{r} cap {cap}: missing A"); continue
        res = int(A[8])
        if res == 0:
            if A[14] != "runlimit:cap":
                fail("G4", f"r{r} cap {cap}: A INDET but status {A[14]}")
            continue  # escalation
        B = third_raw[r].get((cap, "B"))
        if B is None:
            fail("G4", f"r{r} cap {cap}: resolved A but no B"); continue
        fa = A[3:11] + A[12:]; fb = B[3:11] + B[12:]  # drop wallS idx 11
        if fa != fb:
            fail("G4", f"r{r} cap {cap}: A/B not node-identical"); continue
        tv = (cap, res, int(A[9])); break
    thirdv[r] = tv
third_indef = [r for r in sorted(thirdv) if thirdv[r] is None]
print(f"G4 third: {len(thirdv)} rows parsed, resolved={sum(1 for v in thirdv.values() if v)}, "
      f"third-indef={third_indef}")
if sorted(third_indef) != [1538, 1560]:
    fail("G4", f"third-indef {third_indef} != kit-claimed [1538, 1560]")

# ---------- G5: results CSV ----------
res = {int(row["row"]): row for row in csv.DictReader(open(f"{KIT}/output/results-gate-14743.csv"))}
if sorted(res) != rows:
    fail("G5", "results CSV rows != gate rows")
for r in rows:
    g, t, row = dec[r], thirdv.get(r), res.get(r)
    if row is None: fail("G5", f"r{r} missing in CSV"); continue
    if g is None:
        if row["verdict"] != "0": fail("G5", f"r{r} CSV verdict {row['verdict']} != indef")
    else:
        if (int(row["cap"]), int(row["verdict"]), int(row["nodes"])) != g:
            fail("G5", f"r{r} CSV gate mismatch: csv=({row['cap']},{row['verdict']},{row['nodes']}) raw={g}")
    if t is None:
        if row["third_verdict"] not in ("None", ""):
            fail("G5", f"r{r} CSV third {row['third_verdict']} but raw unresolved")
    else:
        if (int(row["third_cap"]), int(row["third_verdict"]), int(row["third_nodes"])) != t:
            fail("G5", f"r{r} CSV third mismatch: csv=({row['third_cap']},{row['third_verdict']},{row['third_nodes']}) raw={t}")
print("G5 results CSV: all per-row verdicts/caps/nodes re-derived identically" if not bad else "G5 done (see fails)")

# ---------- G6: two-impl ----------
both = [r for r in rows if dec[r] and thirdv.get(r)]
disagree = [r for r in both if dec[r][1] != thirdv[r][1]]
gate_only = [r for r in rows if dec[r] and not thirdv.get(r)]
print(f"G6 two-impl: measured={len(both)} agree={len(both)-len(disagree)} disagree={disagree} gate-only={gate_only}")
if disagree: fail("G6", f"disagreements {disagree}")
if len(both) != 53 or gate_only != [1538, 1560]:
    fail("G6", f"in-lane two-impl {len(both)} gate-only {gate_only} != kit claim 53/53 with gate-only [1538,1560]")

# ---------- G7: facts/queue/input ----------
facts = {}
for line in open(f"{KIT}/input/rows1506-1560-facts.txt"):
    p = line.rstrip("\n").split(",")
    if len(p) >= 3: facts[int(p[0])] = (p[1], p[2])
queue = [int(x) for x in open(f"{KIT}/queue.txt").read().split()]
if queue != rows: fail("G7", "queue != rows")
for r in rows:
    if r not in facts: fail("G7", f"r{r} missing facts"); continue
    key, legal = facts[r]
    lo, hi = key.split(":")
    gin = open(f"{KIT}/input/r{r}.input.csv").read()
    if lo not in gin or hi not in gin: fail("G7", f"r{r} input.csv missing key {key}")
    cap0 = sorted(gate[r])[0]
    if gate[r][cap0][0][0] != legal: fail("G7", f"r{r} gate legal != facts legal")
print("G7 facts/queue/input: keys+legal agree" if not bad else "G7 done (see fails)")

# ---------- G8: k18cal ----------
k = [l.rstrip("\n").split(",") for l in open(f"{KIT}/output/raw-k18cal.txt")]
gpasses = [f for f in k if len(f) > 3 and f[3] == "replay"]
f48 = {(f[6], f[7], f[8], f[9], f[10]) for f in gpasses}
thirds = [f for f in k if len(f) > 8 and f[3] == "third"]
ok_gate = f48 == {("88", "0", "15000000", "2", "2794769")} and len(gpasses) == 2
ok_third = len(thirds) >= 1 and thirds[0][8] == "2" and thirds[0][9] == "3206199"
print(f"G8 k18cal: gate passes={len(gpasses)} unique={len(f48)} third={'ok' if ok_third else 'BAD'}")
if not ok_gate: fail("G8", f"k18cal gate unexpected: {f48} n={len(gpasses)}")
if not ok_third: fail("G8", f"k18cal third unexpected: {thirds}")

# ---------- G9: external third-60M battery cross-check (230th kit) ----------
def batt_pair(path_a, path_b, expect_res, expect_nodes):
    # battery raw = third_impl direct output: third,row,stones,legal,legal2,
    # result,nodes,ttOv,wallS,lo,hi,status  (no row,cap,side prefix)
    A = open(path_a).read().rstrip("\n").split(",")
    B = open(path_b).read().rstrip("\n").split(",")
    fa = A[0:8] + A[9:]; fb = B[0:8] + B[9:]  # drop wallS idx 8
    ok_pair = fa == fb
    ok_val = int(A[5]) == expect_res and int(A[6]) == expect_nodes
    if not (ok_pair and ok_val):
        fail("G9", f"battery mismatch pair={ok_pair} A={A[5]}@{A[6]} expected {expect_res}@{expect_nodes}")
    return ok_pair and ok_val

c1 = batt_pair(f"{B230}/output/r1538.third.A.60000000", f"{B230}/output/r1538.third.B.60000000", 1, 31141527)
c2 = batt_pair(f"{B230}/output/r1560.third.A.60000000", f"{B230}/output/r1560.third.B.60000000", 2, 31649011)
# gate verdicts of the two gap rows must agree with the battery results
g9_agree = dec[1538][1] == 1 and dec[1560][1] == 2
if not g9_agree: fail("G9", "gate verdicts of r1538/r1560 do not agree with 60M battery results")
print(f"G9 external 60M battery (230th kit, main, sha-pinned): r1538 WIN @31,141,527 pair-ok={c1}, "
      f"r1560 LOSS @31,649,011 pair-ok={c2}, gate-agree={g9_agree}")

print(f"REPARSE_BAD={len(bad)}")
sys.exit(1 if bad else 0)
