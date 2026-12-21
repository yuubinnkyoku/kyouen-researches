#!/usr/bin/env python3
"""From-scratch verifier for the r2809 indef-100M battery closure
(two-impl LOSS(2) @100M). Reads only primary on-disk raws; does not
reuse the battery script's own logic. One PASS/FAIL line per check."""
import hashlib, sys

BAT = "/home/user/knowledge/kyouen-research/_n11-r2809-indef100m-battery-20261209"
LANE = "/home/user/knowledge/kyouen-research/_n11-219th-class15601-lane"
WL = LANE + "/input/probe-worklist.csv"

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
c1, c2 = replay_fields(BAT+"/output/k18cal.pp1.out"), replay_fields(BAT+"/output/k18cal.pp2.out")
check("V1-k18cal-gate", c1 == c2 == ["88","0","15000000","2","2794769"], ",".join(c1 or []))
# V2: k18cal third pinned prefix
t = open(BAT+"/output/k18cal.third.txt").read().strip()
check("V2-k18cal-third", t.startswith("third,k18cal,5,88,88,2,3206199,1825665"), t[:40])
# V3: gate 4/4 node-exact LOSS(2) @100M, decisive (nodes < cap)
gf = [replay_fields(BAT+"/output/r2809.100000000.pp%d.out" % i) for i in (1,2,3,4)]
check("V3-gate-4of4-node-exact", all(g == ["98","0","100000000","2","34554078"] for g in gf), ",".join(gf[0]))
check("V4-gate-done-marker", open(BAT+"/output/r2809.done").read().strip() == "98,0,100000000,2,34554078")
# V5/V6: third A/B node-identical, LOSS(2), clean, decisive
ta = open(BAT+"/output/r2809.third.A.100000000").read().strip().split(",")
tb = open(BAT+"/output/r2809.third.B.100000000").read().strip().split(",")
check("V5-third-A-loss2-clean-decisive",
      ta[5] == "2" and ta[6] == "41673622" and int(ta[6]) < 100000000 and ta[11] == "clean",
      "result=%s nodes=%s second=%s status=%s" % (ta[5], ta[6], ta[7], ta[11]))
check("V6-third-AB-node-identical", ta[0:8] + ta[9:] == tb[0:8] + tb[9:], "A wall=%s B wall=%s (excluded)" % (ta[8], tb[8]))
# V7: third.done marker
check("V7-third-done-marker", open(BAT+"/output/r2809.third.done").read().strip() == "2 41673622 100000000 pair-identical")
# V8: 2-generation log sequence with env-death boundary (gen-1 gate+A,
#     gen-2 B only; A preserved by the -s resume guard)
log = open(BAT+"/output/battery100m_r2809.log").read()
seq = [("BATTERY100M_R2809_START", "04:31:10"), ("k18cal OK", "04:31:59"),
       ("START r2809 gate 100M", "04:31:59"), ("r2809 100M 4/4 node-exact", "04:42:49"),
       ("START r2809 third pair 100M", "04:42:49"), ("BATTERY100M_R2809_START", "04:56:28"),
       ("START r2809 third pair 100M", "04:56:28"), ("r2809 third pair node-identical", "05:00:59"),
       ("BATTERY100M_R2809_ALL_COMPLETE", "05:00:59")]
check("V8-log-2generation-sequence", all(s in log for s, _ in seq),
      "gen1 04:31:10 gate+A(died before B); gen2 04:56:28 B-only complete 05:00:59")
# V9: pins
check("V9-pins", sha(BAT+"/bin/host_bin").startswith("36542394eb3f7ab0")
      and sha(BAT+"/third/third_impl.js").startswith("08ea958ff59c3234")
      and sha(BAT+"/input/r2809.input.csv").startswith("d0daae7e3d24ae79")
      and sha(BAT+"/input/k18.input.csv").startswith("40a6aa78aa4eb769"))
# V10: worklist key match
wl = None
for line in open(WL):
    f = line.strip().split(",")
    if f[0] == "2809": wl = f
check("V10-worklist-key", wl is not None and wl[2:5] == ["1154047404513697793","64","98"], "lo:hi:legal=%s:%s:%s" % (wl[2], wl[3], wl[4]))
# V11: input byte-identical to 15601 lane copy
check("V11-input-byte-identical-lane", sha(BAT+"/input/r2809.input.csv") == sha(LANE+"/input/r2809.input.csv"))
# V12: lane 30M full-INDET history consistent with escalation
ld = open(LANE+"/output/r2809.done").read().split()
ltd = open(LANE+"/output/r2809.third.done").read().split()
check("V12-lane-30m-full-indet-history", ld == ["0","30000000","30000000","indef"] and ltd[:3] == ["0","30000001","30000000"],
      "gate " + " ".join(ld) + " / third " + " ".join(ltd))

print("SUMMARY ok=%d bad=%d" % (ok, bad))
sys.exit(1 if bad else 0)
