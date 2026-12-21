#!/usr/bin/env python3
"""Independent published-blobs re-parse of the r2023 100M battery kit
(n11-indef100m-battery-class22637-r2023-two-hundred-twenty-first-host,
commit 32e8738d), written from scratch by a second session
(2026-12-08 ~06:3xZ). Does NOT reuse the kit's own
verify-battery100m-r2023.py logic. Verdicts NOT consumed; the row
stays adoption-pending scratch. 11x11 remains UNKNOWN."""
import hashlib, sys

P = "/home/user/knowledge/kyouen-research/_r2023kit-reparse-20261208/published/"
BATT = "/home/user/knowledge/kyouen-research/_n11-219th-r2023-indef100m-battery/"
LANE = "/home/user/knowledge/kyouen-research/_n11-210th-class22637-lane/output/"
WL = "/home/user/knowledge/kyouen-research/_coverage-census-20261208-0600z/input/probe-worklist.csv"

fails = []
def gate(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ("  " + detail if detail else ""))
    if not cond: fails.append(name)

man = {p.replace("/", "__"): h for h, p in (l.split() for l in open(P + "MANIFEST-sha256") if l.strip())}
gate("V1 manifest-sha256 " + f"{len(man)}/{len(man)}",
     all(hashlib.sha256(open(P + f, "rb").read()).hexdigest() == h for f, h in man.items()))

def replay_fields(fn):
    for line in open(P + fn, errors="replace"):
        if line.startswith("replay,"):
            p = line.strip().split(",")
            return p[3:8], p[8]  # legal,is_or,budget,result,nodes ; wall_s
    return None, None

# V2: gate 4/4 node-exact @100M
gf, walls = [], []
for i in (1, 2, 3, 4):
    f, w = replay_fields(f"output__gate__r2023.100000000.pp{i}.out")
    gf.append(f); walls.append(w)
gate("V2 gate 4/4 node-exact (fields 4-8) result=2 @38,096,570 @100M",
     all(f == ["101", "0", "100000000", "2", "38096570"] for f in gf),
     f"wallS={walls}")

def third_line(fn):
    for line in open(P + fn, errors="replace"):
        if line.startswith("third,"):
            return line.strip().split(",")
    return None

ta = third_line("output__third__r2023.third.A.100000000")
tb = third_line("output__third__r2023.third.B.100000000")
gate("V3 third A/B node-identical (1-8,10-) result=2 @45,180,875 clean",
     ta[:8] + ta[9:] == tb[:8] + tb[9:] and ta[5] == "2" and ta[6] == "45180875"
     and ta[11] == "clean", f"A wallS={ta[8]} B wallS={tb[8]}")

c1, cw1 = replay_fields("output__calibration__k18cal.pp1.out")
c2, cw2 = replay_fields("output__calibration__k18cal.pp2.out")
ct = third_line("output__calibration__k18cal.third.txt")
gate("V4 k18cal exact (gate x2 + third prefix)",
     c1 == ["88", "0", "15000000", "2", "2794769"] and c1 == c2
     and ",".join(ct[:8]) == "third,k18cal,5,88,88,2,3206199,1825665")

wl = None
for line in open(WL):
    c = line.strip().split(",")
    if c[0] == "2023": wl = c; break
gate("V5 worklist facts", wl is not None and ta[9] == wl[2] and ta[10] == wl[3]
     and ta[3] == wl[4] and ta[4] == wl[4] and ta[2] == "5" and wl[5] == "22637",
     f"key={ta[9]}:{ta[10]} legal={ta[3]} class={wl[5]}")

gate("V6 two-implementation agreement", gf[0][3] == ta[5] == "2",
     f"gate result={gf[0][3]} third result={ta[5]}")

# V7: lane-local mirror (battery dir on the mount) + the lane's own
# pre-battery INDET markers (the gap the battery closed was real)
mirror_files = ["gate/r2023.100000000.pp1.out", "gate/r2023.100000000.pp4.out",
                "third/r2023.third.A.100000000", "third/r2023.third.B.100000000",
                "battery100m.log"]
mirror = True
for f in mirror_files:
    batt_f = BATT + "output/" + f.replace("gate/", "").replace("third/", "")
    pub_f = P + "output__" + f.replace("/", "__")
    try:
        if open(batt_f, "rb").read() != open(pub_f, "rb").read():
            mirror = False
    except FileNotFoundError:
        mirror = False
ld = open(LANE + "r2023.done").read().split()
ltd = open(LANE + "r2023.third.done").read().split()
gate("V7 lane-local mirror + pre-battery lane INDET@30M markers",
     mirror and ld[0] == "0" and ltd[0] == "0" and ltd[3] == "indef",
     f"lane r2023.done={' '.join(ld)} third.done={' '.join(ltd)}")

log = open(P + "output__battery100m.log").read()
gate("V8 log consistency",
     "BATTERY100M_ALL_COMPLETE" in log and log.count("START") >= 1
     and "36542394eb3f7ab0" in log)

res = open(P + "output__results.md").read()
gate("V9 results.md claims reproduce",
     "101,0,100000000,2,38096570" in res and "2,45180875" in res
     and "295.23 / 250.25" in res and "195/189/177/174" in res)

print()
print("ALL PASS" if not fails else "FAILURES: " + ", ".join(fails))
sys.exit(0 if not fails else 1)
