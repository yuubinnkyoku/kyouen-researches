#!/usr/bin/env python3
"""Compare the fresh family-stage rerun (rerun_49/fam_49_Y{y}_c{i}.raw) against
the published driver_49.log per-chunk JSONs, field-by-field with ms excluded.
Also aggregates per-Y sums (configs, safe) and checks them against the
published family_sweep_49.jsonl rows. Fresh implementation, kit scripts unused.
"""
import json
import sys
from pathlib import Path

PUB_DRV = Path(sys.argv[1])  # .../m49kit/output/driver_49.log
PUB_FAM = Path(sys.argv[2])  # .../m49kit/output/family_sweep_49.jsonl
RERUN = Path(sys.argv[3])    # .../m49xcheck/rerun_49

pub_chunks = {}
for line in PUB_DRV.read_text().splitlines():
    if line.startswith("done Y="):
        j = json.loads(line[line.index("{"):])
        pub_chunks[(j["Y"], tuple(j["ia"]))] = j

PASS = BAD = 0


def check(name, cond, detail=""):
    global PASS, BAD
    print(f"{'PASS' if cond else 'BAD'} {name} {detail}")
    if cond:
        PASS += 1
    else:
        BAD += 1


check("pub_chunk_count", len(pub_chunks) == 24, str(len(pub_chunks)))
per_y_cfg = {0: 0, 1: 0, 2: 0}
per_y_safe = {0: 0, 1: 0, 2: 0}
n = 0
for y in (0, 1, 2):
    for i in range(8):
        p = RERUN / f"fam_49_Y{y}_c{i}.raw"
        if not p.is_file() or not p.read_text().strip():
            check(f"rerun_exists_Y{y}_c{i}", False, str(p))
            continue
        j = json.loads(p.read_text().strip())
        key = (j["Y"], tuple(j["ia"]))
        pub = pub_chunks.get(key)
        if pub is None:
            check(f"rerun_key_Y{y}_c{i}", False, str(key))
            continue
        same = all(j[k] == pub[k] for k in j if k != "ms") and all(
            pub[k] == j.get(k) for k in pub if k != "ms"
        )
        check(f"rerun_fields_Y{y}_c{i}", same, f"rerun={ {k: v for k, v in j.items() if k != 'ms'} }")
        per_y_cfg[y] += j["configs"]
        per_y_safe[y] += j["safe"]
        n += 1
check("rerun_all24", n == 24, str(n))

fam = [json.loads(l) for l in PUB_FAM.read_text().strip().splitlines()]
for r in fam:
    y = r["Y"]
    check(f"sum_cfg_Y{y}", per_y_cfg[y] == r["configs"], f"{per_y_cfg[y]} vs {r['configs']}")
    check(f"sum_safe_Y{y}", per_y_safe[y] == r["safe"], f"{per_y_safe[y]} vs {r['safe']}")

print(f"FAMRERUN_DONE PASS={PASS} BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
