#!/usr/bin/env python3
"""analyze_ledger.py -- dup-group cross-context consistency analysis over the
knowledge-mount measurement ledger (ledger.json from dump_ledger.py).

Checks, per duplicate-key group of the pinned worklist:
  (a) within-row multi-context agreement (same row measured in more than
      one context: verdict + gate nodes + third nodes must agree),
  (b) cross-row agreement among decisive members (verdict + gate nodes
      + third nodes must agree; INDET members are pending, never compared).
Emits dup-audit-report.txt + dup-audit-groups.json.
"""
import json, sys

WL = "/home/user/knowledge/kyouen-research/_n11-221st-class6239-lane/input/probe-worklist.csv"

key2rows, row2key, row2cls = {}, {}, {}
with open(WL) as f:
    next(f)
    for line in f:
        p = line.strip().split(",")
        if len(p) < 6:
            continue
        row, lo, hi, cls = int(p[0]), p[2], p[3], p[5]
        key2rows.setdefault((lo, hi), []).append(row)
        row2key[row] = (lo, hi)
        row2cls[row] = cls
dup_groups = {k: v for k, v in key2rows.items() if len(v) > 1}

led = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "ledger.json"))["rows"]

# (a0) within-row multi-context agreement over ALL ledger rows
# (dup-group members and non-dup rows alike: e.g. rows measured both in a
# gate-only lane and a full lane, in an esc battery and a lane, or in a
# completion-kit gap battery and a lane)
conflicts = []
row_multi_all = 0
for r, ctxs in led.items():
    if len(ctxs) < 2:
        continue
    row_multi_all += 1
    gvals = {(c["gate"][0], c["gate"][1]) for c in ctxs if c["gate"][0] in (1, 2)}
    tvals = {(c["third"][0], c["third"][1]) for c in ctxs if c["third"] and c["third"][0] in (1, 2)}
    if len(gvals) > 1:
        conflicts.append({"row": r, "type": "WITHIN-ROW GATE mismatch (all-ledger)", "detail": sorted(gvals), "ctxs": [c["src"] for c in ctxs]})
    if len(tvals) > 1:
        conflicts.append({"row": r, "type": "WITHIN-ROW THIRD mismatch (all-ledger)", "detail": sorted(tvals), "ctxs": [c["src"] for c in ctxs]})
row_multi = 0
groups_dec = 0
groups_partial = 0
groups_unmeas = 0
entries = []
for k, rows in sorted(dup_groups.items()):
    per = {r: led.get(str(r), []) for r in rows}
    # (a) within-row multi-context
    for r, ctxs in per.items():
        if len(ctxs) > 1:
            row_multi += 1
            gvals = {(c["gate"][0], c["gate"][1]) for c in ctxs if c["gate"][0] in (1, 2)}
            tvals = {(c["third"][0], c["third"][1]) for c in ctxs if c["third"] and c["third"][0] in (1, 2)}
            if len(gvals) > 1:
                conflicts.append({"key": f"{k[0]}:{k[1]}", "row": r, "type": "WITHIN-ROW GATE mismatch", "detail": sorted(gvals), "ctxs": [c["src"] for c in ctxs]})
            if len(tvals) > 1:
                conflicts.append({"key": f"{k[0]}:{k[1]}", "row": r, "type": "WITHIN-ROW THIRD mismatch", "detail": sorted(tvals), "ctxs": [c["src"] for c in ctxs]})
    # (b) cross-row decisive
    dec = {}
    for r, ctxs in per.items():
        vals = {(c["gate"][0], c["gate"][1]) for c in ctxs if c["gate"][0] in (1, 2)}
        if vals:
            dec[r] = vals.pop()
    if len(dec) >= 2:
        groups_dec += 1
        v = {r: x[0] for r, x in dec.items()}
        n = {r: x[1] for r, x in dec.items()}
        if len(set(v.values())) > 1:
            conflicts.append({"key": f"{k[0]}:{k[1]}", "type": "DUP VERDICT CONFLICT", "detail": v})
        if len(set(n.values())) > 1:
            conflicts.append({"key": f"{k[0]}:{k[1]}", "type": "DUP GATE-NODE MISMATCH", "detail": n})
        # third cross-row
        t = {}
        for r, ctxs in per.items():
            tv = {(c["third"][0], c["third"][1]) for c in ctxs if c["third"] and c["third"][0] in (1, 2)}
            if tv:
                t[r] = tv.pop()
        tconf = None
        if len(t) >= 2:
            tv = {r: x[0] for r, x in t.items()}
            tn = {r: x[1] for r, x in t.items()}
            if len(set(tv.values())) > 1 or len(set(tn.values())) > 1:
                tconf = {"verdicts": tv, "nodes": tn}
                conflicts.append({"key": f"{k[0]}:{k[1]}", "type": "DUP THIRD mismatch", "detail": tconf})
        entries.append({"key": f"{k[0]}:{k[1]}", "rows": rows, "classes": [row2cls[r] for r in rows],
                        "gate": {r: list(dec[r]) for r in sorted(dec)},
                        "third": {r: list(t[r]) for r in sorted(t)},
                        "verdict_agree": len(set(v.values())) == 1,
                        "node_agree": len(set(n.values())) == 1})
    elif any(per[r] for r in rows):
        groups_partial += 1
    else:
        groups_unmeas += 1

lines = []
lines.append(f"worklist dup groups: {len(dup_groups)}")
lines.append(f"ledger rows with measurements: {len(led)}")
lines.append(f"rows measured in >1 context, ALL ledger (within-row checked): {row_multi_all}")
lines.append(f"groups >=2 decisive members (cross-checked): {groups_dec}")
lines.append(f"groups partial (pin pending): {groups_partial}")
lines.append(f"groups unmeasured: {groups_unmeas}")
va = sum(1 for e in entries if e["verdict_agree"])
na = sum(1 for e in entries if e["node_agree"])
lines.append(f"cross-checked groups verdict-agree: {va}/{len(entries)}")
lines.append(f"cross-checked groups gate-node-agree: {na}/{len(entries)}")
lines.append(f"CONFLICTS: {len(conflicts)}")
for c in conflicts:
    lines.append("CONFLICT: " + json.dumps(c))
txt = "\n".join(lines) + "\n"
open(sys.argv[2] if len(sys.argv) > 2 else "dup-audit-report.txt", "w").write(txt)
json.dump(entries, open(sys.argv[3] if len(sys.argv) > 3 else "dup-audit-groups.json", "w"), indent=1)
print(txt)
