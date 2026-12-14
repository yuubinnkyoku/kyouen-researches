#!/usr/bin/env python3
"""verify_gather_parse_exact.py <gather-file> <lane-output-dir>
Parse-exact verification of a lane-output gather file: every '==> <name> <size>'
header must be followed by exactly <size> bytes that byte-match the named file
in the lane output dir; the file set must be exactly the dir listing (sorted).
Prints PARSE_EXACT_OK <n> or a BAD line per problem; exit code 1 on any BAD."""
import os, sys

gpath, ldir = sys.argv[1], sys.argv[2]
data = open(gpath, "rb").read()
i = 0
n = 0
bad = 0
seen = []
while i < len(data):
    nl = data.find(b"\n", i)
    if nl < 0:
        print(f"BAD trailing-bytes at {i} ({len(data)-i} bytes)"); bad += 1; break
    header = data[i:nl]
    if not header.startswith(b"==> "):
        print(f"BAD header at {i}: {header[:60]!r}"); bad += 1; break
    parts = header[4:].rsplit(b" ", 1)
    name, szs = parts[0].decode(), int(parts[1])
    body = data[nl+1: nl+1+szs]
    if len(body) != szs:
        print(f"BAD short-body {name}: want {szs} got {len(body)}"); bad += 1; break
    src = os.path.join(ldir, name)
    if not os.path.isfile(src):
        print(f"BAD no-source {name}"); bad += 1
    else:
        with open(src, "rb") as f:
            if f.read() != body:
                print(f"BAD body-mismatch {name}"); bad += 1
    seen.append(name)
    n += 1
    i = nl + 1 + szs
listing = sorted(x for x in os.listdir(ldir) if os.path.isfile(os.path.join(ldir, x)))
if seen != listing:
    print(f"BAD file-set mismatch: gather={len(seen)} dir={len(listing)}")
    missing = set(listing) - set(seen); extra = set(seen) - set(listing)
    if missing: print("  missing-from-gather:", sorted(missing)[:10])
    if extra: print("  extra-in-gather:", sorted(extra)[:10])
    bad += 1
if bad == 0:
    print(f"PARSE_EXACT_OK {n}")
else:
    print(f"PARSE_EXACT_BAD {bad}")
    sys.exit(1)
