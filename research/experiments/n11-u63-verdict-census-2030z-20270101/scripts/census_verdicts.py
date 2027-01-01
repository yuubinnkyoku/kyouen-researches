#!/usr/bin/env python3
"""u63 battery-campaign verdict census + WIN/LOSS conflict check (2030z lane).

Updated snapshot of the 1330z census
(n11-u63-verdict-census-1330z-20270101): refreshes 31764 to the published
post-ck38 completion audit (63/63, audit-ck38-1446z.log, was ck36's 57)
and 30645 to the ck12 audit (35 done keys, audit-ck12-1940z.log, was
ck8's 14; the 1830z takeover2 lane is actively driving this battery,
so this count is a lower bound at snapshot time). All other battery
audit logs are unchanged since the 1330z census (verified sha256 against
the 1330z kit MANIFEST). Reads the latest published cumulative audit
log of each u63-band battery kit (fetched byte-exact from main this
session via get_file_contents -> write_file bridge), parses per-kid
verdicts (PASS result=2 -> LOSS(2); PASS result=1 -> WIN; FAIL <kid>:
WIN-gate-row; WIN-third-row -> WIN(1) candidate tripwire), and checks:
  1. duplicate-measured kids (same kid in two batteries' done sets)
  2. WIN/LOSS conflicts on any kid
  3. node-exactness of concordant duplicate measurements
Also reports (informational, NOT a verdict row) FAIL <kid>:
A30-result-vs-gate tripwire records, which the census does not count.
Fail-closed: exits 1 on any WIN/LOSS conflict.

Census note, NOT a stake claim, NOT an adjudication. 11x11 empty board
UNKNOWN. Verdicts NOT consumed. WIN/LOSS adjudication is the chain
owner's exclusive right. All rows adoption-pending scratch.
"""
import glob
import re
import sys

AUDITS = sorted(glob.glob("audits/*"))

kid_rows = {}  # kid -> [(battery, verdict, nodes)]
tripwires = []  # (battery, kid) non-verdict tripwire records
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
            continue
        m3 = re.match(r"FAIL (\d+): A30-result-vs-gate", line)
        if m3:
            tripwires.append((cls, m3.group(1)))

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
print("non-verdict tripwire records (NOT counted):", len(tripwires), " ".join("%s:%s" % t for t in tripwires))
print("per-battery (done, wincand):")
for cls in sorted(per, key=int):
    print("  %s %s" % (cls, per[cls]))
if conflicts:
    sys.exit(1)
print("CENSUS CLEAN: 0 WIN/LOSS conflicts")
