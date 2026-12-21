#!/usr/bin/env python3
"""supplement_f_r649_r5954.py -- upgrade the dup group r649(14103) ==
r5954(14170) from GATE to GATE+1THIRD, from primary raws on both lane
mounts. Supplement E (0fee1943, 07:55Z) verified this group at gate
level and deferred the third upgrade because the 14170 owner driver
had not yet written r5954's third raws ("third raws pending on owner
lane"). The 14170 owner's interim closures #3 (81bb3866, 07:40Z)
closed r5954 with a third pair; this script verifies those third
raws now exist and re-derives the full group verification
independently. Exit 0 iff SUPPF_BAD == 0.

  F1  worklist identity: rows 649 (class 14103) and 5954 (class 14170)
      share key 1154047404513689632:68719476738, legal 94, s5_index
      482598, on the pinned probe-worklist (fleet pin 202992f5...)
  F2  gate .done equality: both sides "1 4207891 15000000"
  F3  gate 4/4 node-exact both sides (replay fields 3-7,9,10; wall
      field 8 excluded), independent lane drivers
  F4  third .done on the 14170 side: "1 4916116 15000000
      pair-identical"
  F5  third A/B raws node-identical on fields 1-8,10- (walls
      29.56/30.03 excluded), clean, WIN(1), nodes 4,916,116 < 15M cap,
      key/legal/quads/tt/memo re-parsed
  F6  two-impl agreement on the 14170 side: gate WIN(1) == third WIN(1)
  F7  the 143rd gate lane carries no r649 third raws (gate-only pin,
      no third obligation on the 14103 side)
"""
import hashlib
import os
import sys

K = "/home/user/knowledge/kyouen-research"
WL = os.path.join(K, "_n11-179th-class8583-lane", "input", "probe-worklist.csv")
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
GATE14103 = os.path.join(K, "_n11-143rd-gate-lane", "output")
LANE14170 = os.path.join(K, "_n11-178th-class14170-lane", "output")
KEY_HI = "1154047404513689632"
KEY_LO = "68719476738"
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
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def rd(p):
    return open(p, "r", errors="replace").read()


# F1 worklist identity
if sha(WL) != WL_SHA:
    fail("F1", "worklist sha mismatch")
else:
    rows = {}
    for ln in rd(WL).splitlines():
        f = ln.split(",")
        if f and f[0] in ("649", "5954"):
            rows[f[0]] = f
    f1bad = []
    if set(rows) != {"649", "5954"}:
        f1bad.append(f"rows found {sorted(rows)}")
    else:
        if rows["649"][2] != KEY_HI or rows["649"][3] != KEY_LO or rows["5954"][2] != KEY_HI or rows["5954"][3] != KEY_LO:
            f1bad.append("key")
        if rows["649"][4] != "94" or rows["5954"][4] != "94":
            f1bad.append("legal")
        if rows["649"][1] != rows["5954"][1]:
            f1bad.append(f"s5_index {rows['649'][1]} vs {rows['5954'][1]}")
        if rows["649"][5] != "14103" or rows["5954"][5] != "14170":
            f1bad.append("serving class")
    if f1bad:
        fail("F1", str(f1bad))
    else:
        ok("F1", "rows 649 (14103) and 5954 (14170) share key 1154047404513689632:68719476738, legal 94, s5_index 482598 on the pinned worklist")

# F2 gate .done equality
d649 = rd(os.path.join(GATE14103, "r649.done")).split()
d5954 = rd(os.path.join(LANE14170, "r5954.done")).split()
if d649 == d5954 == ["1", "4207891", "15000000"]:
    ok("F2", "gate .done both sides '1 4207891 15000000' (WIN(1) @ 4,207,891 @ 15M)")
else:
    fail("F2", f"{d649} vs {d5954}")

# F3 gate 4/4 node-exact both sides
def gate_replays(outdir, row, cap):
    reps = []
    for pp in (1, 2, 3, 4):
        p = os.path.join(outdir, f"r{row}.{cap}.pp{pp}.out")
        lines = [ln for ln in rd(p).splitlines() if ln.startswith("replay,")]
        if len(lines) != 1:
            return None
        f = lines[0].split(",")
        # fields: 0 tag,1 ?,2 stones,3 legal,4 is_or,5 budget,6 result,7 nodes,8 wall,9 hi,10 lo
        reps.append((f[3], f[4], f[5], f[6], f[7], f[9], f[10]))
    return reps

g649 = gate_replays(GATE14103, 649, d649[2])
g5954 = gate_replays(LANE14170, 5954, d5954[2])
if g649 is None or g5954 is None:
    fail("F3", "replay line count != 1 on a pass")
elif len(set(g649)) == 1 and len(set(g5954)) == 1 and g649 == g5954:
    ok("F3", f"gate 4/4 node-exact both sides and across drivers: result={g649[0][3]} nodes={g649[0][4]} cap={d649[2]} (wall field excluded)")
else:
    fail("F3", f"gate mismatch {g649} vs {g5954}")

# F4 third .done on the 14170 side
t5954 = rd(os.path.join(LANE14170, "r5954.third.done")).split()
if t5954 == ["1", "4916116", "15000000", "pair-identical"]:
    ok("F4", "third .done on 14170 side: '1 4916116 15000000 pair-identical' (WIN(1) @ 4,916,116 @ 15M)")
else:
    fail("F4", str(t5954))

# F5 third A/B raws
A = rd(os.path.join(LANE14170, "r5954.third.A.15000000")).strip().split(",")
B = rd(os.path.join(LANE14170, "r5954.third.B.15000000")).strip().split(",")
f5bad = []
if A[0] != "third" or A[1] != "5954" or B[1] != "5954":
    f5bad.append("tag/row")
if A[5] != "1" or B[5] != "1":
    f5bad.append(f"result A={A[5]} B={B[5]}")
if A[6] != "4916116" or B[6] != "4916116":
    f5bad.append(f"nodes A={A[6]} B={B[6]}")
if int(A[6]) >= 15000000:
    f5bad.append("nodes >= cap")
if A[7] != "2583636" or B[7] != "2583636":
    f5bad.append("second")
if A[11] != "clean" or B[11] != "clean":
    f5bad.append(f"status A={A[11]} B={B[11]}")
if A[9] != KEY_HI or A[10] != KEY_LO or B[9] != KEY_HI or B[10] != KEY_LO:
    f5bad.append("key")
if A[3] != "94" or A[4] != "94":
    f5bad.append("legal")
if A[12] != "quads=95670" or A[13] != "ttOverwrites=855002" or A[14] != "memoPower=22":
    f5bad.append(f"tail {A[12:]}")
if A[0:8] + A[9:] != B[0:8] + B[9:]:
    f5bad.append("A/B node-identity broken on fields 1-8,10-")
if f5bad:
    fail("F5", str(f5bad))
else:
    ok("F5", "third A/B node-identical fields 1-8,10- (walls 29.56/30.03 excluded), WIN(1) @ 4,916,116 @ 15M clean, key/legal/quads/tt/memo re-parsed")

# F6 two-impl agreement on the 14170 side
if d5954[0] == A[5] == "1":
    ok("F6", "two-impl agreement on the 14170 side: gate WIN(1) == third WIN(1)")
else:
    fail("F6", f"gate {d5954[0]} vs third {A[5]}")

# F7 no third raws for r649 in the 143rd gate lane (gate-only pin)
thirds = [fn for fn in os.listdir(GATE14103) if fn.startswith("r649.third")]
if thirds:
    fail("F7", f"unexpected r649 third raws in the 143rd gate lane: {thirds}")
else:
    ok("F7", "143rd gate lane carries no r649 third raws (gate-only pin; no third obligation on the 14103 side)")

print(f"SUPPF_OK={N_OK} SUPPF_BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
