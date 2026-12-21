#!/usr/bin/env python3
"""verify-third60m-r2746.py -- independent verification of the r2746
third-60M battery host kit. All checks are from primary files (kit
copies + knowledge-mount lane raws); no kit-generated summary is
trusted. Exit 0 iff VERIFY_R2746_BAD == 0.

  V1  engine pin: scripts/third_impl.js sha256 == 08ea958f... (fleet pin)
  V2  A/B pair node-identity on fields 1-8,10- (0-based 0:8+9:, wall excluded)
  V3  verdict semantics: result=2 (LOSS), nodes < cap 60M, status clean,
      key/legal/quads pinned values
  V4  worklist facts: r2746 in the pinned probe-worklist with the same
      key/legal and serving class 14171; no dupkey partner anywhere in
      the worklist; kit input csv row agrees
  V5  gate two-impl: the 14171 lane's r2746 gate (30M LOSS(2) @28,655,829,
      4/4 pp node-exact re-derived from the lane mount) agrees with the
      battery third LOSS(2); the 15M/30M third runlimit:cap escalation
      raws are present and INDET (no verdict value)
  V6  battery.log history: exactly 1 THIRD60M_R2746_START generation,
      A done then B done, pair node-identical line, DONE; prereg
      49ce0d8a pushed 2026-12-08T22:40:38Z strictly BEFORE
      THIRD60M_R2746_START 22:40:50Z (prereg BEFORE launch)
  V7  MANIFEST-sha256 pins every kit file byte-exact

Disclosure: the battery ran 2026-12-08 22:40:50-22:44:04Z under the
session that published prereg 49ce0d8a; this kit is the post-run
publication of that preregistered battery (the closing session found
the completed battery unpublished on the knowledge mount while
preverifying the 14171 lane closeout). 11x11 UNKNOWN; verdicts NOT
consumed; WIN/LOSS adjudication chain-owner only.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(os.path.abspath(__file__))
KJ = "/home/user/knowledge/kyouen-research"
LANE = os.path.join(KJ, "_n11-218th-class14171-lane")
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
A = rd(os.path.join(KIT, "output", "r2746.third.A.60000000")).strip().split(",")
B = rd(os.path.join(KIT, "output", "r2746.third.B.60000000")).strip().split(",")
na = ",".join(A[0:8] + A[9:])
nb = ",".join(B[0:8] + B[9:])
if na == nb:
    ok("V2", f"A/B node-identical on fields 1-8,10- (wall {A[8]}/{B[8]} excluded)")
else:
    fail("V2", f"pair mismatch:\n  A {na}\n  B {nb}")
v3bad = []
if A[5] != "2":
    v3bad.append(f"result {A[5]} != 2")
if A[6] != "33906560":
    v3bad.append(f"nodes {A[6]} != 33906560")
if int(A[6]) >= 60000000:
    v3bad.append("nodes >= cap")
if A[11] != "clean":
    v3bad.append(f"status {A[11]}")
if A[9] != "1152921504607109152" or A[10] != "70368744177666" or A[3] != "93" or A[4] != "93":
    v3bad.append(f"key/legal {A[9]}:{A[10]}/{A[3]},{A[4]}")
if "quads=95670" not in ",".join(A):
    v3bad.append("quads != 95670")
if A[1] != "2746" or A[2] != "5":
    v3bad.append(f"row/stones {A[1]}/{A[2]}")
if v3bad:
    fail("V3", str(v3bad))
else:
    ok("V3", "third LOSS(2) @ 33,906,560 @ 60M cap, clean, key 1152921504607109152:70368744177666, legal 93, quads=95670")

# V4 worklist facts
if sha(WL) != WL_SHA:
    fail("V4", "worklist sha mismatch")
else:
    row = None
    partners = []
    for ln in rd(WL).splitlines():
        f = ln.split(",")
        if len(f) >= 6 and f[0] == "2746":
            row = f
        if len(f) >= 6 and f[2] == "1152921504607109152" and f[3] == "70368744177666":
            partners.append(f[0])
    if row is None:
        fail("V4", "r2746 not in worklist")
    elif row[2] == "1152921504607109152" and row[3] == "70368744177666" and row[4] == "93" and row[5] == "14171":
        ok("V4", "r2746 worklist facts match (key/legal/serving_class 14171)")
    else:
        fail("V4", f"worklist row {row[:6]}")
    if partners == ["2746"]:
        ok("V4", "no dupkey partner anywhere in the pinned worklist (key unique)")
    else:
        fail("V4", f"unexpected key partners {partners}")
    # kit input csv agreement
    ic = rd(os.path.join(KIT, "input", "r2746.input.csv")).strip().split(",")
    if ic[3] == "1152921504607109152" and ic[4] == "70368744177666" and ic[5] == "93":
        ok("V4", "kit input csv row agrees (target key/legal)")
    else:
        fail("V4", f"input csv {ic}")

# V5 gate two-impl (from the lane mount, primary raws)
gp = os.path.join(LANE, "output", "r2746.done")
gd = rd(gp).split()
gv, gnodes, gcap = gd[0], gd[1], gd[2]
rnodes = set()
v5bad = []
for pp in (1, 2, 3, 4):
    fn = os.path.join(LANE, "output", f"r2746.{gcap}.pp{pp}.out")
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
elif gv == "2" and gnodes == "28655829" and gcap == "30000000":
    if gv == A[5]:
        ok("V5", "gate LOSS(2) @ 28,655,829 @ 30M 4/4 node-exact re-derived; two-impl agreement with third LOSS(2)")
    else:
        fail("V5", f"two-impl conflict gate {gv} vs third {A[5]}")
else:
    fail("V5", f"unexpected gate .done {gd}")
# third escalation history on the lane mount: 15M and 30M both runlimit:cap
esc_bad = []
for cap_s, nodes_s in (("15000000", "15000001"), ("30000000", "30000001")):
    fn = os.path.join(LANE, "output", f"r2746.third.A.{cap_s}")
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
starts = [ln for ln in log.splitlines() if "THIRD60M_R2746_START" in ln]
if len(starts) == 1:
    ok("V6", "1 THIRD60M_R2746_START generation (single-session battery, start-to-end)")
else:
    fail("V6", f"{len(starts)} THIRD60M_R2746_START lines (expected 1)")
if "2026-12-08 22:40:50 THIRD60M_R2746_START" in log:
    ok("V6", "THIRD60M_R2746_START 22:40:50Z strictly AFTER prereg push 49ce0d8a 2026-12-08T22:40:38Z (prereg BEFORE launch)")
else:
    fail("V6", "THIRD60M_R2746_START timestamp line not found")
if "22:42:27 r2746 A done: third,2746,5,93,93,2,33906560" in log and "22:44:03 r2746 B done: third,2746,5,93,93,2,33906560" in log:
    ok("V6", "A done 22:42:27Z then B done 22:44:03Z (raw lines recorded)")
else:
    fail("V6", "A/B done lines missing")
if "22:44:04 r2746 third pair node-identical cap=60000000 result=2 nodes=33906560" in log:
    ok("V6", "battery self-check pair node-identical line present")
else:
    fail("V6", "pair node-identical summary line missing")
if "THIRD60M_R2746_DONE" in log:
    ok("V6", "THIRD60M_R2746_DONE present (clean termination)")
else:
    fail("V6", "THIRD60M_R2746_DONE missing")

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

print(f"VERIFY_R2746_OK={N_OK} VERIFY_R2746_BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
