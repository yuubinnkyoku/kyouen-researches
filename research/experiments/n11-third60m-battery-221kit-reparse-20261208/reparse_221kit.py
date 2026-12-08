#!/usr/bin/env python3
"""Independent published-blobs re-parse of the 221st host kit
(n11-third60m-battery-r989-r1814-r2026-two-hundred-twenty-first-host,
commit 9a700df3), written from scratch by a second session
(2026-12-08 ~06:2xZ). Does NOT reuse the kit's own
verify-third60m-221st.py logic. Verdicts are NOT consumed; rows stay
adoption-pending scratch. 11x11 remains UNKNOWN."""
import hashlib, re, sys

P = "/home/user/knowledge/kyouen-research/_221kit-reparse-20261208/published/"
BATT = "/home/user/knowledge/kyouen-research/_n11-221st-r989-r2026-third60m-battery/output/"
LANES = {989: "/home/user/knowledge/kyouen-research/_n11-156th-class25835-lane/output/",
         1814: "/home/user/knowledge/kyouen-research/_n11-174th-class11641-lane/output/",
         2026: "/home/user/knowledge/kyouen-research/_n11-210th-class22637-lane/output/"}
WL = "/home/user/knowledge/kyouen-research/_coverage-census-20261208-0600z/input/probe-worklist.csv"

fails = []
def gate(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ("  " + detail if detail else ""))
    if not cond: fails.append(name)

man = {p.replace("/", "__"): h for h, p in (l.split() for l in open(P + "MANIFEST-sha256") if l.strip())}
gate("V1 manifest-sha256 " + f"{len(man)}/{len(man)}",
     all(hashlib.sha256(open(P + f, "rb").read()).hexdigest() == h for f, h in man.items()))

wl = {}
for line in open(WL):
    c = line.strip().split(",")
    if c[0].isdigit(): wl[int(c[0])] = c

raws = {}
for row in (989, 1814, 2026):
    a = open(P + f"output__r{row}.third.A.60000000").read().strip().split(",")
    b = open(P + f"output__r{row}.third.B.60000000").read().strip().split(",")
    raws[row] = (a, b)
    gate(f"V2 r{row} A/B pair node-identical (1-8,10-)", a[:8] + a[9:] == b[:8] + b[9:],
         f"A wallS={a[8]} B wallS={b[8]}")
    w = wl[row]
    gate(f"V3 r{row} facts+verdict", a[1] == str(row) and a[2] == "5" and a[9] == w[2]
         and a[10] == w[3] and a[3] == w[4] and a[4] == w[4] and a[5] == "1" and a[11] == "clean",
         f"result={a[5]} nodes={a[6]} key={a[9]}:{a[10]} legal={a[3]}")
    gd = open(LANES[row] + f"r{row}.done").read().split()
    gate(f"V4 r{row} gate agreement (lane marker)", gd[0] == a[5] and gd[2] == "30000000",
         f"lane gate=({gd[0]},{gd[1]},{gd[2]}) third result={a[5]} nodes={a[6]}")
    mirror = all(open(BATT + f, "rb").read() == open(P + "output__" + f, "rb").read()
                 for f in [f"r{row}.third.A.60000000", f"r{row}.third.B.60000000",
                           f"r{row}.third.A.60000000.err", f"r{row}.third.B.60000000.err"])
    gate(f"V5 r{row} lane-local mirror byte-identical", mirror)
    def benign(fn):
        t = open(P + fn).read()
        return all(("UNDICI" in l or "trace-warnings" in l) for l in t.strip().splitlines())
    gate(f"V6 r{row} stderr benign",
         benign(f"output__r{row}.third.A.60000000.err") and benign(f"output__r{row}.third.B.60000000.err"))

log = open(P + "output__third60m.log").read()
# The kit README discloses the ~03:14Z reset: the first generation's log
# was lost; this log begins at the 03:15:29 relaunch, with r989 A/B SKIP
# guards (measured pre-reset, raws carry the ground truth) and r1814 /
# r2026 measured fresh in this generation.
gate("V7 log consistency (relaunch generation, reset disclosed)",
     "THIRD60M_START" in log and log.count("SKIP (done)") == 2
     and log.count("r1814 A done") == 1 and log.count("r1814 B done") == 1
     and log.count("r2026 A done") == 1 and log.count("r2026 B done") == 1
     and "THIRD60M_DONE" in log and "08ea958ff59c3234" in log)
summ = [l for l in open(P + "output__third-60m-summary.txt").read().strip().splitlines() if l.startswith("third,")]
gate("V8 summary==raws", summ == [x for row in (989, 1814, 2026) for x in
      (open(P + f"output__r{row}.third.A.60000000").read().strip(),
       open(P + f"output__r{row}.third.B.60000000").read().strip())])

print()
print("ALL PASS" if not fails else "FAILURES: " + ", ".join(fails))
sys.exit(0 if not fails else 1)
