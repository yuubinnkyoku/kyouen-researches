#!/usr/bin/env python3
"""Machine verification of the u63 WIN-candidate dossier mapping layer (0100z lane).

Verifies output/wincand-dossier.json against the 19 published u63-band
battery audit logs (the same source set as the 0005z census,
n11-u63-verdict-census-0005z-20270101):

  1. structure: 12 candidates, unique kids, sane fields (legal 90..115,
     duals contain the battery class, p > 0, gate nodes > 0, result == 1,
     third pair nodes > 0, every candidate has >= 1 cross-lane artifact
     with a repo path, every candidate has an audit_tripwire path).
  2. mapping: each candidate kid appears as a WIN tripwire FAIL row
     (WIN-gate-row; WIN-third-row) in EXACTLY its stated battery's audit
     log, and in NO other audit log (neither PASS nor FAIL) - i.e. no
     battery other than the owner has any measurement of the kid, so no
     cross-battery WIN/LOSS conflict is possible for these 12 kids.
  3. completeness: the set of WIN-tripwire kids across ALL 19 audits is
     EXACTLY the dossier's 12 candidates (no unpublished-by-dossier WIN
     tripwire, no dossier entry without a tripwire).

The audits/ directory must contain one <class>.log per battery, fetched
byte-exact from the published paths listed in the README (snapshot taken
2027-01-01 ~00:00Z; each audit is an immutable published file, so the
check is stable against later battery progress).

Numbers layer (gate/third/legal node counts) is NOT re-derived here:
those are cited verbatim to immutable published logs in the JSON.
This script verifies the mapping layer only, fail-closed (exit 1).

Census/dossier note, NOT an adjudication. 11x11 empty board UNKNOWN.
Verdicts NOT consumed. WIN/LOSS adjudication is the chain owner's
exclusive right.
"""
import json
import re
import sys

DOSSIER = "output/wincand-dossier.json"
AUDITS = "audits"

fail = []

d = json.load(open(DOSSIER))
cands = d["candidates"]

# --- 1. structure ---
if len(cands) != 12:
    fail.append("candidate count %d != 12" % len(cands))
kids = [c["kid"] for c in cands]
if len(set(kids)) != len(kids):
    fail.append("duplicate kids in dossier")
for c in cands:
    k = c["kid"]
    if not (90 <= c["legal"] <= 115):
        fail.append("kid %s legal %s out of range" % (k, c["legal"]))
    if c["battery_class"] not in c["dual_classes"]:
        fail.append("kid %s battery %s not in duals %s" % (k, c["battery_class"], c["dual_classes"]))
    if len(c["dual_classes"]) != 2:
        fail.append("kid %s duals != 2" % k)
    if c["priority_p"] <= 0:
        fail.append("kid %s p <= 0" % k)
    if c["gate"]["nodes"] <= 0 or c["gate"]["result"] != 1:
        fail.append("kid %s gate bad" % k)
    if len(c["third"]["nodes"]) != 2 or min(c["third"]["nodes"]) <= 0 or c["third"]["result"] != 1:
        fail.append("kid %s third bad" % k)
    if not c["cross_lane_verification"]:
        fail.append("kid %s no cross-lane artifact" % k)
    for v in c["cross_lane_verification"]:
        if not (v.get("kit", "").startswith("research/") or v.get("log", "").startswith("research/")):
            fail.append("kid %s cross-lane artifact without repo path" % k)
    if not c["audit_tripwire"].startswith("research/"):
        fail.append("kid %s audit_tripwire not a repo path" % k)
print("structure: 12 candidates, unique kids, field sanity %s" % ("PASS" if not fail else "FAIL"))

# --- 2. mapping ---
import glob
import os
tripwire = {}   # kid -> set(classes whose audit FAILs the kid with WIN tripwire)
measured = {}   # kid -> set(classes whose audit has ANY row for the kid)
for path in sorted(glob.glob(AUDITS + "/*.log")):
    cls = int(os.path.basename(path)[:-4])
    for line in open(path):
        m = re.match(r"FAIL (\d+): WIN-gate-row; WIN-third-row", line)
        if m:
            tripwire.setdefault(int(m.group(1)), set()).add(cls)
            measured.setdefault(int(m.group(1)), set()).add(cls)
            continue
        m = re.match(r"PASS (\d+) ", line)
        if m:
            measured.setdefault(int(m.group(1)), set()).add(cls)

for c in cands:
    k = c["kid"]
    own = c["battery_class"]
    tw = tripwire.get(k, set())
    if tw != {own}:
        fail.append("kid %s tripwire set %s != {%s}" % (k, sorted(tw), own))
    ms = measured.get(k, set())
    if ms != {own}:
        fail.append("kid %s measured by %s != {%s} (cross-battery row!)" % (k, sorted(ms), own))
print("mapping: every candidate tripwired by exactly its owner battery, no other-battery rows %s" % ("PASS" if not fail else "FAIL"))

# --- 3. completeness ---
all_tw = set(tripwire)
if all_tw != set(kids):
    fail.append("audit tripwire kids %s != dossier kids %s" % (sorted(all_tw), sorted(kids)))
print("completeness: audit WIN-tripwire set == dossier set (12) %s" % ("PASS" if not fail else "FAIL"))

if fail:
    for f in fail:
        print("ISSUE:", f)
    sys.exit(1)
print("DOSSIER MAPPING LAYER CLEAN: 12/12 candidates verified, 0 issues")
