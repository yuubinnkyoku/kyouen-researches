#!/usr/bin/env python3
"""From-scratch verifier for the r2802 indef-100M battery closure
(two-impl WIN(1) @100M). Reads only primary on-disk raws; does not
reuse the battery script's own logic. One PASS/FAIL line per check.
"""
import hashlib, sys

BAT = "/home/user/knowledge/kyouen-research/_n11-r2802-indef100m-battery-20261208"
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

# V1: k18cal gate 2 passes node-exact, pinned values
c1, c2 = replay_fields(f"{BAT}/output/k18cal.pp1.out"), replay_fields(f"{BAT}/output/k18cal.pp2.out")
check("V1-k18cal-gate", c1 == c2 == ["88","0","15000000","2","2794769"], ",".join(c1 or []))
# V2: k18cal third pinned prefix
t = open(f"{BAT}/output/k18cal.third.txt").read().strip()
check("V2-k18cal-third", t.startswith("third,k18cal,5,88,88,2,3206199,1825665"), t[:40])
# V3: gate 4/4 node-exact WIN(1) @100M, decisive (nodes < cap)
gf = [replay_fields(f"{BAT}/output/r2802.100000000.pp{i}.out") for i in (1,2,3,4)]
check("V3-gate-4of4-node-exact", all(g == ["96","0","100000000","1","48747560"] for g in gf), ",".join(gf[0]))
check("V4-gate-done-marker", open(f"{BAT}/output/r2802.done").read().strip() == "96,0,100000000,1,48747560")
# V5/V6: third A/B node-identical, WIN(1), clean, decisive
ta = open(f"{BAT}/output/r2802.third.A.100000000").read().strip().split(",")
tb = open(f"{BAT}/output/r2802.third.B.100000000").read().strip().split(",")
check("V5-third-A-win1-clean-decisive",
      ta[5] == "1" and ta[6] == "58565986" and int(ta[6]) < 100000000 and ta[11] == "clean",
      f"result={ta[5]} nodes={ta[6]} second={ta[7]} status={ta[11]}")
check("V6-third-AB-node-identical", ta[0:8] + ta[9:] == tb[0:8] + tb[9:], f"A wall={ta[8]} B wall={tb[8]} (excluded)")
# V7: third.done marker
check("V7-third-done-marker", open(f"{BAT}/output/r2802.third.done").read().strip() == "1 58565986 100000000 pair-identical")
# V8: 2-generation log sequence with env-death boundary
log = open(f"{BAT}/output/battery100m_r2802.log").read()
seq = [("BATTERY100M_R2802_START", "03:18:49"), ("k18cal OK", "03:19:38"),
       ("START r2802 gate 100M", "03:19:38"), ("r2802 100M 4/4 node-exact", "03:36:28"),
       ("START r2802 third pair 100M", "03:36:28"), ("BATTERY100M_R2802_START", "04:18:14"),
       ("START r2802 third pair 100M", "04:18:15"), ("r2802 third pair node-identical", "04:30:31"),
       ("BATTERY100M_R2802_ALL_COMPLETE", "04:30:31")]
check("V8-log-2generation-sequence", all(s in log for s, _ in seq),
      "gen1 03:18:49 gate-done 03:36:28 died-mid-A; gen2 04:18:14 third-only complete 04:30:31")
# V9: pins
check("V9-pins", sha(f"{BAT}/bin/host_bin").startswith("36542394eb3f7ab0")
      and sha(f"{BAT}/third/third_impl.js").startswith("08ea958ff59c3234")
      and sha(f"{BAT}/input/r2802.input.csv").startswith("d70442c390aeb748")
      and sha(f"{BAT}/input/k18.input.csv").startswith("40a6aa78aa4eb769"))
# V10: worklist key match
wl = None
for line in open(WL):
    f = line.strip().split(",")
    if f[0] == "2802": wl = f
check("V10-worklist-key", wl is not None and wl[2:5] == ["1154047404513689603","64","96"], f"lo:hi:legal={wl[2]}:{wl[3]}:{wl[4]}")
# V11: input byte-identical to 15601 lane copy
check("V11-input-byte-identical-lane", sha(f"{BAT}/input/r2802.input.csv") == sha(f"{LANE}/input/r2802.input.csv"))
# V12: lane 30M full-INDET history consistent with escalation
ld = open(f"{LANE}/output/r2802.done").read().split()
ltd = open(f"{LANE}/output/r2802.third.done").read().split()
check("V12-lane-30m-full-indet-history", ld == ["0","30000000","30000000","indef"] and ltd[:3] == ["0","30000001","30000000"],
      "gate " + " ".join(ld) + " / third " + " ".join(ltd))

print(f"SUMMARY ok={ok} bad={bad}")
sys.exit(1 if bad else 0)
