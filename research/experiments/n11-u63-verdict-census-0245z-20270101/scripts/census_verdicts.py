#!/usr/bin/env python3
"""u63 battery-campaign verdict census + WIN/LOSS conflict check (0245z lane).

Updated snapshot of the 0005z census
(n11-u63-verdict-census-0005z-20270101): adds the COMPLETE 12016
battery (63 keys, first fully-complete 63-key u63-band battery),
the new 31764 battery (first 10 done keys), the 23769 ck29 audit
(44 keys, was 36 at the 0005z snapshot, incl. the 760030 WIN
tripwire remeasure), and the newer 12243/14711/30645/31762/31764
audit snapshots. Reads the latest published cumulative audit log
of each u63-band battery kit (fetched byte-exact from main this
session; 12016's closure audit produced locally this session and
pushed as 33b8da16/41176839), parses per-kid verdicts (PASS
result=2 -> LOSS(2); PASS result=1 -> WIN; FAIL WIN-gate-row;WIN-third-row
-> WIN(1) candidate tripwire), and checks:
  1. duplicate-measured kids (same kid in two batteries' done sets)
  2. WIN/LOSS conflicts on any kid
  3. node-exactness of concordant duplicate measurements
Fail-closed: exits 1 on any WIN/LOSS conflict.

Census note, NOT a stake claim, NOT an adjudication. 11x11 empty board
UNKNOWN. Verdicts NOT consumed. WIN/LOSS adjudication is the chain
owner's exclusive right.
"""
import glob
import re
import sys

AUDITS = sorted(glob.glob("audits/*"))

kid_rows = {}  # kid -> [(battery, verdict, nodes)]
def parse(path, cls):
    for line in open(path):
        m = re.match(r"PASS (\d+) capres=(\d+) res15=(\d+) result=(\d+) nodes=(\d+)", line)
        if m:
            kid = m.group(1)
            verd = "LOSS" if m.group(4) == "2" else "WIN"
            kid_rows.setdefault(kid, []).append((cls, verd, int(m.group(5))))
            continue
        m2 = re.match(r"FAIL (\d+): WIN-gate-row; WIN-third-row", line)
        if m2:
            kid_rows.setdefault(m2.group(1), []).append((cls, "WINCAND", None))

for f in AUDITS:
    cls = f.split("/")[-1].split(".")[0]
    parse(f, cls)

total = sum(len(v) for v in kid_rows.values())
dups = {k: v for k, v in kid_rows.items() if len(v) > 1}
conflicts = {}
for k, v in dups.items():
    verd = set(x[1] for x in v)
    if len(verd) > 1:
        conflicts[k] = v
wincand = sorted(k for k, v in kid_rows.items() if any(x[1] in ("WIN", "WINCAND") for x in v))
per = {}
for k, v in kid_rows.items():
    for cls, verd, nodes in v:
        per.setdefault(cls, [0, 0])
        per[cls][0] += 1
        if verd in ("WIN", "WINCAND"):
            per[cls][1] += 1

print("unique kids:", len(kid_rows), " total measurements:", total)
print("duplicate-measured kids:", len(dups))
for k in sorted(dups):
    v = dups[k]
    nodeex = len(set(x[2] for x in v)) == 1
    print("  DUP %s %s node-exact=%s" % (k, v, nodeex))
print("WIN/LOSS CONFLICTS:", len(conflicts))
for k in sorted(conflicts):
    print("  CONFLICT", k, conflicts[k])
print("LOSS-only kids:", sum(1 for v in kid_rows.values() if all(x[1] == "LOSS" for x in v)))
print("WIN-candidate kids:", len(wincand), " ".join(wincand))
print("per-battery (done, wincand):")
for cls in sorted(per, key=int):
    print("  %s %s" % (cls, per[cls]))
if conflicts:
    sys.exit(1)
print("CENSUS CLEAN: 0 WIN/LOSS conflicts")
