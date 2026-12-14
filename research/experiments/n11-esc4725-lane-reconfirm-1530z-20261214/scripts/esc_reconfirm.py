#!/usr/bin/env python3
"""esc_reconfirm.py -- machine comparison of the lane4725 re-measurements of
the esc4725 battery rows (r2348-r2354) against the published esc4725 harvest
kit values (research/experiments/n11-4725-residue-esc-harvest-1340z-20261214,
claim 876f21f9). Emits esc-reconfirm-report.txt."""
import os

LANE = "/home/user/knowledge/kyouen-research/_n11-175th-class4725-lane/output"
# published esc.done values (third result, third nodes, cap, gate result, gate nodes)
ESC = {
    2348: (1, 40628988, 60000000, 1, 34048432),
    2349: (1, 21298718, 60000000, 1, 17645335),
    2350: (1, 53482469, 60000000, 1, 45536595),
    2351: (2, 3279600, 60000000, 2, 2905006),
    2352: (1, 13118150, 60000000, 1, 11205156),
    2353: (1, 15791476, 60000000, 1, 13439694),
    2354: (2, 3019966, 60000000, 2, 2682463),
}
lines = []
bad = 0
checks = 0
for row in sorted(ESC):
    et, en, ecap, eg, egn = ESC[row]
    dp = os.path.join(LANE, f"r{row}.done")
    tp = os.path.join(LANE, f"r{row}.third.done")
    g = open(dp).read().split()
    gres, gnodes, gcap = int(g[0]), int(g[1]), int(g[2])
    gindef = "indef" in g
    t = open(tp).read().split()
    tres, tnodes, tcap = int(t[0]), int(t[1]), int(t[2])
    tpair = "pair-identical" in t
    # gate check
    if gindef:
        checks += 1
        # lane INDET at gcap: consistent iff esc resolution needed more nodes than the lane cap
        if egn > gcap:
            lines.append(f"r{row}: lane gate INDET@{gcap} vs esc gate {eg}@{egn} (@{ecap}) -> CONSISTENT-PENDING (esc nodes exceed lane cap; not node-comparable)")
        else:
            bad += 1
            lines.append(f"r{row}: BAD lane gate INDET@{gcap} but esc resolved at {egn} <= lane cap")
    else:
        checks += 2
        if gres == eg and gnodes == egn:
            lines.append(f"r{row}: lane gate {gres}@{gnodes} == esc gate {eg}@{egn} -> NODE-EXACT MATCH")
        else:
            bad += 1
            lines.append(f"r{row}: BAD lane gate {gres}@{gnodes} vs esc gate {eg}@{egn}")
    # third check
    if not tpair and tres == 0:
        checks += 1
        if en > tcap:
            lines.append(f"r{row}: lane third INDET@{tcap} vs esc third {et}@{en} -> CONSISTENT-PENDING")
        else:
            bad += 1
            lines.append(f"r{row}: BAD lane third INDET@{tcap} but esc third resolved at {en} <= lane cap")
    else:
        checks += 2
        if tres == et and tnodes == en and tpair:
            lines.append(f"r{row}: lane third {tres}@{tnodes} (pair-identical) == esc third {et}@{en} -> NODE-EXACT MATCH")
        else:
            bad += 1
            lines.append(f"r{row}: BAD lane third {tres}@{tnodes} pair={tpair} vs esc third {et}@{en}")
    # verdict agreement (decisive cases)
    if not gindef and gres in (1,2) and tres in (1,2):
        checks += 1
        if gres != tres:
            bad += 1
            lines.append(f"r{row}: BAD lane two-impl disagree gate={gres} third={tres}")
        elif gres != et:
            bad += 1
            lines.append(f"r{row}: BAD lane verdict {gres} vs esc verdict {et}")
        else:
            lines.append(f"r{row}: verdict {gres} agrees across lane gate, lane third, esc gate, esc third")
lines.insert(0, f"checks={checks} BAD={bad}")
txt = "\n".join(lines) + "\n"
open("esc-reconfirm-report.txt", "w").write(txt)
print(txt)
import sys
sys.exit(0 if bad == 0 else 1)
