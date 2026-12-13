#!/usr/bin/env python3
"""analyze_noderatio_v2_0800z.py -- NEW third-party script (0800z kit; fork of
the 1115z kit's analyze_noderatio.py sha256 2677a457..., disclosed as new).

Why the fork: the 1115z analyzer's A3 axis asserts "all rows result=2".
That assumption was correct for every row of the 19299/20417/20423 block
until 20423 r6921 resolved WIN-form (gate 30M result=1 @ 23,876,171 +
third pair result=1 @ 28,293,332, both implementations, 2026-12-13
~08:05Z). The original analyzer therefore reports BAD=1 on the live
mount today -- a stale assumption, not a data anomaly. This v2:

  A3'  reports the result distribution and asserts the stronger
       cross-implementation invariant instead: every landed row has
       result in {0,1,2}, and for every row with a landed third pair
       the third result == the gate result (two-implementation
       agreement, WIN or LOSS alike).
  A5'  recomputes the pace projection from the CURRENT lane logs
       instead of printing the stale kit-build-time text.

A1/A2/A4 are unchanged from the 1115z original (same extraction, same
band [1.10, 1.21], same r2 < 0.30 assertion). Live mode only; the 1115z
CSV row-for-row comparison axis is not repeated here (the 1155z kit
already closed it; the CSV is a 10:50Z snapshot and today's mount has
strictly more rows).

No verdict is consumed; result=1 rows are adoption-pending scratch
battery values; WIN/LOSS adjudication is chain-owner only; nodes are
df-pn ledger counts, not distances. 11x11 empty board UNKNOWN.
"""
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
        tres = ""
        tp = os.path.join(d, "r%d.third.done" % rn)
        if os.path.exists(tp):
            tt = open(tp).read().split()
            if len(tt) >= 2:
                tn = tt[1]
                tres = tt[0]
        out.append((lane, rn, result, nodes, cap, tn, legal, tres))
    return out


rows = []
print("# mode: live extraction (v2)")
for lane, (lo, hi) in LANES.items():
    root = os.environ.get("LANE%s_DIR" % lane, MOUNT[lane])
    rows.extend(extract(lane, root, lo, hi))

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

# A3': result distribution + cross-implementation agreement
dist = {}
for r in rows:
    dist[r[2]] = dist.get(r[2], 0) + 1
rep(all(r[2] in ("0", "1", "2") for r in rows),
    "A3' every landed row result in {0,1,2}; distribution %s" % dict(sorted(dist.items())))
disagree = [(r[0], r[1], r[2], r[7]) for r in rows if r[7] != "" and r[7] != r[2]]
rep(not disagree,
    "A3' third result == gate result for all %d pair-landed rows (two-implementation agreement)"
    % len([r for r in rows if r[7] != ""]))
esc = [(r[0], r[1], r[4], r[3], r[2]) for r in rows if r[4] != 15000000]
print("# A3' escalations (cap != 15M): %s" % (esc if esc else "none"))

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

# A5': pace projection from the CURRENT lane logs
TS = re.compile(r"^(\d\d):(\d\d):(\d\d) ")


def secs(m):
    return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3))


for lane, (lo, hi) in LANES.items():
    root = os.environ.get("LANE%s_DIR" % lane, MOUNT[lane])
    log = os.path.join(root, "output", "lane%s.log" % lane)
    if not os.path.exists(log):
        continue
    start, dur = {}, []
    for ln in open(log):
        m = TS.match(ln)
        if not m:
            continue
        ms = re.search(r"START r(\d+) ", ln)
        if ms:
            start[ms.group(1)] = secs(m)
            continue
        mt = re.search(r"r(\d+) third pair node-identical", ln)
        if mt and mt.group(1) in start:
            d = secs(m) - start.pop(mt.group(1))
            if d > 0:
                dur.append(d)
    done = set()
    for r in rows:
        if r[0] == lane:
            done.add(r[1])
    remaining = [rn for rn in range(lo, hi + 1) if rn not in done]
    if dur:
        last = dur[-20:]
        med = statistics.median(last)
        print("# A5' %s: %d rows timed, last-20 median %ds/row; %d rows remaining -> ~%d min"
              % (lane, len(dur), med, len(remaining), round(med * len(remaining) / 60)))

print("NODERATIO0800Z_OK=%d BAD=%d" % (OK, BAD))
sys.exit(0 if BAD == 0 else 1)
