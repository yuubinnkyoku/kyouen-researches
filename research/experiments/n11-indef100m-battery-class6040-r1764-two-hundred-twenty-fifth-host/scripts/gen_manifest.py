#!/usr/bin/env python3
"""gen_manifest.py -- MANIFEST-sha256 generator for the 225th-host
r1764 100M battery kit. Lists sha256 of every kit file (excluding
MANIFEST-sha256 itself)."""
import os, sys, hashlib

kit = sys.argv[1] if len(sys.argv) > 1 else "."
entries = []
for root, dirs, files in os.walk(kit):
    dirs.sort()
    for fn in sorted(files):
        p = os.path.join(root, fn)
        rel = os.path.relpath(p, kit)
        if rel == "MANIFEST-sha256":
            continue
        with open(p, "rb") as f:
            h = hashlib.sha256(f.read()).hexdigest()
        entries.append((rel, h))
with open(os.path.join(kit, "MANIFEST-sha256"), "w") as f:
    for rel, h in entries:
        f.write(f"{h}  {rel}\n")
print(f"{len(entries)} files pinned")
