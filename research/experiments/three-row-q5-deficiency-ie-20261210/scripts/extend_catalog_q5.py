#!/usr/bin/env python3
"""Extend the three_row_q5 circle catalog (>=5 grid points) to larger m.

Same machinery as extend_catalog.py (q4): imports catalog() from
catalog_exact.py (from-scratch exact integer/Fraction arithmetic; the m<=16
q5 catalog agrees with K1658's published catalogs_exact.json) and writes
m=M1..M2 into catalogs_q5_ext.json.

Usage: python3 extend_catalog_q5.py [M1] [M2] [OUT]
"""
import json
import sys
from catalog_exact import catalog

M1 = int(sys.argv[1]) if len(sys.argv) > 1 else 4
M2 = int(sys.argv[2]) if len(sys.argv) > 2 else 23
OUT = sys.argv[3] if len(sys.argv) > 3 else "catalogs_q5_ext.json"

try:
    with open(OUT) as f:
        d = json.load(f)
except FileNotFoundError:
    d = {"three_row_q5": {}}

for m in range(M1, M2 + 1):
    cat = catalog(3, m, 5)
    d["three_row_q5"][str(m)] = {
        "count": len(cat),
        "circles": [c["pts"] if isinstance(c, dict) else c for c in cat],
    }
    with open(OUT, "w") as f:
        json.dump(d, f, indent=1)
    print(f"3xm q5 m={m}: {len(cat)} circles (>=5 pts)", flush=True)
print("done")
