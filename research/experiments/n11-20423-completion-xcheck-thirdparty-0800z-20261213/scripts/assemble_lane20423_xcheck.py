#!/usr/bin/env python3
"""assemble_lane20423_xcheck.py -- third-party script (0800z session,
20423-completion xcheck preparation; adaptation of the 0800z kit's
assemble_lane20417_0800z.py, itself adapted from the 19299 completion
kit's assembler; disclosed as new; the only functional changes are the
segment constants, the dup-key cross-check line for class 20423, and
writing outputs to THIS prep dir -- third-party lanes-read-only
convention).

Independent re-parse and cross-check of the 183rd-prep lane class-20423
segment battery (probe worklist rows 6898..6955, full class, in flight
at prep time; LANE20423_DONE not yet observed).

Re-derives, from the raw files only:
  - per-row gate node-exactness (replay fields 4-8 across passes),
  - the decisive cap and verdict,
  - the third-impl pair identity (fields 1-8,10-, wallS excluded),
  - key/legal agreement with the pinned facts file (lane input, whose
    sha256 is cross-checked against the launch-claim pins separately),
  - two-implementation verdict agreement (gate vs third),
  - coverage: 58/58 measured (lane complete) or PENDING rows reported.
Emits results-gate-20423.csv and verify-report-20423.txt into this
prep dir. BAD != 0 fails. No verdict is consumed; result values are
adoption-pending scratch battery values; WIN/LOSS adjudication is
chain-owner only; nodes are df-pn ledger counts, not distances.
"""
import os, sys

LANE = "/home/user/knowledge/kyouen-research/_n11-183rd-class20423-lane"
OUT = os.path.join(LANE, "output")
FACTS = os.path.join(LANE, "input", "rows6898-6955-facts.txt")
KITOUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "output")
ROWS = list(range(6898, 6956))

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
with open(os.path.join(KITOUT, "results-gate-20423.csv"), "w") as f:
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
lines.append("dupkey cross-check (lane README, prep 2026-12-08): intra 0; backward 6: r6907=r835 (class 16901 PIN 153rd lane, gate 15M 2 @5755092, third 2 @6623275 pair-identical), r6909=r1994 (class 16686, r1717: THIS lane measured first, pin created gate 2 @5181462, third 2 @5984537), r6927=r6717 (class 18683, r1717: THIS lane measured first, pin created gate 2 @12132825, third 2 @14301147), r6936=r6837 (class 19299, r1717: partner 19299 lane completed 2026-12-13 07:59Z first, pin gate 2 @5494263, third 2 @6297139, DISCHARGED 2026-12-13 09:13Z node-exact), r6942=r914 (class 19749 PIN 153rd lane, gate 15M 2 @2731189, third 2 @3078646), r6951=r6896 (class 20417 MUTUAL pair, r1717: 20417 side landed first 2026-12-13, pin gate 2 @5905403, third 2 @6862801, DISCHARGED 2026-12-13 09:40Z node-exact); forward 1: r6952=r8252 (class 20418, unmeasured, no lane, r1717); machine-checked at prep by awk and python independent derivations (2026-12-08 staging session)")
lines.append(f"BAD={len(bad)}")
for b in bad:
    lines.append("BAD: " + b)
report = "\n".join(lines) + "\n"
with open(os.path.join(KITOUT, "verify-report-20423.txt"), "w") as f:
    f.write(report)
print(report)
sys.exit(0 if not bad else 1)
