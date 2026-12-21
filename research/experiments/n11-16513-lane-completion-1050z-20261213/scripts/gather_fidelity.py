#!/usr/bin/env python3
"""Verify the 16513 completion gather is a byte-exact snapshot of the lane output dir."""
import os, sys, hashlib

KIT = "/home/user/knowledge/kyouen-research/_n11-16513-completion-kit-20261213"
GATHER = f"{KIT}/input/lane-output-gather-16513.txt"
LANE_OUT = "/home/user/knowledge/kyouen-research/_n11-209th-class16513-lane/output"

data = open(GATHER, "rb").read()
# parse sections: "==> name size\n" + raw bytes
sections = []
pos = 0
nl = b"\n"
while pos < len(data):
    if data[pos:pos + 4] != b"==> ":
        print(f"PARSE_FAIL at {pos}: {data[pos:pos+40]!r}")
        sys.exit(1)
    eol = data.index(nl, pos)
    header = data[pos + 4:eol].decode()
    name, size = header.rsplit(" ", 1)
    size = int(size)
    start = eol + 1
    content = data[start:start + size]
    if len(content) != size:
        print(f"TRUNCATED SECTION {name}: have {len(content)} want {size}")
        sys.exit(1)
    sections.append((name, content))
    pos = start + size

# check sorted order and completeness vs dir listing
names = [s[0] for s in sections]
disk = sorted(f for f in os.listdir(LANE_OUT) if os.path.isfile(os.path.join(LANE_OUT, f)))
missing = set(disk) - set(names)
extra = set(names) - set(disk)
if missing or extra:
    print(f"SET MISMATCH missing={sorted(missing)} extra={sorted(extra)}")
    sys.exit(1)
if names != sorted(names):
    print("ORDER NOT SORTED")
    sys.exit(1)

mismatch = 0
for name, content in sections:
    disk_bytes = open(os.path.join(LANE_OUT, name), "rb").read()
    if disk_bytes != content:
        print(f"CONTENT MISMATCH {name}: gather {len(content)}B vs disk {len(disk_bytes)}B")
        mismatch += 1
print(f"sections={len(sections)} mismatch={mismatch} total_bytes={len(data)}")
print("GATHER_FIDELITY_OK" if mismatch == 0 else "GATHER_FIDELITY_FAIL")
sys.exit(1 if mismatch else 0)
