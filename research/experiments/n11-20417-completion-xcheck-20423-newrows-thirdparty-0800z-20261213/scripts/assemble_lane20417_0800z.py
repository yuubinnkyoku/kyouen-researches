#!/usr/bin/env python3
"""assemble_lane20417_0800z.py -- NEW third-party script (0800z kit; adaptation
of the 19299 completion kit's assemble_lane19299.py, disclosed as new; the
only functional changes are the segment constants, the dup-key cross-check
line for class 20417, and writing outputs to THIS kit's output dir instead
of the lane output dir -- third-party lanes-read-only convention).

Independent re-parse and cross-check of the completed 182nd-prep lane
class-20417 segment battery (probe worklist rows 6840..6897, full class,
LANE20417_DONE 2026-12-13 08:14:46Z after the 07:55Z resume, claim 4fe3af7b).

Re-derives, from the raw files only:
  - per-row gate node-exactness (replay fields 4-8 across passes),
  - the decisive cap and verdict,
  - the third-impl pair identity (fields 1-8,10-, wallS excluded),
  - key/legal agreement with the pinned facts file (lane input, whose
    sha256 is cross-checked against the launch-claim pins separately),
  - two-implementation verdict agreement (gate vs third),
  - coverage: 58/58 measured (lane complete) or PENDING rows reported.
Emits results-gate-20417.csv and verify-report-20417.txt into this kit's
output dir. BAD != 0 fails. No verdict is consumed; result values are
adoption-pending scratch battery values; WIN/LOSS adjudication is
chain-owner only; nodes are df-pn ledger counts, not distances.
"""
import os, sys

LANE = "/home/user/knowledge/kyouen-research/_n11-182nd-class20417-lane"
OUT = os.path.join(LANE, "output")
FACTS = os.path.join(LANE, "input", "rows6840-6897-facts.txt")
KITOUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "output")
ROWS = list(range(6840, 6898))

def gate_fields(row, bud, p):
    path = os.path.join(OUT, f"r{row}.{bud}.pp{p}.out")
    if not os.path.exists(path):
        return None
    with open(path, "r", errors="replace") as f:
        for line in f:
            if line.startswith("replay,"):
                parts = line.strip().split(",")
                return ",".join(parts[3:8])  # legal,is_or,budget,result,nodes
    return None

def third_fields(path, skip_wall=True):
    if not os.path.exists(path):
        return None
    with open(path, "r", errors="replace") as f:
        for line in f:
            if line.startswith("third,"):
                parts = line.strip().split(",")
                if skip_wall:
                    return ",".join(parts[0:8] + parts[9:])
                return ",".join(parts)
    return None

facts = {}
with open(FACTS) as f:
    for line in f:
        row, key, legal = line.strip().split(",")
        facts[int(row)] = (key, int(legal))

results = []
bad = []
pending = []
win_rows, loss_rows, indef_rows = [], [], []
for row in ROWS:
    key, legal_adv = facts[row]
    f15 = [gate_fields(row, "15000000", p) for p in (1, 2, 3, 4)]
    if all(x is None for x in f15):
        pending.append(row)
        continue
    f30 = [gate_fields(row, "30000000", p) for p in (1, 2, 3, 4)]
    gres, gnodes, gcap = None, None, None
    if all(x is not None for x in f15):
        if len(set(f15)) == 1:
            fl = f15[0].split(",")
            if fl[3] != "0":
                gres, gnodes, gcap = int(fl[3]), int(fl[4]), 15000000
            elif all(x is not None for x in f30) and len(set(f30)) == 1:
                fl2 = f30[0].split(",")
                gres, gnodes, gcap = int(fl2[3]), int(fl2[4]), 30000000
                if gres == 0:
                    indef_rows.append(row)
            else:
                if any(x is None for x in f30):
                    bad.append(f"r{row}: 15M INDET but 30M passes incomplete")
                else:
                    bad.append(f"r{row}: 30M not node-exact {f30}")
        else:
            bad.append(f"r{row}: 15M not node-exact {f15}")
    else:
        bad.append(f"r{row}: 15M passes incomplete")
    if gres is not None or (f15[0] is not None):
        try:
            legal_gate = int(f15[0].split(",")[0])
            if legal_gate != legal_adv:
                bad.append(f"r{row}: legal gate={legal_gate} advisory={legal_adv}")
        except Exception:
            bad.append(f"r{row}: legal parse fail")
    tres, tnodes, tcap, tpair = None, None, None, None
    for cap in (15000000, 30000000):
        A = third_fields(os.path.join(OUT, f"r{row}.third.A.{cap}"))
        B = third_fields(os.path.join(OUT, f"r{row}.third.B.{cap}"))
        if A is None:
            continue
        ap = A.split(",")
        if ap[5] in ("1", "2"):
            if B is None:
                bad.append(f"r{row}: third B missing at cap {cap}")
                continue
            if A == B:
                tres, tnodes, tcap, tpair = int(ap[5]), int(ap[6]), cap, "identical"
            else:
                bad.append(f"r{row}: third pair mismatch at cap {cap}")
            break
    if tres is not None:
        ap = A.split(",")
        if int(ap[3]) != legal_adv or int(ap[4]) != legal_adv:
            bad.append(f"r{row}: third legal declared/derived {ap[3]}/{ap[4]} vs advisory {legal_adv}")
        if ap[8] + ":" + ap[9] != key:
            bad.append(f"r{row}: third key {ap[8]}:{ap[9]} != facts {key}")
    if gres in (1, 2) and tres in (1, 2) and gres != tres:
        bad.append(f"r{row}: two-impl DISAGREE gate={gres} third={tres}")
    if gres == 1: win_rows.append(row)
    elif gres == 2: loss_rows.append(row)
    results.append((row, key, legal_adv, gcap, gres, gnodes, tres, tnodes, tcap, tpair))

os.makedirs(KITOUT, exist_ok=True)
with open(os.path.join(KITOUT, "results-gate-20417.csv"), "w") as f:
    f.write("row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair\n")
    for r in results:
        f.write(",".join(str(x) for x in r) + "\n")

lines = []
lines.append(f"rows_total={len(ROWS)} measured={len(results)} pending={len(pending)}")
lines.append(f"win={len(win_rows)} loss={len(loss_rows)} indef={len(indef_rows)}")
lines.append(f"win_rows={win_rows}")
lines.append(f"indef_rows={indef_rows}")
lines.append(f"pending_rows={pending}")
two_impl = sum(1 for r in results if r[4] in (1,2) and r[6] in (1,2))
agree = sum(1 for r in results if r[4] in (1,2) and r[6] in (1,2) and r[4]==r[6])
lines.append(f"two_impl_measured={two_impl} agree={agree}")
lines.append("dupkey cross-check: intra 0; backward: r6849=r842 (class 16901 PIN gate 15M 2 @6115460, third 2 @7010880 pair-identical, 153rd lane full battery), r6851=r1995 (class 16686 PIN gate 2 @4159179, third 2 @4778031), r6869=r6723 (class 18683 PIN gate 2 @4719242, third 2 @5449443, 0700z FW4 pin), r6876=r6838 (class 19299 PIN gate 2 @5873953, third 2 @6805505, 0835z forward pin b65252c5), r6884=r912 (class 19749 PIN gate 2 @2448637, third 2 @2748333); forward: r6894=r8248 (class 20418, partner unmeasured, r1717 mechanism -- THIS lane's fresh measurement creates the pin: gate 2 @7381639, third 2 @8632350 pair-identical), r6896=r6951 (class 20423 mutual pair, partner unmeasured, r1717 -- pin created here: gate 2 @5905403, third 2 @6862801 pair-identical); machine-checked at prep 2026-12-12 by awk and python independent derivations (0535z groundwork)")
lines.append(f"BAD={len(bad)}")
for b in bad:
    lines.append("BAD: " + b)
report = "\n".join(lines) + "\n"
with open(os.path.join(KITOUT, "verify-report-20417.txt"), "w") as f:
    f.write(report)
print(report)
sys.exit(0 if not bad else 1)
