#!/usr/bin/env python3
"""Independent published-blobs re-parse of the 224th host kit
(n11-third60m-battery-r1399-two-hundred-twenty-fourth-host),
written from scratch by a second session (2026-12-08 ~06:1xZ).
Does NOT reuse the kit's own verify-third60m-224th.py logic; re-derives
every load-bearing claim from the published blobs only, plus two
mount-side cross-checks (lane gate marker, battery lane-local mirror)
that are disclosed as such. Verdicts are NOT consumed; the row stays
adoption-pending scratch. 11x11 remains UNKNOWN.
"""
import hashlib, re, sys

P = "/home/user/knowledge/kyouen-research/_224kit-reparse-20261208/published/"
LANE = "/home/user/knowledge/kyouen-research/_n11-167th-class5160-lane/output/"
BATT = "/home/user/knowledge/kyouen-research/_n11-r1399-third60m-battery/output/"

fails = []
def gate(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ("  " + detail if detail else ""))
    if not cond: fails.append(name)

# V1: every published blob sha256-verified against the kit's own MANIFEST
man = {p: h for h, p in (l.split() for l in open(P + "MANIFEST-sha256") if l.strip())}
v1 = all(hashlib.sha256(open(P + p.replace("/", "__"), "rb").read()).hexdigest() == h
         for p, h in man.items())
gate("V1 manifest-sha256 " + f"{len(man)}/{len(man)}", v1)

# V2/V3: A/B raw transcripts
def parse(fn):
    line = open(P + fn).read().strip()
    f = line.split(",")
    return line, f
la, fa = parse("output__r1399.third.A.60000000")
lb, fb = parse("output__r1399.third.B.60000000")
# pair node-identity on fields 1-8,10- (field 9 = wallS excluded)
ida = fa[:8] + fa[9:]
idb = fb[:8] + fb[9:]
gate("V2 A/B pair node-identical (fields 1-8,10-; wallS excluded)", ida == idb,
     f"A wallS={fa[8]} B wallS={fb[8]}")
gate("V3 result/nodes/status", fa[5] == "2" and fa[6] == "31336736" and fa[11] == "clean"
     and fb[5] == "2" and fb[6] == "31336736" and fb[11] == "clean",
     f"result={fa[5]} nodes={fa[6]} status={fa[11]}")

# V4: worklist facts (key lo:hi, legal) vs raw fields; stones=5
# worklist r1399: lo=1153485622791372804 hi=0 legal=94 (pinned worklist
# sha 202992f5...; row re-derived here from the census staging copy)
wl = None
for line in open("/home/user/knowledge/kyouen-research/_coverage-census-20261208-0600z/input/probe-worklist.csv"):
    c = line.strip().split(",")
    if c[0] == "1399": wl = c; break
gate("V4 worklist facts", wl is not None and fa[9] == wl[2] and fa[10] == wl[3]
     and fa[3] == wl[4] and fa[4] == wl[4] and fa[2] == "5" and fa[1] == "1399",
     f"key={fa[9]}:{fa[10]} legal={fa[3]},{fa[4]} stones={fa[2]}")

# V5: gate agreement vs the lane's own r1399.done marker (mount-side,
# disclosed): gate result=2 @25,884,778 @30M; lane third was runlimit
# at 30M (the gap this battery closed)
gd = open(LANE + "r1399.done").read().split()
td = open(LANE + "r1399.third.done").read().split()
gate("V5 gate agreement (lane marker)", gd[0] == "2" and gd[1] == "25884778"
     and gd[2] == "30000000" and gd[0] == fa[5],
     f"lane gate=({gd[0]},{gd[1]},{gd[2]}) third-battery result={fa[5]}")
gate("V5b pre-battery third was INDET@30M (gap real)", td[0] == "0" and td[2] == "30000000"
     and td[3] == "indef", f"lane third.done={' '.join(td)}")

# V6: lane-local mirror (mount-side, disclosed): battery raws, summary
# and log byte-identical to the published blobs
gate("V6 lane-local mirror byte-identical",
     all(open(BATT + f, "rb").read() == open(P + "output__" + f, "rb").read()
         for f in ["r1399.third.A.60000000", "r1399.third.B.60000000",
                   "third-60m-summary.txt", "third60m.log"]))

# V7: stderr benign (only node UNDICI experimental warnings)
def benign(fn):
    t = open(P + fn).read()
    return all(("UNDICI" in l or "trace-warnings" in l) for l in t.strip().splitlines())
gate("V7 stderr benign", benign("output__r1399.third.A.60000000.err")
     and benign("output__r1399.third.B.60000000.err"))

# V8: log consistency: two generations (reset incident disclosed in
# the kit README), A done in gen-1, A SKIP + B done in gen-2, DONE end
log = open(P + "output__third60m.log").read()
c1 = len(re.findall(r"THIRD60M_R1399_START", log))
gate("V8 log consistency", c1 == 2 and "r1399 A SKIP (done)" in log
     and log.count("r1399 B done") == 1 and "THIRD60M_R1399_DONE" in log
     and "08ea958ff59c3234" in log, f"START lines={c1}")

# V9: summary = exactly the two raw lines
summ = [l for l in open(P + "output__third-60m-summary.txt").read().strip().splitlines()
        if l.startswith("third,")]
gate("V9 summary==raws", summ == [la, lb])

print()
print("ALL PASS" if not fails else "FAILURES: " + ", ".join(fails))
sys.exit(0 if not fails else 1)
