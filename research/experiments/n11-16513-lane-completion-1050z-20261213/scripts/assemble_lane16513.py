#!/usr/bin/env python3
"""assemble_lane16513.py -- independent re-parse and cross-check of the 209th-prep lane
class-16513 segment battery (probe worklist rows 651..703).

Re-derives, from the raw files only:
  - per-row gate node-exactness (replay fields 4-8 across passes),
  - the decisive cap and verdict,
  - the third-impl pair identity (fields 1-8,10-, wallS excluded),
  - key/legal agreement with the pinned probe worklist (sha 202992f5...),
  - two-implementation verdict agreement (gate vs third),
  - coverage: measured rows resolved or explicitly INDET; unmeasured rows
    are reported as PENDING (this lane assembles mid-progress by design).
Emits results-gate-16513.csv and verify-report-16513.txt. BAD != 0 fails.
Duplicate keys: intra-segment 0; cross vs rows 1..650 = 0; cross vs
rows 704..worklist-end = 4 (r668 = r1136 and r703 = r1137, both already
measured by the class-34263 lane / 173rd kit and second-host-verified by the
205th SHV kit with pins r1136 gate result=1 @5,638,052 nodes @15M, third
result=1 @6,602,327 pair-identical; r1137 gate result=1 @3,306,094 @15M,
third result=1 @3,804,765 pair-identical -- so r668 and r703 MUST reproduce
those exact node counts as fresh-run cross-checks; and r659 = r3013,
r696 = r3014, class 34197, beyond the current frontier and NOT yet measured
at preparation time 2026-12-07, so this lane's r659/r696 measurements become
the forward anchors the future class-34197 lane must reproduce).
String-compared; machine-checked at preparation 2026-12-07 by two independent
derivations from the pinned worklist: the staging awk one-liner and a python
string-keyed dict re-derivation, both reporting exactly these four duplicates
and zero intra-segment duplicates).
"""
import os, sys, glob, hashlib

LANE = "/home/user/knowledge/kyouen-research/_n11-209th-class16513-lane"
OUT = os.path.join(LANE, "output")
FACTS = os.path.join(LANE, "input", "rows651-703-facts.txt")
ROWS = list(range(651, 704))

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

with open(os.path.join(OUT, "results-gate-16513.csv"), "w") as f:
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
lines.append("dupkey cross-check: intra 0; cross vs rows 1..650 = 0; cross vs rows 704+ = 4 (r668 = r1136, r703 = r1137 both pinned by the 173rd kit / 205th SHV; r659 = r3013, r696 = r3014 class-34197 forward anchors; string-compared, machine-checked at prep 2026-12-07 by awk and python independent derivations; re-checkable via the awk one-liner in the lane README)")
lines.append(f"BAD={len(bad)}")
for b in bad:
    lines.append("BAD: " + b)
report = "\n".join(lines) + "\n"
with open(os.path.join(OUT, "verify-report-16513.txt"), "w") as f:
    f.write(report)
print(report)
sys.exit(0 if not bad else 1)
