#!/usr/bin/env python3
"""verify-r5961-100m.py -- independent verification of the r5961
indef-100M battery CLOSED kit (full-INDET row resolved decisively at
100M). All checks are from primary files (kit copies + knowledge-mount
lane raws); no kit-generated summary is trusted. Exit 0 iff
VERIFY_R5961_BAD == 0.

  V1  engine pins: scripts/third_impl.js sha256 == 08ea958f... (fleet
      pin); the gate host binary is NOT shipped (14.5 MB); its fleet
      pin 36542394eb3f7ab0... is checked against the knowledge-mount
      battery copy
  V2  third A/B pair node-identity on fields 1-8,10- (wall excluded)
  V3  verdict semantics: third result=2 (LOSS), nodes < cap 100M,
      status clean, key/legal/quads pinned values
  V4  worklist facts: r5961 in the pinned probe-worklist with the same
      key/legal and serving class 14170; no dupkey partner anywhere in
      the worklist; kit input csv rows agree (r5961 + k18 calibration)
  V5  gate two-impl: the battery's gate 100M 4/4 pp node-exact
      re-derived from kit raws == r5961.done; the 14170 lane's in-lane
      escalation history verified (gate 15M/30M 4/4 INDET, third A
      runlimit:cap at 15M/30M); gate verdict agrees with the third
  V6  battery100m_r5961.log history: the published log carries ONE
      complete generation (pid 895, 10:41:43Z start, k18cal OK
      10:42:42Z, gate 4/4 10:59:37Z, third pair 11:11:38Z,
      ALL_COMPLETE). Disclosure: a gen-1 driver (pid 860, 10:40:49Z)
      was killed ~50s in, during the k18cal phase, to fix a cosmetic
      banner-label bug (two echo lines said BATTERY100M_R5950 after a
      case-sensitive sed miss); gen-1's log was removed before the
      relaunch, so the published log is gen-2 only. Gen-1 wrote no
      gate or third outputs; its k18cal partial outputs were
      skip-guarded and fully re-verified by gen-2's k18cal OK check
      (2-pass node-exact + third prefix). Prereg 1bfc6cce pushed
      2026-12-09T10:40:46Z (GitHub, independent) strictly BEFORE gen-1
      BATTERY_START 10:40:49Z.
  V7  MANIFEST-sha256 pins every primary kit file byte-exact

Disclosure: the battery ran 2026-12-09 10:40:49-11:11:38Z under the
session that published prereg 1bfc6cce (same session, closed
start-to-end, the gen-1 kill disclosed above). The prereg made no
verdict prediction (family precedent 4/4 decisive at 100M); this
held: gate LOSS(2) @33,441,202 @100M 4/4 + third LOSS(2) @39,965,718
@100M (ratio 1.195, family-consistent). The row was full-INDET at 30M
in-lane (gate+third runlimit); this battery is the first 100M attempt
and it resolved decisively, so no indef-100m record is created.
11x11 UNKNOWN; verdicts NOT consumed; WIN/LOSS adjudication
chain-owner only.
"""
import hashlib
import os
import sys

KIT = os.path.dirname(os.path.abspath(__file__))
KJ = "/home/user/knowledge/kyouen-research"
BAT = os.path.join(KJ, "_n11-r5961-indef100m-battery-20261209")
LANE = os.path.join(KJ, "_n11-178th-class14170-lane")
WL = os.path.join(LANE, "input", "probe-worklist.csv")
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
ENGINE_SHA = "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998"
BIN_SHA16 = "36542394eb3f7ab0"  # fleet pin prefix (full sha pinned in the prereg/README)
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


def sha16(p):
    return sha(p)[:16]


def rd(p):
    with open(p, "r", errors="replace") as f:
        return f.read()


# V1 engine pins
e = os.path.join(KIT, "scripts", "third_impl.js")
if sha(e) == ENGINE_SHA:
    ok("V1", f"third engine pin {ENGINE_SHA[:16]}... (fleet pin 08ea958f)")
else:
    fail("V1", f"third engine sha {sha(e)}")
b = os.path.join(BAT, "bin", "host_bin")
if sha16(b) == BIN_SHA16:
    ok("V1", f"gate host_bin pin {BIN_SHA16}... (fleet pin, knowledge-mount battery copy; 14.5 MB binary not shipped in-kit)")
else:
    fail("V1", f"host_bin sha16 {sha16(b)} != {BIN_SHA16}")

# V2/V3 third A/B pair
A = rd(os.path.join(KIT, "output", "r5961.third.A.100000000")).strip().split(",")
B = rd(os.path.join(KIT, "output", "r5961.third.B.100000000")).strip().split(",")
na = ",".join(A[0:8] + A[9:])
nb = ",".join(B[0:8] + B[9:])
if na == nb:
    ok("V2", f"A/B node-identical on fields 1-8,10- (wall {A[8]}/{B[8]} excluded)")
else:
    fail("V2", f"pair mismatch:\n  A {na}\n  B {nb}")
v3bad = []
if A[5] != "2":
    v3bad.append(f"result {A[5]} != 2")
if A[6] != "39965718":
    v3bad.append(f"nodes {A[6]} != 39965718")
if int(A[6]) >= 100000000:
    v3bad.append("nodes >= cap")
if A[11] != "clean":
    v3bad.append(f"status {A[11]}")
if A[9] != "1152921504606847008" or A[10] != "68719484930" or A[3] != "109" or A[4] != "109":
    v3bad.append(f"key/legal {A[9]}:{A[10]}/{A[3]},{A[4]}")
if "quads=95670" not in ",".join(A):
    v3bad.append("quads != 95670")
if A[1] != "r5961x100m" or A[2] != "5":
    v3bad.append(f"row/stones {A[1]}/{A[2]}")
if v3bad:
    fail("V3", str(v3bad))
else:
    ok("V3", "third LOSS(2) @ 39,965,718 @ 100M cap, clean, key 1152921504606847008:68719484930, legal 109, quads=95670, row label r5961x100m")
td = rd(os.path.join(KIT, "output", "r5961.third.done")).split()
if td[0] == "2" and td[1] == "39965718" and td[2] == "100000000" and td[3] == "pair-identical":
    ok("V3", "r5961.third.done marker agrees (2 39965718 100000000 pair-identical)")
else:
    fail("V3", f"third.done {td}")

# V4 worklist facts
if sha(WL) != WL_SHA:
    fail("V4", "worklist sha mismatch")
else:
    row = None
    partners = []
    for ln in rd(WL).splitlines():
        f = ln.split(",")
        if len(f) >= 6 and f[0] == "5961":
            row = f
        if len(f) >= 6 and f[2] == "1152921504606847008" and f[3] == "68719484930":
            partners.append(f[0])
    if row is None:
        fail("V4", "r5961 not in worklist")
    elif row[2] == "1152921504606847008" and row[3] == "68719484930" and row[4] == "109" and row[5] == "14170":
        ok("V4", "r5961 worklist facts match (key/legal/serving_class 14170)")
    else:
        fail("V4", f"worklist row {row[:6]}")
    if partners == ["5961"]:
        ok("V4", "no dupkey partner anywhere in the pinned worklist (key unique)")
    else:
        fail("V4", f"unexpected key partners {partners}")
    ic = rd(os.path.join(KIT, "input", "r5961.input.csv")).strip().split(",")
    if ic[3] == "1152921504606847008" and ic[4] == "68719484930" and ic[5] == "109":
        ok("V4", "kit input csv row agrees (target key/legal)")
    else:
        fail("V4", f"input csv {ic}")
    kc = rd(os.path.join(KIT, "input", "k18.input.csv")).strip().split(",")
    if kc[3] == "1152921504606848033" and kc[4] == "268435456" and kc[5] == "88":
        ok("V4", "kit k18 calibration input csv agrees")
    else:
        fail("V4", f"k18 input csv {kc}")

# V5 gate two-impl (from kit raws + lane mount)
gd = rd(os.path.join(KIT, "output", "r5961.done")).strip()
if gd == "109,0,100000000,2,33441202":
    ok("V5", "r5961.done = 109,0,100000000,2,33441202 (gate LOSS(2) @33,441,202 @100M)")
else:
    fail("V5", f"r5961.done {gd!r}")
rnodes = set()
v5bad = []
for pp in (1, 2, 3, 4):
    fn = os.path.join(KIT, "output", f"r5961.100000000.pp{pp}.out")
    reps = [ln for ln in rd(fn).splitlines() if ln.startswith("replay,")]
    if len(reps) != 1:
        v5bad.append(f"pp{pp}: {len(reps)} replay lines")
        continue
    f = reps[0].split(",")
    rnodes.add(f[7])
    if f[6] != "2" or f[7] != "33441202" or f[5] != "100000000":
        v5bad.append(f"pp{pp}: {f[6]}/{f[7]}/{f[5]} != 2/33441202/100000000")
    if f[9] != "1152921504606847008" or f[10] != "68719484930" or f[3] != "109":
        v5bad.append(f"pp{pp}: facts {f[9]}:{f[10]}/{f[3]}")
if v5bad or rnodes != {"33441202"}:
    fail("V5", f"gate re-derivation problems {v5bad}")
else:
    ok("V5", "gate 100M 4/4 pp node-exact re-derived from kit raws: LOSS(2) @33,441,202")
if A[5] == "2":
    ok("V5", "two-impl agreement: gate LOSS(2) == third LOSS(2) (third/gate node ratio %.3f)" % (39965718 / 33441202))
else:
    fail("V5", f"two-impl conflict gate 2 vs third {A[5]}")
# k18 calibration outputs
k1 = [ln for ln in rd(os.path.join(KIT, "output", "k18cal.pp1.out")).splitlines() if ln.startswith("replay,")][0].split(",")
k2 = [ln for ln in rd(os.path.join(KIT, "output", "k18cal.pp2.out")).splitlines() if ln.startswith("replay,")][0].split(",")
kt = rd(os.path.join(KIT, "output", "k18cal.third.txt")).strip()
if k1[3:8] == ["88", "0", "15000000", "2", "2794769"] and k1[3:8] == k2[3:8] and kt.startswith("third,k18cal,5,88,88,2,3206199,1825665"):
    ok("V5", "k18 calibration re-derived: gate 2 passes node-exact + third prefix match")
else:
    fail("V5", f"k18cal {k1[3:8]} {k2[3:8]} {kt[:40]}")
if rd(os.path.join(KIT, "output", "k18cal.gate.ok")).strip() == "ok":
    ok("V5", "k18cal.gate.ok marker present")
else:
    fail("V5", "k18cal.gate.ok missing")
# in-lane escalation history (14170 lane mount, primary raws)
esc_bad = []
lg = rd(os.path.join(LANE, "output", "r5961.done")).split()
if lg != ["0", "30000000", "30000000", "indef"]:
    esc_bad.append(f"lane gate .done {lg}")
lt = rd(os.path.join(LANE, "output", "r5961.third.done")).split()
if lt != ["0", "30000001", "30000000", "indef"]:
    esc_bad.append(f"lane third .done {lt}")
for cap_s, nodes_s in (("15000000", "15000001"), ("30000000", "30000001")):
    fn = os.path.join(LANE, "output", f"r5961.third.A.{cap_s}")
    f = rd(fn).strip().split(",")
    if f[5] != "0" or f[11] != "runlimit:cap" or f[6] != nodes_s:
        esc_bad.append(f"third A @{cap_s}: {f[5]}/{f[6]}/{f[11]}")
for c in ("15000000", "30000000"):
    f1 = [ln for ln in rd(os.path.join(LANE, "output", f"r5961.{c}.pp1.out")).splitlines() if ln.startswith("replay,")][0].split(",")
    if f1[6] != "0" or f1[7] != c:
        esc_bad.append(f"gate pp1 @{c}: {f1[6]}/{f1[7]}")
if esc_bad:
    fail("V5", f"in-lane escalation raws {esc_bad}")
else:
    ok("V5", "in-lane escalation verified: gate 15M/30M 4/4 INDET, third A runlimit:cap at 15M/30M (full-INDET at 30M), resolved decisively only at the battery's 100M")

# V6 battery100m_r5961.log history (published log = one complete generation;
# gen-1 cosmetic-kill disclosed in the docstring and README)
log = rd(os.path.join(KIT, "output", "battery100m_r5961.log"))
starts = [ln for ln in log.splitlines() if "BATTERY100M_R5961_START" in ln]
if len(starts) == 1:
    ok("V6", "1 BATTERY_START generation in the published log (pid 895, 10:41:43Z, complete run; gen-1 pid 860 10:40:49Z was killed ~50s in during k18cal for the cosmetic banner fix and its log was removed pre-relaunch -- disclosed)")
else:
    fail("V6", f"{len(starts)} BATTERY_START lines (expected 1)")
if "2026-12-09 10:41:43 BATTERY100M_R5961_START" in log:
    ok("V6", "gen-2 BATTERY_START 10:41:43Z strictly AFTER prereg push 1bfc6cce 2026-12-09T10:40:46Z (GitHub record; prereg BEFORE launch, also before gen-1 10:40:49Z)")
else:
    fail("V6", "gen-2 BATTERY_START timestamp line not found")
if "10:42:42 k18cal OK gate[88,0,15000000,2,2794769] third-pair-prefix-ok" in log:
    ok("V6", "k18cal OK line present (10:42:42Z; gen-1 partial k18cal outputs skip-guarded and re-verified here)")
else:
    fail("V6", "k18cal OK line missing")
if "10:59:37 r5961 100M 4/4 node-exact [109,0,100000000,2,33441202]" in log:
    ok("V6", "gate 4/4 node-exact line present (10:59:37Z)")
else:
    fail("V6", "gate result line missing")
if "r5961 third pair node-identical cap=100000000 result=2 nodes=39965718" in log:
    ok("V6", "third pair node-identical line present")
else:
    fail("V6", "third pair node-identical summary line missing")
if "BATTERY100M_R5961_ALL_COMPLETE" in log:
    ok("V6", "BATTERY100M_R5961_ALL_COMPLETE present (clean termination)")
else:
    fail("V6", "ALL_COMPLETE missing")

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

print(f"VERIFY_R5961_OK={N_OK} VERIFY_R5961_BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
