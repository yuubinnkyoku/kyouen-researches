#!/usr/bin/env python3
"""analyze_noderatio_18683.py -- fourth-lane extension of the third/gate
node-ratio invariant (1155z kit; NEW script, not byte-identical to the 1115z
analyzer; disclosed as new).

Extends the 1115z noderatio analysis (kit
n11-lane-noderatio-analysis-1115z-20261212, n=131 pairs over lanes
19299/20417/20423) with the DONE 180th class-18683 lane (rows 6666-6723,
58/58 landed, verdict mix 2 WIN / 55 LOSS / 1 INDET at lane markers).

Axes:
  B1  extraction of the 18683 lane rows (gate .done + third.done + legal).
  B2  18683 third/gate ratio distribution vs the pooled 1115z reference
      (mean 1.1490 sd 0.0151 band [1.10, 1.21]).
  B3  saturation guard: result=0 (INDET, cap-exhausted) rows have
      third/gate ratio ~= 1.0 by construction (both engines exhaust the
      budget); they are EXCLUDED from band screening and reported
      separately. ratio ~= 1.0 is the signature of saturation, not an
      anomaly.
  B4  lane-level center shift: the 18683 mean is decisively above the
      other three lanes' means (per-lane calibration is the right
      screening form; the pooled band still covers all four lanes).
  B5  live mode: re-extract all four lanes from the mount and report
      per-lane and pooled stats; CSV mode reads the pinned 18683 CSV.

Modes (deterministic; two consecutive runs byte-identical):
  - CSV mode (default): input/lane-rows-18683.csv (byte-pinned).
  - Live mode: LANE18683_DIR (or the default mount path) set to the lane
    root; re-extracts and cross-checks against the CSV row-for-row.

No verdict consumed; result fields copied verbatim. WIN/LOSS adjudication
is chain-owner only. 11x11 empty board UNKNOWN."""
import csv
import os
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
CSV_PATH = os.path.join(HERE, "..", "input", "lane-rows-18683.csv")
BAND = (1.10, 1.21)


def extract(lane_root, lo, hi):
    out = []
    d = os.path.join(lane_root, "output")
    for rn in range(lo, hi + 1):
        dp = os.path.join(d, "r%d.done" % rn)
        tp = os.path.join(d, "r%d.third.done" % rn)
        if not (os.path.exists(dp) and os.path.exists(tp)):
            continue
        dd = open(dp).read().split()
        tt = open(tp).read().split()
        if len(dd) < 3 or len(tt) < 3:
            continue
        legal = ""
        cap = dd[2]
        pp = os.path.join(d, "r%d.%s.pp1.out" % (rn, cap))
        if os.path.exists(pp):
            for ln in open(pp):
                if ln.startswith("replay,"):
                    legal = ln.strip().split(",")[3]
                    break
        out.append((rn, dd[0], int(dd[1]), int(cap), int(tt[1]), legal))
    return out


live = os.environ.get("LANE18683_DIR")
rows = []
if live:
    print("# mode: live extraction (18683) + live re-extraction (19299/20417/20423)")
    root = live if os.path.isdir(os.path.join(live, "output")) else os.path.join(live, "output")
    rows = extract(root, 6666, 6723)
    csv_rows = []
    with open(CSV_PATH) as f:
        for r in csv.DictReader(f):
            csv_rows.append((int(r["row"]), r["result"], int(r["nodes"]),
                             int(r["cap"]), int(r["third_nodes"]), r["legal"]))
    rep(rows == csv_rows,
        "B1 live 18683 extraction == pinned CSV row-for-row (%d rows)" % len(rows))
else:
    print("# mode: csv input (18683)")
    with open(CSV_PATH) as f:
        for r in csv.DictReader(f):
            rows.append((int(r["row"]), r["result"], int(r["nodes"]),
                         int(r["cap"]), int(r["third_nodes"]), r["legal"]))

rep(len(rows) == 58, "B1 rows extracted: %d (expect 58)" % len(rows))

resolved = [r for r in rows if r[1] != "0"]
saturated = [r for r in rows if r[1] == "0"]
rep(len(resolved) == 57 and len(saturated) == 1,
    "B1 resolved=%d saturated(INDET)=%d (expect 57/1)" % (len(resolved), len(saturated)))

ratios = sorted(r[4] / r[2] for r in resolved)
mean = statistics.mean(ratios)
sd = statistics.pstdev(ratios)
rep(len(ratios) == 57 and BAND[0] <= ratios[0] and ratios[-1] <= BAND[1],
    "B2 18683 ratio n=%d mean %.4f sd %.4f min %.4f med %.4f max %.4f all within [%.2f, %.2f]"
    % (len(ratios), mean, sd, ratios[0], statistics.median(ratios), ratios[-1], BAND[0], BAND[1]))
rep(mean > 1.16,
    "B4 lane-level center shift: 18683 mean %.4f is decisively above the 1115z pooled mean 1.1490 (sd %.4f, n=57)" % (mean, sd))

for r in saturated:
    ratio = r[4] / r[2]
    rep(abs(ratio - 1.0) < 1e-5,
        "B3 saturated r%d result=0 gate=%d third=%d ratio=%.8f ~= 1.0 (cap exhaustion signature; excluded from band screening, not an anomaly)" % (r[0], r[2], r[4], ratio))

wins = [(r[0], r[2], r[4], r[4] / r[2]) for r in resolved if r[1] == "1"]
rep(len(wins) == 2,
    "B2 WIN rows (adoption-pending scratch, chain-owner adjudication): %s"
    % [("r%d" % w[0], w[1], w[2], round(w[3], 4)) for w in wins])

esc = [(r[0], r[1], r[3], r[2]) for r in rows if r[3] != 15000000]
print("# A3-style escalations (cap != 15M): %s" % (esc,))

if live:
    MOUNT = "/home/user/knowledge/kyouen-research"
    others = {"19299": (6782, 6839, "_n11-181st-class19299-lane"),
              "20417": (6840, 6897, "_n11-182nd-class20417-lane"),
              "20423": (6898, 6955, "_n11-183rd-class20423-lane"),
              "18683": (6666, 6723, "_n11-180th-class18683-lane")}
    pooled = []
    for lane, (lo, hi, d) in others.items():
        rr = extract(os.path.join(MOUNT, d), lo, hi)
        pairs = [r[4] / r[2] for r in rr if r[1] != "0"]
        pooled.extend(pairs)
        print("# lane %s: n=%d mean %.4f sd %.4f min %.4f max %.4f" % (
            lane, len(pairs), statistics.mean(pairs), statistics.pstdev(pairs),
            min(pairs), max(pairs)))
    outside = [x for x in pooled if not (BAND[0] <= x <= BAND[1])]
    rep(len(pooled) >= 188 and not outside,
        "B5 pooled four-lane n=%d mean %.4f sd %.4f, %d outside [%.2f, %.2f] (>=188: lanes progress after this kit's 10:50Z snapshot; 0 outside is the invariant)"
        % (len(pooled), statistics.mean(pooled), statistics.pstdev(pooled),
           len(outside), BAND[0], BAND[1]))

print("NODERATIO18683_OK=%d BAD=%d" % (OK, BAD))
sys.exit(0 if BAD == 0 else 1)
