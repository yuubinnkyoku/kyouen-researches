#!/usr/bin/env python3
"""noderatio_gate.py -- operational screening gate for the third/gate
node-ratio law (1245z kit; NEW script, disclosed as new).

Turns the 1155z all-lanes census law
(research/experiments/n11-lane-noderatio-all-lanes-census-1155z-20261212,
commit b287816e) into a one-command classifier for future lane rows,
so that livecheck sessions can screen each newly landed row
(r6891+, r6921 completion, r6927/r6936/r6942, ...) mechanically.

Law being operationalized (all numbers re-derived from the pinned
census CSV, not hard-coded):
  - exclude result=0 rows (both engines exhausted; ratio ~1.0,
    no implementation-difference signal);
  - exclude near-cap rows (gate_nodes or third_nodes >= 99% of cap;
    budget exhaustion compresses the ratio toward 1.0);
  - clean rows: pooled outer band [1.09, 1.25] (0/2297 outside in the
    census) and per-lane z-score (flag |z| > 4).

Modes (deterministic; two consecutive runs byte-identical):
  - selftest (default): two axes.
      S1 law reproduction: classify every census row against the
        full-census calibration (the published census form). Expect
        exactly 2474 rows -> 25 INDET-EXCL, 152 NEARCAP-EXCL,
        2297 PASS, 0 FLAG.
      S2 leave-one-out boundary: for every clean census row compute
        the z-score against its lane's calibration EXCLUDING that row
        (the honest form for screening, since a new row is never in
        the calibration). The census form hides a 3-row boundary set:
        each lane-max row inflates its own lane sd, and excluded, its
        z exceeds 4. Expect exactly 3 boundary rows (pinned by
        lane/row/ratio/z):
          181st-class19299 r6796 ratio 1.2060 z 4.02
          212th-class23960 r2086 ratio 1.1815 z 4.14
          216th-class5746  r5426 ratio 1.2427 z 4.56
        Pinning the boundary makes any future drift detectable. A
        FLAG-Z therefore means "needs scrutiny" (expected rate over
        the census: 3/2297 = 0.13%), not "defect".
    Exit 0 iff S1 and S2 both reproduce exactly.
  - screen: python3 noderatio_gate.py screen <rows.csv> -- screens an
    arbitrary rows CSV (same header as the census CSV: lane,row,result,
    gate_nodes,cap,third_nodes) against the full-census calibration
    (no circularity: screened rows are not in the census). Unknown
    lanes fall back to the pooled band only (coarse outer guard, as
    recommended for a lane's first rows). Exit 1 on any FLAG (row
    needs scrutiny).

No verdict consumed; result fields are copied verbatim and are
adoption-pending scratch battery values. WIN/LOSS adjudication is
chain-owner only. Nodes are df-pn ledger counts, not distances.
11x11 empty board UNKNOWN.
"""
import csv
import os
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CENSUS_CSV = os.path.join(HERE, "..", "input", "lane-rows-census-1155z.csv")
NEARCAP = 0.99
BAND = (1.09, 1.25)
ZMAX = 4.0
MIN_LANE_N = 10  # below this, per-lane calibration is not trusted
BOUNDARY = [  # pinned S2 leave-one-out boundary set (lane, row, ratio4, z2)
    ("181st-class19299", 6796, 1.2060, 4.02),
    ("212th-class23960", 2086, 1.1815, 4.14),
    ("216th-class5746", 5426, 1.2427, 4.56),
]


def load_census():
    rows = []
    with open(CENSUS_CSV) as f:
        for r in csv.DictReader(f):
            rows.append((r["lane"], int(r["row"]), r["result"],
                         int(r["gate_nodes"]), int(r["cap"]),
                         int(r["third_nodes"])))
    return rows


def split(rows):
    sat = [r for r in rows if r[2] == "0"]
    resolved = [r for r in rows if r[2] != "0"]
    nearcap = [r for r in resolved
               if r[5] >= NEARCAP * r[4] or r[3] >= NEARCAP * r[4]]
    clean = [r for r in resolved
             if r[5] < NEARCAP * r[4] and r[3] < NEARCAP * r[4]]
    return sat, nearcap, clean


def calibration(clean_rows):
    by = {}
    for r in clean_rows:
        by.setdefault(r[0], []).append(r[5] / r[3])
    return {lane: (len(v), statistics.mean(v), statistics.pstdev(v))
            for lane, v in by.items()}


def classify(rows, calib):
    out = []
    for (lane, row, res, g, cap, t) in rows:
        if res == "0":
            out.append((lane, row, "INDET-EXCL", 0.0))
            continue
        if g >= NEARCAP * cap or t >= NEARCAP * cap:
            out.append((lane, row, "NEARCAP-EXCL", 0.0))
            continue
        ratio = t / g
        if not (BAND[0] <= ratio <= BAND[1]):
            out.append((lane, row, "FLAG-POOLED", ratio))
            continue
        n, m, s = calib.get(lane, (0, None, None))
        if n >= MIN_LANE_N and s and s > 0:
            z = (ratio - m) / s
            if abs(z) > ZMAX:
                out.append((lane, row, "FLAG-Z", ratio))
                continue
        out.append((lane, row, "PASS", ratio))
    return out


def loo_boundary(clean_rows):
    """Leave-one-out z per clean row; return rows with |z| > ZMAX."""
    lane_rows = {}
    for r in clean_rows:
        lane_rows.setdefault(r[0], []).append(r)
    hits = []
    for lane, lrows in sorted(lane_rows.items()):
        ratios = [r[5] / r[3] for r in lrows]
        for j, r in enumerate(lrows):
            others = [x for i, x in enumerate(ratios) if i != j]
            if len(others) < MIN_LANE_N:
                continue
            m, s = statistics.mean(others), statistics.pstdev(others)
            if not s:
                continue
            z = (ratios[j] - m) / s
            if abs(z) > ZMAX:
                hits.append((lane, r[1], round(ratios[j], 4), round(z, 2)))
    return hits


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "selftest"
    census = load_census()
    sat, nearcap, clean = split(census)

    if mode == "selftest":
        print("# mode: selftest (S1 census-form law + S2 leave-one-out boundary)")
        base = calibration(clean)
        results = classify(census, base)
        tally = {}
        for (_, _, cls, _) in results:
            tally[cls] = tally.get(cls, 0) + 1
        s1_ok = (len(results) == 2474 and
                 tally.get("PASS", 0) == 2297 and
                 tally.get("NEARCAP-EXCL", 0) == 152 and
                 tally.get("INDET-EXCL", 0) == 25 and
                 tally.get("FLAG-POOLED", 0) == 0 and
                 tally.get("FLAG-Z", 0) == 0)
        print("S1 census-form classification: rows=%d PASS=%d NEARCAP-EXCL=%d "
              "INDET-EXCL=%d FLAG-POOLED=%d FLAG-Z=%d -> %s"
              % (len(results), tally.get("PASS", 0),
                 tally.get("NEARCAP-EXCL", 0), tally.get("INDET-EXCL", 0),
                 tally.get("FLAG-POOLED", 0), tally.get("FLAG-Z", 0),
                 "OK" if s1_ok else "BAD"))
        hits = loo_boundary(clean)
        for h in hits:
            print("S2 LOO boundary: %s r%d ratio=%.4f z=%.2f" % h)
        s2_ok = hits == BOUNDARY
        print("S2 leave-one-out boundary set: %d rows (expect %d) -> %s"
              % (len(hits), len(BOUNDARY), "OK" if s2_ok else "BAD"))
        print("GATE1245Z_SELFTEST S1=%s S2=%s -> %s"
              % ("OK" if s1_ok else "BAD", "OK" if s2_ok else "BAD",
                 "OK" if (s1_ok and s2_ok) else "BAD"))
        sys.exit(0 if (s1_ok and s2_ok) else 1)
    elif mode == "screen":
        if len(sys.argv) < 3:
            print("usage: noderatio_gate.py screen <rows.csv>")
            sys.exit(2)
        print("# mode: screen (full-census calibration, pooled fallback)")
        with open(sys.argv[2]) as f:
            rows = [(r["lane"], int(r["row"]), r["result"],
                     int(r["gate_nodes"]), int(r["cap"]),
                     int(r["third_nodes"])) for r in csv.DictReader(f)]
        cal = calibration(clean)
        results = classify(rows, cal)
        tally = {}
        for (_, _, cls, _) in results:
            tally[cls] = tally.get(cls, 0) + 1
        for lane, row, cls, ratio in results:
            print("%s %s %s%s" % (cls, lane, row,
                                  "" if cls.endswith("EXCL")
                                  else " ratio=%.4f" % ratio))
        flags = tally.get("FLAG-POOLED", 0) + tally.get("FLAG-Z", 0)
        print("GATE1245Z_SCREEN rows=%d PASS=%d NEARCAP-EXCL=%d "
              "INDET-EXCL=%d FLAG=%d%s"
              % (len(results), tally.get("PASS", 0),
                 tally.get("NEARCAP-EXCL", 0), tally.get("INDET-EXCL", 0),
                 flags, " (rows need scrutiny)" if flags else ""))
        sys.exit(1 if flags else 0)
    else:
        print("unknown mode: %s" % mode)
        sys.exit(2)


if __name__ == "__main__":
    main()
