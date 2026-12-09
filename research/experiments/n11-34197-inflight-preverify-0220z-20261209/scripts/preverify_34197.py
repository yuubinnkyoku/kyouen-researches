#!/usr/bin/env python3
"""preverify_34197.py -- read-only independent pre-verification of the
217th class-34197 lane (probe worklist rows 3004-3059, 56 rows).

Re-derives each completed row's verdict from the raw gate/third files
only (no .done trust, no assemble_lane25835.py reuse) and cross-checks
against the .done / .third.done markers. Read-only: writes nothing into
the lane directory. Reports per-row PASS/FAIL and a summary.

Field conventions (from raw transcripts):
  gate pp out:  replay,id,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
                node-exactness = equality of parts[3:8] (legal,is_or,budget,result,nodes)
                across the 4 passes.
  third A/B:    third,row,stones,legal,legal2,result,nodes,tt?,wall_s,key_lo,key_hi,status,extras
                pair-identity = equality of parts[0:8]+parts[9:] (wall_s excluded).
"""
import os, sys, glob, json

LANE = "/home/user/knowledge/kyouen-research/_n11-217th-class34197-lane"
OUT = os.path.join(LANE, "output")
ROWS = list(range(3004, 3060))

def gate_replay(row, cap, p):
    path = os.path.join(OUT, f"r{row}.{cap}.pp{p}.out")
    if not os.path.exists(path):
        return None
    with open(path, "r", errors="replace") as f:
        for line in f:
            if line.startswith("replay,"):
                return line.strip().split(",")[3:8]  # legal,is_or,budget,result,nodes
    return None

def third_line(row, cap, side):
    path = os.path.join(OUT, f"r{row}.third.{side}.{cap}")
    if not os.path.exists(path):
        return None
    with open(path, "r", errors="replace") as f:
        for line in f:
            if line.startswith("third,"):
                parts = line.strip().split(",")
                return parts[0:8] + parts[9:]  # wall_s excluded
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

results = {"PASS": [], "FAIL": [], "PENDING": []}
fails = []

for row in ROWS:
    done = read_done(row)
    if done is None:
        results["PENDING"].append(row)
        continue
    dparts = done.split()
    # find caps with gate passes
    caps = sorted({int(os.path.basename(p).split(".")[1]) for p in glob.glob(os.path.join(OUT, f"r{row}.*.pp*.out"))})
    problems = []
    if dparts[-1] == "indef":
        # expect 4/4 node-exact result=0 at the highest cap (30M protocol)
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
        if any(x is None for x in passes):
            problems.append(f"gate: missing pass at cap {cap}")
        elif len({",".join(x) for x in passes}) != 1:
            problems.append(f"gate: not node-exact at {cap}: {passes}")
        else:
            g = passes[0]
            if g[3] != res:
                problems.append(f"gate: result {g[3]} != done {res}")
            if g[4] != nodes:
                problems.append(f"gate: nodes {g[4]} != done {nodes}")
            if int(g[2]) != cap:
                problems.append(f"gate: budget {g[2]} != cap {cap}")
            # 15M INDET must have escalated: if cap==30M, 15M passes must be result=0
            if cap == 30000000:
                p15 = [gate_replay(row, 15000000, p) for p in (1, 2, 3, 4)]
                if any(x is None for x in p15) or len({",".join(x) for x in p15}) != 1 or p15[0][3] != "0":
                    problems.append(f"gate: 15M escalation precondition violated: {p15}")
        td = read_third_done(row)
        if td is None:
            problems.append("third.done missing")
        else:
            tparts = td.split()
            if tparts[-1] == "indef":
                # gate resolved but third INDET at the gate cap -> gate-only row
                # (r1538/r1560 precedent: needs a third-60M battery at closeout)
                ta = third_line(row, cap, "A")
                if ta is None or ta[5] != "0":
                    problems.append(f"gate-only: third.A at cap {cap} missing or result!=0: {ta}")
                verdict = "GATE-ONLY-" + verdict
            elif tparts[-1] != "pair-identical":
                problems.append(f"third.done unexpected: {td!r}")
            else:
                tcap = int(tparts[2])
                if tcap != cap:
                    # third escalated beyond the gate cap: third at gate cap must be INDET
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
                    if int(ta[3]) != int(gate_replay(row, cap, 1)[0]):
                        problems.append("third legal != gate legal")
        verdict = "WIN" if res == "1" else ("LOSS" if res == "2" else f"res{res}")
    if problems:
        results["FAIL"].append((row, verdict, problems))
        fails.extend((row, p) for p in problems)
    else:
        results["PASS"].append((row, verdict))

print(f"rows total={len(ROWS)} PASS={len(results['PASS'])} FAIL={len(results['FAIL'])} PENDING={len(results['PENDING'])}")
w = sum(1 for _, v in results["PASS"] if v == "WIN")
l = sum(1 for _, v in results["PASS"] if v == "LOSS")
i = sum(1 for _, v in results["PASS"] if v == "INDET")
print(f"PASS verdicts: {w} WIN / {l} LOSS / {i} INDET")
if results["FAIL"]:
    print("FAILS:")
    for row, v, probs in results["FAIL"]:
        for p in probs:
            print(f"  r{row} ({v}): {p}")
if results["PENDING"]:
    print("PENDING rows:", " ".join(f"r{r}" for r in results["PENDING"]))
sys.exit(1 if fails else 0)
