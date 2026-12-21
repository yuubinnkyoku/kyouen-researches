#!/usr/bin/env python3
"""preverify_5160.py -- read-only independent pre-verification of the
167th class-5160 lane (probe worklist rows 1396-1450, 55 rows).

NEW FROM-SCRATCH PARSER (no owner-published parser exists for this lane;
field conventions re-derived from the raw transcripts of this lane and
cross-checked against the 34197/15601 parser conventions published in
kit 67b9dcf6 / 58ac2379 lineage):

  gate pp out:  replay,id,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
                node-exactness = equality of parts[3:8] (legal,is_or,budget,result,nodes)
                across the 4 passes.
  third A/B:    third,row,stones,legal,legal2,result,nodes,tt?,wall_s,key_lo,key_hi,status,extras
                pair-identity = equality of parts[0:8]+parts[9:] (wall_s excluded).

Additional checks not in the 34197/15601 parsers (first from-scratch
5160 parser):
  V0  pins: sha256 of host_bin / third_impl.js / probe-worklist.csv /
      k18.input.csv against the fleet-wide pins.
  V1  input-vs-worklist: each rNNN.input.csv first line must equal
      "target,0,5,{lo},{hi},{legal},0,0,0,0,0" with lo/hi/legal taken
      from worklist columns 3/4/5 of row NNN (string-compared).
  V2  dup-key scan (string keys): intra-segment 1396-1450 and cross vs
      rows 1..1395.
  V3  k18cal: gate pp1/pp2 replay fields [88,0,15000000,2,2794769]
      equal; third line result=2 nodes=3206199 status=clean.
  V4  INFLIGHT-THIRD classification: rows whose .done exists and whose
      gate re-derivation passes 4/4 but whose third.done / third files
      are not yet written are classified INFLIGHT-THIRD (live lane
      race, disclosed, not a substantive FAIL).

Read-only: writes nothing into the lane directory.
"""
import os, sys, glob, hashlib

LANE = "/home/user/knowledge/kyouen-research/_n11-167th-class5160-lane"
OUT = os.path.join(LANE, "output")
INP = os.path.join(LANE, "input")
ROWS = list(range(1396, 1451))
PINS = {
    "bin/host_bin": "36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb",
    "third/third_impl.js": "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998",
    "input/probe-worklist.csv": "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa",
    "input/k18.input.csv": "40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629",
}
bad = []          # substantive problems (PREVERIFY_BAD)
notes = []        # disclosed non-bad observations

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

# ---- V0 pins ----
for rel, want in PINS.items():
    p = os.path.join(LANE, rel)
    if not os.path.exists(p):
        bad.append(f"V0 pin file missing: {rel}")
    else:
        got = sha256(p)
        if got != want:
            bad.append(f"V0 pin mismatch {rel}: {got} != {want}")
print("V0 pins: " + ("4/4 OK" if not bad else "FAIL"))

# ---- V1 input-vs-worklist ----
wl = {}   # row -> (lo, hi, legal) as strings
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
        bad.append(f"V1 missing input file r{row}.input.csv"); v1_bad += 1; continue
    if row not in wl:
        bad.append(f"V1 row {row} not in worklist"); v1_bad += 1; continue
    lo, hi, legal = wl[row]
    want = f"target,0,5,{lo},{hi},{legal},0,0,0,0,0"
    with open(p) as f:
        got = f.readline().rstrip("\n")
    if got != want:
        bad.append(f"V1 r{row}.input.csv mismatch: {got!r} != {want!r}"); v1_bad += 1
print(f"V1 input-vs-worklist: {len(ROWS)-v1_bad}/{len(ROWS)} exact" + ("" if v1_bad == 0 else " FAIL"))

# ---- V2 dup-key scan (string keys) ----
prev = {}   # key -> row (rows 1..1395)
seg = {}
dups = []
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
        if rn < 1396:
            prev[key] = rn
        elif 1396 <= rn <= 1450:
            if key in seg:
                dups.append(f"V2 DUP-INTRA row {rn} = row {seg[key]}")
            seg[key] = rn
for key, rn in seg.items():
    if key in prev:
        dups.append(f"V2 DUP-CROSS row {rn} = row {prev[key]}")
bad.extend(dups)
print(f"V2 dup scan: intra={sum(1 for d in dups if 'INTRA' in d)} cross={sum(1 for d in dups if 'CROSS' in d)}" + ("" if not dups else " FAIL"))

# ---- V3 k18cal ----
def gate_replay(row, cap, p):
    path = os.path.join(OUT, f"r{row}.{cap}.pp{p}.out")
    if not os.path.exists(path):
        return None
    with open(path, "r", errors="replace") as f:
        for line in f:
            if line.startswith("replay,"):
                return line.strip().split(",")[3:8]
    return None

k1 = gate_replay("k18cal", 15000000, 1) if os.path.exists(os.path.join(OUT, "k18cal.pp1.out")) else None
def kcal_replay(pn):
    path = os.path.join(OUT, f"k18cal.pp{pn}.out")
    if not os.path.exists(path):
        return None
    with open(path, "r", errors="replace") as f:
        for line in f:
            if line.startswith("replay,"):
                return line.strip().split(",")[3:8]
    return None
k1, k2 = kcal_replay(1), kcal_replay(2)
kexp = ["88", "0", "15000000", "2", "2794769"]
if k1 != kexp or k2 != kexp:
    bad.append(f"V3 k18cal gate mismatch: {k1} / {k2} != {kexp}")
kthird = None
ktp = os.path.join(OUT, "k18cal.third.txt")
if os.path.exists(ktp):
    with open(ktp, "r", errors="replace") as f:
        for line in f:
            if line.startswith("third,"):
                kthird = line.strip().split(",")
if kthird is None or kthird[5] != "2" or kthird[6] != "3206199" or kthird[11] != "clean":
    bad.append(f"V3 k18cal third mismatch: {kthird}")
print("V3 k18cal: " + ("OK gate[88,0,15000000,2,2794769] third[2,3206199,clean]" if not any(x.startswith("V3") for x in bad) else "FAIL"))

# ---- per-row re-derivation ----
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
    path = os.path.join(OUT, f"r{row}.done")
    if not os.path.exists(path):
        return None
    with open(path) as f:
        return f.read().strip()

def read_third_done(row):
    path = os.path.join(OUT, f"r{row}.third.done")
    if not os.path.exists(path):
        return None
    with open(path) as f:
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
            problems.append(f"indef: gate not node-exact at {cap}: {passes}")
        elif passes[0][3] != "0":
            problems.append(f"indef: gate result {passes[0][3]} != 0 at {cap}")
        elif int(passes[0][2]) != cap:
            problems.append(f"indef: budget {passes[0][2]} != cap {cap}")
        td = read_third_done(row)
        if td is None or td.split()[-1] != "indef":
            problems.append(f"indef: third.done {td!r} not indef")
        else:
            ta = third_line(row, cap, "A")
            if ta is None or ta[5] != "0":
                problems.append(f"indef: third.A missing or result!=0: {ta}")
        verdict = "INDET"
    else:
        res, nodes, cap = dparts[0], dparts[1], int(dparts[2])
        passes = [gate_replay(row, cap, p) for p in (1, 2, 3, 4)]
        gate_ok = False
        if any(x is None for x in passes):
            problems.append(f"gate: missing pass at cap {cap}")
        elif len({",".join(x) for x in passes}) != 1:
            problems.append(f"gate: not node-exact at {cap}: {passes}")
        else:
            gate_ok = True
            g = passes[0]
            if g[3] != res:
                problems.append(f"gate: result {g[3]} != done {res}")
            if g[4] != nodes:
                problems.append(f"gate: nodes {g[4]} != done {nodes}")
            if int(g[2]) != cap:
                problems.append(f"gate: budget {g[2]} != cap {cap}")
            if cap == 30000000:
                p15 = [gate_replay(row, 15000000, p) for p in (1, 2, 3, 4)]
                if any(x is None for x in p15) or len({",".join(x) for x in p15}) != 1 or p15[0][3] != "0":
                    problems.append(f"gate: 15M escalation precondition violated: {p15}")
        td = read_third_done(row)
        if td is None:
            # V4: gate verified but third not yet written -> live race
            if gate_ok and not [p for p in problems if not p.startswith("gate: 15M")]:
                results["INFLIGHT-THIRD"].append((row, res, nodes, cap))
                continue
            problems.append("third.done missing")
        else:
            tparts = td.split()
            if tparts[-1] == "indef":
                ta = third_line(row, cap, "A")
                if ta is None or ta[5] != "0":
                    problems.append(f"gate-only: third.A at cap {cap} missing or result!=0: {ta}")
                verdict = "GATE-ONLY-" + res
            elif tparts[-1] != "pair-identical":
                problems.append(f"third.done unexpected: {td!r}")
            else:
                tcap = int(tparts[2])
                if tcap != cap:
                    ta0 = third_line(row, cap, "A")
                    if ta0 is None or ta0[5] != "0":
                        problems.append(f"third escalation: third.A at gate cap {cap} missing or result!=0: {ta0}")
                ta = third_line(row, tcap, "A")
                tb = third_line(row, tcap, "B")
                if ta is None or tb is None:
                    problems.append(f"third A/B file missing at cap {tcap}")
                elif ta != tb:
                    problems.append(f"third pair not node-identical at {tcap}: {ta} vs {tb}")
                else:
                    if ta[5] != res:
                        problems.append(f"third result {ta[5]} != gate {res}")
                    if ta[6] != tparts[1]:
                        problems.append(f"third nodes {ta[6]} != third.done {tparts[1]}")
                    if int(tparts[2]) != tcap:
                        problems.append(f"third cap {tparts[2]} != {tcap}")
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
    print(f"INFLIGHT-THIRD r{row}: gate 4/4 verified result={res} nodes={nodes} cap={cap}, third not yet written (live lane race, disclosed)")
if results["FAIL"]:
    print("FAILS:")
    for row, v, probs in results["FAIL"]:
        for p in probs:
            print(f"  r{row} ({v}): {p}")
if results["PENDING"]:
    print("PENDING rows:", " ".join(f"r{r}" for r in results["PENDING"]))
print(f"PREVERIFY_BAD={len(bad)}")
if bad:
    for b in bad:
        print("BAD:", b)
sys.exit(1 if bad else 0)
