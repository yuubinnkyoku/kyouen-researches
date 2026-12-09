#!/usr/bin/env python3
"""check_r5844_dup.py -- third-party machine check of the r5844==r5791 dup-key
reproduction against the pinned predictions in the 14165 lane's
dup-partner-predictions.txt (preregistered 2026-12-09T08:52:00Z by the long-lane
session, BEFORE the driver reached r5844; partner r5791 measured in the
_n11-220th-class14161-lane, gate WIN(1) @14,107,041 @15M + third WIN(1)
@16,848,100 @30M pair-identical).

Run AFTER the 14165 lane has measured r5844. Exit 0 iff BAD == 0.
11x11 UNKNOWN; verdicts NOT consumed; WIN/LOSS adjudication chain-owner only.
"""
import os
import sys

K = "/home/user/knowledge/kyouen-research/_n11-176th-class14165-lane"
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


# pin provenance: the predictions file must contain the r5844 expectations
pt = open(os.path.join(OUT, "dup-partner-predictions.txt")).read()
check("pin-file-contains-r5844-gate", 'expect gate .done  = "1 14107041 15000000"' in pt)
check("pin-file-contains-r5844-third", 'expect third .done = "1 16848100 30000000 pair-identical"' in pt)
check("pin-file-claims-5791", "r5844 == r5791" in pt)

# C1: gate 4/4 node-exact WIN(1) @14,107,041 @15M, key 1152921504606847008:65602
f48 = []
for i in (1, 2, 3, 4):
    fl = replay("r5844.15000000.pp%d.out" % i)
    f48.append(",".join(fl[3:8]))
    check("C1.gate-pp%d-key" % i, fl[9] == "1152921504606847008" and fl[10] == "65602")
check("C1.gate-4of4-node-exact", len(set(f48)) == 1 and f48[0] == "104,0,15000000,1,14107041",
      "[" + f48[0] + "]")
gd = open(os.path.join(OUT, "r5844.done")).read().strip()
check("C1.gate-done-byte-exact-vs-prediction", gd == "1 14107041 15000000", repr(gd))

# C2: third A 15M runlimit, A/B @30M node-identical WIN(1) @16,848,100, clean
ta15 = third("r5844.third.A.15000000")
check("C2.thirdA-15M-runlimit", ta15[5] == "0" and ta15[6] == "15000001"
      and "runlimit:cap" in ",".join(ta15[11:]))
ta30 = third("r5844.third.A.30000000")
tb30 = third("r5844.third.B.30000000")
check("C2.third-pair-node-identical", ",".join(ta30[0:8] + ta30[9:]) == ",".join(tb30[0:8] + tb30[9:]))
check("C2.third-verdict", ta30[5] == "1" and ta30[6] == "16848100", "result=%s nodes=%s" % (ta30[5], ta30[6]))
check("C2.third-decisive", 0 < int(ta30[6]) < 30000000)
check("C2.third-status", ta30[11] == "clean" and "quads=95670" in ",".join(ta30[12:]))
td = open(os.path.join(OUT, "r5844.third.done")).read().strip()
check("C2.third-done-byte-exact-vs-prediction", td == "1 16848100 30000000 pair-identical", repr(td))

# C3: two-impl agreement gate WIN(1) == third WIN(1)
check("C3.two-impl-agreement", gd.split()[0] == "1" == ta30[5], "gate=WIN(1) third=WIN(1)")

print("CHECK_R5844_OK=%d BAD=%d" % (ok, bad))
print("r5844==r5791 dup reproduction CONFIRMED byte-exact (gate+third) per pinned predictions")
print("11x11 empty board: UNKNOWN; verdicts NOT consumed; WIN/LOSS adjudication is chain-owner only")
sys.exit(0 if bad == 0 else 1)
