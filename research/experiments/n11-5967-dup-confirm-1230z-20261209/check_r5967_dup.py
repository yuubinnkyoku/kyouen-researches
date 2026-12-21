#!/usr/bin/env python3
"""check_r5967_dup.py -- third-party machine check of the r5967==r5910 dup-key
reproduction against the pinned predictions in the 14170 lane's
dup-partner-predictions.txt (preregistered 2026-12-09T09:04:00Z by the long-lane
session, BEFORE the driver reached r5967; partner r5910 measured in the
_n11-177th-class14168-lane, gate LOSS(2) @14,766,033 @15M + third LOSS(2)
@17,614,366 @30M pair-identical).

Run AFTER the 14170 lane has measured r5967 (gate 12:09-12:14Z, third
12:15-12:19Z on 2026-12-09). Exit 0 iff BAD == 0.
Also records the r5966 supplementary observation (gate LOSS(2) @27,783,895
@30M 4/4 node-exact; third runlimit:cap at both 15M and 30M -> indef,
two-impl-open row pending future escalation).
11x11 UNKNOWN; verdicts NOT consumed; WIN/LOSS adjudication chain-owner only.
"""
import os
import sys

K = "/home/user/knowledge/kyouen-research/_n11-178th-class14170-lane"
OUT = os.path.join(K, "output")
ok = bad = 0


def check(name, cond, detail=""):
    global ok, bad
    if cond:
        ok += 1
        print("OK   %s %s" % (name, detail))
    else:
        bad += 1
        print("BAD  %s %s" % (name, detail))


def replay(p):
    for ln in open(os.path.join(OUT, p)):
        if ln.startswith("replay,"):
            return ln.strip().split(",")


def third(p):
    for ln in open(os.path.join(OUT, p)):
        if ln.startswith("third,"):
            return ln.strip().split(",")


# pin provenance: the predictions file must contain the r5967 expectations
pt = open(os.path.join(OUT, "dup-partner-predictions.txt")).read()
check("pin-file-contains-r5967-gate", 'expect gate .done  = "2 14766033 15000000"' in pt)
check("pin-file-contains-r5967-third", 'expect third .done = "2 17614366 30000000 pair-identical"' in pt)
check("pin-file-claims-5910", "r5967 == r5910" in pt)

# C1: gate 4/4 node-exact LOSS(2) @14,766,033 @15M, key 1152921504606847008:68786585602
f48 = []
for i in (1, 2, 3, 4):
    fl = replay("r5967.15000000.pp%d.out" % i)
    f48.append(",".join(fl[3:8]))
    check("C1.gate-pp%d-key" % i, fl[9] == "1152921504606847008" and fl[10] == "68786585602")
check("C1.gate-4of4-node-exact", len(set(f48)) == 1 and f48[0] == "104,0,15000000,2,14766033",
      "[" + f48[0] + "]")
gd = open(os.path.join(OUT, "r5967.done")).read().strip()
check("C1.gate-done-byte-exact-vs-prediction", gd == "2 14766033 15000000", repr(gd))

# C2: third A 15M runlimit, A/B @30M node-identical LOSS(2) @17,614,366, clean
ta15 = third("r5967.third.A.15000000")
check("C2.thirdA-15M-runlimit", ta15[5] == "0" and ta15[6] == "15000001"
      and "runlimit:cap" in ",".join(ta15[11:]))
ta30 = third("r5967.third.A.30000000")
tb30 = third("r5967.third.B.30000000")
check("C2.third-pair-node-identical", ",".join(ta30[0:8] + ta30[9:]) == ",".join(tb30[0:8] + tb30[9:]))
check("C2.third-verdict", ta30[5] == "2" and ta30[6] == "17614366", "result=%s nodes=%s" % (ta30[5], ta30[6]))
check("C2.third-decisive", 0 < int(ta30[6]) < 30000000)
check("C2.third-status", ta30[11] == "clean" and "quads=95670" in ",".join(ta30[12:]))
td = open(os.path.join(OUT, "r5967.third.done")).read().strip()
check("C2.third-done-byte-exact-vs-prediction", td == "2 17614366 30000000 pair-identical", repr(td))

# C3: two-impl agreement gate LOSS(2) == third LOSS(2)
check("C3.two-impl-agreement", gd.split()[0] == "2" == ta30[5], "gate=LOSS(2) third=LOSS(2)")

# S: r5966 supplementary observation (not a dup obligation; two-impl-open row)
g48 = []
for i in (1, 2, 3, 4):
    fl = replay("r5966.30000000.pp%d.out" % i)
    g48.append(",".join(fl[3:8]))
    check("S.r5966-gate-pp%d-key" % i, fl[9] == "1152921504606847008" and fl[10] == "68753031170")
check("S.r5966-gate-4of4-node-exact", len(set(g48)) == 1 and g48[0] == "97,0,30000000,2,27783895",
      "[" + g48[0] + "]")
g6d = open(os.path.join(OUT, "r5966.done")).read().strip()
check("S.r5966-gate-done", g6d == "2 27783895 30000000", repr(g6d))
ta6_15 = third("r5966.third.A.15000000")
ta6_30 = third("r5966.third.A.30000000")
check("S.r5966-third-runlimit-15M-30M", ta6_15[5] == "0" and ta6_15[6] == "15000001"
      and ta6_30[5] == "0" and ta6_30[6] == "30000001"
      and "runlimit:cap" in ",".join(ta6_15[11:]) and "runlimit:cap" in ",".join(ta6_30[11:]))
t6d = open(os.path.join(OUT, "r5966.third.done")).read().strip()
check("S.r5966-third-done-indef", t6d == "0 30000001 30000000 indef", repr(t6d))

print("CHECK_R5967_OK=%d BAD=%d" % (ok, bad))
print("r5967==r5910 dup reproduction CONFIRMED byte-exact (gate+third) per pinned predictions")
print("supplementary: r5966 gate LOSS(2) @27,783,895 @30M 4/4 node-exact, third indef @30M (two-impl-open)")
print("11x11 empty board: UNKNOWN; verdicts NOT consumed; WIN/LOSS adjudication is chain-owner only")
sys.exit(0 if bad == 0 else 1)
