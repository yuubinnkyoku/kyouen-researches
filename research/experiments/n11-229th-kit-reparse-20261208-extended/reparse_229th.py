#!/usr/bin/env python3
"""Independent second-host re-parse of the published 229th host kit
(class 11641, segment rows 1781-1835), written from scratch by the
2026-12-08 14:52Z session WITHOUT reusing the kit's own assemble or
consolidate scripts (fetched for pin verification only, never run).

  G1  raw-gate-passes parts join (byte size check)
  G2  per-row gate 4/4 node-exactness (replay fields 4-8)
  G3  decisive cap + verdict per row; 13-row escalation set with
      node counts; the single gate-INDET row [1816]
  G4  third A/B node-identity (wallS excluded); 7 third-only 30M
      escalations; in-lane third-indef rows [1814, 1816, 1827]
      (all runlimit:cap budget insufficiency, closed externally)
  G5  results-gate-11641.csv agreement
  G6  two-implementation agreement 52/52 in-lane; gate-only set
  G7  queue/facts/input key+legal agreement
  G8  k18cal raw re-parse
  G9  dup-key partner claims re-derived from the pinned worklist
      (9 forward pairs; 5 WIN-keyed); intra 0; cross vs 1..1780 = 0
  G10 gate node totals (resolving-pass accounting, r1816 at 30M cap)
  G11 lane log: queue-complete terminal with the DISCLOSED
      LANE6040_DONE stale token (grep the queue-complete line)
"""
import sys, csv

KIT = "/home/user/knowledge/kyouen-research/_229kit-reparse-20261208/kit"
WORKLIST = "/home/user/knowledge/kyouen-research/_n11-167th-class5160-lane/input/probe-worklist.csv"
bad = []

def fail(code, msg):
    bad.append(code); print(f"FAIL {code}: {msg}")

# ---------- G1 ----------
p1 = open(f"{KIT}/output/raw-gate-passes.txt.part1of2","rb").read()
p2 = open(f"{KIT}/output/raw-gate-passes.txt.part2of2","rb").read()
joined = (p1 + p2).decode()
print(f"G1 parts {len(p1)}+{len(p2)}={len(joined)} bytes")

# ---------- G2/G3 ----------
gate = {}
for line in joined.splitlines():
    f = line.split(",")
    if len(f) > 3 and f[3] == "replay":
        row, cap = int(f[0][1:]), int(f[1])
        gate.setdefault(row, {}).setdefault(cap, []).append((f[6], f[7], f[8], f[9], f[10]))

rows = sorted(gate)
if rows != list(range(1781, 1836)):
    fail("G2", f"row set != 1781..1835 (n={len(rows)})")

dec = {}
indef_nodes = {}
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
        elif cap == 30000000:
            indef_nodes[r] = int(nodes)
    dec[r] = verdict

WIN_EXPECT = [1783, 1785, 1787, 1788, 1792, 1794, 1795, 1802, 1807, 1809,
              1812, 1813, 1814, 1818, 1823, 1825, 1826, 1827, 1828, 1834]
win_rows = [r for r in rows if dec[r] and dec[r][1] == 1]
loss_rows = [r for r in rows if dec[r] and dec[r][1] == 2]
indef_rows = [r for r in rows if dec[r] is None]
print(f"G2/G3 gate: {len(rows)} rows, win={len(win_rows)}, loss={len(loss_rows)}, indef={indef_rows}")
if win_rows != WIN_EXPECT: fail("G3", f"win rows {win_rows} != README")
if len(loss_rows) != 34: fail("G3", f"loss count {len(loss_rows)} != 34")
if indef_rows != [1816]: fail("G3", f"gate-INDET rows {indef_rows} != [1816]")

ESC = {1792: (1, 17482321), 1803: (2, 16313267), 1808: (2, 22595283), 1813: (1, 20836472),
       1814: (1, 27612566), 1818: (1, 15196130), 1824: (2, 16163671), 1825: (1, 23864779),
       1827: (1, 27491322), 1828: (1, 19424864), 1830: (2, 17234299), 1835: (2, 18392002)}
esc_actual = {r: (dec[r][1], dec[r][2]) for r in rows if dec[r] and dec[r][0] == 30000000}
if sorted(esc_actual) != sorted(ESC) + [1816] and sorted(esc_actual) != sorted(ESC):
    fail("G3", f"30M escalation set mismatch: {sorted(esc_actual)}")
for r, (v, n) in ESC.items():
    if esc_actual.get(r) != (v, n):
        fail("G3", f"r{r} 30M {esc_actual.get(r)} != README {(v,n)}")
if 1816 in indef_nodes and indef_nodes[1816] != 30000000:
    fail("G3", f"r1816 30M INDET nodes {indef_nodes.get(1816)} != 30000000 (cap)")
print(f"G3 escalations: 12 decisive 30M rows with exact node counts + r1816 INDET @30M cap")

# ---------- G4 ----------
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
            continue
        B = third_raw[r].get((cap, "B"))
        if B is None:
            fail("G4", f"r{r} cap {cap}: resolved A but no B"); continue
        fa = A[3:11] + A[12:]; fb = B[3:11] + B[12:]
        if fa != fb:
            fail("G4", f"r{r} cap {cap}: A/B not node-identical"); continue
        tv = (cap, res, int(A[9])); break
    thirdv[r] = tv

resolved = [r for r in sorted(thirdv) if thirdv[r]]
tindef = [r for r in sorted(thirdv) if not thirdv[r]]
print(f"G4 third: {len(thirdv)} rows parsed, resolved={len(resolved)}, third-indef={tindef}")
if tindef != [1814, 1816, 1827]: fail("G4", f"third-indef {tindef} != [1814,1816,1827]")

THIRD_ONLY = {1781: (2, 15130918), 1795: (1, 15340077), 1801: (2, 15500747), 1809: (1, 16127765),
              1821: (2, 17307558), 1823: (1, 17458650), 1829: (2, 17918181)}
t_only = {r: (thirdv[r][1], thirdv[r][2]) for r in resolved if dec[r][0] == 15000000 and thirdv[r][0] == 30000000}
if sorted(t_only) != sorted(THIRD_ONLY):
    fail("G4", f"third-only 30M escalations {sorted(t_only)} != README {sorted(THIRD_ONLY)}")
for r, (v, n) in THIRD_ONLY.items():
    if t_only.get(r) != (v, n):
        fail("G4", f"r{r} third-only {t_only.get(r)} != README {(v,n)}")
print("G4 third-only escalations: 7 rows, node counts match README")

# ---------- G5 ----------
res = {int(row["row"]): row for row in csv.DictReader(open(f"{KIT}/output/results-gate-11641.csv"))}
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

# ---------- G6 ----------
both = [r for r in rows if dec[r] and thirdv.get(r)]
disagree = [r for r in both if dec[r][1] != thirdv[r][1]]
gate_only = [r for r in rows if dec[r] and not thirdv.get(r)]
print(f"G6 two-impl: in-lane measured={len(both)} agree={len(both)-len(disagree)} disagree={disagree} gate-only={gate_only}")
if disagree: fail("G6", f"disagreements {disagree}")
if len(both) != 52: fail("G6", f"in-lane two-impl measured {len(both)} != 52")
if gate_only != [1814, 1827]: fail("G6", f"gate-only rows {gate_only} != [1814,1827]")

# ---------- G7 ----------
facts = {}
for line in open(f"{KIT}/input/rows1781-1835-facts.txt"):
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

# ---------- G8 ----------
k = [l.rstrip("\n").split(",") for l in open(f"{KIT}/output/raw-k18cal.txt")]
gpasses = [f for f in k if len(f) > 3 and f[3] == "replay"]
f48 = {(f[6], f[7], f[8], f[9], f[10]) for f in gpasses}
thirds = [f for f in k if len(f) > 8 and f[3] == "third"]
ok_gate = f48 == {("88", "0", "15000000", "2", "2794769")} and len(gpasses) == 2
ok_third = len(thirds) >= 1 and thirds[0][8] == "2" and thirds[0][9] == "3206199"
print(f"G8 k18cal: gate passes={len(gpasses)} unique={len(f48)} third={'ok' if ok_third else 'BAD'}")
if not ok_gate: fail("G8", f"k18cal gate unexpected: {f48} n={len(gpasses)}")
if not ok_third: fail("G8", f"k18cal third unexpected: {thirds}")

# ---------- G9 ----------
wl = {}
for line in open(WORKLIST):
    p = line.rstrip("\n").split(",")
    if len(p) >= 4 and p[0].isdigit():
        wl[int(p[0])] = (p[2], p[3])
PARTNERS = {1785: 10896, 1787: 11142, 1788: 13336, 1793: 14400, 1796: 63269,
            1797: 49556, 1807: 11366, 1810: 44499, 1834: 11440}
for r, pr in PARTNERS.items():
    if wl.get(r) != wl.get(pr):
        fail("G9", f"r{r} key {wl.get(r)} != partner r{pr} key {wl.get(pr)}")
seen = {}
for r in rows:
    k2 = wl.get(r)
    if k2 in seen: fail("G9", f"intra-segment dup r{r} = r{seen[k2]}")
    seen[k2] = r
for r in rows:
    for prev in range(1, 1781):
        if wl.get(prev) == wl.get(r):
            fail("G9", f"cross dup r{r} = r{prev}"); break
print("G9 dup partners: 9 forward pairs re-derived (5 WIN-keyed: r1785/r1787/r1788/r1807/r1834); intra 0; cross vs 1..1780 = 0")

# ---------- G10 ----------
total = sum(dec[r][2] for r in rows if dec[r]) + sum(indef_nodes.values())
mx = max(dec[r][2] for r in rows if dec[r])
print(f"G10 gate node totals: sum={total:,} max-decisive={mx:,}")
if total != 609190851: fail("G10", f"node sum {total} != README 609,190,851")
if mx != 27491322: fail("G10", f"max decisive {mx} != README 27,491,322")

# ---------- G11 ----------
loglines = open(f"{KIT}/output/lane11641.log").read().splitlines()
last = [l for l in loglines if "DONE" in l or "queue complete" in l]
if not any("LANE6040_DONE (queue complete)" in l for l in last):
    fail("G11", f"log terminal lines {last[-3:]}")
else:
    print("G11 lane log terminal: LANE6040_DONE (queue complete) - disclosed stale token confirmed (cosmetic)")

print(f"REPARSE_BAD={len(bad)}")
sys.exit(1 if bad else 0)
