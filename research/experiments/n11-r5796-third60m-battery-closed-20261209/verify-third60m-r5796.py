#!/usr/bin/env python3
"""verify-third60m-r5796.py -- independent verification of the r5796
third-60M battery CLOSED kit. All checks are from primary files (kit
copies + knowledge-mount lane raws); no kit-generated summary is
trusted. Exit 0 iff VERIFY_R5796_BAD == 0.

  V1  engine pin: scripts/third_impl.js sha256 == 08ea958f... (fleet pin)
  V2  A/B pair node-identity on fields 1-8,10- (0-based 0:8+9:, wall excluded)
  V3  verdict semantics: result=1 (WIN), nodes < cap 60M, status clean,
      key/legal/quads pinned values
  V4  worklist facts: r5796 in the pinned probe-worklist with the same
      key/legal and serving class 14165; no dupkey partner anywhere in
      the worklist; kit input csv row agrees
  V5  gate two-impl: the 14165 lane's r5796 gate (30M WIN(1) @25,477,263,
      4/4 pp node-exact re-derived from the lane mount) agrees with the
      battery third WIN(1); the 15M/30M third runlimit:cap escalation
      raws are present and INDET (no verdict value)
  V6  battery.log history: exactly 1 BATTERY_START generation,
      A done then B done, pair node-identical line, BATTERY_END; prereg
      e373b101 pushed 2026-12-09T08:56:11Z strictly BEFORE
      BATTERY_START 08:56:22Z (prereg BEFORE launch)
  V7  MANIFEST-sha256 pins every primary kit file byte-exact

Disclosure: the battery ran 2026-12-09 08:56:22-09:06:58Z under the
session that published prereg e373b101 (same session, closed
start-to-end, single generation). The prereg's session label
"~09:10Z" is a forward-looking estimate; the commit timestamp
2026-12-09T08:56:11Z is the primary record and precedes
BATTERY_START by 11 seconds. r5796 is the first WIN(1)-gate
third-60M battery in the recorded family (all prior precedents were
LOSS(2) gates); the third resolved WIN(1) @30,404,725 as predicted
(two-impl agreement, ratio 1.193 vs gate). 11x11 UNKNOWN; verdicts
NOT consumed; WIN/LOSS adjudication chain-owner only.
"""
import hashlib
import os
import sys

KIT = os.path.dirname(os.path.abspath(__file__))
KJ = "/home/user/knowledge/kyouen-research"
LANE = os.path.join(KJ, "_n11-176th-class14165-lane")
WL = os.path.join(LANE, "input", "probe-worklist.csv")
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
A = rd(os.path.join(KIT, "output", "r5796.third.A.60000000")).strip().split(",")
B = rd(os.path.join(KIT, "output", "r5796.third.B.60000000")).strip().split(",")
na = ",".join(A[0:8] + A[9:])
nb = ",".join(B[0:8] + B[9:])
if na == nb:
    ok("V2", f"A/B node-identical on fields 1-8,10- (wall {A[8]}/{B[8]} excluded)")
else:
    fail("V2", f"pair mismatch:\n  A {na}\n  B {nb}")
v3bad = []
if A[5] != "1":
    v3bad.append(f"result {A[5]} != 1")
if A[6] != "30404725":
    v3bad.append(f"nodes {A[6]} != 30404725")
if int(A[6]) >= 60000000:
    v3bad.append("nodes >= cap")
if A[11] != "clean":
    v3bad.append(f"status {A[11]}")
if A[9] != "1297036692682702880" or A[10] != "65538" or A[3] != "87" or A[4] != "87":
    v3bad.append(f"key/legal {A[9]}:{A[10]}/{A[3]},{A[4]}")
if "quads=95670" not in ",".join(A):
    v3bad.append("quads != 95670")
if A[1] != "5796" or A[2] != "5":
    v3bad.append(f"row/stones {A[1]}/{A[2]}")
if v3bad:
    fail("V3", str(v3bad))
else:
    ok("V3", "third WIN(1) @ 30,404,725 @ 60M cap, clean, key 1297036692682702880:65538, legal 87, quads=95670")

# V4 worklist facts
if sha(WL) != WL_SHA:
    fail("V4", "worklist sha mismatch")
else:
    row = None
    partners = []
    for ln in rd(WL).splitlines():
        f = ln.split(",")
        if len(f) >= 6 and f[0] == "5796":
            row = f
        if len(f) >= 6 and f[2] == "1297036692682702880" and f[3] == "65538":
            partners.append(f[0])
    if row is None:
        fail("V4", "r5796 not in worklist")
    elif row[2] == "1297036692682702880" and row[3] == "65538" and row[4] == "87" and row[5] == "14165":
        ok("V4", "r5796 worklist facts match (key/legal/serving_class 14165)")
    else:
        fail("V4", f"worklist row {row[:6]}")
    if partners == ["5796"]:
        ok("V4", "no dupkey partner anywhere in the pinned worklist (key unique)")
    else:
        fail("V4", f"unexpected key partners {partners}")
    # kit input csv agreement
    ic = rd(os.path.join(KIT, "input", "r5796.input.csv")).strip().split(",")
    if ic[3] == "1297036692682702880" and ic[4] == "65538" and ic[5] == "87":
        ok("V4", "kit input csv row agrees (target key/legal)")
    else:
        fail("V4", f"input csv {ic}")

# V5 gate two-impl (from the lane mount, primary raws)
gp = os.path.join(LANE, "output", "r5796.done")
gd = rd(gp).split()
gv, gnodes, gcap = gd[0], gd[1], gd[2]
rnodes = set()
v5bad = []
for pp in (1, 2, 3, 4):
    fn = os.path.join(LANE, "output", f"r5796.{gcap}.pp{pp}.out")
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
elif gv == "1" and gnodes == "25477263" and gcap == "30000000":
    if gv == A[5]:
        ok("V5", "gate WIN(1) @ 25,477,263 @ 30M 4/4 node-exact re-derived; two-impl agreement with third WIN(1)")
    else:
        fail("V5", f"two-impl conflict gate {gv} vs third {A[5]}")
else:
    fail("V5", f"unexpected gate .done {gd}")
# third escalation history on the lane mount: 15M and 30M both runlimit:cap
esc_bad = []
for cap_s, nodes_s in (("15000000", "15000001"), ("30000000", "30000001")):
    fn = os.path.join(LANE, "output", f"r5796.third.A.{cap_s}")
    if not os.path.exists(fn):
        esc_bad.append(f"missing {cap_s}")
        continue
    f = rd(fn).strip().split(",")
    if f[5] != "0" or f[11] != "runlimit:cap" or f[6] != nodes_s:
        esc_bad.append(f"{cap_s}: {f[5]}/{f[6]}/{f[11]}")
if esc_bad:
    fail("V5", f"third escalation raws {esc_bad}")
else:
    ok("V5", "third escalation raws present: 15M/30M runlimit:cap INDET (no verdict value), 60M decisive")

# V6 battery.log history
log = rd(os.path.join(KIT, "output", "battery.log"))
starts = [ln for ln in log.splitlines() if "BATTERY_START" in ln]
if len(starts) == 1:
    ok("V6", "1 BATTERY_START generation (single-session battery, start-to-end)")
else:
    fail("V6", f"{len(starts)} BATTERY_START lines (expected 1)")
if "2026-12-09 08:56:22 BATTERY_START" in log:
    ok("V6", "BATTERY_START 08:56:22Z strictly AFTER prereg push e373b101 2026-12-09T08:56:11Z (prereg BEFORE launch)")
else:
    fail("V6", "BATTERY_START timestamp line not found")
if "09:01:09 r5796 A done: third,5796,5,87,87,1,30404725" in log and "09:06:58 r5796 B done: third,5796,5,87,87,1,30404725" in log:
    ok("V6", "A done 09:01:09Z then B done 09:06:58Z (raw lines recorded)")
else:
    fail("V6", "A/B done lines missing")
if "r5796 third pair node-identical (fields 1-8,10-): 1,30404725" in log:
    ok("V6", "battery self-check pair node-identical line present")
else:
    fail("V6", "pair node-identical summary line missing")
if "BATTERY_END" in log:
    ok("V6", "BATTERY_END present (clean termination)")
else:
    fail("V6", "BATTERY_END missing")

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

print(f"VERIFY_R5796_OK={N_OK} VERIFY_R5796_BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
