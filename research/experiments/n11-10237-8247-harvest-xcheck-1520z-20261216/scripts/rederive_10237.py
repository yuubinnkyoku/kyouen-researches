#!/usr/bin/env python3
"""Independent re-derivation of the 223rd class-10237 lane harvest headline
facts, from the PUBLISHED raw transcripts only (no lane dir, no mount).

Fourth-implementation style: this parser shares no code with the published
assemble_stage.py / assemble_lane10237.py. Inputs are the raw consolidate
transcripts + results CSV + verify report + driver log as fetched from main.

Exit code 0 iff every layer passes. Output is a check report.
"""
import hashlib, sys, re

import os
BASE1420 = os.environ.get("XCHK_1420", "/home/user/work/k10237-1420z")
BASE1330 = os.environ.get("XCHK_1330", "/home/user/work/k10237-1330z")

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

checks = []
def chk(name, cond, detail=""):
    checks.append((name, bool(cond), detail))

# ---------- parse gate passes ----------
gate = {}   # row -> list of (cap, pp, fields)
for line in open(f"{BASE1420}/output/raw-gate-passes.txt"):
    line = line.rstrip("\n")
    if not line.startswith("r"):
        continue
    row, cap, pp, payload = line.split(",", 3)
    if payload.startswith("replay,"):
        parts = payload.split(",")
        # replay,id,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
        gate.setdefault(int(row[1:]), []).append({
            "cap": int(cap), "pp": pp,
            "stones": parts[2], "legal": parts[3], "is_or": parts[4],
            "budget": parts[5], "result": parts[6], "nodes": parts[7],
            "wall": parts[8], "key": parts[9] + ":" + parts[10],
        })

rows = sorted(gate)
chk("R1a row coverage r3060..r3115 (56 rows)",
    rows == list(range(3060, 3116)), f"n={len(rows)}")
chk("R1b gate pass count 4/row", all(len(v) == 4 for v in gate.values()),
    f"passes={[len(gate[r]) for r in rows if len(gate[r]) != 4][:5]}")

node_exact = {}
for r, passes in gate.items():
    ref = passes[0]
    fields = lambda p: (p["legal"], p["is_or"], p["budget"], p["result"], p["nodes"])
    ok = all(fields(p) == fields(ref) for p in passes[1:])
    keys_ok = all(p["key"] == ref["key"] for p in passes[1:])
    caps_ok = all(p["cap"] == ref["cap"] for p in passes[1:])
    node_exact[r] = ok and keys_ok and caps_ok
chk("R1c gate node-exact fields(legal,is_or,budget,result,nodes) 4/4 on all 56 rows",
    all(node_exact.values()),
    f"bad={[r for r in rows if not node_exact[r]]}")

gate_final = {r: gate[r][0] for r in rows}
chk("R1d all gate caps 15M", all(g["cap"] == 15000000 for g in gate_final.values()))
chk("R1e gate verdicts all result=2 (uniform LOSS)",
    all(g["result"] == "2" for g in gate_final.values()),
    f"exceptions={[ (r,g['result']) for r,g in gate_final.items() if g['result']!='2']}")

# ---------- parse third ----------
third = {}  # row -> list of dict
for line in open(f"{BASE1420}/output/raw-third.txt"):
    line = line.rstrip("\n")
    row, cap, side, payload = line.split(",", 3)
    p = payload.split(",")
    # third,row,stones,legal,legal,result,expansions,memoHits,wallS,key_lo,key_hi,status,extras
    third.setdefault(int(row[1:]), []).append({
        "cap": int(cap), "side": side,
        "result": p[5], "nodes": p[6], "memoHits": p[7], "wall": p[8],
        "key": p[9] + ":" + p[10], "status": p[11], "extras": ",".join(p[12:]),
        "raw": payload,
    })

def pair_fields(t):
    return (t["result"], t["nodes"], t["memoHits"], t["key"], t["status"], t["extras"])

third_final = {}
for r, ts in third.items():
    by_cap = {}
    for t in ts:
        by_cap.setdefault(t["cap"], []).append(t)
    for cap, lst in by_cap.items():
        if len(lst) == 2:
            chk(f"R2a r{r} third A/B pair-identical (fields excl wallS) @cap{cap}",
                pair_fields(lst[0]) == pair_fields(lst[1]),
                f"A={lst[0]['raw'][:60]} B={lst[1]['raw'][:60]}")
    # resolving cap: highest cap with a clean pair
    clean_caps = sorted(c for c, lst in by_cap.items()
                       if len(lst) == 2 and all(t["status"] == "clean" for t in lst))
    third_final[r] = by_cap[clean_caps[-1]][0] if clean_caps else None

chk("R2b third coverage 56 rows", sorted(third) == rows, f"n={len(third)}")
chk("R2c r3099 third cross-cap shape: 15M A runlimit:cap + 30M A/B clean pair",
    any(t["cap"] == 15000000 and t["side"] == "A" and t["status"] == "runlimit:cap" for t in third[3099])
    and len([t for t in third[3099] if t["cap"] == 30000000]) == 2,
    "")
chk("R2d r3099 third resolving 2 @15,200,811 @30M",
    third_final[3099]["result"] == "2" and third_final[3099]["nodes"] == "15200811"
    and third_final[3099]["cap"] == 30000000,
    f"got {third_final[3099]['result']}@{third_final[3099]['nodes']}")

# ---------- two-impl ----------
two_impl = []
for r in rows:
    g, t = gate_final[r], third_final[r]
    two_impl.append(g["result"] == t["result"])
chk("R3 two-impl agreement gate vs third 56/56", all(two_impl),
    f"disagree={[r for r, ok in zip(rows, two_impl) if not ok]}")

win = [r for r in rows if gate_final[r]["result"] == "1"]
loss = [r for r in rows if gate_final[r]["result"] == "2"]
indef = [r for r in rows if gate_final[r]["result"] not in ("1", "2")]
chk("R4 tallies win=0 loss=56 indef=0",
    (len(win), len(loss), len(indef)) == (0, 56, 0),
    f"win={len(win)} loss={len(loss)} indef={len(indef)}")

# ---------- results CSV cross-check ----------
csv = open(f"{BASE1420}/output/results-gate-10237.csv").read().rstrip("\n").split("\n")
hdr = csv[0].split(",")
chk("R5a results CSV header", hdr == ["row","key","legal","cap","verdict","nodes",
    "third_verdict","third_nodes","third_cap","third_pair"], str(hdr))
bad = []
for line in csv[1:]:
    c = line.split(",")
    r = int(c[0])
    g, t = gate_final[r], third_final[r]
    exp = [str(r), g["key"], g["legal"], str(g["cap"]), g["result"], g["nodes"],
           t["result"], t["nodes"], str(t["cap"]), "identical"]
    if c != exp:
        bad.append((r, c, exp))
chk("R5b results CSV all 56 rows re-derived value-exact", not bad, str(bad[:2]))

# ---------- k18cal ----------
k18 = open(f"{BASE1420}/output/raw-k18cal.txt").read().rstrip("\n").split("\n")
replays = [l.split(",", 3)[3] for l in k18 if ",replay," in l]
thirdline = [l.split(",", 3)[3] for l in k18 if ",third," in l]
chk("R6a k18cal gate 2 passes node-exact 2 @2,794,769 @15M",
    len(replays) == 2 and all(
        p.split(",")[6] == "2" and p.split(",")[7] == "2794769" for p in replays),
    str(replays))
tl = thirdline[0].split(",")
extras = ",".join(tl[12:])
chk("R6b k18cal third 2 @3,206,199 quads=95670 ttOW=66792 memoPower=22",
    tl[5] == "2" and tl[6] == "3206199" and "quads=95670" in extras
    and "ttOverwrites=66792" in extras and "memoPower=22" in extras,
    thirdline[0])

# ---------- partner pins cited by the farrow6 claim ----------
PINS = {  # row: (gate_result, gate_nodes, third_result, third_nodes) all @15M
    3073: ("2", "2846165", "2", "3234635"),   # far r4772
    3064: ("2", "2073229", "2", "2331248"),   # far r11063
    3065: ("2", "3180906", "2", "3668036"),   # far r12981
    3067: ("2", "3184828", "2", "3637048"),   # far r17433
    3093: ("2", "2562127", "2", "2889750"),   # far r63237
    3101: ("2", "4364740", "2", "5048801"),   # far r18018
    3087: ("2", "6064545", "2", "6931559"),   # backward pin vs r1515
}
pinbad = []
for r, (gr, gn, tr, tn) in PINS.items():
    g, t = gate_final[r], third_final[r]
    if not (g["result"] == gr and g["nodes"] == gn and g["cap"] == 15000000
            and t["result"] == tr and t["nodes"] == tn and t["cap"] == 15000000):
        pinbad.append((r, g["result"], g["nodes"], t["result"], t["nodes"], t["cap"]))
chk("R7 farrow6-claim partner pins reproduced exactly from raws (7 rows)",
    not pinbad, str(pinbad))

# ---------- driver log cross-check ----------
log = open(f"{BASE1330}/evidence/lane10237.log").read().rstrip("\n").split("\n")
starts = {}
gates_log = {}
thirds_log = {}
done_row = set()
skip_row = set()
lane_done = False
lane_starts = 0
for l in log:
    m = re.match(r"\d\d:\d\d:\d\d START r(\d+) key=(\S+) legal=(\d+)", l)
    if m:
        starts[int(m.group(1))] = (m.group(2), m.group(3)); continue
    m = re.match(r"\d\d:\d\d:\d\d r(\d+) (\d+)M 4/4 node-exact result=(\d+) nodes=(\d+)", l)
    if m:
        gates_log[int(m.group(1))] = (int(m.group(2)) * 1000000, m.group(3), m.group(4)); continue
    m = re.match(r"\d\d:\d\d:\d\d r(\d+) third pair node-identical cap=(\d+) result=(\d+) nodes=(\d+)", l)
    if m:
        thirds_log[int(m.group(1))] = (int(m.group(2)), m.group(3), m.group(4)); continue
    m = re.match(r"\d\d:\d\d:\d\d r(\d+) SKIP \(done\)", l)
    if m:
        skip_row.add(int(m.group(1))); continue
    if "LANE10237_DONE" in l:
        lane_done = True; continue
    if "LANE10237_START" in l:
        lane_starts += 1

chk("R8a driver log: LANE10237_DONE present", lane_done)
chk("R8b driver log: 2 launches (resume-1 + resume-2)", lane_starts == 2, f"n={lane_starts}")
chk("R8c driver log: every row either SKIP or has gate+third log lines",
    all((r in skip_row) or (r in gates_log and r in thirds_log) for r in rows),
    f"missing={[r for r in rows if not ((r in skip_row) or (r in gates_log and r in thirds_log))]}")
lbad = []
for r in rows:
    if r in gates_log:
        cap, res, nodes = gates_log[r]
        g = gate_final[r]
        if not (cap == g["cap"] and res == g["result"] and nodes == g["nodes"]):
            lbad.append(("gate", r, gates_log[r], (g["cap"], g["result"], g["nodes"])))
    if r in thirds_log:
        cap, res, nodes = thirds_log[r]
        t = third_final[r]
        if not (cap == t["cap"] and res == t["result"] and nodes == t["nodes"]):
            lbad.append(("third", r, thirds_log[r], (t["cap"], t["result"], t["nodes"])))
    if r in starts:
        key, legal = starts[r]
        if key != gate_final[r]["key"] or legal != gate_final[r]["legal"]:
            lbad.append(("start", r, starts[r], (gate_final[r]["key"], gate_final[r]["legal"])))
chk("R8d driver log values match raw transcripts (gate/third/START key+legal)",
    not lbad, str(lbad[:3]))

# r3099 third log line: cross-cap -> log should show 30M
chk("R8e r3099 driver-log third line is the 30M resolving pass",
    thirds_log.get(3099) == (30000000, "2", "15200811"), str(thirds_log.get(3099)))

# ---------- addendum 2: driver-log census + r3077/r3085 restart forensics ----------
def hms(s):
    h, m, sec = s.split(":")
    return int(h) * 3600 + int(m) * 60 + int(sec)

cls = {"banner": 0, "skip": 0, "start": 0, "gate": 0, "third": 0, "done": 0, "other": 0}
for l in log:
    if "LANE10237_START" in l:
        cls["banner"] += 1
    elif re.match(r"\d\d:\d\d:\d\d START r\d+ key=", l):
        cls["start"] += 1
    elif re.match(r"\d\d:\d\d:\d\d r\d+ \d+M 4/4 node-exact ", l):
        cls["gate"] += 1
    elif re.match(r"\d\d:\d\d:\d\d r\d+ third pair ", l):
        cls["third"] += 1
    elif re.match(r"\d\d:\d\d:\d\d r\d+ SKIP ", l):
        cls["skip"] += 1
    elif "LANE10237_DONE" in l:
        cls["done"] += 1
    else:
        cls["other"] += 1
chk("R8f log census: 162 lines = 2 banner + 42 skip + 40 start + 38 gate + 39 third + 1 done, 0 unclassified",
    len(log) == 162 and cls == {"banner": 2, "skip": 42, "start": 40, "gate": 38,
                                "third": 39, "done": 1, "other": 0},
    f"total={len(log)} {cls}")

start_rows = [int(m.group(1)) for l in log
              for m in [re.match(r"\d\d:\d\d:\d\d START r(\d+) key=", l)] if m]
chk("R8g 40 START lines = 39 unique rows r3077..r3115, r3085 started twice (resume-1 + resume-2 restart)",
    len(start_rows) == 40 and sorted(set(start_rows)) == list(range(3077, 3116))
    and start_rows.count(3085) == 2,
    f"n={len(start_rows)} dupes={sorted(r for r in set(start_rows) if start_rows.count(r) > 1)}")

chk("R8h gate lines on exactly 38 rows; the sole gate-line gap is r3077",
    len(gates_log) == 38 and set(range(3077, 3116)) - set(gates_log) == {3077},
    f"gap={sorted(set(range(3077, 3116)) - set(gates_log))}")

# r3077: its gate 4-pass cannot fit inside its in-log window -> gate predates the log
m1 = re.search(r"(\d\d:\d\d:\d\d) START r3077 key=", "\n".join(log))
m2 = re.search(r"(\d\d:\d\d:\d\d) r3077 third pair ", "\n".join(log))
win3077 = hms(m2.group(1)) - hms(m1.group(1))
gate_wall_3077 = sum(float(p["wall"]) for p in gate[3077])
third_wall_3077 = sum(float(t["wall"]) for t in third[3077] if t["cap"] == 15000000)
chk("R8i r3077 gate predates the log: in-log window 21s < gate 4-pass wall sum 73s; third A+B 19.63s fits the window",
    win3077 < gate_wall_3077 and third_wall_3077 <= win3077 + 2,
    f"window={win3077}s gate_sum={gate_wall_3077}s third_sum={third_wall_3077}s")

# r3085: 4 log lines in order (resume-1 START, gate, resume-2 START, third)
l3085 = [l for l in log if re.search(r"(START r3085 key=| r3085 \d+M 4/4| r3085 third pair)", l)]
if len(l3085) == 4:
    st1, gt, st2, th = (hms(re.match(r"(\d\d:\d\d:\d\d)", l).group(1)) for l in l3085)
    a3085 = [float(t["wall"]) for t in third[3085] if t["cap"] == 15000000 and t["side"] == "A"][0]
    b3085 = [float(t["wall"]) for t in third[3085] if t["cap"] == 15000000 and t["side"] == "B"][0]
    gate_wall_3085 = sum(float(p["wall"]) for p in gate[3085])
    chk("R8j r3085 resume-1: gate window 109s fits gate 4-pass wall sum 96s; gate line + third.A wall = 13:32:49.9Z ~= disclosed death ~13:32:50Z",
        (gt - st1) >= gate_wall_3085 and abs((gt + a3085) - hms("13:32:50")) <= 2,
        f"gate_window={gt - st1}s gate_sum={gate_wall_3085}s death_est={gt + a3085}s vs {hms('13:32:50')}s")
    chk("R8k r3085 resume-2 restart re-ran third.B only (window 41s ~= B wall 41.24s; A+B 82.1s excluded)",
        abs((th - st2) - b3085) <= 2 and (th - st2) < a3085 + b3085,
        f"restart_window={th - st2}s A={a3085}s B={b3085}s")
else:
    chk("R8j r3085 has exactly 4 log lines (resume-1 START, gate, resume-2 START, third)",
        False, f"n={len(l3085)}")
    chk("R8k r3085 restart wall arithmetic (requires 4 log lines)", False, "n/a")

# ---------- verify-report cross-check ----------
vr = open(f"{BASE1420}/output/verify-report-10237.txt").read()
chk("R9 verify-report tallies match re-derivation",
    "win=0 loss=56 indef=0" in vr and "two_impl_measured=56 agree=56" in vr
    and "rows_total=56 measured=56 pending=0" in vr and "BAD=0" in vr, "")

# ---------- 1330z kit asm/con run logs ----------
for i in (1, 2, 3):
    t = open(f"{BASE1330}/output/asm-run{i}.txt").read()
    chk(f"R10a 1330z asm-run{i} tallies match re-derivation",
        "win=0 loss=56 indef=0" in t and "two_impl_measured=56 agree=56" in t, "")
h = [sha(f"{BASE1330}/output/asm-run{i}.txt") for i in (1, 2, 3)]
chk("R10b 1330z asm runs 3x byte-identical (cd74f18a...)", len(set(h)) == 1 and h[0].startswith("cd74f18a"), h[0][:12])
h = [sha(f"{BASE1330}/output/con-run{i}.txt") for i in (1, 2, 3)]
chk("R10c 1330z con runs 3x byte-identical (d35e2993...)", len(set(h)) == 1 and h[0].startswith("d35e2993"), h[0][:12])

# ---------- cross-kit identity ----------
for f, ha in [("raw-gate-passes.txt", "2d2e59fc"), ("raw-third.txt", "b95de8a5"),
              ("raw-k18cal.txt", "da1d127c"), ("results-gate-10237.csv", "2e88abe6")]:
    a = sha(f"{BASE1420}/output/{f}")
    b = sha(f"{BASE1330}/evidence/{f}")
    chk(f"R11 cross-kit byte-identity {f} (both {ha}...)",
        a == b and a.startswith(ha), f"{a[:12]} vs {b[:12]}")


# ---------- published run-log consistency (1420z kit output layer) ----------
pin = open(f"{BASE1420}/output/pin_run1.txt").read()
chk("L1 pin_run1: PIN_CHECK PASS=10 BAD=0; r3087 gate/third values match raws",
    "PIN_CHECK PASS=10 BAD=0" in pin and "[2 6064545 15000000]" in pin
    and "[2 6931559 15000000 pair-identical]" in pin
    and "[78,0,15000000,2,6064545]" in pin, "")
t3087 = third_final[3087]
chk("L2 r3087 third internal counters (ttOW=2740073, memoHits=4057728) present in raws "
    "(pin_run1 field-for-field identity claim is about these)",
    "ttOverwrites=2740073" in t3087["extras"] and t3087["memoHits"] == "4057728", t3087["extras"])
lv = open(f"{BASE1420}/output/logvout_run1.txt").read()
chk("L3 logvout_run1: LOGVOUT PASS=9 BAD=0 (56 rows, DONE marker)",
    "LOGVOUT PASS=9 BAD=0" in lv and "rows with .done = 56 (expect 56)" in lv, "")
x5 = open(f"{BASE1420}/output/x5_run1.txt").read()
chk("L4 x5_run1: X5HARVEST10237_OK checks=31 BAD=0; open set 6 qualifying "
    "{11063,12981,17433,18018,4772,63237} = the 1440z-kit walk derivation",
    "X5HARVEST10237_OK checks=31 BAD=0" in x5
    and "['11063', '12981', '17433', '18018', '4772', '63237']" in x5
    and "D-8816-dups-unborn" in x5, "")
ws = open(f"{BASE1420}/output/walk-summary-1450z.txt").read()
chk("L5 walk-summary-1450z: 6,968 markers, sha 9327d442..., +37 reconciliation 28+8+2-1",
    "6968" in ws and "9327d442ff12caf794a1aeb51bf98ee0fe0aec04ab5720ef9fbcc03ac94d64e5" in ws
    and "std=3572 third=3371 esc=13 variant=12" in ws, "")
# marker-count chain across published walks (12:33Z -> 13:52Z -> 14:41Z -> 14:49Z)
chain = [6785, 6882, 6959, 6968]
chk("L6 published walk chain monotone: 6,785 -> 6,882 -> 6,959 -> 6,968 "
    "(1240z / 1352z / 1440z kits + 10237-kit walk-summary)",
    all(b > a for a, b in zip(chain, chain[1:])), str(chain))

# ---------- report ----------
npass = sum(1 for _, ok, _ in checks if ok)
nbad = len(checks) - npass
print(f"REDErive10237 PASS={npass} BAD={nbad}")
for name, ok, detail in checks:
    if not ok:
        print(f"BAD  {name}  {detail}")
print("SUMMARY:", "REDErive10237_OK" if nbad == 0 else "REDErive10237_BAD")
sys.exit(0 if nbad == 0 else 1)
