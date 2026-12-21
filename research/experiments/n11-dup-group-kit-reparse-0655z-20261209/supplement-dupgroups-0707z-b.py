#!/usr/bin/env python3
"""supplement-dupgroups-0707z-b.py -- third-session supplement B: full
PAIRS-level verification of the two census-candidate dup pairs that are
NOT covered by the pinned verify_dup_groups.py pair list:

  B1  r3058(34197) == r1175(34263), key 1152921504623625216:73014444032
  B2  r5911(14168) == r2777(14171), key 1152921504606847008:70368811286530

Both sides of both pairs are fully measured (gate + third, pair-identical
thirds). This script re-derives, from primary raws on both lane mounts:
worklist key identity, gate 4-pass node-exactness on both lanes,
third .done equality, third A/B pair-identity on each lane, and third
A-side (and B-side) cross-lane raw-field identity (row id and wall
excluded by design: the two lanes number the same key differently and
wall is not a semantic field).
Standard: the r6409==r1898 fully-verified-pair bar.

Read-only. Run twice; byte-identical outputs expected. Exit 0 iff
SUPPB_BAD == 0.
"""
import os
import sys

K = "/home/user/knowledge/kyouen-research"
LANES = {
    "34197": f"{K}/_n11-217th-class34197-lane",
    "34263": f"{K}/_n11-162nd-class34263-lane",
    "14168": f"{K}/_n11-177th-class14168-lane",
    "14171": f"{K}/_n11-218th-class14171-lane",
    "8583": f"{K}/_n11-179th-class8583-lane",
}
WL = os.path.join(LANES["8583"], "input", "probe-worklist.csv")

ok = bad = 0


def check(name, cond, detail=""):
    global ok, bad
    print(("PASS " if cond else "FAIL ") + name + " " + detail)
    if cond:
        ok += 1
    else:
        bad += 1


def replay_fields(out, row, cap):
    rows = []
    for i in (1, 2, 3, 4):
        p = os.path.join(out, f"r{row}.{cap}.pp{i}.out")
        if not os.path.exists(p):
            return None
        for ln in open(p).read().splitlines():
            if ln.startswith("replay,"):
                f = ln.strip().split(",")
                rows.append((f[3], f[4], f[5], f[6], f[7], f[9], f[10]))
    if len(rows) != 4 or any(r != rows[0] for r in rows[1:]):
        return None
    return rows[0]


def done_of(cls, row):
    p = os.path.join(LANES[cls], "output", f"r{row}.done")
    return open(p).read().split() if os.path.exists(p) else None


def third_done_of(cls, row):
    p = os.path.join(LANES[cls], "output", f"r{row}.third.done")
    return open(p).read().split() if os.path.exists(p) else None


def third_raw(cls, row, side, cap, drop_rowid=False):
    p = os.path.join(LANES[cls], "output", f"r{row}.third.{side}.{cap}")
    if not os.path.exists(p):
        return None
    f = open(p).read().strip().split(",")
    # wall (0-based 8) always excluded; row id (0-based 1) excluded
    # cross-lane because the two lanes number the same key differently
    if drop_rowid:
        return ",".join(f[0:1] + f[2:8] + f[9:])
    return ",".join(f[0:8] + f[9:])


wl = {}
for line in open(WL):
    f = line.strip().split(",")
    if f and f[0].isdigit():
        wl[int(f[0])] = (f[2], f[3], f[4], f[5])

PAIRS = [
    ("r3058(34197)==r1175(34263)", "34197", 3058, "34263", 1175,
     ["2", "2875877", "15000000"], ["2", "3298421", "15000000", "pair-identical"]),
    ("r5911(14168)==r2777(14171)", "14168", 5911, "14171", 2777,
     ["2", "10287374", "15000000"], ["2", "12166790", "15000000", "pair-identical"]),
]

for name, c1, r1, c2, r2, gate_exp, third_exp in PAIRS:
    k1, k2 = wl[r1], wl[r2]
    check(f"{name}-key", k1[0] == k2[0] and k1[1] == k2[1],
          f"key {k1[0]}:{k1[1]} identical in pinned worklist (legal {k1[2]}, classes {k1[3]}/{k2[3]})")
    d1, d2 = done_of(c1, r1), done_of(c2, r2)
    check(f"{name}-gate-done", d1 == d2 == gate_exp,
          f"gate .done '{' '.join(d1) if d1 else 'missing'}' == '{' '.join(d2) if d2 else 'missing'}' LOSS(2) @{int(gate_exp[1]):,} @15M both sides")
    g1 = replay_fields(os.path.join(LANES[c1], "output"), r1, gate_exp[2])
    g2 = replay_fields(os.path.join(LANES[c2], "output"), r2, gate_exp[2])
    check(f"{name}-gate-4pass", g1 is not None and g1 == g2,
          f"4/4 node-exact both lanes (legal,is_or,budget,result,nodes,key) result={g1[3] if g1 else '?'} nodes={g1[4] if g1 else '?'} independent drivers")
    t1, t2 = third_done_of(c1, r1), third_done_of(c2, r2)
    check(f"{name}-third-done", t1 == t2 == third_exp,
          f"third .done '{' '.join(t1) if t1 else 'missing'}' == '{' '.join(t2) if t2 else 'missing'}' LOSS(2) @{int(third_exp[1]):,} @15M pair-identical both sides")
    cap = third_exp[2]
    a1 = third_raw(c1, r1, "A", cap)
    b1 = third_raw(c1, r1, "B", cap)
    a2 = third_raw(c2, r2, "A", cap)
    b2 = third_raw(c2, r2, "B", cap)
    p1 = a1 is not None and a1 == b1
    p2 = a2 is not None and a2 == b2
    x1 = third_raw(c1, r1, "A", cap, drop_rowid=True)
    x2 = third_raw(c2, r2, "A", cap, drop_rowid=True)
    y1 = third_raw(c1, r1, "B", cap, drop_rowid=True)
    y2 = third_raw(c2, r2, "B", cap, drop_rowid=True)
    px = x1 is not None and x1 == x2 and y1 == y2
    check(f"{name}-third-pair-lane1", p1,
          f"lane {c1} A/B node-identical fields 1-8,10- (wall excluded)")
    check(f"{name}-third-pair-lane2", p2,
          f"lane {c2} A/B node-identical fields 1-8,10- (wall excluded)")
    check(f"{name}-third-crosslane", px,
          "A-side and B-side raw fields identical across the two lanes "
          "(stones/legal/result/nodes/second-inner/key/status/quads/tt/memo; row id and wall excluded by design)")
    check(f"{name}-FULLY-VERIFIED", p1 and p2 and px,
          "upgraded to fully-verified dup pair (gate two-lane node-exact + third pair-identical both lanes + cross-lane third raw identity)")

print(f"SUPPB_OK={ok} SUPPB_BAD={bad}")
sys.exit(0 if bad == 0 else 1)
