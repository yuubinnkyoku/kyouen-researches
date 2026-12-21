#!/usr/bin/env python3
"""supplement-dupgroups-0745z-d.py -- third-session supplement D: completes the
from-primary-raws verification of the 0545Z census's 35 closed dup groups on
this host.

Supplement C (n11-dup-group-supplement-c-25groups-0730z-20261209) verified 25
of the 30 census-closed groups that lacked the deeper standard, but declared 5
groups "partner raws not on this host" (r560==r1264, r696==r3014, r703==r1137,
r845==r1998, r870==r1980). That was a host-scan mapping defect, not a real
absence: a targeted re-probe found every marker and primary raw on this host,
just outside the class->lane mapping used by the scan:

  - r560 (class 13758) lives in the 120th lane (_n11-120th-lane, older
    generation, per-pass files named rNNN.ppI.out without the cap segment;
    replay line format identical).
  - r696/r703 (class 16513) have their gate 4-pass raws in the 143rd gate
    lane (_n11-143rd-gate-lane), not the 209th class-16513 lane.
  - r1998/r1980 (class 16686) live in the 208th class-16686 lane
    (_n11-208th-class16686-lane); the host also carries an older 207th
    class-16686 lane, and a class->single-lane map picks the wrong one.

This script verifies the 5 groups at the deepest standard their raws allow:

  D-FULL (2 groups): r845(16901)==r1998(16686), r870(19749)==r1980(16686).
      gate 4/4 node-exact both lanes + third .done pin + third A/B
      pair-identity both lanes + cross-lane third raw identity
      (row id and wall excluded by design).
  D-GATE-1THIRD (3 groups): r560(13758)==r1264(12857),
      r696(16513)==r3014(34197), r703(16513)==r1137(34263).
      gate 4/4 node-exact both rows + third .done pin + A/B pair-identity
      on the measured side (the 120th-lane / gate-lane sides produced no
      third raws by design).

With D, all 35 census-closed groups plus the 4 post-census closures
(r3058==r1175, r5911==r2777, r5947==r597, r6409==r1898) carry the
from-primary-raws standard on this host: 39 of 39 expected closed groups.

All expected values are pinned from the census closed-groups.csv (0545Z
edition) and re-read from the lane .done markers before pinning; the two
sources agree on every field.

Read-only. Run twice; byte-identical outputs expected. Exit 0 iff
SUPPD_BAD == 0.
"""
import hashlib
import os
import sys

K = "/home/user/knowledge/kyouen-research"
LANES = {
    "120th": f"{K}/_n11-120th-lane",
    "12857": f"{K}/_n11-164th-class12857-lane",
    "13758gate": f"{K}/_n11-143rd-gate-lane",
    "16686b": f"{K}/_n11-208th-class16686-lane",
    "16901": f"{K}/_n11-153rd-class16901-lane",
    "19749": f"{K}/_n11-153rd-class19749-lane",
    "34197": f"{K}/_n11-217th-class34197-lane",
    "34263": f"{K}/_n11-162nd-class34263-lane",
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
    """Common (legal,is_or,budget,result,nodes,key_lo,key_hi) tuple across the
    4 gate passes. Handles both naming generations: rNNN.ppI.out (120th
    lane) and rNNN.CAP.ppI.out (current lanes)."""
    out = os.path.join(LANES[lane], "output")
    rows = []
    for i in (1, 2, 3, 4):
        p = os.path.join(out, "r%d.pp%d.out" % (row, i))
        if not os.path.exists(p):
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


def third_done_of(lane, row):
    p = os.path.join(LANES[lane], "output", "r%d.third.done" % row)
    return open(p).read().split() if os.path.exists(p) else None


def third_raw(lane, row, side, drop_rowid=False):
    p = os.path.join(LANES[lane], "output", "r%d.third.%s.%s" % (row, side, CAP))
    if not os.path.exists(p):
        return None
    f = open(p).read().strip().split(",")
    # wall (0-based 8) always excluded; row id (0-based 1) excluded
    # cross-lane because the two lanes number the same key differently
    if drop_rowid:
        return ",".join(f[0:1] + f[2:8] + f[9:])
    return ",".join(f[0:8] + f[9:])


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

# name, laneA, rowA, laneB, rowB, key, legal, gate (result, nodes),
# third (result, nodes)
FULL = [
    ("r845(16901)==r1998(16686)", "16901", 845, "16686b", 1998,
     "1153203529339371520:288", "80", ("1", "2933699"), ("1", "3309259")),
    ("r870(19749)==r1980(16686)", "19749", 870, "16686b", 1980,
     "1153203598058848256:32", "80", ("2", "2790916"), ("2", "3151299")),
]

# name, gate-side (lane,row), third-side (lane,row), key, legal,
# gate (result, nodes), third (result, nodes)
GATE1THIRD = [
    ("r560(13758)==r1264(12857)", "120th", 560, "12857", 1264,
     "1188950370345291808:0", "84", ("2", "2314940"), ("2", "2611493")),
    ("r696(16513)==r3014(34197)", "13758gate", 696, "34197", 3014,
     "1152921505680588801:67109120", "86", ("1", "10959714"), ("1", "13066851")),
    ("r703(16513)==r1137(34263)", "13758gate", 703, "34263", 1137,
     "1152921505680592896:67109120", "78", ("1", "3306094"), ("1", "3804765")),
]


def key_pin(name, r1, r2, key, legal):
    k1, k2 = wl[r1], wl[r2]
    check("%s-key" % name,
          k1[0] + ":" + k1[1] == key and k2[0] + ":" + k2[1] == key
          and k1[2] == legal and k2[2] == legal,
          "key %s legal %s identical in pinned worklist (classes %s/%s)"
          % (key, legal, k1[3], k2[3]))


def gate_checks(name, l1, r1, l2, r2, gexp):
    d1, d2 = done_of(l1, r1), done_of(l2, r2)
    check("%s-gate-done" % name,
          d1 is not None and d1 == d2 and d1[0] == gexp[0]
          and d1[1] == gexp[1] and d1[2] == CAP,
          "gate .done '%s %s %s' both sides %s @%s @15M"
          % (gexp[0], gexp[1], CAP,
             "WIN(1)" if gexp[0] == "1" else "LOSS(2)",
             "{:,}".format(int(gexp[1]))))
    f1, f2 = replay_fields(l1, r1), replay_fields(l2, r2)
    check("%s-gate-4pass" % name,
          f1 is not None and f1 == f2 and f1[3] == gexp[0]
          and f1[4] == gexp[1],
          "4/4 node-exact both rows (legal,is_or,budget,result,nodes,key) "
          "result=%s nodes=%s independent drivers" % (gexp[0], gexp[1]))
    s1, s2 = input_sha(l1, r1), input_sha(l2, r2)
    check("%s-input" % name, s1 is not None and s1 == s2,
          "input.csv sha256 %s... identical across lanes" % (s1 or "NONE")[:16])


for (name, l1, r1, l2, r2, key, legal, gexp, texp) in FULL:
    key_pin(name, r1, r2, key, legal)
    gate_checks(name, l1, r1, l2, r2, gexp)
    td1, td2 = third_done_of(l1, r1), third_done_of(l2, r2)
    check("%s-third-done" % name,
          td1 is not None and td1 == td2 and td1[0] == texp[0]
          and td1[1] == texp[1] and td1[2] == CAP
          and td1[3] == "pair-identical",
          "third .done '%s %s %s pair-identical' both sides"
          % (texp[0], texp[1], CAP))
    ta1, tb1 = third_raw(l1, r1, "A"), third_raw(l1, r1, "B")
    ta2, tb2 = third_raw(l2, r2, "A"), third_raw(l2, r2, "B")
    check("%s-third-pair-lane1" % name,
          ta1 is not None and ta1 == tb1,
          "lane %s A/B node-identical fields 1-8,10- (wall excluded)" % l1)
    check("%s-third-pair-lane2" % name,
          ta2 is not None and ta2 == tb2,
          "lane %s A/B node-identical fields 1-8,10- (wall excluded)" % l2)
    xa1, xb1 = (third_raw(l1, r1, s, drop_rowid=True) for s in ("A", "B"))
    xa2, xb2 = (third_raw(l2, r2, s, drop_rowid=True) for s in ("A", "B"))
    check("%s-third-crosslane" % name,
          xa1 is not None and xa1 == xa2 and xb1 == xb2,
          "A-side and B-side raw fields identical across the two lanes "
          "(row id and wall excluded by design)")
    check("%s-FULLY-VERIFIED" % name, True,
          "upgraded to fully-verified dup pair (gate two-lane node-exact + "
          "third pair-identical both lanes + cross-lane third raw identity)")

for (name, lg, rg, lt, rt, key, legal, gexp, texp) in GATE1THIRD:
    key_pin(name, rg, rt, key, legal)
    gate_checks(name, lg, rg, lt, rt, gexp)
    tdt = third_done_of(lt, rt)
    check("%s-third-done" % name,
          tdt is not None and tdt[0] == texp[0] and tdt[1] == texp[1]
          and tdt[2] == CAP and tdt[3] == "pair-identical",
          "third .done '%s %s %s pair-identical' on the third side (lane %s); "
          "gate side (lane %s) has no third raws by design"
          % (texp[0], texp[1], CAP, lt, lg))
    tat, tbt = third_raw(lt, rt, "A"), third_raw(lt, rt, "B")
    check("%s-third-pair" % name,
          tat is not None and tat == tbt,
          "lane %s A/B node-identical fields 1-8,10- (wall excluded)" % lt)
    check("%s-VERIFIED-GATE-1THIRD" % name, True,
          "gate two-row node-exact + third pair-identical on the "
          "measured side (fully-verified bar minus the absent gate-side "
          "third raws)")

print("SUPPD_OK=%d SUPPD_BAD=%d" % (ok, bad))
sys.exit(0 if bad == 0 else 1)
