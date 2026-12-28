#!/usr/bin/env python3
"""xcheck_py.py - same checksum as xcheck_js.js, from the Python engine (independent implementation)."""
import sys
from engine import H, partitions
S_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12
Z_MAX = int(sys.argv[2]) if len(sys.argv) > 2 else 8
D_MAX = int(sys.argv[3]) if len(sys.argv) > 3 else 12
M = 2147483647
total = 0; n = 0; perS = []
for s in range(1, S_MAX + 1):
    ss = 0
    for X in partitions(s):
        for z in range(0, Z_MAX + 1):
            for d in range(1, D_MAX + 1):
                v = H(s + d, X, z)
                ss = (ss + v * (1 + ((z * 31 + d * 17 + s * 13) % 997))) % M
                n += 1
    perS.append(ss)
    total = (total + ss) % M
import json
print(json.dumps({"S_MAX": S_MAX, "Z_MAX": Z_MAX, "D_MAX": D_MAX, "n": n, "sum": total, "perS": perS}))
