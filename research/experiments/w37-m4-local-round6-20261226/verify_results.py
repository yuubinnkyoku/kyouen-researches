"""Independently verify every HIT written by ls4.c and compare to known catalogs.

Reads only scratch/m4-local-round6 and tracked catalogs; writes verification.json
and unique_hits.json in scratch/m4-local-round6.
"""
import glob
import json
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import catalog  # noqa: E402

lines, through = catalog.load_geometry()
cat = catalog.load_catalog(check=False)
full = (1 << 400) - 1
# group lookup (first group containing mask)
group_of = {}
for g, ms in cat.items():
    for m in ms:
        group_of.setdefault(m, g)
known_all = catalog.all_known_masks(cat)

records = []
pat = re.compile(r"^HIT mode=(\S+) seed=(\d+) iters=(\d+) time=([0-9.]+) mask=([0-9a-f]+) lines=([0-9,]+)$")
for path in sorted(glob.glob(os.path.join(HERE, "hits_*.txt"))):
    with open(path) as f:
        for ln, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            m = pat.match(line)
            if not m:
                records.append({"file": os.path.basename(path), "line": ln, "error": "unparsed"})
                continue
            mode, seed, iters, tm, hexm, lines_s = m.groups()
            mask = int(hexm, 16)
            L = [int(x) for x in lines_s.split(",")]
            ld = catalog.mask_loads(mask, lines)
            ok_mask_size = mask.bit_count() == 200
            ok_lines_match = len(L) == 200 and len(set(L)) == 200 and all((mask >> v) & 1 for v in L)
            ok_loads = len(ld) == 400 and all(x == 4 for x in ld)
            I = sum(x * (x - 1) // 2 for x in ld)
            # independent load from explicit line list (not the mask)
            ld2 = [0] * 400
            for v in L:
                for p in lines[v]:
                    ld2[p] += 1
            ok_list_loads = all(x == 4 for x in ld2)
            records.append({
                "file": os.path.basename(path), "mode": mode, "seed": int(seed),
                "iters": int(iters), "time": float(tm), "mask": f"{mask:0100x}",
                "ok_mask_size": ok_mask_size, "ok_lines_match": ok_lines_match,
                "ok_loads": ok_loads, "ok_list_loads": ok_list_loads, "I": I,
                "is_known_mask": mask in known_all,
                "known_group": group_of.get(mask),
                "is_complement_of_known": (full ^ mask) in known_all if mask not in known_all else False,
                "overlap_Y0": None,
            })

# Y0 overlap for unique masks (tracked 2-cover Y0, wplane indexing)
y0p = os.path.join(catalog.ROOT, "research", "experiments", "w37-3ovoid-satcl-20261205", "output", "dual_q7_m2.json")
y0mask = 0
if os.path.exists(y0p):
    for v in json.load(open(y0p))["solution"]:
        y0mask |= 1 << v
for r in records:
    if "mask" in r:
        r["overlap_Y0"] = (int(r["mask"], 16) & y0mask).bit_count()

errors = [r for r in records if "error" in r or not (r["ok_mask_size"] and r["ok_lines_match"] and r["ok_loads"] and r["ok_list_loads"] and r["I"] == 2400)]
uniq = {}
for r in records:
    if "mask" in r and r not in errors:
        uniq.setdefault(r["mask"], r)
new = [m for m in uniq if int(m, 16) not in known_all]
summary = {
    "hit_records_total": len(records),
    "verification_errors": len(errors),
    "unique_valid_m4_masks": len(uniq),
    "unique_masks_in_known_catalog_incl_complements": sum(1 for m in uniq if int(m, 16) in known_all),
    "unique_masks_new_not_in_catalog": len(new),
    "new_masks": new,
    "catalog_sizes": {k: len(v) for k, v in cat.items()},
    "catalog_union_incl_complements": len(known_all),
    "unique_hit_records": [
        {k: r[k] for k in ("mask", "mode", "seed", "iters", "time", "is_known_mask", "known_group", "overlap_Y0")}
        for r in uniq.values()
    ],
    "errors": errors,
}
with open(os.path.join(HERE, "verification.json"), "w") as f:
    json.dump(summary, f, indent=1)
with open(os.path.join(HERE, "unique_hits.json"), "w") as f:
    json.dump([r for r in uniq.values()], f, indent=1)
print(json.dumps({k: v for k, v in summary.items() if k not in ("unique_hit_records", "errors", "new_masks")}, indent=1))
for r in uniq.values():
    print("unique valid hit:", r["mode"], "seed", r["seed"], "known", r["is_known_mask"], r["known_group"], "overlapY0", r["overlap_Y0"], r["mask"][:16])
print("new masks:", new)
print("errors:", len(errors))
