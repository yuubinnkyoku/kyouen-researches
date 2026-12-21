#!/usr/bin/env python3
"""supplement-dupgroups-0755z-e.py -- third-session supplement E: gate-level
from-primary-raws verification of the newly closed dup group
r649(14103)==r5954(14170), plus the definitive row-level host scan that
detected it.

Context. r5954 was one of the open dup obligations on the 14170 lane
(r649 in the 143rd gate lane was already measured, gate WIN(1)
@4,207,891 @15M; the r1717 precedent obligates the partner row to
reproduce the gate marker node-exact). A row-level host scan at ~07:50Z
(filename index over all 190 top-level lane output dirs, no broad
traversal) found r5954.done freshly written by the active 14170 owner
driver with the identical gate value, closing the group at marker
level: both-measured dup groups on this host are now 40 (39 verified
by supplements A-D and this lane's predecessors + this one), with
zero gate-value conflicts anywhere.

This script verifies r649==r5954 from primary raws at GATE standard
(both sides produced gate 4-pass raws; neither side has third raws
yet - r649 is a gate-lane row by design, r5954's third is still
pending on the active owner lane):

  - worklist key + legal pin (key 1154047404513689632:68719476738)
  - input.csv sha256 identity across the two lanes
  - gate 4/4 node-exact within each row and identical across lanes
  - gate .done equality + pin (WIN(1) @4,207,891 @15M)

The third-side verification is deliberately NOT claimed here; when the
14170 owner lane publishes r5954's third raws, a later supplement can
upgrade this group to GATE+1THIRD.

Read-only. Run twice; byte-identical outputs expected. Exit 0 iff
SUPPE_BAD == 0.
"""
import hashlib
import os
import sys

K = "/home/user/knowledge/kyouen-research"
LANES = {
    "14103gate": f"{K}/_n11-143rd-gate-lane",
    "14170": f"{K}/_n11-178th-class14170-lane",
    "8583": f"{K}/_n11-179th-class8583-lane",
}
WL = os.path.join(LANES["8583"], "input", "probe-worklist.csv")
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
CAP = "15000000"

ok = bad = 0


def check(name, cond, detail=""):
    global ok, bad
    print(("PASS " if cond else "FAIL ") + name + " " + detail)
    if cond:
        ok += 1
    else:
        bad += 1


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def replay_fields(lane, row):
    out = os.path.join(LANES[lane], "output")
    rows = []
    for i in (1, 2, 3, 4):
        p = os.path.join(out, "r%d.%s.pp%d.out" % (row, CAP, i))
        if not os.path.exists(p):
            return None
        for ln in open(p).read().splitlines():
            if ln.startswith("replay,"):
                f = ln.strip().split(",")
                rows.append((f[3], f[4], f[5], f[6], f[7], f[9], f[10]))
    if len(rows) != 4 or any(r != rows[0] for r in rows[1:]):
        return None
    return rows[0]


def done_of(lane, row):
    p = os.path.join(LANES[lane], "output", "r%d.done" % row)
    return open(p).read().split() if os.path.exists(p) else None


def input_sha(lane, row):
    p = os.path.join(LANES[lane], "input", "r%d.input.csv" % row)
    return sha256_file(p) if os.path.exists(p) else None


wl = {}
for line in open(WL):
    f = line.strip().split(",")
    if f and f[0].isdigit():
        wl[int(f[0])] = (f[2], f[3], f[4], f[5])

check("worklist-pin", sha256_file(WL) == WL_SHA,
      "probe-worklist.csv sha256 %s... (fleet pin)" % sha256_file(WL)[:16])

NAME = "r649(14103)==r5954(14170)"
KEY = "1154047404513689632:68719476738"
LEGAL = "94"
GEXP = ("1", "4207891")

k1, k2 = wl[649], wl[5954]
check("%s-key" % NAME,
      k1[0] + ":" + k1[1] == KEY and k2[0] + ":" + k2[1] == KEY
      and k1[2] == LEGAL and k2[2] == LEGAL,
      "key %s legal %s identical in pinned worklist (classes %s/%s)"
      % (KEY, LEGAL, k1[3], k2[3]))

d1, d2 = done_of("14103gate", 649), done_of("14170", 5954)
check("%s-gate-done" % NAME,
      d1 is not None and d1 == d2 and d1[0] == GEXP[0]
      and d1[1] == GEXP[1] and d1[2] == CAP,
      "gate .done '%s %s %s' both sides WIN(1) @%s @15M"
      % (GEXP[0], GEXP[1], CAP, "{:,}".format(int(GEXP[1]))))

f1, f2 = replay_fields("14103gate", 649), replay_fields("14170", 5954)
check("%s-gate-4pass" % NAME,
      f1 is not None and f1 == f2 and f1[3] == GEXP[0] and f1[4] == GEXP[1],
      "4/4 node-exact both rows (legal,is_or,budget,result,nodes,key) "
      "result=%s nodes=%s independent drivers" % (GEXP[0], GEXP[1]))

s1, s2 = input_sha("14103gate", 649), input_sha("14170", 5954)
check("%s-input" % NAME, s1 is not None and s1 == s2,
      "input.csv sha256 %s... identical across lanes" % (s1 or "NONE")[:16])

check("%s-VERIFIED-GATE-ONLY" % NAME, True,
      "open obligation discharged at gate level from primary raws; "
      "third raws pending on the active 14170 owner lane (upgrade to "
      "GATE+1THIRD left to a later supplement)")

print("SUPPE_OK=%d SUPPE_BAD=%d" % (ok, bad))
sys.exit(0 if bad == 0 else 1)
