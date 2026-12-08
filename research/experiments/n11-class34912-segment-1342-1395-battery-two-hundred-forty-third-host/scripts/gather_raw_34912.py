#!/usr/bin/env python3
"""gather_raw_34912.py -- build the kit's raw-gate-passes.txt and raw-third.txt
from the lane output dir (row-major order, same line format as the 220th-241st
kits: every .out/.third line prefixed with "row,cap,pp," / "row,cap,side,").

Scope: the PINNED lane battery only (15M/30M gate passes + 15M/30M third A/B).
Class 34912 had no INDET rows at closeout (all rows resolved in-lane), so no
external battery raws are included.

Writes to the staging dir given as argv[1] (default /tmp). Prints sha256.
"""
import sys, os, hashlib

LANE = "/home/user/knowledge/kyouen-research/_n11-166th-class34912-lane"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp"

rows = [int(r) for r in open(f"{LANE}/queue.txt").read().split()]

# ---- raw-gate-passes.txt (pinned lane battery: 15M/30M only) ----
lines = []
for r in rows:
    for cap in (15000000, 30000000):
        for i in (1, 2, 3, 4):
            p = f"{LANE}/output/r{r}.{cap}.pp{i}.out"
            if not os.path.exists(p):
                continue
            with open(p) as f:
                for ln in f:
                    lines.append(f"r{r},{cap},pp{i},{ln}".rstrip("\n"))
rgp = "\n".join(lines) + "\n"
open(f"{OUT}/raw-gate-passes.txt", "w").write(rgp)

# ---- raw-third.txt (pinned lane battery: 15M/30M A/B only) ----
lines = []
for r in rows:
    for cap in (15000000, 30000000):
        for s in ("A", "B"):
            p = f"{LANE}/output/r{r}.third.{s}.{cap}"
            if not os.path.exists(p):
                continue
            with open(p) as f:
                for ln in f:
                    lines.append(f"r{r},{cap},{s},{ln}".rstrip("\n"))
rt = "\n".join(lines) + "\n"
open(f"{OUT}/raw-third.txt", "w").write(rt)

for name in ("raw-gate-passes.txt", "raw-third.txt"):
    data = open(f"{OUT}/{name}", "rb").read()
    print(f"{name}: {len(data)} bytes sha256={hashlib.sha256(data).hexdigest()}")
