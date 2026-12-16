#!/usr/bin/env python3
"""Independent re-derivation of the 222nd class-8247 lane harvest headline
facts, from the PUBLISHED raw transcripts only (no lane dir, no mount).
Fourth-implementation style; shares no code with the published scripts.
Handles gate-side 30M escalation (r2559) and third-side cross-cap (r2579).
"""
import hashlib, sys, re, os

BASE = os.environ.get("XCHK_8247", "/home/user/work/k8247-1420z")

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

checks = []
def chk(name, cond, detail=""):
    checks.append((name, bool(cond), detail))

# ---------- gate ----------
gate = {}
for line in open(f"{BASE}/output/raw-gate-passes.txt"):
    line = line.rstrip("\n")
    if not line.startswith("r"):
        continue
    row, cap, pp, payload = line.split(",", 3)
    if payload.startswith("replay,"):
        p = payload.split(",")
        gate.setdefault(int(row[1:]), {}).setdefault(int(cap), []).append(
            {"pp": pp, "legal": p[3], "is_or": p[4], "budget": p[5],
             "result": p[6], "nodes": p[7], "key": p[9] + ":" + p[10]})

rows = sorted(gate)
chk("G1a row coverage r2556..r2611 (56 rows)", rows == list(range(2556, 2612)), f"n={len(rows)}")

def cap_node_exact(passes):
    ref = passes[0]
    f = lambda p: (p["legal"], p["is_or"], p["budget"], p["result"], p["nodes"])
    return all(f(p) == f(ref) for p in passes[1:])

bad = [(r, c) for r in rows for c, ps in gate[r].items()
       if len(ps) != 4 or not cap_node_exact(ps)]
chk("G1b gate 4 passes/cap node-exact on every (row,cap)", not bad, str(bad[:4]))
chk("G1c caps: 15M on all rows + 30M only on r2559",
    all(15000000 in gate[r] for r in rows)
    and sorted(r for r in rows if 30000000 in gate[r]) == [2559],
    str([r for r in rows if 30000000 in gate[r]]))

gate_final = {}
for r in rows:
    caps = sorted(gate[r])
    decisive = None
    for c in caps:
        res = gate[r][c][0]["result"]
        if res in ("1", "2"):
            decisive = c
    gate_final[r] = {"cap": decisive, **{k: gate[r][decisive][0][k] for k in ("result", "nodes", "legal", "key")}}
chk("G1d r2559 gate decisive @30M result=1 @22,472,942 (15M 4x INDET runlimit)",
    gate_final[2559]["cap"] == 30000000 and gate_final[2559]["result"] == "1"
    and gate_final[2559]["nodes"] == "22472942"
    and all(p["result"] == "0" and p["nodes"] == "15000000" for p in gate[2559][15000000]),
    str(gate_final[2559]))

win = sorted(r for r in rows if gate_final[r]["result"] == "1")
loss = sorted(r for r in rows if gate_final[r]["result"] == "2")
indef = sorted(r for r in rows if gate_final[r]["result"] not in ("1", "2"))
chk("G2 tallies win=4 loss=52 indef=0; win rows {2558,2559,2560,2587}",
    win == [2558, 2559, 2560, 2587] and len(loss) == 52 and not indef,
    f"win={win}")

# ---------- third ----------
third = {}
for line in open(f"{BASE}/output/raw-third.txt"):
    line = line.rstrip("\n")
    row, cap, side, payload = line.split(",", 3)
    p = payload.split(",")
    third.setdefault(int(row[1:]), {}).setdefault(int(cap), []).append(
        {"side": side, "result": p[5], "nodes": p[6], "memoHits": p[7],
         "key": p[9] + ":" + p[10], "status": p[11], "extras": ",".join(p[12:])})

def pair_fields(t):
    return (t["result"], t["nodes"], t["memoHits"], t["key"], t["status"], t["extras"])

pbad = []
for r in rows:
    for cap, lst in third[r].items():
        if len(lst) == 2 and pair_fields(lst[0]) != pair_fields(lst[1]):
            pbad.append((r, cap))
chk("T1 third A/B pair-identical (excl wallS) on every full pair", not pbad, str(pbad))

third_final = {}
for r in rows:
    clean = sorted(c for c, lst in third[r].items()
                   if len(lst) == 2 and all(t["status"] == "clean" for t in lst))
    third_final[r] = third[r][clean[-1]][0]
chk("T2 third 30M present only on {2559,2579}",
    sorted(r for r in rows if 30000000 in third[r]) == [2559, 2579],
    str(sorted(r for r in rows if 30000000 in third[r])))
chk("T3 r2559 third 15M A runlimit -> 30M pair 1 @26,481,281",
    len(third[2559][15000000]) == 1 and third[2559][15000000][0]["status"] == "runlimit:cap"
    and third_final[2559]["result"] == "1" and third_final[2559]["nodes"] == "26481281",
    "")
chk("T4 r2579 third 15M A runlimit -> 30M pair 2 @17,208,814 (gate decisive @15M)",
    len(third[2579][15000000]) == 1 and third[2579][15000000][0]["status"] == "runlimit:cap"
    and third_final[2579]["result"] == "2" and third_final[2579]["nodes"] == "17208814"
    and gate_final[2579]["cap"] == 15000000,
    "")

two = [r for r in rows if gate_final[r]["result"] != third_final[r]["result"]]
chk("T5 two-impl agreement 56/56", not two, str(two))

# ---------- results CSV ----------
csv = open(f"{BASE}/output/results-gate-8247.csv").read().rstrip("\n").split("\n")
chk("C1 results CSV header", csv[0].split(",") == ["row","key","legal","cap","verdict","nodes",
    "third_verdict","third_nodes","third_cap","third_pair"], csv[0])
cbad = []
for line in csv[1:]:
    c = line.split(",")
    r = int(c[0])
    g, t = gate_final[r], third_final[r]
    tcap = next(cap for cap, lst in third[r].items() if lst[0] is t)
    exp = [str(r), g["key"], g["legal"], str(g["cap"]), g["result"], g["nodes"],
           t["result"], t["nodes"], str(tcap), "identical"]
    if c != exp:
        cbad.append((r, c, exp))
chk("C2 results CSV all 56 rows re-derived value-exact", not cbad, str(cbad[:2]))

# ---------- k18cal ----------
k18 = open(f"{BASE}/output/raw-k18cal.txt").read().rstrip("\n").split("\n")
replays = [l.split(",", 3)[3] for l in k18 if ",replay," in l]
tl = [l.split(",", 3)[3] for l in k18 if ",third," in l][0].split(",")
chk("K1 k18cal gate 2 passes node-exact 2 @2,794,769 @15M",
    len(replays) == 2 and all(p.split(",")[6] == "2" and p.split(",")[7] == "2794769" for p in replays),
    "")
chk("K2 k18cal third 2 @3,206,199 quads=95670 ttOW=66792 memoPower=22",
    tl[5] == "2" and tl[6] == "3206199" and "quads=95670" in tl[12]
    and "ttOverwrites=66792" in tl[13] and "memoPower=22" in tl[14], "")

# ---------- pin rows (cross-dup discharges) ----------
PINS = {
    2558: ("1", "4318696", "1", "5010375", 15000000),   # = r1415 (167th)
    2560: ("1", "4220602", "1", "4836443", 15000000),   # = r2499 (mutual)
    2580: ("2", "5747889", "2", "6672304", 15000000),   # = r3646 (forward)
}
pbad = []
for r, (gr, gn, tr, tn, cap) in PINS.items():
    g, t = gate_final[r], third_final[r]
    if not (g["result"] == gr and g["nodes"] == gn and g["cap"] == cap
            and t["result"] == tr and t["nodes"] == tn):
        pbad.append((r, g["result"], g["nodes"], t["result"], t["nodes"]))
chk("P1 cross-dup pin rows reproduced exactly (r2558/r2560/r2580)", not pbad, str(pbad))

# ---------- published run logs ----------
vr = open(f"{BASE}/output/verify-report-8247.txt").read()
chk("L1 verify-report tallies match re-derivation",
    "win=4 loss=52 indef=0" in vr and "win_rows=[2558, 2559, 2560, 2587]" in vr
    and "two_impl_measured=56 agree=56" in vr and "BAD=0" in vr, "")
asm = open(f"{BASE}/output/assemble_run1.txt").read()
chk("L2 assemble_run1 tallies match re-derivation",
    "win=4 loss=52 indef=0" in asm and "two_impl_measured=56 agree=56" in asm, "")
pin = open(f"{BASE}/output/pin_run1.txt").read()
chk("L3 pin_run1: PIN_CHECK PASS=10 BAD=0 with r2558/r1415 values",
    "PIN_CHECK PASS=10 BAD=0" in pin and "1 4318696 15000000" in pin
    and "1 5010375 15000000 pair-identical" in pin, "")
lv = open(f"{BASE}/output/logvout_run1.txt").read()
chk("L4 logvout_run1: LOGVOUT PASS=9 BAD=0", "LOGVOUT PASS=9 BAD=0" in lv, "")
x5 = open(f"{BASE}/output/x5_run1.txt").read()
chk("L5 x5_run1: X5HARVEST8247_OK 28/0, open set 6 qualifying {11063,12981,17433,18018,4772,63237}",
    "X5HARVEST8247_OK checks=28 BAD=0" in x5
    and "['11063', '12981', '17433', '18018', '4772', '63237']" in x5, "")
ws = open(f"{BASE}/output/walk-summary-1425z.txt").read()
chk("L6 walk-summary: 6931 markers std=3554 third=3352 esc=13 variant=12, sha ab88abb0...",
    "6931" in ws and "std=3554 third=3352 esc=13 variant=12" in ws
    and "ab88abb064835e6d7f31662046c80d68844867b2f6fbe41f64de3cb4023c0bc9" in ws, "")

# ---------- report ----------
npass = sum(1 for _, ok, _ in checks if ok)
nbad = len(checks) - npass
print(f"REDErive8247 PASS={npass} BAD={nbad}")
for name, ok, detail in checks:
    if not ok:
        print(f"BAD  {name}  {detail}")
print("SUMMARY:", "REDErive8247_OK" if nbad == 0 else "REDErive8247_BAD")
sys.exit(0 if nbad == 0 else 1)
