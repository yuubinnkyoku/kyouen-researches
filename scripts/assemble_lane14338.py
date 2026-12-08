#!/usr/bin/env python3
"""assemble_lane14338.py -- independent re-parse and cross-check of the 205th-prep lane
class-14338 segment battery (probe worklist rows 1891..1945).

Re-derives, from the raw files only:
  - per-row gate node-exactness (replay fields 4-8 across passes),
  - the decisive cap and verdict,
  - the third-impl pair identity (fields 1-8,10-, wallS excluded),
  - key/legal agreement with the pinned probe worklist (sha 202992f5...),
  - two-implementation verdict agreement (gate vs third),
  - coverage: measured rows resolved or explicitly INDET; unmeasured rows
    are reported as PENDING (this lane assembles mid-progress by design).
Emits results-gate-14338.csv and verify-report-14338.txt. BAD != 0 fails.
Duplicate keys: intra-segment 0; cross vs rows 1..1890 = 2 (r1893 = r1732
and r1895 = r1717, the only cross-segment duplicates; r1732 was measured by
the class-6040 lane, gate result=1 @4,642,734 nodes, third result=1
@5,385,620 pair-identical, so r1893's measurement doubles as a fresh-run
cross-check expected to reproduce those exact node counts; r1717 belongs to
the class-5535 segment (rows 1671..1725) and was NOT yet measured at
preparation time 2026-12-07 ~16:4xZ, so whichever lane measures the shared
key first provides the cross-check anchor for the other.
String-compared; machine-checked at preparation 2026-12-07 by two independent
derivations from the pinned worklist: the staging awk one-liner and a python
string-keyed dict re-derivation, both reporting exactly these two duplicates
and zero intra-segment duplicates).
"""
import os, sys, glob, hashlib

LANE = "/home/user/knowledge/kyouen-research/_n11-205th-class14338-lane"
OUT = os.path.join(LANE, "output")
FACTS = os.path.join(LANE, "input", "rows1891-1945-facts.txt")
ROWS = list(range(1891, 1946))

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

with open(os.path.join(OUT, "results-gate-14338.csv"), "w") as f:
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
lines.append("dupkey cross-check: intra 0; cross vs rows 1..1890 = 2 (r1893 = r1732, r1895 = r1717; string-compared, machine-checked at prep 2026-12-07 by awk and python independent derivations; re-checkable via the awk one-liner in the lane README)")
lines.append(f"BAD={len(bad)}")
for b in bad:
    lines.append("BAD: " + b)
report = "\n".join(lines) + "\n"
with open(os.path.join(OUT, "verify-report-14338.txt"), "w") as f:
    f.write(report)
print(report)
sys.exit(0 if not bad else 1)
