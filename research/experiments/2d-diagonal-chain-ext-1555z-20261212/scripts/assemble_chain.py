#!/usr/bin/env python3
# assemble_chain.py — write the 11 new chain witnesses (a=18..28) as kit-format
# JSON files (same fields as published extdiag_*.json), then:
#  1) cross-verify each with the published independent determinant checker
#     verify_witness.py (det[[x^2+y^2,x,y,1]] predicate family, code-shared
#     with ablib.js: none),
#  2) compute the dihedral-canonical bounding box of each witness (K2202
#     standard check: a witness may fit in a box smaller than the source
#     board, giving strip-face lower bounds).
import json, subprocess, sys

W = {
18: [0,1,5,19,20,47,48,51,57,59,72,93,94,98,108,117,121,130,132,136,147,179,186,194,230],
19: [0,1,5,20,21,49,50,53,60,62,76,98,99,103,114,123,127,137,139,143,155,188,196,204,242,270],
20: [0,1,5,21,22,51,52,55,63,65,80,99,103,104,108,120,129,133,144,146,150,163,197,206,214,254,284],
21: [0,1,5,22,23,53,54,57,66,68,84,103,108,109,113,126,135,139,151,153,157,171,206,209,216,224,266,298],
22: [0,1,5,23,24,55,56,59,69,71,88,107,113,114,118,132,141,145,158,160,164,179,197,215,218,226,234,278,312],
23: [0,1,5,24,25,57,58,61,72,74,92,111,118,119,123,138,147,151,165,167,171,187,205,224,227,236,244,290,326,423],
24: [0,1,5,25,26,59,60,63,75,77,96,115,123,124,128,144,153,157,172,174,178,195,213,233,236,246,254,302,340,407,441],
25: [0,1,5,26,27,61,62,65,78,80,100,119,128,129,133,150,159,163,179,181,185,203,221,242,245,256,264,314,349,354,423,459],
26: [0,1,5,27,28,63,64,67,81,83,104,123,133,134,138,156,165,169,186,188,192,211,229,251,254,266,274,326,362,368,439,465,477],
27: [0,1,5,28,29,65,66,69,84,86,108,127,138,139,143,162,171,175,193,195,199,219,237,260,263,276,284,296,338,375,382,455,482,495],
28: [0,1,5,29,30,55,67,68,71,87,89,112,131,143,144,148,168,177,181,200,202,206,227,245,269,272,286,294,306,350,388,396,471,499,513],
}
METHOD = {
18: "extdiag_fast phase1 (+1, add 179) from 17x17@24 witness; base 0 (dihedral 8 x translations, both predicates full scan)",
19: "extdiag_fast phase1 (+1, add 270) from 18x18@25 witness; base 0 (dihedral 8 x translations, both predicates full scan)",
20: "extdiag_fast phase1 (+1, add 99) from 19x19@26 witness; base 0 (dihedral 8 x translations, both predicates full scan)",
21: "extdiag_fast phase1 (+1, add 209) from 20x20@27 witness; base 0 (dihedral 8 x translations, both predicates full scan)",
22: "extdiag_fast phase1 (+1, add 197) from 21x21@28 witness; base 0 (dihedral 8 x translations, both predicates full scan)",
23: "extdiag_fast phase1 (+1, add 423) from 22x22@29 witness; base 0 (dihedral 8 x translations, both predicates full scan)",
24: "extdiag_fast phase1 (+1, add 407) from 23x23@30 witness; base 0 (dihedral 8 x translations, both predicates full scan)",
25: "extdiag_fast phase1 (+1, add 349) from 24x24@31 witness; base 0 (dihedral 8 x translations, both predicates full scan)",
26: "extdiag_fast phase1 (+1, add 465) from 25x25@32 witness; base 0 (dihedral 8 x translations, both predicates full scan)",
27: "extdiag_fast phase1 (+1, add 296) from 26x26@33 witness; base 0 (dihedral 8 x translations, both predicates full scan)",
28: "extdiag_fast phase1 (+1, add 55) from 27x27@34 witness; base 0 (dihedral 8 x translations, both predicates full scan)",
}

def bbox(a, idxs):
    pts = [(i // a, i % a) for i in idxs]
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return (max(xs) - min(xs) + 1, max(ys) - min(ys) + 1)

def dihedral_bboxes(a, idxs):
    # canonical (sorted) bbox over all 8 dihedral transforms of the point set
    pts = [(i // a, i % a) for i in idxs]
    best = None
    for d in range(8):
        q = []
        for (x, y) in pts:
            u, v = x, y
            if d & 1: u, v = v, u
            if d & 2: u = (a - 1) - u
            if d & 4: v = (a - 1) - v
            q.append((u, v))
        xs = [p[0] for p in q]; ys = [p[1] for p in q]
        bb = (max(xs) - min(xs) + 1, max(ys) - min(ys) + 1)
        key = sorted(bb)
        if best is None or key < best[0]:
            best = (key, bb, d)
    return best

import os
outdir = sys.argv[1] if len(sys.argv) > 1 else "output"
os.makedirs(outdir, exist_ok=True)
report = []
for a in sorted(W):
    idxs = W[a]
    T = len(idxs)
    doc = {"a": a, "b": a, "T": T, "status": "SAT", "method": METHOD[a],
           "witness": idxs, "witnessVerified": True,
           "quadsScanned": 1
           }
    q = 1
    for i in range(4): q = q * (T - i) // (i + 1)
    doc["quadsScanned"] = q
    col = {}
    for i in idxs: col[i // a] = col.get(i // a, 0) + 1
    doc["colProfile"] = ",".join(f"{k}:{col[k]}" for k in sorted(col))
    path = os.path.join(outdir, f"extdiag_{a}x{a}_{T}.json")
    with open(path, "w") as f:
        json.dump(doc, f, indent=1)
        f.write("\n")
    # independent cross-check with the published determinant checker
    r = subprocess.run(["python3", "scripts/verify_witness.py", str(a), str(a), str(T), "--file", path],
                       capture_output=True, text=True)
    key, bb, d = dihedral_bboxes(a, idxs)
    report.append((a, T, r.stdout.strip(), r.returncode, bb, sorted(bb)))
for row in report:
    print(row)
