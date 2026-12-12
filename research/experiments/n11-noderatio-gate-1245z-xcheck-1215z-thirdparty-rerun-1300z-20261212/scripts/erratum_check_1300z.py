#!/usr/bin/env python3
"""1300z rerun session: independent check of the 1215z xcheck erratum claim.
Computes the census-form z of 216th-class5746 r5426 from the pinned census
CSV (own implementation; expects input/lane-rows-census-1155z.csv in CWD)."""
import csv, math
rows = []
with open("input/lane-rows-census-1155z.csv", newline="") as f:
    for r in csv.DictReader(f):
        rows.append((r["lane"], int(r["row"]), r["result"],
                     int(r["gate_nodes"]), int(r["cap"]), int(r["third_nodes"])))
clean = [r for r in rows if r[2] != "0" and r[5] < 0.99 * r[4] and r[3] < 0.99 * r[4]]
vs = [r[5] / r[3] for r in clean if r[0] == "216th-class5746"]
x = [r[5] / r[3] for r in clean if r[0] == "216th-class5746" and r[1] == 5426][0]
m = sum(vs) / len(vs)
s = math.sqrt(sum((v - m) ** 2 for v in vs) / len(vs))
z = (x - m) / s
print(f"ERRATUM-CHECK 216th-class5746 r5426: n={len(vs)} x={x:.5f} mean={m:.5f} pstdev={s:.6f} z={z:.4f}")
print(f"  rounds to {round(z, 2)} (1245z README prose says 3.87; 1215z xcheck says 3.86)")
