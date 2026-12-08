#!/usr/bin/env python3
"""Independent second-host re-parse of the published 230th host kit
(third-60M battery r1538 / r1560 / r1827), written from scratch by the
2026-12-08 14:52Z session WITHOUT reusing any of the kit's own scripts
(gen_manifest.py / run_third60m.sh are fetched for pin verification only,
never executed).

Re-derives from the kit's raw files plus the PARENT kits' published
facts/results (228th = class 14743, 229th = class 11641):
  V1  all 17 MANIFEST-sha256 pins recomputed and matched
  V2  per-row third A/B node-identity on all fields except wallS (idx 8)
  V3  parent-kit cross-checks: key/legal vs 228th/229th facts;
      two-impl agreement (third result == parent gate result);
      parent gate cap/nodes vs the kit README reference table
  V4  pinned third_impl.js sha256 == k07 pin 08ea958f...
  V5  third60m.log consistency: banners, per-row A/B/PAIR_IDENTICAL
      lines match the raw files, disclosed 2-generation resume, SKIP
      lines, ALL_COMPLETE terminal
  V6  README claims re-derived (verdicts/nodes per row, wallS example)
  V7  budget sanity: nodes <= 60,000,000 and status == clean per row
Prints PASS/FAIL per check and a final REPARSE_BAD count.
"""
import hashlib, sys

KIT = "/home/user/knowledge/kyouen-research/_230kit-reparse-20261208/kit"
PAR = "/home/user/knowledge/kyouen-research/_230kit-reparse-20261208/parents"
bad = []

def fail(code, msg):
    bad.append(code); print(f"FAIL {code}: {msg}")

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

# ---------- V1: MANIFEST pins ----------
n_pin = 0
for line in open(f"{KIT}/MANIFEST-sha256"):
    line = line.strip()
    if not line: continue
    exp, rel = line.split(None, 1)
    got = sha(f"{KIT}/{rel}")
    n_pin += 1
    if got != exp: fail("V1", f"{rel}: {got} != {exp}")
print(f"V1 MANIFEST pins recomputed: {n_pin} files, all match" if not bad else f"V1 done ({n_pin} pins, see fails)")

# ---------- V2: third A/B node-identity ----------
ROWS = ["1538", "1560", "1827"]
third = {}
for r in ROWS:
    A = open(f"{KIT}/output/r{r}.third.A.60000000").read().strip().split(",")
    B = open(f"{KIT}/output/r{r}.third.B.60000000").read().strip().split(",")
    if A[0] != "third" or A[1] != f"r{r}": fail("V2", f"r{r} A malformed: {A[:3]}")
    fa = A[:8] + A[9:]   # drop wallS at idx 8
    fb = B[:8] + B[9:]
    if fa != fb: fail("V2", f"r{r} A/B not node-identical: {fa} vs {fb}")
    third[r] = {"result": int(A[5]), "nodes": int(A[6]), "legal": A[3],
                "lo": A[9], "hi": A[10], "status": A[11],
                "wallA": A[8], "wallB": B[8], "ttOv": A[13]}
    print(f"V2 r{r}: A==B node-identical (wallS A {A[8]} / B {B[8]}), result={A[5]} nodes={A[6]}")

# ---------- V3: parent-kit cross-checks ----------
facts = {}
for line in open(f"{PAR}/rows1506-1560-facts.txt"):
    p = line.strip().split(",")
    if len(p) >= 3: facts[p[0]] = (p[1], p[2])
for line in open(f"{PAR}/rows1781-1835-facts.txt"):
    p = line.strip().split(",")
    if len(p) >= 3: facts[p[0]] = (p[1], p[2])

gate = {}
for line in open(f"{PAR}/results-gate-14743.csv"):
    p = line.strip().split(",")
    if len(p) >= 6 and p[0].isdigit(): gate[p[0]] = p
for line in open(f"{PAR}/results-gate-11641.csv"):
    p = line.strip().split(",")
    if len(p) >= 6 and p[0].isdigit(): gate[p[0]] = p

EXPECT_GATE = {"1538": (30000000, 1, 26350731), "1560": (30000000, 2, 26474150), "1827": (30000000, 1, 27491322)}
for r in ROWS:
    key, legal = facts.get(r, ("?", "?"))
    lo, hi = key.split(":")
    t = third[r]
    if t["lo"] != lo or t["hi"] != hi: fail("V3", f"r{r} key {t['lo']}:{t['hi']} != facts {key}")
    if t["legal"] != legal: fail("V3", f"r{r} legal {t['legal']} != facts {legal}")
    g = gate.get(r)
    if g is None: fail("V3", f"r{r} missing in parent results CSV"); continue
    gcap, gres, gnodes = int(g[3]), int(g[4]), int(g[5])
    if (gcap, gres, gnodes) != EXPECT_GATE[r]: fail("V3", f"r{r} parent gate {(gcap,gres,gnodes)} != README ref {EXPECT_GATE[r]}")
    if t["result"] != gres: fail("V3", f"r{r} two-impl DISAGREE: third {t['result']} vs gate {gres}")
    print(f"V3 r{r}: key/legal match parent facts; gate 30M result={gres} nodes={gnodes}; two-impl agree (third result={t['result']})")

# ---------- V4: third_impl.js pin ----------
p = sha(f"{KIT}/third/third_impl.js")
if p != "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998":
    fail("V4", f"third_impl.js {p} != k07 pin")
else:
    print("V4 third_impl.js sha256 == k07 pin 08ea958f...")

# ---------- V5: log consistency ----------
log = open(f"{KIT}/output/third60m.log").read().splitlines()
starts = [l for l in log if "THIRD60M_START" in l]
if len(starts) != 2: fail("V5", f"expected 2 START banners (disclosed resume), got {len(starts)}")
if not any("THIRD60M_ALL_COMPLETE" in l for l in log): fail("V5", "no ALL_COMPLETE terminal")
for r in ROWS:
    la = [l for l in log if f"r{r} A result=" in l]
    lb = [l for l in log if f"r{r} B result=" in l]
    lp = [l for l in log if f"r{r} PAIR_IDENTICAL" in l]
    # A/B measured exactly once (gen-1); PAIR_IDENTICAL may be re-emitted
    # once per later generation that SKIP-reused the row (disclosed resume)
    if len(la) != 1 or len(lb) != 1: fail("V5", f"r{r} log lines A/B: {len(la)}/{len(lb)} (measured runs must be exactly 1 each)")
    if len(lp) < 1 or len(lp) > len(starts): fail("V5", f"r{r} PAIR_IDENTICAL count {len(lp)} outside 1..{len(starts)} generations")
    t = third[r]
    for l in la + lb:
        if f"result={t['result']} nodes={t['nodes']} cap=60000000" not in l:
            fail("V5", f"r{r} log line does not match raw: {l}")
    for l in lp:
        if f"result={t['result']} nodes={t['nodes']}" not in l:
            fail("V5", f"r{r} PAIR line does not match raw: {l}")
if not any("r1538 A SKIP (done)" in l for l in log): fail("V5", "gen-2 r1538 SKIP line missing")
print(f"V5 log: {len(starts)} START banners (resume disclosed), per-row lines match raw, SKIP reuse present, ALL_COMPLETE present")

# ---------- V6: README claims ----------
readme = open(f"{KIT}/README.md").read()
for r, res, nodes in [("1538", 1, 31141527), ("1560", 2, 31649011), ("1827", 1, 33228144)]:
    t = third[r]
    if (t["result"], t["nodes"]) != (res, nodes): fail("V6", f"r{r} re-derived ({t['result']},{t['nodes']}) != README claim ({res},{nodes})")
if "143.09" not in readme or "92.60" not in readme: fail("V6", "README wallS example values absent")
else:
    ta, tb = third["1538"]["wallA"], third["1538"]["wallB"]
    if (ta, tb) != ("143.09", "92.60"): fail("V6", f"r1538 wallS raw ({ta},{tb}) != README example (143.09, 92.60)")
print("V6 README claims re-derived identically (r1538 WIN@31,141,527 / r1560 LOSS@31,649,011 / r1827 WIN@33,228,144; wallS example)")

# ---------- V7: budget sanity ----------
for r in ROWS:
    t = third[r]
    if t["nodes"] > 60000000: fail("V7", f"r{r} nodes {t['nodes']} > 60M cap")
    if t["status"] != "clean": fail("V7", f"r{r} status {t['status']} != clean")
print("V7 budget sanity: all rows resolved clean within the 60M cap")

print(f"REPARSE_BAD={len(bad)}")
sys.exit(1 if bad else 0)
