#!/usr/bin/env python3
"""Independent second-host re-parse of the published 228th host kit
(class 14743, segment rows 1506-1560), written from scratch by the
2026-12-08 14:52Z session WITHOUT reusing the kit's own assemble or
consolidate scripts (they are fetched for pin verification only).

Re-derives from the kit's raw files only:
  G1  raw-gate-passes parts join (byte size check)
  G2  per-row gate 4/4 node-exactness (replay fields 4-8)
  G3  decisive cap + verdict per row; escalation set + node counts
      vs the README claims
  G4  third A/B pair node-identity (wallS excluded) with 15M-INDET
      -> 30M escalation and runlimit:cap INDET handling; third-only
      escalations; the repaired r1508 pair
  G5  results-gate-14743.csv agreement (verdict/nodes/caps per row)
  G6  two-implementation agreement (gate vs third); gate-only rows
  G7  queue/facts/input key+legal agreement per row
  G8  k18cal raw re-parse (2 gate passes node-exact + third pin)
  G9  dup-key partner claims re-derived from the pinned worklist
      (r1511=r17382, r1512=r13013, r1514=r18015, r1515=r3087,
       r1519=r47880, r1536=r49025; intra 0, cross vs 1..1505 = 0)
  G10 gate node totals (resolving-pass accounting)
Prints PASS/FAIL per check and a final REPARSE_BAD count.
"""
import sys, csv, hashlib

KIT = "/home/user/knowledge/kyouen-research/_228kit-reparse-20261208/kit"
WORKLIST = "/home/user/knowledge/kyouen-research/_n11-167th-class5160-lane/input/probe-worklist.csv"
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
    fail("G2", f"row set != 1506..1560 (n={len(rows)}, first={rows[:3]}, last={rows[-3:]})")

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
if win_rows != [1509, 1512, 1538, 1544, 1557]: fail("G3", f"win rows {win_rows} != README [1509,1512,1538,1544,1557]")
if len(loss_rows) != 50: fail("G3", f"loss count {len(loss_rows)} != 50")
if indef_rows: fail("G3", f"gate-INDET rows {indef_rows} != []")

ESC = {1522: 20625791, 1538: 26350731, 1539: 16990644, 1544: 24500622,
       1545: 15399457, 1548: 18345110, 1557: 23544293, 1560: 26474150}
esc_actual = {r: dec[r] for r in rows if dec[r] and dec[r][0] == 30000000}
if sorted(esc_actual) != sorted(ESC):
    fail("G3", f"30M escalation set {sorted(esc_actual)} != README {sorted(ESC)}")
for r, nodes in ESC.items():
    if esc_actual.get(r, (0,0,0)) != (30000000, dec[r][1], nodes):
        fail("G3", f"r{r} 30M nodes {dec[r] if r in dec else None} != README {nodes}")
print("G3 escalations: 8 rows, node counts match README")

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

resolved = [r for r in sorted(thirdv) if thirdv[r]]
tindef = [r for r in sorted(thirdv) if not thirdv[r]]
print(f"G4 third: {len(thirdv)} rows parsed, resolved={len(resolved)}, third-indef={tindef}")
if tindef != [1538, 1560]: fail("G4", f"third-indef rows {tindef} != README [1538,1560]")

# third-only 30M escalations (gate resolved at 15M, third needed 30M)
third_only_esc = {r: thirdv[r] for r in resolved if dec[r][0] == 15000000 and thirdv[r][0] == 30000000}
if sorted(third_only_esc) != [1506, 1554]:
    fail("G4", f"third-only 30M escalations {sorted(third_only_esc)} != README [1506,1554]")
else:
    if third_only_esc[1506] != (30000000, 2, 16949575): fail("G4", f"r1506 third {third_only_esc[1506]} != (30M,2,16949575)")
    if third_only_esc[1554] != (30000000, 2, 17590668): fail("G4", f"r1554 third {third_only_esc[1554]} != (30M,2,17590668)")
print("G4 third-only escalations: r1506 LOSS@16,949,575 / r1554 LOSS@17,590,668 (match README)")

# repaired r1508 pair
if thirdv.get(1508) != (15000000, 2, 2858836):
    fail("G4", f"r1508 repaired pair {thirdv.get(1508)} != (15M,2,2858836)")
else:
    print("G4 r1508 repaired pair: LOSS(2) @2,858,836 pair-identical (incident disclosure consistent)")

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
        if row["third_verdict"] not in ("None", "", "0"):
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
if len(both) != 53: fail("G6", f"in-lane two-impl measured {len(both)} != 53")
if gate_only != [1538, 1560]: fail("G6", f"gate-only rows {gate_only} != [1538,1560]")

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

# ---------- G9: dup-key partners from the pinned worklist ----------
wl = {}
for line in open(WORKLIST):
    p = line.rstrip("\n").split(",")
    if len(p) >= 4 and p[0].isdigit():
        wl[int(p[0])] = (p[2], p[3])  # lo, hi as strings
PARTNERS = {1511: 17382, 1512: 13013, 1514: 18015, 1515: 3087, 1519: 47880, 1536: 49025}
for r, pr in PARTNERS.items():
    if wl.get(r) != wl.get(pr):
        fail("G9", f"r{r} key {wl.get(r)} != partner r{pr} key {wl.get(pr)}")
# intra-segment dups
seen = {}
for r in rows:
    k2 = wl.get(r)
    if k2 in seen: fail("G9", f"intra-segment dup r{r} = r{seen[k2]}")
    seen[k2] = r
# cross vs rows 1..1505
for r in rows:
    for prev in range(1, 1506):
        if wl.get(prev) == wl.get(r):
            fail("G9", f"cross dup r{r} = r{prev}"); break
print("G9 dup partners: 6 forward pairs re-derived from pinned worklist (r1512 WIN-keyed dup r13013 flagged); intra 0; cross vs 1..1505 = 0")

# ---------- G10: gate node totals ----------
total = sum(dec[r][2] for r in rows)
mx = max(dec[r][2] for r in rows)
print(f"G10 gate node totals: sum={total:,} max={mx:,} (r{max(rows, key=lambda r: dec[r][2])})")
if total != 477214621: fail("G10", f"resolving-pass node sum {total} != README 477,214,621")
if mx != 26474150: fail("G10", f"max nodes {mx} != README 26,474,150")

print(f"REPARSE_BAD={len(bad)}")
sys.exit(1 if bad else 0)
