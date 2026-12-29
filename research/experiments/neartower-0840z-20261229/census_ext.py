#!/usr/bin/env python3
"""census_ext.py - extend the rigorous d census to s=17,18,19.
Appends per-s results to /home/user/work/row3/census_ext_output.txt (flushed per s)."""
import sys
sys.path.insert(0, "/home/user/work/row3")
from rowengine import row
from engine import partitions
from collections import Counter

OUT = "/home/user/work/row3/census_ext_output.txt"

def allsig(c, X, ywin):
    sig = sum(X) & 1
    for y in range(ywin + 1):
        if row(c, X, y) != sig: return False
    return True

def d_of(X, cmax=16):
    s = sum(X); ywin = 2*s + 1; d = 0
    for c in range(1, cmax+1):
        if allsig(c, X, ywin): d += 1
        else: return d, True
    return d, False

with open(OUT, "a") as f: f.write("# census_ext start\n")
for s in (17, 18, 19):
    dist = Counter(); wit = {}; capped = []
    for X in partitions(s):
        d, exact = d_of(X)
        if not exact: capped.append(X)
        dist[d] += 1
        if d >= 4: wit.setdefault(d, []).append(X)
    with open(OUT, "a") as f:
        f.write(f"s={s}: dist={dict(sorted(dist.items()))} capped={capped}\n")
        for d in sorted(wit):
            f.write(f"  s={s} d={d} ({len(wit[d])}): {wit[d][:20]}\n")
        f.flush()
    print(f"s={s} done", flush=True)
with open(OUT, "a") as f: f.write("# census_ext end\n")
