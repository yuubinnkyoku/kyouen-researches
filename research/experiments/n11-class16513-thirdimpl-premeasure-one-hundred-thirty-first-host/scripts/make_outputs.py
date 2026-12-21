#!/usr/bin/env python3
"""Consolidate raws into raw-passA.txt / raw-passB.txt / raw-indet-15m.txt /
raw-indet-30m.txt (127th-129th host kit layout) and emit MANIFEST-sha256.
Usage: make_outputs.py <kit_dir>
"""
import os, sys, hashlib

KIT = sys.argv[1]
OUT = f"{KIT}/out"
ROWS = list(range(651, 704))

def read(p):
    with open(p) as f:
        return f.read().strip()

passA, passB, indet, indet30 = [], [], [], []
for r in ROWS:
    a15p, a30p, bp = f"{OUT}/{r}.A.15000000", f"{OUT}/{r}.A.30000000", f"{OUT}/{r}.B"
    a15 = read(a15p) if os.path.exists(a15p) else None
    a30 = read(a30p) if os.path.exists(a30p) else None
    b = read(bp) if os.path.exists(bp) else None
    if a15 and a15.split(",")[5] == "0":
        indet.append(a15)
        passA.append(a15)
    if a30 and a30.split(",")[5] in ("1", "2"):
        passA.append(a30)
    elif a30 and a30.split(",")[5] == "0":
        indet30.append(a30)
        passA.append(a30)
    elif a15 and a15.split(",")[5] in ("1", "2"):
        passA.append(a15)
    if b:
        passB.append(b)

with open(f"{OUT}/raw-passA.txt", "w") as f:
    f.write("\n".join(passA) + "\n")
with open(f"{OUT}/raw-passB.txt", "w") as f:
    f.write("\n".join(passB) + "\n")
with open(f"{OUT}/raw-indet-15m.txt", "w") as f:
    f.write("\n".join(indet) + ("\n" if indet else ""))
with open(f"{OUT}/raw-indet-30m.txt", "w") as f:
    f.write("\n".join(indet30) + ("\n" if indet30 else ""))

print(f"raw-passA: {len(passA)} lines (resolving + INDET15 + INDET30), raw-passB: {len(passB)}, raw-indet-15m: {len(indet)}, raw-indet-30m: {len(indet30)}")

lines = []
for root, dirs, files in os.walk(KIT):
    dirs.sort()
    for fn in sorted(files):
        p = os.path.join(root, fn)
        rel = os.path.relpath(p, KIT)
        if rel == "MANIFEST-sha256":
            continue
        h = hashlib.sha256(open(p, "rb").read()).hexdigest()
        lines.append(f"{h}  {rel}")
with open(f"{KIT}/MANIFEST-sha256", "w") as f:
    f.write("\n".join(lines) + "\n")
print(f"MANIFEST-sha256: {len(lines)} files")
