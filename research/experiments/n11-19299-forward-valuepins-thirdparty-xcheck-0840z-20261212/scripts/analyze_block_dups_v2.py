#!/usr/bin/env python3
"""analyze_block_dups_v2.py -- extended version of the 0700Z groundwork kit's
analyze_block_dups.py (git blob a40ae971109cc4b601cf1c15eec99bd86791654a).

Extension authored 2026-12-12 ~08:4xZ by the 08:30Z long-term-lane session
after the class-19299 lane completed (LANE19299_DONE at 2026-12-12 08:26:49Z,
58/58 done): PARTNER_LANES gains rows 6832/6837/6838 ->
_n11-181st-class19299-lane, so the OB-d backward obligations of the staged
class-20417/20423 lanes (r6876==r6838, r6936==r6837) transition from
"partner lane not in map" to measured PIN display, per the staged READMEs'
"if measured elsewhere first, add the pin obligations" clauses.

Only the PARTNER_LANES map and this docstring differ from blob a40ae971;
all analysis logic is byte-identical. Deterministic, stdlib only.
No verdicts consumed; 11x11 UNKNOWN.
"""
import csv
import hashlib
import os
import sys
from collections import defaultdict

ROOT = "/home/user/knowledge/kyouen-research"
WL = os.path.join(ROOT, "_n11-182nd-class20417-lane", "input", "probe-worklist.csv")
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
SEGMENTS = {
    "20417": (6840, 6897, "_n11-182nd-class20417-lane"),
    "20423": (6898, 6955, "_n11-183rd-class20423-lane"),
}
# known partner->lane map for measured-status lookup (extended as lanes land)
PARTNER_LANES = {
    1973: "_n11-208th-class16686-lane",
    1964: "_n11-208th-class16686-lane",
    1994: "_n11-208th-class16686-lane",
    1995: "_n11-208th-class16686-lane",
    862: "_n11-153rd-class16901-lane",
    860: "_n11-153rd-class16901-lane",
    842: "_n11-153rd-class16901-lane",
    835: "_n11-153rd-class16901-lane",
    888: "_n11-153rd-class19749-lane",
    894: "_n11-153rd-class19749-lane",
    912: "_n11-153rd-class19749-lane",
    914: "_n11-153rd-class19749-lane",
    6701: "_n11-180th-class18683-lane",
    6715: "_n11-180th-class18683-lane",
    6717: "_n11-180th-class18683-lane",
    6723: "_n11-180th-class18683-lane",
    # v2 extension 2026-12-12: class-19299 lane landed (LANE19299_DONE)
    6832: "_n11-181st-class19299-lane",
    6837: "_n11-181st-class19299-lane",
    6838: "_n11-181st-class19299-lane",
}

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
        bad(f"worklist sha256 mismatch {h}")
        print(f"FINALBLOCKGROUNDWORK_OK={OK} BAD={BAD}")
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

    for cls, (lo, hi, lane) in SEGMENTS.items():
        print(f"\n=== class {cls} (rows {lo}..{hi}, lane {lane}) ===")
        seg = list(range(lo, hi + 1))
        if all(cls_of_row[r] == cls for r in seg):
            ok(f"{cls}: segment rows {lo}..{hi} all serving_class {cls}")
        else:
            bad(f"{cls}: segment class mismatch")
        keys = [key_of_row[r] for r in seg]
        nkeys = len(set(keys))
        if nkeys == len(seg):
            ok(f"{cls}: {len(seg)} rows / {nkeys} distinct keys (intra 0)")
        else:
            bad(f"{cls}: intra-segment dups {len(seg) - nkeys}")
        b0, b1 = lo - 1, hi + 1
        print(f"   boundary: r{b0} class {cls_of_row.get(b0)}, r{b1} class {cls_of_row.get(b1)}")
        backward, forward = [], []
        for r in seg:
            for p in sorted(x for x in rows_of_key[key_of_row[r]] if x != r):
                if p < lo:
                    backward.append((r, p, cls_of_row[p]))
                elif p > hi:
                    forward.append((r, p, cls_of_row[p]))
        print(f"   backward {len(backward)}: {[(r, p, c) for r, p, c in backward]}")
        print(f"   forward {len(forward)}: {[(r, p, c) for r, p, c in forward]}")
        print("   -- backward obligations (primary raws) --")
        for r, p, c in backward:
            lane2 = PARTNER_LANES.get(p)
            if lane2 is None:
                # try any lane dir on the mount: search known lane outputs
                print(f"   r{r}==r{p} (class {c}): partner lane not in map (unmeasured or unknown)")
                continue
            g, t = read_done(p, lane2)
            if g is None:
                print(f"   r{r}==r{p} (class {c}): PENDING (partner r{p} not yet measured in {lane2})")
            else:
                print(f"   r{r}==r{p} (class {c}): PIN gate [{g}] third [{t}]")
        print("   -- forward pairings --")
        for r, p, c in forward:
            lane2 = PARTNER_LANES.get(p)
            g, t = read_done(p, lane2) if lane2 else (None, None)
            print(f"   r{r}==r{p} (class {c}): {'PIN gate [' + str(g) + '] third [' + str(t) + ']' if g else 'unmeasured'}")

    print(f"\nFINALBLOCKGROUNDWORK_OK={OK} BAD={BAD}")
    return 0 if BAD == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
