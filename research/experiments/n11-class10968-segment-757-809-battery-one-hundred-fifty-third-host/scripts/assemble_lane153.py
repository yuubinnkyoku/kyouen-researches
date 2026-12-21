#!/usr/bin/env python3
"""assemble_lane153.py -- independent re-parse and cross-check of the 153rd-host
class-10968 segment battery (probe worklist rows 757..809).

Re-derives, from the raw files only:
  - per-row gate node-exactness (replay fields 4-8 across passes),
  - the decisive cap and verdict,
  - the third-impl pair identity (fields 1-8,10-, wallS excluded),
  - key/legal agreement with the pinned probe worklist (sha 202992f5...),
  - two-implementation verdict agreement (gate vs third),
  - coverage: measured rows resolved or explicitly INDET; unmeasured rows
    are reported as PENDING (this lane assembles mid-progress by design).
Emits results-gate-10968.csv and verify-report-10968.txt. BAD != 0 fails.
Duplicate-key cross-check: r762 shares its key with in-chain r299
(class 8106, in_chain verdict 2 / nodes 4,864,344 / closed_by k613 per the
92nd-host in-chain rows CSV); the measured r762 verdict is compared
against that published in-chain verdict.
"""
import os, sys, glob, hashlib

LANE = "/home/user/knowledge/kyouen-research/_n11-153rd-class10968-lane"
OUT = os.path.join(LANE, "output")
FACTS = os.path.join(LANE, "input", "rows757-809-facts.txt")
ROWS = list(range(757, 810))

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
    # gate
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
    # legal advisory check (gate field 0 of f4-8 is legal)
    if gres is not None or (f15[0] is not None):
        try:
            legal_gate = int(f15[0].split(",")[0])
            if legal_gate != legal_adv:
                bad.append(f"r{row}: legal gate={legal_gate} advisory={legal_adv}")
        except Exception:
            bad.append(f"r{row}: legal parse fail")
    # third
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
        # INDET at this cap; keep the raw, continue to next cap
    # legal derived check (third fields 3/4 = declared/derived)
    if tres is not None:
        ap = A.split(",")
        if int(ap[3]) != legal_adv or int(ap[4]) != legal_adv:
            bad.append(f"r{row}: third legal declared/derived {ap[3]}/{ap[4]} vs advisory {legal_adv}")
    # two-impl agree
    if gres in (1, 2) and tres in (1, 2) and gres != tres:
        bad.append(f"r{row}: two-impl DISAGREE gate={gres} third={tres}")
    if gres == 1: win_rows.append(row)
    elif gres == 2: loss_rows.append(row)
    results.append((row, key, legal_adv, gcap, gres, gnodes, tres, tnodes, tcap, tpair))

with open(os.path.join(OUT, "results-gate-10968.csv"), "w") as f:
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
# duplicate-key cross-check r762 vs in-chain r299 (92nd-host in-chain rows CSV:
# 299,8106,1152926194711199744,0,2,4864344,k613 -- verdict 2 LOSS)
V299 = 2
N299 = 4864344
if any(r[0] == 762 for r in results):
    r762 = next((r for r in results if r[0] == 762), None)
    if r762 is not None and r762[4] in (1, 2):
        if r762[4] == V299:
            lines.append(f"dupkey r762==r299 verdict agree (LOSS); r299 in-chain nodes={N299} (k613)")
        else:
            bad.append(f"r762: dupkey DISAGREE vs in-chain r299 gate={r762[4]} chain={V299}")
    else:
        lines.append("dupkey r762/r299 cross-check not evaluable (r762 unresolved)")
else:
    lines.append("dupkey r762/r299 cross-check skipped (r762 unmeasured)")
lines.append(f"BAD={len(bad)}")
for b in bad:
    lines.append("BAD: " + b)
report = "\n".join(lines) + "\n"
with open(os.path.join(OUT, "verify-report-10968.txt"), "w") as f:
    f.write(report)
print(report)
sys.exit(0 if not bad else 1)
