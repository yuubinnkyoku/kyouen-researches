#!/usr/bin/env python3
"""check-r5853-dup.py -- machine check of the r5853==r5964 dup-key
reproduction against the reverse prereg 41902921 (published
2026-12-09 ~11:16Z, BEFORE the 14165 driver reached r5853; the driver
was at r5840 at publication time). Published BEFORE the row is
measured (script-first policy).

Run AFTER the 14165 lane has measured r5853 (r5853.done exists).
Exit 0 iff CHECK_R5853_BAD == 0.

Checks (all from primary lane raws on the knowledge mount):
  C1  r5853.done == "2 28217209 30000000" byte-exact
      (gate LOSS(2) @28,217,209 @30M, first measured by r5964 at
      11:09:08Z)
  C2  r5853 gate 30M 4/4 node-exact: fields 4-8
      "104,0,30000000,2,28217209" on all four passes, key/legal agree
  C3  r5853 gate 15M 4/4 INDET: fields 4-8 "104,0,15000000,0,15000000"
  C4  r5853 third A 15M/30M node-identical to r5964's on fields
      1,3-8,10- (row label field 2 excluded: 5853 vs 5964; wall field
      9 excluded): runlimit:cap, visited 7,536,422 / 14,942,236,
      ttOverwrites 10,805,688 / 25,805,688, quads=95670, memoPower=22
  C5  r5853.third.done == "0 30000001 30000000 indef"; no third B
      files in-lane (A never decisive in-lane)
  C6  worklist: r5853 (14165) and r5964 (14170) are the key's only two
      rows (pinned worklist sha 202992f5...)

On PASS: both rows carry the same two-impl-open state on key
1152921504606847008:68719542274; combined with the r5964 third-60M
battery (prereg a3f1dac6), a decisive pair closes the key's third
side for both rows. On any FAIL: machine-detectable engine/cache
anomaly, report as-is, do not silently re-run.
11x11 UNKNOWN; verdicts NOT consumed; WIN/LOSS adjudication
chain-owner only.
"""
import glob
import hashlib
import os
import sys

KJ = "/home/user/knowledge/kyouen-research"
L176 = os.path.join(KJ, "_n11-176th-class14165-lane")
L178 = os.path.join(KJ, "_n11-178th-class14170-lane")
WL = os.path.join(L178, "input", "probe-worklist.csv")
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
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


def rd(p):
    with open(p, "r", errors="replace") as f:
        return f.read()


def replay_fields(lane, row, cap):
    out = []
    for pp in (1, 2, 3, 4):
        fn = os.path.join(lane, "output", f"r{row}.{cap}.pp{pp}.out")
        reps = [ln for ln in rd(fn).splitlines() if ln.startswith("replay,")]
        if len(reps) != 1:
            return None
        out.append(reps[0].split(","))
    return out


done = os.path.join(L176, "output", "r5853.done")
if not os.path.exists(done):
    print("r5853 not yet measured by the 14165 lane (r5853.done absent); run again after the driver reaches the row")
    sys.exit(2)

# C1
d = rd(done).strip()
if d == "2 28217209 30000000":
    ok("C1", "r5853.done = 2 28217209 30000000 (byte-exact reproduction of r5964's gate LOSS(2) @28,217,209 @30M)")
else:
    fail("C1", f"r5853.done {d!r} != '2 28217209 30000000'")

# C2
r30 = replay_fields(L176, "5853", "30000000")
if r30 is None:
    fail("C2", "gate 30M raws incomplete (not 1 replay line per pass)")
else:
    bad = []
    for i, f in enumerate(r30, 1):
        if ",".join(f[3:8]) != "104,0,30000000,2,28217209":
            bad.append(f"pp{i}: {f[3:8]}")
        if f[9] != "1152921504606847008" or f[10] != "68719542274" or f[3] != "104":
            bad.append(f"pp{i}: facts {f[9]}:{f[10]}/{f[3]}")
    if bad:
        fail("C2", str(bad))
    else:
        ok("C2", "gate 30M 4/4 node-exact, fields 4-8 = 104,0,30000000,2,28217209, key/legal agree")

# C3
r15 = replay_fields(L176, "5853", "15000000")
if r15 is None:
    fail("C3", "gate 15M raws incomplete")
else:
    bad = [f"pp{i}: {f[3:8]}" for i, f in enumerate(r15, 1) if ",".join(f[3:8]) != "104,0,15000000,0,15000000"]
    if bad:
        fail("C3", str(bad))
    else:
        ok("C3", "gate 15M 4/4 INDET (104,0,15000000,0,15000000), matching r5964's escalation")

# C4 third A pair vs r5964
c4bad = []
for cap, visited, tto in (("15000000", "7536422", "10805688"), ("30000000", "14942236", "25805688")):
    a58 = rd(os.path.join(L176, "output", f"r5853.third.A.{cap}")).strip().split(",")
    a59 = rd(os.path.join(L178, "output", f"r5964.third.A.{cap}")).strip().split(",")
    f58 = [a58[0]] + a58[2:8] + a58[9:]
    f59 = [a59[0]] + a59[2:8] + a59[9:]
    if f58 != f59:
        c4bad.append(f"@{cap}: field mismatch\n  5853 {f58}\n  5964 {f59}")
    if a58[5] != "0" or a58[11] != "runlimit:cap" or a58[6] != str(int(cap) + 1) or a58[7] != visited:
        c4bad.append(f"@{cap}: 5853 semantics {a58[5]}/{a58[6]}/{a58[7]}/{a58[11]}")
    if f"ttOverwrites={tto}" not in ",".join(a58) or "quads=95670" not in ",".join(a58):
        c4bad.append(f"@{cap}: 5853 ttOverwrites/quads mismatch")
if c4bad:
    fail("C4", str(c4bad))
else:
    ok("C4", "third A 15M/30M node-identical to r5964's on fields 1,3-8,10- (row label + wall excluded): runlimit:cap, visited 7,536,422/14,942,236, ttOverwrites 10,805,688/25,805,688")

# C5
td = rd(os.path.join(L176, "output", "r5853.third.done")).split()
bfiles = glob.glob(os.path.join(L176, "output", "r5853.third.B.*"))
if td == ["0", "30000001", "30000000", "indef"] and not bfiles:
    ok("C5", "r5853.third.done = 0 30000001 30000000 indef; no third B files (A never decisive in-lane), matching r5964")
else:
    fail("C5", f"third.done {td}, B files {bfiles}")

# C6
if hashlib.sha256(open(WL, "rb").read()).hexdigest() != WL_SHA:
    fail("C6", "worklist sha mismatch")
else:
    partners = []
    for ln in rd(WL).splitlines():
        f = ln.split(",")
        if len(f) >= 6 and f[2] == "1152921504606847008" and f[3] == "68719542274":
            partners.append((f[0], f[5]))
    if partners == [("5853", "14165"), ("5964", "14170")]:
        ok("C6", "key's only two worklist rows: r5853 (14165) + r5964 (14170)")
    else:
        fail("C6", f"unexpected partners {partners}")

print(f"CHECK_R5853_OK={N_OK} CHECK_R5853_BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
