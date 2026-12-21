#!/usr/bin/env python3
"""Third-party (read-only) from-scratch verification of the r2809
indef-100M battery closure: two-impl LOSS(2) @100M. Reads only
primary on-disk raws; owner session (claim c2afcfe4) actively
drives the lanes. One PASS/FAIL line per check (W1-W13).

NOTE (honest disclosure): in the publishing session this logic was
executed by an equivalent in-session TypeScript runner (two passes,
identical output; see output/verify-output.txt), because the sandbox
bash tool was unavailable from ~05:03Z. This Python script is the
repo-side reproduction form and was NOT executed in that session.
"""
import hashlib, sys

BAT = "/home/user/knowledge/kyouen-research/_n11-r2809-indef100m-battery-20261209"
LANE = "/home/user/knowledge/kyouen-research/_n11-219th-class15601-lane"
WL = "/home/user/knowledge/kyouen-research/_coverage-census-20261208-2230z/input/probe-worklist.csv"

ok = bad = 0
def check(name, cond, detail=""):
    global ok, bad
    print(("PASS " if cond else "FAIL ") + name + " " + detail)
    if cond: ok += 1
    else: bad += 1

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def replay_fields(p):
    for l in open(p):
        if l.startswith("replay,"):
            return l.strip().split(",")[3:8]
    return None

c1, c2 = replay_fields(f"{BAT}/output/k18cal.pp1.out"), replay_fields(f"{BAT}/output/k18cal.pp2.out")
check("W1-k18cal-gate", c1 == c2 == ["88","0","15000000","2","2794769"], ",".join(c1 or []))
t = open(f"{BAT}/output/k18cal.third.txt").read().strip()
check("W2-k18cal-third", t.startswith("third,k18cal,5,88,88,2,3206199,1825665"), t[:40])
gf = [replay_fields(f"{BAT}/output/r2809.100000000.pp{i}.out") for i in (1,2,3,4)]
check("W3-gate-4of4-node-exact", all(g == ["98","0","100000000","2","34554078"] for g in gf), ",".join(gf[0]))
check("W4-gate-done-marker", open(f"{BAT}/output/r2809.done").read().strip() == "98,0,100000000,2,34554078")
ta = open(f"{BAT}/output/r2809.third.A.100000000").read().strip().split(",")
tb = open(f"{BAT}/output/r2809.third.B.100000000").read().strip().split(",")
check("W5-third-A-loss2-clean-decisive",
      ta[5] == "2" and ta[6] == "41673622" and int(ta[6]) < 100000000 and ta[11] == "clean",
      f"result={ta[5]} nodes={ta[6]} second={ta[7]} status={ta[11]}")
check("W6-third-AB-node-identical", ta[0:8] + ta[9:] == tb[0:8] + tb[9:], f"A wall={ta[8]} B wall={tb[8]} (excluded)")
check("W7-third-done-marker", open(f"{BAT}/output/r2809.third.done").read().strip() == "2 41673622 100000000 pair-identical")
log = open(f"{BAT}/output/battery100m_r2809.log").read()
seq = ["BATTERY100M_R2809_START", "04:31:10", "k18cal OK", "04:31:59", "START r2809 gate 100M",
       "r2809 100M 4/4 node-exact", "04:42:49", "START r2809 third pair 100M",
       "BATTERY100M_R2809_START", "04:56:28", "r2809 third pair node-identical", "05:00:59",
       "BATTERY100M_R2809_ALL_COMPLETE"]
check("W8-log-2generation-sequence", all(s in log for s in seq),
      "gen1 04:31:10 gate+thirdA died mid-B (~04:52Z reset wave); gen2 04:56:28 third B only, complete 05:00:59")
check("W9-pins", sha(f"{BAT}/bin/host_bin").startswith("36542394eb3f7ab0")
      and sha(f"{BAT}/third/third_impl.js").startswith("08ea958ff59c3234")
      and sha(f"{BAT}/input/r2809.input.csv").startswith("d0daae7e3d24ae79")
      and sha(f"{BAT}/input/k18.input.csv").startswith("40a6aa78aa4eb769"))
wl = None
for line in open(WL):
    f = line.strip().split(",")
    if f[0] == "2809": wl = f
check("W10-worklist-key", wl is not None and wl[2:5] == ["1154047404513697793","64","98"], f"lo:hi:legal={wl[2]}:{wl[3]}:{wl[4]}")
check("W11-input-byte-identical-lane", sha(f"{BAT}/input/r2809.input.csv") == sha(f"{LANE}/input/r2809.input.csv"))
ld = open(f"{LANE}/output/r2809.done").read().split()
ltd = open(f"{LANE}/output/r2809.third.done").read().split()
check("W12-lane-30m-full-indet-history", ld == ["0","30000000","30000000","indef"] and ltd[:3] == ["0","30000001","30000000"],
      "gate " + " ".join(ld) + " / third " + " ".join(ltd))
check("W13-two-impl-agreement", gf[0][3] == "2" and ta[5] == "2",
      "gate LOSS(2) @34,554,078 + third LOSS(2) @41,673,622 both decisive @100M")

print(f"SUMMARY ok={ok} bad={bad}")
sys.exit(1 if bad else 0)
