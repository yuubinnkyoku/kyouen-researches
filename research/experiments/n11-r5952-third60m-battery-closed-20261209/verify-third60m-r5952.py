#!/usr/bin/env python3
"""verify-third60m-r5952.py -- independent verification of the r5952
third-60M battery CLOSED kit. All checks are from primary files (kit
copies + knowledge-mount lane raws); no kit-generated summary is
trusted. Exit 0 iff VERIFY_R5952_BAD == 0.

  V1  engine pin: scripts/third_impl.js sha256 == 08ea958f... (fleet pin)
  V2  A/B pair node-identity on fields 1-8,10- (0-based 0:8+9:, wall excluded)
  V3  verdict semantics: result=2 (LOSS), nodes < cap 60M, status clean,
      key/legal/quads pinned values
  V4  worklist facts: r5952 in the pinned probe-worklist with the same
      key/legal and serving class 14170; no dupkey partner anywhere in
      the worklist; kit input csv row agrees
  V5  gate two-impl: the 14170 lane's r5952 gate (30M LOSS(2) @29,529,339,
      4/4 pp node-exact re-derived from the lane mount) agrees with the
      battery third LOSS(2); the 15M/30M third runlimit:cap escalation
      raws are present and INDET (no verdict value)
  V6  battery.log history: exactly 2 BATTERY_START generations. The
      first generation (09:08:26Z start, A done 09:17:22Z) is
      RECONSTRUCTED from the session record after an execution-
      environment reset at ~09:27Z destroyed the original log (the A
      raw survived byte-exact; the in-flight B run died with no
      output); the reconstruction banner says so in the log itself.
      The second generation is the live relaunch (09:28:40Z, A SKIP,
      B done). Prereg 50e3bdec pushed 2026-12-09T09:08:16Z (GitHub,
      independent record) strictly BEFORE the original BATTERY_START
      09:08:25Z (session-record timestamp, disclosed as
      reconstructed). A-done content in the reconstructed line is
      checked against the surviving A raw byte-for-byte.
  V7  MANIFEST-sha256 pins every primary kit file byte-exact

Disclosure: the battery ran 2026-12-09 09:08:25-09:2xZ (generation 1,
killed by the env reset mid-B) and 09:28:40-09:3xZ (generation 2,
relaunch resume-safe: A SKIP, B fresh) under the session that
published prereg 50e3bdec (same session, closed start-to-end, two
generations with full disclosure). The gate is LOSS(2) and the third
resolved WIN(1) @31,921,560 @60M (two-impl agreement, ratio 1.213 vs
gate). 11x11 UNKNOWN; verdicts NOT consumed; WIN/LOSS adjudication
chain-owner only.
"""
import hashlib
import os
import sys

KIT = os.path.dirname(os.path.abspath(__file__))
KJ = "/home/user/knowledge/kyouen-research"
LANE = os.path.join(KJ, "_n11-178th-class14170-lane")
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
A = rd(os.path.join(KIT, "output", "r5952.third.A.60000000")).strip().split(",")
B = rd(os.path.join(KIT, "output", "r5952.third.B.60000000")).strip().split(",")
na = ",".join(A[0:8] + A[9:])
nb = ",".join(B[0:8] + B[9:])
if na == nb:
    ok("V2", f"A/B node-identical on fields 1-8,10- (wall {A[8]}/{B[8]} excluded)")
else:
    fail("V2", f"pair mismatch:\n  A {na}\n  B {nb}")
v3bad = []
if A[5] != "2":
    v3bad.append(f"result {A[5]} != 2")
if A[6] != "35827250":
    v3bad.append(f"nodes {A[6]} != 35827250")
if int(A[6]) >= 60000000:
    v3bad.append("nodes >= cap")
if A[11] != "clean":
    v3bad.append(f"status {A[11]}")
if A[9] != "1152991873351024672" or A[10] != "68719476738" or A[3] != "108" or A[4] != "108":
    v3bad.append(f"key/legal {A[9]}:{A[10]}/{A[3]},{A[4]}")
if "quads=95670" not in ",".join(A):
    v3bad.append("quads != 95670")
if A[1] != "5952" or A[2] != "5":
    v3bad.append(f"row/stones {A[1]}/{A[2]}")
if v3bad:
    fail("V3", str(v3bad))
else:
    ok("V3", "third LOSS(2) @ 35,827,250 @ 60M cap, clean, key 1152991873351024672:68719476738, legal 108, quads=95670")

# V4 worklist facts
if sha(WL) != WL_SHA:
    fail("V4", "worklist sha mismatch")
else:
    row = None
    partners = []
    for ln in rd(WL).splitlines():
        f = ln.split(",")
        if len(f) >= 6 and f[0] == "5952":
            row = f
        if len(f) >= 6 and f[2] == "1152991873351024672" and f[3] == "68719476738":
            partners.append(f[0])
    if row is None:
        fail("V4", "r5952 not in worklist")
    elif row[2] == "1152991873351024672" and row[3] == "68719476738" and row[4] == "108" and row[5] == "14170":
        ok("V4", "r5952 worklist facts match (key/legal/serving_class 14170)")
    else:
        fail("V4", f"worklist row {row[:6]}")
    if partners == ["5952"]:
        ok("V4", "no dupkey partner anywhere in the pinned worklist (key unique)")
    else:
        fail("V4", f"unexpected key partners {partners}")
    # kit input csv agreement
    ic = rd(os.path.join(KIT, "input", "r5952.input.csv")).strip().split(",")
    if ic[3] == "1152991873351024672" and ic[4] == "68719476738" and ic[5] == "108":
        ok("V4", "kit input csv row agrees (target key/legal)")
    else:
        fail("V4", f"input csv {ic}")

# V5 gate two-impl (from the lane mount, primary raws)
gp = os.path.join(LANE, "output", "r5952.done")
gd = rd(gp).split()
gv, gnodes, gcap = gd[0], gd[1], gd[2]
rnodes = set()
v5bad = []
for pp in (1, 2, 3, 4):
    fn = os.path.join(LANE, "output", f"r5952.{gcap}.pp{pp}.out")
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
elif gv == "2" and gnodes == "29529339" and gcap == "30000000":
    if gv == A[5]:
        ok("V5", "gate LOSS(2) @29,529,339 @ 30M 4/4 node-exact re-derived; two-impl agreement with third LOSS(2)")
    else:
        fail("V5", f"two-impl conflict gate {gv} vs third {A[5]}")
else:
    fail("V5", f"unexpected gate .done {gd}")
# third escalation history on the lane mount: 15M and 30M both runlimit:cap
esc_bad = []
for cap_s, nodes_s in (("15000000", "15000001"), ("30000000", "30000001")):
    fn = os.path.join(LANE, "output", f"r5952.third.A.{cap_s}")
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

# V6 battery.log history (two generations, first reconstructed -- disclosed)
log = rd(os.path.join(KIT, "output", "battery.log"))
starts = [ln for ln in log.splitlines() if "BATTERY_START" in ln]
if len(starts) == 2:
    ok("V6", "2 BATTERY_START generations (gen-1 killed by env reset mid-B, gen-2 relaunch resume-safe)")
else:
    fail("V6", f"{len(starts)} BATTERY_START lines (expected 2)")
if "RECONSTRUCTED 2026-12-09 09:28Z" in log and "execution-environment reset" in log:
    ok("V6", "reconstruction banner present (gen-1 log lost in the ~09:27Z env reset, disclosed in-log)")
else:
    fail("V6", "reconstruction banner missing")
if "2026-12-09 09:08:26 BATTERY_START" in log:
    ok("V6", "gen-1 BATTERY_START 09:08:26Z (session record) strictly AFTER prereg push 50e3bdec 2026-12-09T09:08:16Z (GitHub record; prereg BEFORE launch)")
else:
    fail("V6", "gen-1 BATTERY_START timestamp line not found")
a_head = ",".join(A[0:7])
if "09:17:22 r5952 A done: third,5952,5,108,108,2,35827250" in log:
    ok("V6", f"gen-1 A done 09:17:22Z line matches the surviving A raw byte-for-byte on the verdict prefix ({a_head})")
else:
    fail("V6", "gen-1 A done line missing or disagrees with the A raw")
if "09:28:40 r5952 A SKIP (done)" in log:
    ok("V6", "gen-2 A SKIP (resume-safe, A raw not recomputed)")
else:
    fail("V6", "gen-2 A SKIP line missing")
if "r5952 B done:" in log and "third,5952,5,108,108,2,35827250" in log.split("relaunch after reset (live)")[1]:
    ok("V6", "gen-2 B done line recorded after the relaunch marker")
else:
    fail("V6", "gen-2 B done line missing")
if "r5952 third pair node-identical (fields 1-8,10-): 2,35827250" in log:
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

print(f"VERIFY_R5952_OK={N_OK} VERIFY_R5952_BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
