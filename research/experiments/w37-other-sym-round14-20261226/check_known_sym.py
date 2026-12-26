"""Test which known1428 B_pseudo-invariant covers are invariant under diagonal symplectic elements."""
from __future__ import annotations
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
parts = json.loads((HERE / "diagonal_partitions.json").read_text())
data = json.loads((HERE / "known1428_masks.json").read_text())
masks = [int(h, 16) for h in data["mask_hex"]]
print("known masks", len(masks))
for rec in parts:
    pid = rec["id"]
    if pid == 0:
        continue
    orbs = rec["orbits"]
    cnt = 0
    hits = []
    for i, m in enumerate(masks):
        ok = True
        for o in orbs:
            if len(o) == 1:
                continue
            bits = [(m >> l) & 1 for l in o]
            if any(bits) and not all(bits):
                ok = False
                break
        if ok:
            cnt += 1
            hits.append(i)
    print(f"id{pid} proj_ord{rec['summary']['proj_order']} orbits{rec['summary']['n_orbits']} {rec['summary']['orbit_sizes']}: invariant_known={cnt} hits={hits[:20]}")
    if hits:
        print("  first mask hex", data["mask_hex"][hits[0]])
