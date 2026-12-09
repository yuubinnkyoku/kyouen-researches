#!/usr/bin/env python3
"""Third-party preverify of two pending dup-key group candidates:
  r5755 (14161 lane) == r1272 (12857 lane)
  r5871 (14168 lane) == r1275 (12857 lane)
Read-only. Compares primary on-disk lane outputs (no snapshot reuse):
  D1: input.csv byte-exact (sha256)
  G1-G4: gate pass replay fields 4-8 node-exact across lanes (per pass)
  T1-T2: third A/B node fields identical across lanes (fields 3-8,10+;
         row-id (2) and wallS (9) excluded by design)
  K: worklist key (lo:hi,legal) identical
Prints one PASS/FAIL line per check; exit 1 on any FAIL.
"""
import hashlib, sys

BASE = "/home/user/knowledge/kyouen-research"
PAIRS = [
    ("r5755", "_n11-220th-class14161-lane", "r1272", "_n11-164th-class12857-lane"),
    ("r5871", "_n11-177th-class14168-lane", "r1275", "_n11-164th-class12857-lane"),
]
WL = f"{BASE}/_coverage-census-20261208-2230z/input/probe-worklist.csv"

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def worklist_row(r):
    for line in open(WL):
        f = line.strip().split(",")
        if f[0] == r[1:]:
            return f
    return None

ok = bad = 0
def check(name, cond, detail=""):
    global ok, bad
    if cond:
        ok += 1
        print(f"PASS {name} {detail}")
    else:
        bad += 1
        print(f"FAIL {name} {detail}")

for ra, da, rb, db in PAIRS:
    A, B = f"{BASE}/{da}", f"{BASE}/{db}"
    print(f"== dup group {ra} ({da}) vs {rb} ({db})")
    # D1: input byte-exact
    sa, sb = sha(f"{A}/input/{ra}.input.csv"), sha(f"{B}/input/{rb}.input.csv")
    check(f"D1-{ra}-{rb}-input-sha256", sa == sb, sa[:16])
    # K: worklist keys identical
    wa, wb = worklist_row(ra), worklist_row(rb)
    check(f"K-{ra}-{rb}-worklist-key", wa[2:5] == wb[2:5], f"lo:hi:legal={wa[2]}:{wa[3]}:{wa[4]}")
    # G1-G4: gate passes node-exact across lanes
    for i in (1, 2, 3, 4):
        ga = [l for l in open(f"{A}/output/{ra}.15000000.pp{i}.out") if l.startswith("replay,")]
        gb = [l for l in open(f"{B}/output/{rb}.15000000.pp{i}.out") if l.startswith("replay,")]
        fa = ga[0].strip().split(",")[3:8]
        fb = gb[0].strip().split(",")[3:8]
        check(f"G{i}-{ra}-{rb}-gate-node-exact", fa == fb, ",".join(fa))
    # done markers
    da_ = open(f"{A}/output/{ra}.done").read().split()
    db_ = open(f"{B}/output/{rb}.done").read().split()
    check(f"GD-{ra}-{rb}-done-equal", da_ == db_, " ".join(da_))
    # T1/T2: third A/B node fields identical across lanes
    for side in ("A", "B"):
        ta = open(f"{A}/output/{ra}.third.{side}.15000000").read().strip().split(",")
        tb = open(f"{B}/output/{rb}.third.{side}.15000000").read().strip().split(",")
        # fields 3-8 (idx 2..7) and 10+ (idx 9..); idx 1 = row id, idx 8 = wallS excluded
        na, nb = ta[2:8] + ta[9:], tb[2:8] + tb[9:]
        check(f"T{side}-{ra}-{rb}-third-node-identical", na == nb, f"nodes={ta[6]} second={ta[7]}")
    # pair-identical within each row (A vs B, wallS excluded)
    for r, d in ((ra, A), (rb, B)):
        ta = open(f"{d}/output/{r}.third.A.15000000").read().strip().split(",")
        tb = open(f"{d}/output/{r}.third.B.15000000").read().strip().split(",")
        check(f"TP-{r}-AB-pair-identical", ta[2:8] + ta[9:] == tb[2:8] + tb[9:], f"nodes={ta[6]}")
    # third.done equal
    ta = open(f"{A}/output/{ra}.third.done").read().split()
    tb = open(f"{B}/output/{rb}.third.done").read().split()
    check(f"TD-{ra}-{rb}-thirddone-equal", ta == tb, " ".join(ta))

print(f"SUMMARY ok={ok} bad={bad}")
sys.exit(1 if bad else 0)
