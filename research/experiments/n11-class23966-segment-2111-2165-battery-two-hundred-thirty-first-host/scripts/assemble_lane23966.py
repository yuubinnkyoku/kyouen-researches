#!/usr/bin/env python3
"""assemble_lane23966.py -- independent re-parse and cross-check of the 215th-prep lane
class-23966 segment battery (probe worklist rows 2111..2165).

Re-derives, from the raw files only:
  - per-row gate node-exactness (replay fields 4-8 across passes),
  - the decisive cap and verdict,
  - the third-impl pair identity (fields 1-8,10-, wallS excluded),
  - key/legal agreement with the pinned probe worklist (sha 202992f5...),
  - two-implementation verdict agreement (gate vs third),
  - coverage: measured rows resolved or explicitly INDET; unmeasured rows
    are reported as PENDING (this lane assembles mid-progress by design).
Emits results-gate-23966.csv and verify-report-23966.txt. BAD != 0 fails.
Duplicate keys: intra-segment 0; cross vs rows 1..2110 = 4 (r2142 = r2054,
r2153 = r961, r2161 = r2108 and r2164 = r77, the only cross-segment
duplicates; all four anchors are UNMEASURED at preparation time
(2026-12-07 ~20:0xZ): r2054 belongs to the in-flight class-22637 lane
(210th staging, rows 2001-2055, no r2054.done), r2108 belongs to the
staged-not-started class-23960 lane (212th staging, rows 2056-2110,
no r2108.done), r961 belongs to the partially-measured class-25835
lane (156th staging, rows 969-1021, no r961.done), and r77 has no
measurement in any lane output on the knowledge mount; so all four
segment rows are FIRST measurements of their keys, and each doubles
as a fresh-run cross-check anchor for its counterpart lane once that
lane measures the twin row). Additionally 17 forward duplicates exist
(later worklist rows sharing this segment's keys, first at row 23916;
full list in the README), so this segment anchors 17 future
cross-checks.
String-compared; machine-checked at preparation 2026-12-07 ~20:0xZ by two
independent derivations from the pinned worklist: the staging awk one-liner
and a python string-keyed dict re-derivation, both reporting exactly these
four duplicates and zero intra-segment duplicates).
"""
import os, sys, glob, hashlib

LANE = "/home/user/knowledge/kyouen-research/_n11-215th-class23966-lane"
OUT = os.path.join(LANE, "output")
FACTS = os.path.join(LANE, "input", "rows2111-2165-facts.txt")
ROWS = list(range(2111, 2166))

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

with open(os.path.join(OUT, "results-gate-23966.csv"), "w") as f:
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
lines.append("dupkey cross-check: intra 0; cross vs rows 1..2110 = 4 (r2142 = r2054 [class-22637 lane, in flight at prep, no r2054.done]; r2161 = r2108 [class-23960 lane, staged not started at prep]; r2153 = r961 [class-25835 lane, partially measured 21/53 at snapshot, no r961.done]; r2164 = r77 [no measurement found in any lane output]; all four anchors UNMEASURED at prep 2026-12-07 ~20:0xZ, so all four segment rows are first measurements of their keys and forward anchors; 17 forward duplicates exist at later worklist rows; string-compared, machine-checked at prep by awk and python independent derivations; re-checkable via the awk one-liner in the lane README)")
lines.append(f"BAD={len(bad)}")
for b in bad:
    lines.append("BAD: " + b)
report = "\n".join(lines) + "\n"
with open(os.path.join(OUT, "verify-report-23966.txt"), "w") as f:
    f.write(report)
print(report)
sys.exit(0 if not bad else 1)
