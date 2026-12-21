#!/usr/bin/env python3
"""Broad scan for SIZE/GRUNDY dumps anywhere under research/experiments/*/output.

Read-only. Prints one line per candidate dump so nothing is missed by the
explicit candidate list in collect.py.  Only the summary is printed.
"""
import os
import re
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()
SIZE = re.compile(r"^SIZE (\d+) (\d+)(?: (\d+))?(?: (\d+))?\s*$")
GR = re.compile(r"^GRUNDY (\d+) (\d+)\s*$")

rows = []
for dirpath, dirnames, filenames in os.walk(os.path.join(ROOT, "research", "experiments")):
    if os.path.basename(dirpath) not in ("output", "out"):
        continue
    for fn in filenames:
        if not fn.endswith(".txt"):
            continue
        path = os.path.join(dirpath, fn)
        try:
            if os.path.getsize(path) > 4_000_000:
                continue
            with open(path, "r", encoding="utf-8", errors="replace") as f:
                text = f.read()
        except OSError:
            continue
        if "SIZE " not in text or "GRUNDY " not in text:
            continue
        maximal = {}
        grundy = {}
        for line in text.splitlines():
            m = SIZE.match(line)
            if m:
                k = int(m.group(1))
                mx = int(m.group(3)) if m.group(3) is not None else 0
                if mx:
                    maximal[k] = mx
                continue
            m = GR.match(line)
            if m:
                grundy[int(m.group(1))] = int(m.group(2))
        if not grundy:
            continue
        rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
        rows.append((rel, maximal, grundy))

rows.sort()
for rel, maximal, grundy in rows:
    ms = ",".join(f"{k}:{v}" for k, v in sorted(maximal.items()))
    gs = ",".join(str(g) for g in sorted(grundy))
    print(f"{rel:95s} max=[{ms}] G=[{gs}]")
print(f"\n{len(rows)} dumps with SIZE+GRUNDY")
