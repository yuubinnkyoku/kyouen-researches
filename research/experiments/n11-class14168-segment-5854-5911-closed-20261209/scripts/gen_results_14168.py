#!/usr/bin/env python3
"""Generate results-gate-14168.csv and verify-report-14168.txt from the
14168 lane primary raws (rows 5854-5911). Read-only over the lane
mount; writes only into this kit staging dir."""
import os, sys

LANE = "/home/user/knowledge/kyouen-research/_n11-177th-class14168-lane"
OUT = LANE + "/output"
FACTS = LANE + "/input/rows5854-5911-facts.txt"
STAGE = sys.argv[1] if len(sys.argv) > 1 else "."
ROWS = list(range(5854, 5912))

facts = {}
for l in open(FACTS):
    f = l.strip().split(",")
    if len(f) == 3: facts[int(f[0])] = (f[1], f[2])

lines = ["row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair"]
win = loss = measured = agree = 0
win_rows, loss_rows, indef_rows, pending_rows = [], [], [], []
for r in ROWS:
    dp, tp = f"{OUT}/r{r}.done", f"{OUT}/r{r}.third.done"
    if not (os.path.exists(dp) and os.path.exists(tp)):
        pending_rows.append(r); continue
    d = open(dp).read().split(); td = open(tp).read().split()
    measured += 1
    if d[0] == td[0]: agree += 1
    else: indef_rows.append(r)
    if d[0] == "1": win += 1; win_rows.append(r)
    elif d[0] == "2": loss += 1; loss_rows.append(r)
    else: indef_rows.append(r)
    lines.append(f"{r},{facts[r][0]},{facts[r][1]},{d[2]},{d[0]},{d[1]},{td[0]},{td[1]},{td[2]},{'identical' if td[-1]=='pair-identical' else 'DIFF'}")

os.makedirs(STAGE, exist_ok=True)
with open(os.path.join(STAGE, "results-gate-14168.csv"), "w") as f:
    f.write("\n".join(lines) + "\n")
with open(os.path.join(STAGE, "verify-report-14168.txt"), "w") as f:
    f.write(f"rows_total={len(ROWS)} measured={measured} pending={len(pending_rows)}\n")
    f.write(f"win={win} loss={loss} indef={len([r for r in indef_rows if r not in pending_rows])}\n")
    f.write(f"win_rows={win_rows}\n")
    f.write(f"indef_rows={[r for r in indef_rows if r not in pending_rows]}\n")
    f.write(f"pending_rows={pending_rows}\n")
    f.write(f"two_impl_measured={measured} agree={agree}\n")
print(f"measured={measured} pending={len(pending_rows)} win={win} loss={loss} agree={agree}")
