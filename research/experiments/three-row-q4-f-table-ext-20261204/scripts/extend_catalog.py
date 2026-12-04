#!/usr/bin/env python3
"""Extend the three_row_q4 circle catalog (>=4 grid points) to larger m.

Imports catalog() from catalog_exact.py (from-scratch exact integer
arithmetic; agrees with K1654 published counts for m<=16) and appends
m=M1..M2 to catalogs_q4_ext.json, cross-checking counts against the
published list where available.
"""
import json
import sys
from catalog_exact import catalog

M1 = int(sys.argv[1]) if len(sys.argv) > 1 else 17
M2 = int(sys.argv[2]) if len(sys.argv) > 2 else 25
OUT = sys.argv[3] if len(sys.argv) > 3 else "catalogs_q4_ext.json"

try:
    with open(OUT) as f:
        d = json.load(f)
except FileNotFoundError:
    d = {"three_row_q4": {}}

published = {1: 0, 2: 3, 3: 14, 4: 26, 5: 47, 6: 83, 7: 138, 8: 218, 9: 311,
             10: 431, 11: 578, 12: 762, 13: 979, 14: 1231, 15: 1526, 16: 1862,
             17: 2247, 18: 2679, 19: 3158, 20: 3690, 21: 4279, 22: 4923, 23: 5630}

for m in range(M1, M2 + 1):
    cat = catalog(3, m, 4)
    d["three_row_q4"][str(m)] = {"count": len(cat), "circles": [c["pts"] if isinstance(c, dict) else c for c in cat]}
    with open(OUT, "w") as f:
        json.dump(d, f, indent=1)
    note = ""
    if m in published:
        note = f"  published={published[m]}  MATCH={len(cat) == published[m]}"
    print(f"3xm q4 m={m}: {len(cat)} circles (>=4 pts){note}", flush=True)
print("done")
