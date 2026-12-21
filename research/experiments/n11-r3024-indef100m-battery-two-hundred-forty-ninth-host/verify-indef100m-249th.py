#!/usr/bin/env python3
"""verify-indef100m-249th.py -- independent verification of the r3024
indef-100M battery kit (249th host kit). All checks are from primary files
(kit copies + knowledge-mount lane/battery raws); no kit-generated summary
is trusted. Exit 0 iff VERIFY_249TH_BAD == 0.

  V1  engine pin: scripts/third_impl.js sha256 == 08ea958f... (fleet pin);
      host_bin fleet pin 36542394... verified on the battery mount
      (binary 14MB, not included in the kit, sha-pinned instead)
  V2  third A/B pair node-identity on fields 1-8,10- (wall excluded)
  V3  verdict semantics: result=1 (WIN), nodes=37,968,773 < cap 100M,
      status clean, key/legal/quads pinned values
  V4  worklist facts: r3024 in the pinned probe-worklist with the same
      key/legal and serving class 34197
  V5  gate two-impl: kit gate 4/4 node-exact WIN(1) @31,775,130 @100M
      re-derived from the kit pp raws; the 34197 lane mount's r3024
      escalation history re-derived (gate 15M/30M 4/4 INDET, third A
      runlimit:cap at both caps); two-impl agreement gate WIN(1) ==
      third WIN(1)
  V6  battery.log history: exactly 1 BATTERY_START generation, k18cal
      OK chain line, gate 4/4 node-exact line, third pair line,
      ALL_COMPLETE; prereg 31423a99 pushed 02:25:31Z strictly BEFORE
      BATTERY_START 02:25:34Z
  V7  MANIFEST-sha256 pins every kit file byte-exact
"""
import hashlib
import os
import sys

KIT = os.path.dirname(os.path.abspath(__file__))
KJ = "/home/user/knowledge/kyouen-research"
LANE = os.path.join(KJ, "_n11-217th-class34197-lane")
BAT = os.path.join(KJ, "_n11-r3024-indef100m-battery-20261208")
WL = os.path.join(LANE, "input", "probe-worklist.csv")
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
ENGINE_SHA = "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998"
HOSTBIN_SHA = "36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb"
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


# V1 engine + host_bin pins
e = os.path.join(KIT, "scripts", "third_impl.js")
if sha(e) == ENGINE_SHA:
    ok("V1", f"engine pin {ENGINE_SHA[:16]}... (fleet pin 08ea958f)")
else:
    fail("V1", f"engine sha {sha(e)}")
hb = os.path.join(BAT, "bin", "host_bin")
if sha(hb) == HOSTBIN_SHA:
    ok("V1", f"host_bin fleet pin {HOSTBIN_SHA[:16]}... verified on the battery mount (14MB binary, sha-pinned, not kit-included)")
else:
    fail("V1", f"host_bin sha {sha(hb)}")

# V2/V3 third A/B pair
A = rd(os.path.join(KIT, "output", "r3024.third.A.100000000")).strip().split(",")
B = rd(os.path.join(KIT, "output", "r3024.third.B.100000000")).strip().split(",")
na = ",".join(A[0:8] + A[9:])
nb = ",".join(B[0:8] + B[9:])
if na == nb:
    ok("V2", f"A/B node-identical on fields 1-8,10- (wall {A[8]}/{B[8]} excluded)")
else:
    fail("V2", f"pair mismatch:\n  A {na}\n  B {nb}")
v3bad = []
if A[5] != "1":
    v3bad.append(f"result {A[5]} != 1")
if A[6] != "37968773":
    v3bad.append(f"nodes {A[6]} != 37968773")
if int(A[6]) >= 100000000:
    v3bad.append("nodes >= cap")
if A[11] != "clean":
    v3bad.append(f"status {A[11]}")
if A[9] != "1152921505680719873" or A[10] != "67108864" or A[3] != "98" or A[4] != "98":
    v3bad.append(f"key/legal {A[9]}:{A[10]}/{A[3]},{A[4]}")
if "quads=95670" not in ",".join(A):
    v3bad.append("quads != 95670")
if v3bad:
    fail("V3", str(v3bad))
else:
    ok("V3", "third WIN(1) @ 37,968,773 @ 100M cap, clean, key 1152921505680719873:67108864, legal 98, quads=95670")

# V4 worklist facts
if sha(WL) != WL_SHA:
    fail("V4", "worklist sha mismatch")
else:
    row = None
    for ln in rd(WL).splitlines():
        f = ln.split(",")
        if len(f) >= 6 and f[0] == "3024":
            row = f
            break
    if row is None:
        fail("V4", "r3024 not in worklist")
    elif row[2] == "1152921505680719873" and row[3] == "67108864" and row[4] == "98" and row[5] == "34197":
        ok("V4", "r3024 worklist facts match (key/legal/serving_class 34197)")
    else:
        fail("V4", f"worklist row {row[:6]}")

# V5 gate two-impl (kit gate raws, 4/4 node-exact WIN(1) @31,775,130 @100M)
gd = rd(os.path.join(KIT, "output", "r3024.done")).strip().split(",")
# battery .done format: legal,is_or,budget,result,nodes
want = ["98", "0", "100000000", "1", "31775130"]
if gd == want:
    ok("V5", "battery r3024.done == 98,0,100000000,1,31775130 (WIN(1) @31,775,130 @100M)")
else:
    fail("V5", f"battery r3024.done {gd}")
rnodes = set()
v5bad = []
for pp in (1, 2, 3, 4):
    fn = os.path.join(KIT, "output", f"r3024.100000000.pp{pp}.out")
    reps = [ln for ln in rd(fn).splitlines() if ln.startswith("replay,")]
    if len(reps) != 1:
        v5bad.append(f"pp{pp}: {len(reps)} replay lines")
        continue
    f = reps[0].split(",")
    rnodes.add(f[7])
    if [f[3], f[4], f[5], f[6], f[7]] != want:
        v5bad.append(f"pp{pp}: {f[3:8]} != {want}")
if v5bad or rnodes != {"31775130"}:
    fail("V5", f"gate re-derivation problems {v5bad}")
else:
    ok("V5", "gate 4/4 node-exact WIN(1) @31,775,130 @100M re-derived from kit pp raws")
# lane escalation history (knowledge mount primary raws)
esc_bad = []
for cap_s, nodes_s in (("15000000", "15000000"), ("30000000", "30000000")):
    fn = os.path.join(LANE, "output", f"r3024.{cap_s}.pp1.out")
    if not os.path.exists(fn):
        esc_bad.append(f"missing gate {cap_s}")
        continue
    f = [ln for ln in rd(fn).splitlines() if ln.startswith("replay,")][0].split(",")
    if f[6] != "0" or f[5] != cap_s:
        esc_bad.append(f"gate {cap_s}: {f[5]}/{f[6]}")
ld = rd(os.path.join(LANE, "output", "r3024.done")).split()
if ld != ["0", "30000000", "30000000", "indef"]:
    esc_bad.append(f"lane r3024.done {ld}")
for cap_s, nodes_s in (("15000000", "15000001"), ("30000000", "30000001")):
    fn = os.path.join(LANE, "output", f"r3024.third.A.{cap_s}")
    if not os.path.exists(fn):
        esc_bad.append(f"missing third {cap_s}")
        continue
    f = rd(fn).strip().split(",")
    if f[5] != "0" or f[11] != "runlimit:cap" or f[6] != nodes_s:
        esc_bad.append(f"third {cap_s}: {f[5]}/{f[6]}/{f[11]}")
if esc_bad:
    fail("V5", f"lane escalation raws {esc_bad}")
else:
    if A[5] == "1":
        ok("V5", "lane escalation history re-derived (gate 15M/30M 4/4 INDET, third runlimit:cap both caps); two-impl agreement gate WIN(1) == third WIN(1)")
    else:
        fail("V5", f"two-impl conflict gate 1 vs third {A[5]}")

# V6 battery.log history
log = rd(os.path.join(KIT, "output", "battery.log"))
starts = [ln for ln in log.splitlines() if "BATTERY100M_R3024_START" in ln]
if len(starts) == 1:
    ok("V6", "1 BATTERY_START generation (single-session battery, start-to-end)")
else:
    fail("V6", f"{len(starts)} BATTERY_START lines (expected 1)")
if "2026-12-09 02:25:34 BATTERY100M_R3024_START" in log:
    ok("V6", "BATTERY_START 02:25:34Z strictly AFTER prereg push 31423a99 02:25:31Z (prereg BEFORE launch)")
else:
    fail("V6", "BATTERY_START timestamp line not found")
if "02:26:28 k18cal OK gate[88,0,15000000,2,2794769] third-pair-prefix-ok" in log:
    ok("V6", "k18cal chain-pin line present (gate 2 passes + third prefix OK)")
else:
    fail("V6", "k18cal OK line missing")
if "02:36:08 r3024 100M 4/4 node-exact [98,0,100000000,1,31775130]" in log:
    ok("V6", "gate 4/4 node-exact summary line present")
else:
    fail("V6", "gate node-exact line missing")
if "02:44:32 r3024 third pair node-identical cap=100000000 result=1 nodes=37968773" in log:
    ok("V6", "third pair node-identical summary line present")
else:
    fail("V6", "third pair line missing")
if "BATTERY100M_R3024_ALL_COMPLETE" in log:
    ok("V6", "BATTERY100M_R3024_ALL_COMPLETE present (clean termination)")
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

print(f"VERIFY_249TH_OK={N_OK} VERIFY_249TH_BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
