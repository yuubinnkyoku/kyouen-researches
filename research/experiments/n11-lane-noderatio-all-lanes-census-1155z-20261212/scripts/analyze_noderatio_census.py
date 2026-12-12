#!/usr/bin/env python3
"""analyze_noderatio_census.py -- all-lanes census of the third/gate
node-ratio invariant (1155z kit; NEW script, disclosed as new).

Covers every lane directory in the knowledge mount that has full
two-implementation batteries (gate .done + third.done per row): 46 lanes
(43 DONE, 3 in flight at this session's ~10:50Z snapshot), 2449 resolved
pairs + 25 saturated (result=0) rows. Supersedes the calibration of the
1115z noderatio kit (band [1.10, 1.21] over n=131 pairs from 3 lanes).

Findings encoded as checks:
  C1  extraction: 2474 rows total (2449 resolved + 25 saturated).
  C2  saturation family (excluded from band screening, disclosed):
      - result=0 rows (both engines exhausted): 25.
      - near-cap rows (result!=0 but gate or third >= 99% of cap): 152.
        Both compress the ratio toward 1.0 and carry no
        implementation-difference signal. The 1115z band flagged 27 of
        the 2449 resolved pairs (1.1%) -- all of them are in this
        family or genuine high-ratio rows just above 1.21.
  C3  clean pairs (resolved, both engines < 99% of cap): n=2297,
      pooled mean 1.1612 sd 0.0194 min 1.1109 max 1.2427,
      0 outside the refined outer band [1.09, 1.25].
  C4  per-lane calibration (the screening form): 46 lane means within
      [1.136, 1.185], 46 lane sds within [0.0099, 0.0193], and 0 rows
      with per-lane |z| > 4. Recommended screening: per-lane z-score
      (flag |z| > 4), with [1.09, 1.25] as the pooled outer guard and
      the near-cap/result=0 exclusion applied first.

Modes (deterministic; two consecutive runs byte-identical):
  - CSV mode (default): input/lane-rows-census-1155z.csv (byte-pinned;
    fields copied verbatim from the primary raws).
  - Live mode (LANE_CENSUS_LIVE=1): re-extract all 46 lanes from the
    mount and cross-check row-for-row against the CSV, then run the same
    checks. (Slow: ~3 min over the mount; the snapshot is static within
    a session.)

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
CSV_PATH = os.path.join(HERE, "..", "input", "lane-rows-census-1155z.csv")
MOUNT = "/home/user/knowledge/kyouen-research"
LANES = [
    "150th-class31600", "153rd-class10968", "153rd-class16901", "153rd-class19749",
    "154th-class23482", "156th-class25835", "160th-class30565", "161st-class5690",
    "162nd-class34263", "163rd-class34948", "164th-class12857", "165th-class8956",
    "166th-class34912", "167th-class5160", "168th-class11490", "169th-class14743",
    "170th-class15453", "171st-class16008", "172nd-class1016", "172nd-class5535",
    "173rd-class6040", "173rd-class6203", "174th-class11641", "176th-class14165",
    "177th-class14168", "178th-class14170", "179th-class8583", "180th-class18683",
    "181st-class19299", "186th-class9001", "187th-class11426", "188th-class11779",
    "199th-class14295", "205th-class14338", "208th-class16686", "209th-class16513",
    "210th-class22637", "212th-class23960", "215th-class23966", "216th-class5746",
    "217th-class34197", "218th-class14171", "219th-class15601", "220th-class14161",
    "182nd-class20417", "183rd-class20423",
]
BAND = (1.09, 1.25)
OLD_BAND = (1.10, 1.21)
NEARCAP = 0.99


def extract():
    rows = []
    for name in LANES:
        out = os.path.join(MOUNT, "_n11-" + name + "-lane", "output")
        if not os.path.isdir(out):
            continue
        for f in sorted(os.listdir(out)):
            if not f.endswith(".done") or f.endswith(".third.done"):
                continue
            rn = f[1:-5]
            if not rn.isdigit():
                continue
            dp = os.path.join(out, f)
            tp = dp.replace(".done", ".third.done")
            if not os.path.exists(tp):
                continue
            dd = open(dp).read().split()
            tt = open(tp).read().split()
            if len(dd) < 3 or len(tt) < 2:
                continue
            try:
                g, t, res, cap = int(dd[1]), int(tt[1]), dd[0], int(dd[2])
            except ValueError:
                continue
            rows.append((name, int(rn), res, g, cap, t))
    return rows


live = os.environ.get("LANE_CENSUS_LIVE")
if live:
    print("# mode: live extraction (46 lanes) + CSV cross-check")
    rows = extract()
    with open(CSV_PATH) as f:
        csv_rows = [(r["lane"], int(r["row"]), r["result"], int(r["gate_nodes"]),
                     int(r["cap"]), int(r["third_nodes"])) for r in csv.DictReader(f)]
    rep(rows == csv_rows,
        "C1 live extraction == pinned CSV row-for-row (%d rows)" % len(rows))
else:
    print("# mode: csv input")
    rows = []
    with open(CSV_PATH) as f:
        for r in csv.DictReader(f):
            rows.append((r["lane"], int(r["row"]), r["result"], int(r["gate_nodes"]),
                         int(r["cap"]), int(r["third_nodes"])))

sat = [r for r in rows if r[2] == "0"]
resolved = [r for r in rows if r[2] != "0"]
nearcap = [r for r in resolved if r[5] >= NEARCAP * r[4] or r[3] >= NEARCAP * r[4]]
clean = [r for r in resolved if r not in nearcap]
rep(len(rows) == 2474 and len(resolved) == 2449 and len(sat) == 25,
    "C1 rows=%d resolved=%d saturated(result=0)=%d (expect 2474/2449/25)"
    % (len(rows), len(resolved), len(sat)))
rep(len(nearcap) == 152,
    "C2 near-cap family (>=99%% of cap on either engine, result!=0): %d (expect 152; excluded from band screening)"
    % len(nearcap))

old_oob = [r for r in resolved if not (OLD_BAND[0] <= r[5] / r[3] <= OLD_BAND[1])]
rep(len(old_oob) == 27,
    "C2 the 1115z band [1.10, 1.21] flags %d of 2449 resolved pairs (1.1%%) over the full census (expect 27)"
    % len(old_oob))

ratios = [r[5] / r[3] for r in clean]
rep(len(ratios) == 2297,
    "C3 clean pairs n=%d (expect 2297)" % len(ratios))
oob = [r for r in ratios if not (BAND[0] <= r <= BAND[1])]
rep(not oob,
    "C3 clean pooled mean %.4f sd %.4f min %.4f max %.4f, %d outside refined band [%.2f, %.2f]"
    % (statistics.mean(ratios), statistics.pstdev(ratios), min(ratios), max(ratios),
       len(oob), BAND[0], BAND[1]))

bylane = {}
for r in clean:
    bylane.setdefault(r[0], []).append(r[5] / r[3])
means = [statistics.mean(v) for v in bylane.values()]
sds = [statistics.pstdev(v) for v in bylane.values()]
bigz = []
for lane, v in bylane.items():
    m, s = statistics.mean(v), statistics.pstdev(v)
    for x in v:
        z = (x - m) / s if s else 0.0
        if abs(z) > 4:
            bigz.append((lane, round(x, 4), round(z, 2)))
rep(len(bylane) == 46 and 1.136 <= round(min(means), 4) and round(max(means), 4) <= 1.185
    and 0.0095 <= round(min(sds), 4) and round(max(sds), 4) <= 0.0195 and not bigz,
    "C4 per-lane calibration: %d lanes, means [%.4f, %.4f], sds [%.4f, %.4f], |z|>4 rows: %d"
    % (len(bylane), min(means), max(means), min(sds), max(sds), len(bigz)))

print("NODERATIOCENSUS_OK=%d BAD=%d" % (OK, BAD))
sys.exit(0 if BAD == 0 else 1)
