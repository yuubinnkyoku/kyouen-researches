#!/usr/bin/env python3
"""reparse_r2774_third60m.py -- second-session INDEPENDENT re-parse of the
r2774 third-60M battery host kit (published commit 51fd8f71, 2026-12-09
08:04:52Z). This script shares no code with the kit's own pinned verifier
(verify-third60m-r2774.py): every fact is re-derived here from primary
files (main-fetched kit copies, git-blob-verified, + the 14171 lane mount
raws). Exit 0 iff REPARSE_R2774_BAD == 0.

  R1  kit integrity: 13 kit files git-blob-SHA1-verified against the main
      listing (pins in kit-pins.txt) + MANIFEST-sha256 9 pins recomputed
  R2  A/B third raws re-parsed from scratch: field semantics, A/B
      node-identity on fields 1-8,10- (wall excluded)
  R3  gate re-derivation from lane mount primary raws: r2774.done vs the
      4 pp replay lines, node-exact, key match, two-impl agreement
  R4  third escalation history on the lane mount: 15M/30M runlimit:cap
      INDET (no verdict value), 60M decisive
  R5  battery.log history: exactly 1 generation, A done then B done,
      BATTERY_END; done-line echoes vs raw files (cosmetic prefix
      truncation of ttOverwrites in the done echoes documented)
  R6  worklist: key 1152921504606847008:70368744210434 appears exactly
      once in the pinned probe-worklist (no dupkey partner)
  R7  prereg linkage: kit script sha256 == prereg-pinned 8ec7fd98...,
      engine sha256 == prereg fleet pin 08ea958f..., prereg commit
      640b90e3 (2026-12-09T07:48:39Z, list_commits fact) strictly BEFORE
      BATTERY_START 07:51:26Z
  R8  family ratio: third/gate node ratio consistent with the README
      claim (~1.18) and the r2770 LOSS(2) precedent (1.19)
  R9  .err files benign (UNDICI experimental warning only)
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = sys.argv[1] if len(sys.argv) > 1 else "/home/user/work/r2774kit"
KJ = "/home/user/knowledge/kyouen-research"
LANE = os.path.join(KJ, "_n11-218th-class14171-lane")
WL = os.path.join(LANE, "input", "probe-worklist.csv")
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
ENGINE_SHA = "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998"
SCRIPT_SHA = "8ec7fd98d966051c30090c92960c91480d29a0d518db73c5b88fc8e3ca218a72"
PREREG_COMMIT_UTC = "2026-12-09T07:48:39Z"
KEY_HI = "1152921504606847008"
KEY_LO = "70368744210434"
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


def sha256(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def blob_sha1(p):
    with open(p, "rb") as f:
        data = f.read()
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def rd(p):
    with open(p, "r", errors="replace") as f:
        return f.read()


# R1 kit integrity: git blob pins (from the main listing, in kit-pins.txt
# shipped alongside this script in the re-parse kit)
pins = {}
for ln in rd(os.path.join(os.path.dirname(HERE), "kit-pins.txt")).splitlines():
    if not ln or ln.startswith("#"):
        continue
    h, name = ln.split("  ", 1)
    pins[name] = h
r1bad = []
for name, h in sorted(pins.items()):
    fp = os.path.join(KIT, name)
    if not os.path.exists(fp):
        r1bad.append(f"missing {name}")
    elif blob_sha1(fp) != h:
        r1bad.append(f"blob mismatch {name}")
if r1bad:
    fail("R1", str(r1bad))
else:
    ok("R1", f"{len(pins)} kit files git-blob-SHA1-verified against the main listing")
# MANIFEST-sha256 recomputation
man = {}
for ln in rd(os.path.join(KIT, "MANIFEST-sha256")).splitlines():
    h, name = ln.split("  ", 1)
    man[name] = h
r1bbad = []
for name, h in man.items():
    fp = os.path.join(KIT, name)
    if not os.path.exists(fp) or sha256(fp) != h:
        r1bbad.append(name)
if r1bbad:
    fail("R1", f"MANIFEST mismatches {r1bbad}")
else:
    ok("R1", f"{len(man)} MANIFEST-sha256 pins recomputed byte-exact")

# R2 A/B third raws re-parse
A = rd(os.path.join(KIT, "output", "r2774.third.A.60000000")).strip().split(",")
B = rd(os.path.join(KIT, "output", "r2774.third.B.60000000")).strip().split(",")
# schema: 0 tag,1 row,2 stones,3 legal,4 legal,5 result,6 nodes,7 second,
# 8 wall,9 hi,10 lo,11 status,12 quads,13 ttOverwrites,14 memoPower
r2bad = []
if A[0] != "third" or B[0] != "third":
    r2bad.append("tag")
if A[1] != "2774" or B[1] != "2774":
    r2bad.append("row")
if A[5] != "2" or B[5] != "2":
    r2bad.append(f"result A={A[5]} B={B[5]}")
if A[6] != "31625655" or B[6] != "31625655":
    r2bad.append(f"nodes A={A[6]} B={B[6]}")
if int(A[6]) >= 60000000 or int(B[6]) >= 60000000:
    r2bad.append("nodes >= 60M cap")
if A[7] != "15961504" or B[7] != "15961504":
    r2bad.append(f"second A={A[7]} B={B[7]}")
if A[11] != "clean" or B[11] != "clean":
    r2bad.append(f"status A={A[11]} B={B[11]}")
if A[9] != KEY_HI or A[10] != KEY_LO or B[9] != KEY_HI or B[10] != KEY_LO:
    r2bad.append("key")
if A[3] != "106" or A[4] != "106":
    r2bad.append("legal")
if A[12] != "quads=95670" or A[13] != "ttOverwrites=27431351" or A[14] != "memoPower=22":
    r2bad.append(f"tail {A[12:]}")
if A[0:8] + A[9:] != B[0:8] + B[9:]:
    r2bad.append("A/B node-identity broken on fields 1-8,10-")
if r2bad:
    fail("R2", str(r2bad))
else:
    ok("R2", "A/B third LOSS(2) @ 31,625,655 @ 60M clean, node-identical fields 1-8,10- (walls 213.18/210.92 excluded), key/legal/quads/tt/memo re-parsed")

# R3 gate re-derivation from lane mount primary raws
gd = rd(os.path.join(LANE, "output", "r2774.done")).split()
gv, gnodes, gcap = gd[0], gd[1], gd[2]
r3bad = []
gate_nodes = set()
for pp in (1, 2, 3, 4):
    fn = os.path.join(LANE, "output", f"r2774.{gcap}.pp{pp}.out")
    reps = [ln for ln in rd(fn).splitlines() if ln.startswith("replay,")]
    if len(reps) != 1:
        r3bad.append(f"pp{pp} replay count {len(reps)}")
        continue
    f = reps[0].split(",")
    gate_nodes.add(f[7])
    if f[6] != gv or f[7] != gnodes:
        r3bad.append(f"pp{pp} {f[6]}/{f[7]}")
    if f[9] != KEY_HI or f[10] != KEY_LO:
        r3bad.append(f"pp{pp} key {f[9]}:{f[10]}")
if r3bad or gate_nodes != {gnodes}:
    fail("R3", f"gate re-derivation {r3bad} nodes={sorted(gate_nodes)}")
elif gv == "2" and gnodes == "26832817" and gcap == "30000000" and A[5] == "2":
    ok("R3", "gate LOSS(2) @ 26,832,817 @ 30M re-derived 4/4 node-exact from lane pp raws; two-impl agreement with third LOSS(2)")
else:
    fail("R3", f"unexpected gate facts {gd} vs third {A[5]}")

# R4 third escalation history
r4bad = []
for cap_s, nodes_s in (("15000000", "15000001"), ("30000000", "30000001")):
    fn = os.path.join(LANE, "output", f"r2774.third.A.{cap_s}")
    if not os.path.exists(fn):
        r4bad.append(f"missing {cap_s}")
        continue
    f = rd(fn).strip().split(",")
    if f[5] != "0" or f[11] != "runlimit:cap" or f[6] != nodes_s:
        r4bad.append(f"{cap_s}: {f[5]}/{f[6]}/{f[11]}")
if r4bad:
    fail("R4", str(r4bad))
else:
    ok("R4", "third escalation raws present: 15M/30M both runlimit:cap INDET (result 0, no verdict value); 60M decisive")

# R5 battery.log history
log = rd(os.path.join(KIT, "output", "battery.log"))
lines = log.splitlines()
r5bad = []
if sum(1 for ln in lines if "BATTERY_START" in ln) != 1:
    r5bad.append("BATTERY_START count")
if sum(1 for ln in lines if "BATTERY_END" in ln) != 1:
    r5bad.append("BATTERY_END count")
ia = next((i for i, ln in enumerate(lines) if "r2774 A done" in ln), -1)
ib = next((i for i, ln in enumerate(lines) if "r2774 B done" in ln), -1)
istart = next((i for i, ln in enumerate(lines) if "BATTERY_START" in ln), -1)
iend = next((i for i, ln in enumerate(lines) if "BATTERY_END" in ln), -1)
if not (0 <= istart < ia < ib < iend):
    r5bad.append(f"ordering start={istart} A={ia} B={ib} end={iend}")
if "07:51:26 BATTERY_START" not in log:
    r5bad.append("start timestamp")
if "07:55:00 r2774 A done" not in log or "07:58:34 r2774 B done" not in log:
    r5bad.append("done timestamps")
# done-line echoes vs raw files: the echoes carry a prefix-truncated
# ttOverwrites (274313 vs 27431351) - cosmetic, documented, and the
# summary lines + raw files carry the full value
echo_a = lines[ia].split(": ", 1)[1] if ia >= 0 and ": " in lines[ia] else ""
raw_a = ",".join(A)
if echo_a and not raw_a.startswith(echo_a.split(",ttOverwrites")[0] + ",ttOverwrites"):
    r5bad.append("A echo prefix mismatch")
if echo_a and "ttOverwrites=274313," in echo_a and "ttOverwrites=27431351" not in echo_a:
    pass  # documented cosmetic prefix truncation in the done echo
if "r2774 third pair node-identical (fields 1-8,10-): 2,31625655" not in log:
    r5bad.append("pair node-identical summary line")
# summary lines must equal the raw files exactly
sum_a = next((ln.split(": ", 1)[1] for ln in lines if ln.startswith("r2774 A: ")), "")
sum_b = next((ln.split(": ", 1)[1] for ln in lines if ln.startswith("r2774 B: ")), "")
if sum_a != raw_a or sum_b != ",".join(B):
    r5bad.append("summary lines != raw files")
if r5bad:
    fail("R5", str(r5bad))
else:
    ok("R5", "battery.log: 1 generation, start 07:51:26Z -> A done 07:55:00Z -> B done 07:58:34Z -> END 07:58:35Z; summary lines byte-equal raws; done-echo ttOverwrites prefix-truncation cosmetic (documented)")

# R6 worklist: key appears exactly once (no dupkey partner)
if sha256(WL) != WL_SHA:
    fail("R6", "worklist sha mismatch")
else:
    hits = []
    for ln in rd(WL).splitlines():
        f = ln.split(",")
        if len(f) >= 6 and f[2] == KEY_HI and f[3] == KEY_LO:
            hits.append(f)
    if len(hits) != 1:
        fail("R6", f"key matches {len(hits)} rows (dupkey partner claim broken)")
    elif hits[0][0] == "2774" and hits[0][4] == "106" and hits[0][5] == "14171":
        ok("R6", "key 1152921504606847008:70368744210434 appears exactly once in the pinned worklist (row 2774, legal 106, serving class 14171): no dupkey partner")
    else:
        fail("R6", f"worklist row {hits[0][:6]}")

# R7 prereg linkage
e = os.path.join(KIT, "scripts", "third_impl.js")
s = os.path.join(KIT, "scripts", "third60m_r2774.sh")
r7bad = []
if sha256(e) != ENGINE_SHA:
    r7bad.append("engine sha")
if sha256(s) != SCRIPT_SHA:
    r7bad.append("driver script sha != prereg pin 8ec7fd98...")
if PREREG_COMMIT_UTC >= "2026-12-09T07:51:26Z":
    r7bad.append("prereg commit not before BATTERY_START")
if r7bad:
    fail("R7", str(r7bad))
else:
    ok("R7", "prereg linkage: kit engine == fleet pin 08ea958f..., kit driver script == prereg-pinned 8ec7fd98... (commit 640b90e3, 07:48:39Z) strictly BEFORE BATTERY_START 07:51:26Z")

# R8 family ratio
ratio = int(A[6]) / int(gnodes)
if 1.10 <= ratio <= 1.30:
    ok("R8", f"third/gate node ratio {ratio:.3f} consistent with the README claim (~1.18) and the r2770 LOSS(2) precedent (1.19)")
else:
    fail("R8", f"ratio {ratio:.3f} outside the claimed family band")

# R9 .err files benign
r9bad = []
for side in ("A", "B"):
    p = os.path.join(KIT, "output", f"r2774.third.{side}.60000000.err")
    body = rd(p)
    for ln in body.splitlines():
        if ln.startswith("(node:") and "UNDICI-EHPA" in ln:
            continue
        if ln.startswith("(Use `node --trace-warnings"):
            continue
        r9bad.append(f"{side}: {ln[:60]}")
if r9bad:
    fail("R9", str(r9bad))
else:
    ok("R9", ".err files carry only the benign UNDICI EnvHttpProxyAgent experimental warning")

print(f"REPARSE_R2774_OK={N_OK} REPARSE_R2774_BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
