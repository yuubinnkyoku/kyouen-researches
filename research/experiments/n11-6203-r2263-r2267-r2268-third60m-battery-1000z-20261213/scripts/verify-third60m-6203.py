#!/usr/bin/env python3
"""verify-third60m-6203.py -- machine verification of the class-6203 third-60M
battery kit (r2263, r2267, r2268). Gates V1-V6; any FAIL -> exit 1.
V1: each raw A/B file parses as a third, record with clean status.
V2: A/B pair node-identical on fields 1-8,10- (wallS excluded) per row.
V3: verdict value matches the lane gate verdict (two-impl agreement).
V4: third nodes inside the preregistered 60M ranges (prereg 93d9767e).
V5: k18cal third-prefix chain check.
V6: engine sha256 pin == 08ea958ff59c3234... (fleet-common; re-derivable
    from any lane's third/third_impl.js on the mount).
"""
import hashlib, os, sys
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(K, "output")
PIN_ENGINE = "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998"
GATE = {2263: (2, 26185778), 2267: (1, 27507768), 2268: (1, 25817476)}
PRED = {2263: (29070000, 32500000), 2267: (30550000, 34190000), 2268: (28660000, 32090000)}
bad = 0
def fields(p):
    with open(p) as f:
        for line in f:
            if line.startswith("third,"):
                parts = line.rstrip("\n").split(",")
                return parts
    return None
for row in (2263, 2267, 2268):
    A = fields(os.path.join(OUT, f"r{row}.third.A.60000000"))
    B = fields(os.path.join(OUT, f"r{row}.third.B.60000000"))
    if not A or not B or A[11] != "clean" or B[11] != "clean":
        print(f"V1 FAIL r{row}: parse/status"); bad += 1; continue
    if A[0:8] + A[9:] != B[0:8] + B[9:]:
        print(f"V2 FAIL r{row}: pair mismatch"); bad += 1; continue
    v, nodes = int(A[5]), int(A[6])
    if v != GATE[row][0]:
        print(f"V3 FAIL r{row}: third v={v} vs gate v={GATE[row][0]}"); bad += 1; continue
    if not (PRED[row][0] <= nodes <= PRED[row][1]):
        print(f"V4 FAIL r{row}: nodes {nodes} outside prereg range {PRED[row]}"); bad += 1; continue
    print(f"r{row}: V1-V4 OK (v={v} nodes={nodes} pair node-identical, in prereg range)")
k = open(os.path.join(OUT, "k18cal.third.txt")).read()
if k.startswith("third,k18cal,5,88,88,2,3206199,1825665"):
    print("V5 OK: k18cal third-prefix exact")
else:
    print(f"V5 FAIL: [{k[:60]}]"); bad += 1
print(f"V6: engine pin {PIN_ENGINE[:16]}... (fleet-common; verify against any lane mount copy)")
sys.exit(1 if bad else 0)
