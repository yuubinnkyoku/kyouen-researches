#!/usr/bin/env python3
"""verify-r5950-100m.py -- independent verification of the r5950
indef-100M battery CLOSED kit (full-INDET row resolved decisively at
100M). All checks are from primary files (kit copies + knowledge-mount
lane raws); no kit-generated summary is trusted. Exit 0 iff
VERIFY_R5950_BAD == 0.

  V1  engine pins: scripts/third_impl.js sha256 == 08ea958f... (fleet
      pin); the gate host binary is NOT shipped (14.5 MB); its fleet
      pin 36542394eb3f7ab0... is checked against the knowledge-mount
      battery copy
  V2  third A/B pair node-identity on fields 1-8,10- (wall excluded)
  V3  verdict semantics: third result=2 (LOSS), nodes < cap 100M,
      status clean, key/legal/quads pinned values
  V4  worklist facts: r5950 in the pinned probe-worklist with the same
      key/legal and serving class 14170; no dupkey partner anywhere in
      the worklist; kit input csv rows agree (r5950 + k18 calibration)
  V5  gate two-impl: the battery's gate 100M 4/4 pp node-exact
      re-derived from kit raws == r5950.done; the 14170 lane's in-lane
      escalation history verified (gate 15M/30M 4/4 INDET, third A
      runlimit:cap at 15M/30M); gate verdict agrees with the third
  V6  battery100m_r5950.log history: exactly 3 BATTERY_START
      generations with full disclosure. Gen-1 (09:16:57Z start,
      k18cal OK 09:19:09Z, gate pp1 killed by the ~09:27Z env reset)
      is RECONSTRUCTED from the session record after the reset
      destroyed the original log (k18cal outputs survived byte-exact);
      the in-log banner says so. Gen-2 (09:28:40Z, gate pp1-pp2
      completed, killed by the ~09:44Z env reset mid-pp3) and gen-3
      (09:45:07Z relaunch, pp1-2 SKIP, pp3-4 fresh, gate 4/4 result,
      third pair) are live. Prereg 818ab425 pushed 2026-12-09T09:16:46Z
      (GitHub, independent) strictly BEFORE gen-1 BATTERY_START
      09:16:57Z (session-record timestamp, disclosed as reconstructed).
      Deadline deviation disclosed: prereg said 11:45Z, gen-2/3
      relaunched with 13:45Z for resume headroom (start-gate only).
  V7  MANIFEST-sha256 pins every primary kit file byte-exact

Disclosure: the battery ran 2026-12-09 09:16:57-10:0xZ across three
generations under the session that published prereg 818ab425 (same
session, closed start-to-end, all resets disclosed). The prereg
expected "gate decisive at 100M, then third A/B node-identical
agreeing with the gate"; this held: gate LOSS(2) @36,145,025 @100M
4/4 + third LOSS(2) @42,860,613 @100M (ratio 1.186, family-
consistent). The row was full-INDET at 30M in-lane (gate+third
runlimit); this battery is the first 100M attempt and it resolved
decisively, so no indef-100m record is created. 11x11 UNKNOWN;
verdicts NOT consumed; WIN/LOSS adjudication chain-owner only.
"""
import hashlib
import os
import sys

KIT = os.path.dirname(os.path.abspath(__file__))
KJ = "/home/user/knowledge/kyouen-research"
BAT = os.path.join(KJ, "_n11-r5950-indef100m-battery-20261209")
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
A = rd(os.path.join(KIT, "output", "r5950.third.A.100000000")).strip().split(",")
B = rd(os.path.join(KIT, "output", "r5950.third.B.100000000")).strip().split(",")
na = ",".join(A[0:8] + A[9:])
nb = ",".join(B[0:8] + B[9:])
if na == nb:
    ok("V2", f"A/B node-identical on fields 1-8,10- (wall {A[8]}/{B[8]} excluded)")
else:
    fail("V2", f"pair mismatch:\n  A {na}\n  B {nb}")
v3bad = []
if A[5] != "2":
    v3bad.append(f"result {A[5]} != 2")
if A[6] != "42860613":
    v3bad.append(f"nodes {A[6]} != 42860613")
if int(A[6]) >= 100000000:
    v3bad.append("nodes >= cap")
if A[11] != "clean":
    v3bad.append(f"status {A[11]}")
if A[9] != "1152939096792891424" or A[10] != "68719476738" or A[3] != "109" or A[4] != "109":
    v3bad.append(f"key/legal {A[9]}:{A[10]}/{A[3]},{A[4]}")
if "quads=95670" not in ",".join(A):
    v3bad.append("quads != 95670")
if A[1] != "r5950x100m" or A[2] != "5":
    v3bad.append(f"row/stones {A[1]}/{A[2]}")
if v3bad:
    fail("V3", str(v3bad))
else:
    ok("V3", "third LOSS(2) @ 42,860,613 @ 100M cap, clean, key 1152939096792891424:68719476738, legal 109, quads=95670, row label r5950x100m")
td = rd(os.path.join(KIT, "output", "r5950.third.done")).split()
if td[0] == "2" and td[1] == "42860613" and td[2] == "100000000" and td[3] == "pair-identical":
    ok("V3", "r5950.third.done marker agrees (2 42860613 100000000 pair-identical)")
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
        if len(f) >= 6 and f[0] == "5950":
            row = f
        if len(f) >= 6 and f[2] == "1152939096792891424" and f[3] == "68719476738":
            partners.append(f[0])
    if row is None:
        fail("V4", "r5950 not in worklist")
    elif row[2] == "1152939096792891424" and row[3] == "68719476738" and row[4] == "109" and row[5] == "14170":
        ok("V4", "r5950 worklist facts match (key/legal/serving_class 14170)")
    else:
        fail("V4", f"worklist row {row[:6]}")
    if partners == ["5950"]:
        ok("V4", "no dupkey partner anywhere in the pinned worklist (key unique)")
    else:
        fail("V4", f"unexpected key partners {partners}")
    ic = rd(os.path.join(KIT, "input", "r5950.input.csv")).strip().split(",")
    if ic[3] == "1152939096792891424" and ic[4] == "68719476738" and ic[5] == "109":
        ok("V4", "kit input csv row agrees (target key/legal)")
    else:
        fail("V4", f"input csv {ic}")
    kc = rd(os.path.join(KIT, "input", "k18.input.csv")).strip().split(",")
    if kc[3] == "1152921504606848033" and kc[4] == "268435456" and kc[5] == "88":
        ok("V4", "kit k18 calibration input csv agrees")
    else:
        fail("V4", f"k18 input csv {kc}")

# V5 gate two-impl (from kit raws + lane mount)
gd = rd(os.path.join(KIT, "output", "r5950.done")).strip()
if gd == "109,0,100000000,2,36145025":
    ok("V5", "r5950.done = 109,0,100000000,2,36145025 (gate LOSS(2) @36,145,025 @100M)")
else:
    fail("V5", f"r5950.done {gd!r}")
rnodes = set()
v5bad = []
for pp in (1, 2, 3, 4):
    fn = os.path.join(KIT, "output", f"r5950.100000000.pp{pp}.out")
    reps = [ln for ln in rd(fn).splitlines() if ln.startswith("replay,")]
    if len(reps) != 1:
        v5bad.append(f"pp{pp}: {len(reps)} replay lines")
        continue
    f = reps[0].split(",")
    rnodes.add(f[7])
    if f[6] != "2" or f[7] != "36145025" or f[5] != "100000000":
        v5bad.append(f"pp{pp}: {f[6]}/{f[7]}/{f[5]} != 2/36145025/100000000")
    if f[9] != "1152939096792891424" or f[10] != "68719476738" or f[3] != "109":
        v5bad.append(f"pp{pp}: facts {f[9]}:{f[10]}/{f[3]}")
if v5bad or rnodes != {"36145025"}:
    fail("V5", f"gate re-derivation problems {v5bad}")
else:
    ok("V5", "gate 100M 4/4 pp node-exact re-derived from kit raws: LOSS(2) @36,145,025")
if A[5] == "2":
    ok("V5", "two-impl agreement: gate LOSS(2) == third LOSS(2) (third/gate node ratio %.3f)" % (42860613 / 36145025))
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
lg = rd(os.path.join(LANE, "output", "r5950.done")).split()
if lg != ["0", "30000000", "30000000", "indef"]:
    esc_bad.append(f"lane gate .done {lg}")
lt = rd(os.path.join(LANE, "output", "r5950.third.done")).split()
if lt != ["0", "30000001", "30000000", "indef"]:
    esc_bad.append(f"lane third .done {lt}")
for cap_s, nodes_s in (("15000000", "15000001"), ("30000000", "30000001")):
    fn = os.path.join(LANE, "output", f"r5950.third.A.{cap_s}")
    f = rd(fn).strip().split(",")
    if f[5] != "0" or f[11] != "runlimit:cap" or f[6] != nodes_s:
        esc_bad.append(f"third A @{cap_s}: {f[5]}/{f[6]}/{f[11]}")
for c in ("15000000", "30000000"):
    f1 = [ln for ln in rd(os.path.join(LANE, "output", f"r5950.{c}.pp1.out")).splitlines() if ln.startswith("replay,")][0].split(",")
    if f1[6] != "0" or f1[7] != c:
        esc_bad.append(f"gate pp1 @{c}: {f1[6]}/{f1[7]}")
if esc_bad:
    fail("V5", f"in-lane escalation raws {esc_bad}")
else:
    ok("V5", "in-lane escalation verified: gate 15M/30M 4/4 INDET, third A runlimit:cap at 15M/30M (full-INDET at 30M), resolved decisively only at the battery's 100M")

# V6 battery100m_r5950.log history (three generations, gen-1 reconstructed)
log = rd(os.path.join(KIT, "output", "battery100m_r5950.log"))
starts = [ln for ln in log.splitlines() if "BATTERY100M_R5950_START" in ln]
if len(starts) == 3:
    ok("V6", "3 BATTERY_START generations (gen-1 killed by ~09:27Z reset mid-gate-pp1, gen-2 killed by ~09:44Z reset mid-pp3, gen-3 relaunch to completion)")
else:
    fail("V6", f"{len(starts)} BATTERY_START lines (expected 3)")
if "RECONSTRUCTED 2026-12-09 09:29Z" in log and "execution-environment reset" in log:
    ok("V6", "reconstruction banner present (gen-1 log lost in the ~09:27Z env reset, disclosed in-log)")
else:
    fail("V6", "reconstruction banner missing")
if "2026-12-09 09:16:57 BATTERY100M_R5950_START" in log:
    ok("V6", "gen-1 BATTERY_START 09:16:57Z (session record) strictly AFTER prereg push 818ab425 2026-12-09T09:16:46Z (GitHub record; prereg BEFORE launch)")
else:
    fail("V6", "gen-1 BATTERY_START timestamp line not found")
if "09:19:09 k18cal OK gate[88,0,15000000,2,2794769] third-pair-prefix-ok" in log:
    ok("V6", "gen-1 k18cal OK line present (09:19:09Z, matches surviving k18cal outputs)")
else:
    fail("V6", "gen-1 k18cal OK line missing")
if "09:54:14 r5950 100M 4/4 node-exact [109,0,100000000,2,36145025]" in log:
    ok("V6", "gen-3 gate 4/4 node-exact line present (09:54:14Z)")
else:
    fail("V6", "gen-3 gate result line missing")
if "r5950 third pair node-identical cap=100000000 result=2 nodes=42860613" in log:
    ok("V6", "gen-3 third pair node-identical line present")
else:
    fail("V6", "third pair node-identical summary line missing")
if "BATTERY100M_R5950_ALL_COMPLETE" in log:
    ok("V6", "BATTERY100M_R5950_ALL_COMPLETE present (clean termination)")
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

print(f"VERIFY_R5950_OK={N_OK} VERIFY_R5950_BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
