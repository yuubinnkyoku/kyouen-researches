#!/usr/bin/env python3
"""Band-structure census for diff(k,0,a,v), the k-th forward difference at t=0
of NumL_a(a,t,v) (see engine.py, identical to the K8455 T17-EXACT kit engine).

For each k in [2,70] and each row a in [k+1, k+18], and each v in {1,2,3},
record the sign of diff(k,0,a,v). Derived per k: w(k), hole list, depth(k)
(rows with v=1,2 all negative), zeros in window. Deterministic output.
"""
import json
import hashlib
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) or ".")
from engine import diff

K_MIN, K_MAX = 2, 70
ROW_CAP = 18
V_RANGE = (1, 2, 3)

def sign(d):
    return -1 if d < 0 else (0 if d == 0 else 1)

def main():
    out = {
        "meta": {
            "tool": "census_band.py",
            "engine": "diff(k,0,a,v) = sum_{j=0}^{k} (-1)^(k-j) C(k,j) NumL_a(a,j,v)",
            "k_range": [K_MIN, K_MAX],
            "row_cap": ROW_CAP,
            "v_range": list(V_RANGE),
            "note": "sign of diff; -1 negative, 0 zero, +1 positive",
        },
        "k": {},
    }
    for k in range(K_MIN, K_MAX + 1):
        rows = {}
        for a in range(k + 1, k + 1 + ROW_CAP):
            rows[str(a)] = {str(v): sign(diff(k, 0, a, v)) for v in V_RANGE}
        w = 0
        a = k + 1
        while rows[str(a)]["1"] == -1:
            w += 1
            a += 1
        holes = [a for a in range(k + w + 2, k + 1 + ROW_CAP)
                 if rows[str(a)]["1"] == -1]
        d = 0
        a = k + 1
        while rows[str(a)]["1"] == -1 and rows[str(a)]["2"] == -1:
            d += 1
            a += 1
        zeros = {a: [v for v in V_RANGE if rows[str(a)][str(v)] == 0]
                 for a in range(k + 1, k + 1 + ROW_CAP)
                 if any(rows[str(a)][str(v)] == 0 for v in V_RANGE)}
        out["k"][str(k)] = {
            "rows": rows, "w": w, "depth": d, "holes": holes, "zeros": zeros,
        }
    blob = json.dumps(out, sort_keys=True, separators=(",", ":"))
    md5 = hashlib.md5(blob.encode()).hexdigest()
    dest = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "..", "output", "band_census_k2_70.json")
    with open(dest, "w") as f:
        f.write(json.dumps(out, indent=1, sort_keys=True) + "\n")
    print("md5(canonical) =", md5)

if __name__ == "__main__":
    main()
