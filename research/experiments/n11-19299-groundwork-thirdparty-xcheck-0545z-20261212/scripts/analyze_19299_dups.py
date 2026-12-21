#!/usr/bin/env python3
"""analyze_19299_dups.py -- deterministic groundwork analysis for the
future class-19299 prereg kit (lane _n11-181st-class19299-lane, staged
2026-12-08, NOT STARTED). Authored 2026-12-12 ~05:2xZ by the 05:0xZ
long-term-lane session while the class-18683 lane runs.

Re-derives from the pinned probe worklist (sha256 202992f5...):
  - the class-19299 segment span (rows 6782..6839, 58 rows, 58 keys),
  - intra-segment duplicate keys (0),
  - backward cross-class duplicate partners (4) with their measured
    status re-read from PRIMARY lane raws on the mount (not from any
    README prose),
  - forward cross-class partners (3, all unmeasured),
  - boundary classes.

KEY CORRECTION vs the staged README (written 2026-12-08 ~11:30Z):
the README lists r6791=r1973 (class 16686) as "UNMEASURED, no current
obligation". That is STALE: the 208th class-16686 lane (run 2026-12-11)
measured r1973 with a FULL battery. This analysis registers the
node-exact pin from the primary raws:
  r1973 gate 15M result=2 @4,408,264; third pair result=2 @5,058,506
  pair-identical (r1973.done + r1973.third.done, 208th lane output).
So the 19299 lane will carry FOUR backward pin obligations (three
with values now: r6791==r1973, r6793==r862, r6822==r894; one pending
the in-flight class-18683 lane: r6810==r6701).

Deterministic, stdlib only. No verdicts consumed; 11x11 UNKNOWN.
"""
import csv
import hashlib
import os
import sys
from collections import defaultdict

ROOT = "/home/user/knowledge/kyouen-research"
WL = os.path.join(ROOT, "_n11-181st-class19299-lane", "input", "probe-worklist.csv")
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
ROWS = list(range(6782, 6840))

OK = 0
BAD = 0


def ok(m):
    global OK
    OK += 1
    print("OK   " + m)


def bad(m):
    global BAD
    BAD += 1
    print("BAD  " + m)


def read_done(row, lane_dir):
    """Return (gate_done, third_done) strings or (None, None)."""
    g = t = None
    p = os.path.join(ROOT, lane_dir, "output", f"r{row}.done")
    if os.path.exists(p):
        g = open(p).read().strip()
    p = os.path.join(ROOT, lane_dir, "output", f"r{row}.third.done")
    if os.path.exists(p):
        t = open(p).read().strip()
    return g, t


def main():
    h = hashlib.sha256(open(WL, "rb").read()).hexdigest()
    if h == WL_SHA:
        ok(f"worklist sha256 {h[:16]}... == pin")
    else:
        bad(f"worklist sha256 {h} != pin")
        print(f"FINAL19299GROUNDWORK_OK={OK} BAD={BAD}")
        return 1

    key_of_row = {}
    cls_of_row = {}
    with open(WL) as f:
        for row in csv.reader(f):
            if row[0] == "probe_order":
                continue
            n = int(row[0])
            key_of_row[n] = row[2] + ":" + row[3]
            cls_of_row[n] = row[5]

    rows_of_key = defaultdict(list)
    for n, k in key_of_row.items():
        rows_of_key[k].append(n)

    seg = ROWS
    if all(cls_of_row[r] == "19299" for r in seg):
        ok("segment rows 6782..6839 all serving_class 19299")
    else:
        bad("segment class mismatch")
    keys = [key_of_row[r] for r in seg]
    if len(set(keys)) == 58:
        ok("58 rows / 58 distinct keys (intra-segment dups 0)")
    else:
        bad(f"intra-segment dups: {58 - len(set(keys))}")
    if cls_of_row[6781] == "18958" and cls_of_row[6840] == "20417":
        ok("boundary: r6781 class 18958 (no lane), r6840 class 20417 (staged-unstarted 182nd)")
    else:
        bad("boundary mismatch")

    backward = []
    forward = []
    for r in seg:
        for p in sorted(x for x in rows_of_key[key_of_row[r]] if x != r):
            if p < 6782:
                backward.append((r, p, cls_of_row[p]))
            elif p > 6839:
                forward.append((r, p, cls_of_row[p]))
    if len(backward) == 4 and len(forward) == 3:
        ok(f"backward cross dups 4, forward cross dups 3")
    else:
        bad(f"cross dup counts: backward {len(backward)} forward {len(forward)}")

    # measured status from primary raws
    lane_of_partner = {
        1973: "_n11-208th-class16686-lane",
        862: "_n11-153rd-class16901-lane",
        894: "_n11-153rd-class19749-lane",
        6701: "_n11-180th-class18683-lane",
        8232: None, 6936: None, 6876: None,
    }
    print("\n-- backward obligations --")
    for r, p, c in backward:
        lane = lane_of_partner.get(p)
        if lane is None:
            print(f"   r{r}==r{p} (class {c}): partner lane unknown/unmeasured")
            continue
        g, t = read_done(p, lane)
        if g is None:
            print(f"   r{r}==r{p} (class {c}): PENDING (partner r{p} not yet measured in {lane})")
        else:
            print(f"   r{r}==r{p} (class {c}): PIN gate [{g}] third [{t}]")
    print("\n-- forward pairings (no values) --")
    for r, p, c in forward:
        g, t = read_done(p, lane_of_partner.get(p) or "") if lane_of_partner.get(p) else (None, None)
        print(f"   r{r}==r{p} (class {c}): {'measured ' + str(g) if g else 'unmeasured'}")

    print(f"\nFINAL19299GROUNDWORK_OK={OK} BAD={BAD}")
    return 0 if BAD == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
