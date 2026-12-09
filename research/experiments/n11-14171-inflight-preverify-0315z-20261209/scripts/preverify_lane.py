#!/usr/bin/env python3
"""preverify_lane.py LANE_DIR FIRST_ROW LAST_ROW -- generic read-only
owner-run integrity audit of an n11 lane, adapted from the from-scratch
5160 parser (preverify_5160.py, kit 5e0cc901) with identical V0-V4
checks. Re-derives every completed row's verdict from raw transcripts
(no .done trust). Read-only."""
import os, sys, hashlib

LANE = sys.argv[1]
FIRST, LAST = int(sys.argv[2]), int(sys.argv[3])
OUT = os.path.join(LANE, "output")
INP = os.path.join(LANE, "input")
ROWS = list(range(FIRST, LAST + 1))
PINS = {
    "bin/host_bin": "36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb",
    "third/third_impl.js": "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998",
    "input/probe-worklist.csv": "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa",
    "input/k18.input.csv": "40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629",
}
bad = []

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

for rel, want in PINS.items():
    p = os.path.join(LANE, rel)
    if not os.path.exists(p):
        bad.append(f"V0 pin file missing: {rel}")
    elif sha256(p) != want:
        bad.append(f"V0 pin mismatch {rel}")
print("V0 pins: " + ("4/4 OK" if not any(x.startswith("V0") for x in bad) else "FAIL"))

wl = {}
with open(os.path.join(INP, "probe-worklist.csv")) as f:
    for line in f:
        parts = line.rstrip("\n").split(",")
        if not parts[0] or parts[0] == "row":
            continue
        try:
            rn = int(parts[0])
        except ValueError:
            continue
        wl[rn] = (parts[2], parts[3], parts[4])
v1_bad = 0
for row in ROWS:
    p = os.path.join(INP, f"r{row}.input.csv")
    if not os.path.exists(p):
        bad.append(f"V1 missing input r{row}.input.csv"); v1_bad += 1; continue
    lo, hi, legal = wl[row]
    want = f"target,0,5,{lo},{hi},{legal},0,0,0,0,0"
    with open(p) as f:
        got = f.readline().rstrip("\n")
    if got != want:
        bad.append(f"V1 r{row}.input.csv mismatch"); v1_bad += 1
print(f"V1 input-vs-worklist: {len(ROWS)-v1_bad}/{len(ROWS)} exact" + ("" if v1_bad == 0 else " FAIL"))

prev, seg, dups = {}, {}, []
with open(os.path.join(INP, "probe-worklist.csv")) as f:
    for line in f:
        parts = line.rstrip("\n").split(",")
        if not parts[0] or parts[0] == "row":
            continue
        try:
            rn = int(parts[0])
        except ValueError:
            continue
        key = parts[2] + ":" + parts[3]
        if rn < FIRST:
            prev[key] = rn
        elif FIRST <= rn <= LAST:
            if key in seg:
                dups.append(f"V2 DUP-INTRA row {rn} = row {seg[key]}")
            seg[key] = rn
for key, rn in seg.items():
    if key in prev:
        dups.append(f"V2 DUP-CROSS row {rn} = row {prev[key]}")
bad.extend(dups)
print(f"V2 dup scan: intra={sum(1 for d in dups if 'INTRA' in d)} cross={sum(1 for d in dups if 'CROSS' in d)}" + ("" if not dups else " FAIL"))

def gate_replay(row, cap, p):
    path = os.path.join(OUT, f"r{row}.{cap}.pp{p}.out")
    if not os.path.exists(path):
        return None
    with open(path, "r", errors="replace") as f:
        for line in f:
            if line.startswith("replay,"):
                return line.strip().split(",")[3:8]
    return None

def kcal_replay(pn):
    path = os.path.join(OUT, f"k18cal.pp{pn}.out")
    if not os.path.exists(path):
        return None
    with open(path, "r", errors="replace") as f:
        for line in f:
            if line.startswith("replay,"):
                return line.strip().split(",")[3:8]
    return None

kexp = ["88", "0", "15000000", "2", "2794769"]
k1, k2 = kcal_replay(1), kcal_replay(2)
if k1 != kexp or k2 != kexp:
    bad.append(f"V3 k18cal gate mismatch: {k1} / {k2}")
kthird = None
ktp = os.path.join(OUT, "k18cal.third.txt")
if os.path.exists(ktp):
    with open(ktp, "r", errors="replace") as f:
        for line in f:
            if line.startswith("third,"):
                kthird = line.strip().split(",")
if kthird is None or kthird[5] != "2" or kthird[6] != "3206199" or kthird[11] != "clean":
    bad.append(f"V3 k18cal third mismatch: {kthird}")
print("V3 k18cal: " + ("OK" if not any(x.startswith("V3") for x in bad) else "FAIL"))

def third_line(row, cap, side):
    path = os.path.join(OUT, f"r{row}.third.{side}.{cap}")
    if not os.path.exists(path):
        return None
    with open(path, "r", errors="replace") as f:
        for line in f:
            if line.startswith("third,"):
                parts = line.strip().split(",")
                return parts[0:8] + parts[9:]
    return None

def read_done(row):
    p = os.path.join(OUT, f"r{row}.done")
    if not os.path.exists(p):
        return None
    with open(p) as f:
        return f.read().strip()

def read_third_done(row):
    p = os.path.join(OUT, f"r{row}.third.done")
    if not os.path.exists(p):
        return None
    with open(p) as f:
        return f.read().strip()

results = {"PASS": [], "FAIL": [], "PENDING": [], "INFLIGHT-THIRD": []}
for row in ROWS:
    done = read_done(row)
    if done is None:
        results["PENDING"].append(row)
        continue
    dparts = done.split()
    problems = []
    if dparts[-1] == "indef":
        cap = int(dparts[2])
        passes = [gate_replay(row, cap, p) for p in (1, 2, 3, 4)]
        if any(x is None for x in passes):
            problems.append(f"indef: missing gate pass at cap {cap}")
        elif len({",".join(x) for x in passes}) != 1:
            problems.append(f"indef: gate not node-exact at {cap}")
        elif passes[0][3] != "0":
            problems.append(f"indef: gate result {passes[0][3]} != 0")
        elif int(passes[0][2]) != cap:
            problems.append(f"indef: budget != cap")
        td = read_third_done(row)
        if td is None or td.split()[-1] != "indef":
            problems.append(f"indef: third.done {td!r} not indef")
        else:
            ta = third_line(row, cap, "A")
            if ta is None or ta[5] != "0":
                problems.append("indef: third.A missing or result!=0")
        verdict = "INDET"
    else:
        res, nodes, cap = dparts[0], dparts[1], int(dparts[2])
        passes = [gate_replay(row, cap, p) for p in (1, 2, 3, 4)]
        gate_ok = False
        if any(x is None for x in passes):
            problems.append(f"gate: missing pass at cap {cap}")
        elif len({",".join(x) for x in passes}) != 1:
            problems.append(f"gate: not node-exact at {cap}")
        else:
            gate_ok = True
            g = passes[0]
            if g[3] != res:
                problems.append(f"gate: result {g[3]} != done {res}")
            if g[4] != nodes:
                problems.append(f"gate: nodes {g[4]} != done {nodes}")
            if int(g[2]) != cap:
                problems.append(f"gate: budget != cap")
            if cap == 30000000:
                p15 = [gate_replay(row, 15000000, p) for p in (1, 2, 3, 4)]
                if any(x is None for x in p15) or len({",".join(x) for x in p15}) != 1 or p15[0][3] != "0":
                    problems.append("gate: 15M escalation precondition violated")
        td = read_third_done(row)
        if td is None:
            if gate_ok and not [p for p in problems if not p.startswith("gate: 15M")]:
                results["INFLIGHT-THIRD"].append((row, res, nodes, cap))
                continue
            problems.append("third.done missing")
        else:
            tparts = td.split()
            if tparts[-1] == "indef":
                ta = third_line(row, cap, "A")
                if ta is None or ta[5] != "0":
                    problems.append(f"gate-only: third.A missing or result!=0 at {cap}")
                verdict = "GATE-ONLY-" + res
            elif tparts[-1] != "pair-identical":
                problems.append(f"third.done unexpected: {td!r}")
            else:
                tcap = int(tparts[2])
                if tcap != cap:
                    ta0 = third_line(row, cap, "A")
                    if ta0 is None or ta0[5] != "0":
                        problems.append(f"third escalation: third.A at gate cap {cap} missing or result!=0")
                ta = third_line(row, tcap, "A")
                tb = third_line(row, tcap, "B")
                if ta is None or tb is None:
                    problems.append(f"third A/B file missing at cap {tcap}")
                elif ta != tb:
                    problems.append(f"third pair not node-identical at {tcap}")
                else:
                    if ta[5] != res:
                        problems.append(f"third result {ta[5]} != gate {res}")
                    if ta[6] != tparts[1]:
                        problems.append("third nodes != third.done")
                    if int(ta[3]) != int(passes[0][0]):
                        problems.append("third legal != gate legal")
        verdict = "WIN" if res == "1" else ("LOSS" if res == "2" else f"res{res}")
    if problems:
        results["FAIL"].append((row, verdict, problems))
        bad.extend(f"r{row}: {p}" for p in problems)
    else:
        results["PASS"].append((row, verdict))

print(f"rows total={len(ROWS)} PASS={len(results['PASS'])} FAIL={len(results['FAIL'])} PENDING={len(results['PENDING'])} INFLIGHT-THIRD={len(results['INFLIGHT-THIRD'])}")
w = sum(1 for _, v in results["PASS"] if v == "WIN")
l = sum(1 for _, v in results["PASS"] if v == "LOSS")
i = sum(1 for _, v in results["PASS"] if v == "INDET")
print(f"PASS verdicts: {w} WIN / {l} LOSS / {i} INDET")
for row, res, nodes, cap in results["INFLIGHT-THIRD"]:
    print(f"INFLIGHT-THIRD r{row}: gate 4/4 verified result={res} nodes={nodes} cap={cap}, third not yet written")
for row, v, probs in results["FAIL"]:
    for p in probs:
        print(f"  FAIL r{row} ({v}): {p}")
if results["PENDING"]:
    print("PENDING rows:", " ".join(f"r{r}" for r in results["PENDING"]))
print(f"PREVERIFY_BAD={len(bad)}")
sys.exit(1 if bad else 0)
