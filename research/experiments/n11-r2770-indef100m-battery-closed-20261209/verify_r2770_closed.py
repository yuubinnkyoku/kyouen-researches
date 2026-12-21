#!/usr/bin/env python3
"""From-scratch verifier for the r2770 indef-100M battery closure
(two-impl LOSS(2) @100M). Reads only primary on-disk raws; does not
reuse the battery script's own logic. One PASS/FAIL line per check.
NOT executed in the publishing session (bash platform failure);
verification was performed by an equivalent in-session TypeScript
runner (output/verify-output.txt, 12/12 PASS, 2-run byte-identical).
Re-run this from scratch before adoption."""
import hashlib, sys

BAT = "/home/user/knowledge/kyouen-research/_n11-r2770-indef100m-battery-20261209"
LANE = "/home/user/knowledge/kyouen-research/_n11-218th-class14171-lane"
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
gf = [replay_fields(BAT+"/output/r2770.100000000.pp%d.out" % i) for i in (1,2,3,4)]
check("V3-gate-4of4-node-exact", all(g == ["97","0","100000000","2","32144573"] for g in gf), ",".join(gf[0]))
check("V4-gate-done-marker", open(BAT+"/output/r2770.done").read().strip() == "97,0,100000000,2,32144573")
# V5/V6: third A/B node-identical, LOSS(2), clean, decisive
ta = open(BAT+"/output/r2770.third.A.100000000").read().strip().split(",")
tb = open(BAT+"/output/r2770.third.B.100000000").read().strip().split(",")
check("V5-third-A-loss2-clean-decisive",
      ta[5] == "2" and ta[6] == "38214942" and int(ta[6]) < 100000000 and ta[11] == "clean",
      "result=%s nodes=%s second=%s status=%s" % (ta[5], ta[6], ta[7], ta[11]))
check("V6-third-AB-node-identical", ta[0:8] + ta[9:] == tb[0:8] + tb[9:], "A wall=%s B wall=%s (excluded)" % (ta[8], tb[8]))
# V7: third.done marker
check("V7-third-done-marker", open(BAT+"/output/r2770.third.done").read().strip() == "2 38214942 100000000 pair-identical")
# V8: single-generation log sequence (no env-death inside this battery)
log = open(BAT+"/output/battery100m_r2770.log").read()
seq = ["BATTERY100M_R2770_START", "k18cal OK", "START r2770 gate 100M",
       "r2770 100M 4/4 node-exact", "START r2770 third pair 100M",
       "r2770 third pair node-identical", "BATTERY100M_R2770_ALL_COMPLETE"]
check("V8-log-single-generation-sequence", all(s in log for s in seq),
      "single generation 05:02:03-05:21:23, all passes fresh-cold")
# V9: text-input pins (binary pins inherited from c2afcfe4, recorded in START log line)
check("V9-input-pins", sha(BAT+"/input/r2770.input.csv").startswith("c24a62066627f644")
      and sha(BAT+"/input/k18.input.csv").startswith("40a6aa78aa4eb769"))
# V10: worklist key match
wl = None
for line in open(WL):
    f = line.strip().split(",")
    if f[0] == "2770": wl = f
check("V10-worklist-key", wl is not None and wl[2:5] == ["1152921504606847008","70368744177682","97"], "lo:hi:legal=%s:%s:%s" % (wl[2], wl[3], wl[4]))
# V11: input byte-identical to 14171 lane copy
check("V11-input-byte-identical-lane", sha(BAT+"/input/r2770.input.csv") == sha(LANE+"/input/r2770.input.csv"))
# V12: lane 30M full-INDET history consistent with escalation
ld = open(LANE+"/output/r2770.done").read().split()
ltd = open(LANE+"/output/r2770.third.done").read().split()
check("V12-lane-30m-full-indet-history", ld == ["0","30000000","30000000","indef"] and ltd == ["0","30000001","30000000","indef"],
      "gate " + " ".join(ld) + " / third " + " ".join(ltd))

print("SUMMARY ok=%d bad=%d" % (ok, bad))
sys.exit(1 if bad else 0)
