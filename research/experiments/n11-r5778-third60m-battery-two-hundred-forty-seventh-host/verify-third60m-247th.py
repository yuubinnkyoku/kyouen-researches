#!/usr/bin/env python3
"""verify-third60m-247th.py -- independent verification of the r5778
third-60M battery kit (247th host kit). All checks are from primary files
(kit copies + knowledge-mount lane raws); no kit-generated summary is
trusted. Exit 0 iff VERIFY_247TH_BAD == 0.

  V1  engine pin: scripts/third_impl.js sha256 == 08ea958f... (fleet pin)
  V2  A/B pair node-identity on fields 1-8,10- (0-based 0:8+9:, wall excluded)
  V3  verdict semantics: result=1 (WIN), nodes < cap 60M, status clean,
      key/legal/quads pinned values
  V4  worklist facts: r5778 in the pinned probe-worklist with the same
      key/legal and serving class 14161
  V5  gate two-impl: the 14161 lane's r5778 gate (30M WIN(1) @29,379,147,
      4/4 pp node-exact re-derived from the lane mount) agrees with the
      battery third WIN(1)
  V6  battery.log history: 4 disclosed BATTERY_START generations, A-side
      SKIP in gen-4 (byte-preserved owner raw), attempt-1 starvation
      disclosed, B side fresh in gen-4
  V7  MANIFEST-sha256 pins every kit file byte-exact
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(os.path.abspath(__file__))
KJ = "/home/user/knowledge/kyouen-research"
LANE = os.path.join(KJ, "_n11-220th-class14161-lane")
WL = os.path.join(KJ, "_n11-220th-class14161-lane", "input", "probe-worklist.csv")
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
ENGINE_SHA = "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998"
BAD = 0
N_OK = 0


def ok(tag, msg):
    global N_OK
    N_OK += 1
    print(f"{tag} PASS: {msg}")


def fail(tag, msg):
    global BAD
    BAD += 1
    print(f"{tag} FAIL: {msg}")


def sha(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def rd(p):
    with open(p, "r", errors="replace") as f:
        return f.read()


# V1 engine pin
e = os.path.join(KIT, "scripts", "third_impl.js")
if sha(e) == ENGINE_SHA:
    ok("V1", f"engine pin {ENGINE_SHA[:16]}... (fleet pin 08ea958f)")
else:
    fail("V1", f"engine sha {sha(e)}")

# V2/V3 A/B pair
A = rd(os.path.join(KIT, "output", "r5778.third.A.60000000")).strip().split(",")
B = rd(os.path.join(KIT, "output", "r5778.third.B.60000000")).strip().split(",")
na = ",".join(A[0:8] + A[9:])
nb = ",".join(B[0:8] + B[9:])
if na == nb:
    ok("V2", f"A/B node-identical on fields 1-8,10- (wall {A[8]}/{B[8]} excluded)")
else:
    fail("V2", f"pair mismatch:\n  A {na}\n  B {nb}")
v3bad = []
if A[5] != "1":
    v3bad.append(f"result {A[5]} != 1")
if A[6] != "34961532":
    v3bad.append(f"nodes {A[6]} != 34961532")
if int(A[6]) >= 60000000:
    v3bad.append("nodes >= cap")
if A[11] != "clean":
    v3bad.append(f"status {A[11]}")
if A[9] != "1153062242095202336" or A[10] != "66" or A[3] != "105" or A[4] != "105":
    v3bad.append(f"key/legal {A[9]}:{A[10]}/{A[3]},{A[4]}")
if "quads=95670" not in ",".join(A):
    v3bad.append("quads != 95670")
if v3bad:
    fail("V3", str(v3bad))
else:
    ok("V3", "third WIN(1) @ 34,961,532 @ 60M cap, clean, key 1153062242095202336:66, legal 105, quads=95670")

# V4 worklist facts
if sha(WL) != WL_SHA:
    fail("V4", "worklist sha mismatch")
else:
    row = None
    for ln in rd(WL).splitlines():
        f = ln.split(",")
        if len(f) >= 6 and f[0] == "5778":
            row = f
            break
    if row is None:
        fail("V4", "r5778 not in worklist")
    elif row[2] == "1153062242095202336" and row[3] == "66" and row[4] == "105" and row[5] == "14161":
        ok("V4", "r5778 worklist facts match (key/legal/serving_class 14161)")
    else:
        fail("V4", f"worklist row {row[:6]}")

# V5 gate two-impl (from the lane mount, primary raws)
gp = os.path.join(LANE, "output", "r5778.done")
gd = rd(gp).split()
gv, gnodes, gcap = gd[0], gd[1], gd[2]
rnodes = set()
v5bad = []
for pp in (1, 2, 3, 4):
    fn = os.path.join(LANE, "output", f"r5778.{gcap}.pp{pp}.out")
    reps = [ln for ln in rd(fn).splitlines() if ln.startswith("replay,")]
    if len(reps) != 1:
        v5bad.append(f"pp{pp}: {len(reps)} replay lines")
        continue
    f = reps[0].split(",")
    rnodes.add(f[7])
    if f[6] != gv or f[7] != gnodes:
        v5bad.append(f"pp{pp}: {f[6]}/{f[7]} != {gv}/{gnodes}")
if v5bad or rnodes != {gnodes}:
    fail("V5", f"gate re-derivation problems {v5bad}")
elif gv == "1" and gnodes == "29379147" and gcap == "30000000":
    if gv == A[5]:
        ok("V5", f"gate WIN(1) @ 29,379,147 @ 30M 4/4 node-exact re-derived; two-impl agreement with third WIN(1)")
    else:
        fail("V5", f"two-impl conflict gate {gv} vs third {A[5]}")
else:
    fail("V5", f"unexpected gate .done {gd}")

# V6 battery.log history
log = rd(os.path.join(KIT, "output", "battery.log"))
starts = [ln for ln in log.splitlines() if "BATTERY_START" in ln]
if len(starts) == 4:
    ok("V6", f"4 BATTERY_START generations disclosed: " + " | ".join(s.split("Z ")[-1][:60] for s in starts))
else:
    fail("V6", f"{len(starts)} BATTERY_START lines (expected 4)")
if "r5778 A SKIP (done)" in log and "02:06:40" in starts[-1]:
    ok("V6", "gen-4 A side SKIP (verdict-line guard, owner raw byte-preserved), B side fresh")
else:
    fail("V6", "gen-4 A-side SKIP line missing")
a1 = rd(os.path.join(KIT, "output", "r5778.third.A.60000000.attempt1")).strip().split(",")
if a1[5] == "0" and a1[11] == "runlimit:wall" and a1[6] == "6029312":
    ok("V6", "attempt-1 starvation raw preserved: INDET runlimit:wall @6,029,312 (nice-19 starvation, owner log)")
else:
    fail("V6", f"attempt-1 raw unexpected: {a1[5]}/{a1[6]}/{a1[11]}")

# V7 manifest
mp = os.path.join(KIT, "MANIFEST-sha256")
n = 0
v7bad = []
for ln in rd(mp).splitlines():
    h, name = ln.split("  ", 1)
    fp = os.path.join(KIT, name)
    if not os.path.exists(fp):
        v7bad.append(f"missing {name}")
        continue
    if sha(fp) != h:
        v7bad.append(f"sha mismatch {name}")
    n += 1
if v7bad:
    fail("V7", str(v7bad))
else:
    ok("V7", f"{n} MANIFEST pins verified byte-exact")

print(f"VERIFY_247TH_OK={N_OK} VERIFY_247TH_BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
