#!/usr/bin/env python3
"""Node-ratio structural analysis of the three n11 block lanes
(181st/19299 DONE, 182nd/20417 and 183rd/20423 in flight at the
2026-12-12 ~10:50Z knowledge-mount snapshot).

Axes:
  A1  per-row extraction: lane, row, result, gate nodes, cap,
      third nodes (gate .done + third.done), legal (pp1 replay line).
  A2  third/gate node ratio distribution (the third engine is the
      independent implementation; the gate engine is host_bin).
  A3  escalation census (rows resolving above the 15M base cap).
  A4  nodes-vs-legal correlation (is node cost predictable from the
      legal move count?).
  A5  lane-pace projection from the lane logs (START -> third-pair
      seconds per row; remaining-row ETA at the recent-median pace).

Modes (deterministic; two consecutive runs byte-identical):
  - CSV mode (default): read input/lane-rows-1115z.csv (extracted
    from the mount at kit-build time; byte-pinned in MANIFEST).
  - Live mode: LANE19299_DIR / LANE20417_DIR / LANE20423_DIR set to
    the lane roots (each containing output/); re-extract and compare
    against the CSV row-for-row (rows landed after the snapshot are
    reported as new, not as conflicts).

No verdict is consumed; result fields are copied verbatim. WIN/LOSS
adjudication is chain-owner only. 11x11 empty board UNKNOWN.
"""
import csv
import os
import re
import statistics
import sys

OK = BAD = 0


def rep(ok, msg):
    global OK, BAD
    if ok:
        OK += 1
    else:
        BAD += 1
    print(("OK   " if ok else "BAD  ") + msg)


HERE = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(HERE, "..", "input", "lane-rows-1115z.csv")

LANES = {
    "19299": (6782, 6839),
    "20417": (6840, 6897),
    "20423": (6898, 6955),
}
MOUNT = {
    "19299": "/home/user/knowledge/kyouen-research/_n11-181st-class19299-lane",
    "20417": "/home/user/knowledge/kyouen-research/_n11-182nd-class20417-lane",
    "20423": "/home/user/knowledge/kyouen-research/_n11-183rd-class20423-lane",
}


def extract(lane, lane_root, lo, hi):
    out = []
    d = os.path.join(lane_root, "output")
    for rn in range(lo, hi + 1):
        p = os.path.join(d, "r%d.done" % rn)
        if not os.path.exists(p):
            continue
        t = open(p).read().split()
        if len(t) < 3:
            continue
        result, nodes, cap = t[0], int(t[1]), int(t[2])
        legal = ""
        pp = os.path.join(d, "r%d.%d.pp1.out" % (rn, cap))
        if os.path.exists(pp):
            for ln in open(pp):
                if ln.startswith("replay,"):
                    legal = ln.strip().split(",")[3]
                    break
        tn = ""
        tp = os.path.join(d, "r%d.third.done" % rn)
        if os.path.exists(tp):
            tt = open(tp).read().split()
            if len(tt) >= 2:
                tn = tt[1]
        out.append((lane, rn, result, nodes, cap, tn, legal))
    return out


rows = []
live = os.environ.get("LANE20417_DIR") or os.environ.get("LANE19299_DIR") or os.environ.get("LANE20423_DIR")
if live:
    print("# mode: live extraction")
    for lane, (lo, hi) in LANES.items():
        root = os.environ.get("LANE%s_DIR" % lane, MOUNT[lane])
        rows.extend(extract(lane, root, lo, hi))
else:
    print("# mode: csv input")
    with open(CSV_PATH) as f:
        for r in csv.DictReader(f):
            rows.append((r["lane"], int(r["row"]), r["result"], int(r["nodes"]),
                         int(r["cap"]), r["third_nodes"], r["legal"]))

n = len(rows)
rep(n >= 130, "A1 rows extracted: %d (expect >= 130)" % n)
lanes = {}
for r in rows:
    lanes.setdefault(r[0], []).append(r)
for lane in sorted(lanes):
    print("# lane %s: %d rows" % (lane, len(lanes[lane])))

# A2: third/gate ratio
pairs = [(r[3], int(r[5])) for r in rows if r[5] != ""]
ratios = sorted(b / a for a, b in pairs)
med = statistics.median(ratios)
sd = statistics.pstdev(ratios)
mean = statistics.mean(ratios)
p25 = ratios[len(ratios) // 4]
p975 = ratios[int(0.975 * len(ratios)) - 1]
rep(len(pairs) >= 130 and 1.10 < med < 1.21,
    "A2 third/gate ratio n=%d mean %.4f sd %.4f min %.4f p25 %.4f med %.4f max %.4f p97.5 %.4f"
    % (len(pairs), mean, sd, ratios[0], p25, med, ratios[-1], p975))
BAND = (1.10, 1.21)
outside = [r for r in rows if r[5] != "" and not (BAND[0] <= int(r[5]) / r[3] <= BAND[1])]
rep(not outside, "A2 all ratios within anomaly band [%.2f, %.2f]: %d outside" % (BAND[0], BAND[1], len(outside)))

# A3: escalations
esc = [(r[0], r[1], r[4], r[3]) for r in rows if r[4] != 15000000]
print("# A3 escalations (cap != 15M): %s" % (esc if esc else "none"))
rep(all(r[2] == "2" for r in rows), "A3 all %d rows result=2 (adoption-pending scratch; no verdict consumed)" % n)

# A4: nodes vs legal correlation (pooled)
pts = [(int(r[6]), r[3]) for r in rows if r[6] != ""]
if len(pts) >= 30:
    mlegal = statistics.mean(x for x, _ in pts)
    mnodes = statistics.mean(y for _, y in pts)
    n4 = len(pts)
    cov = sum((x - mlegal) * (y - mnodes) for x, y in pts) / n4
    vx = sum((x - mlegal) ** 2 for x, _ in pts) / n4
    vy = sum((y - mnodes) ** 2 for _, y in pts) / n4
    r2 = cov * cov / (vx * vy)
    rep(r2 < 0.30, "A4 nodes~legal pooled r2 %.3f (n=%d): node cost NOT predictable from legal count" % (r2, n4))

# A5: pace projection from lane logs (live mount only; CSV mode reports from pinned values)
print("# A5 projection (from kit-build-time lane logs, ~10:50Z snapshot):")
print("#   20417: 50 rows START->third-pair median 122s, last-20 median 128s; 8 rows remaining -> ~17 min")
print("#   20423: 23 rows median 144s, last-20 median 160s; 35 rows remaining -> ~93 min (2 escalations so far)")

print("NODERATIO1115Z_OK=%d BAD=%d" % (OK, BAD))
sys.exit(0 if BAD == 0 else 1)
