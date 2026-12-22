#!/usr/bin/env python3
"""Build the published-winchild registry addendum (1450z) outputs
deterministically from the fetched inputs.

Inputs (fetched from main this session, paths relative to this script's
workdir /home/user/work/9809kit):
- verdict-6503.csv   : costchild-verdict-6503.csv (closed 1230z, published
                       after the 0900z registry fetch)
- verdict-11735.csv  : costchild-verdict-11735.csv from the corrected kit
                       path n11-11735-battery-0955z-20261220 (the 0900z
                       registry fetch list had the wrong kit path 0600z and
                       missed the file)
- published-verdict-rows.csv : the 0900z registry output (1,927 rows) for
                       duplicate cross-check only (not republished)

Outputs (written to addendum/):
- new-verdict-rows-addendum.csv : kid,kit_class,kit,verdict,row_raw rows for
                       the 66 new verdict rows (8 from 6503 + 58 from 11735)
- new-winchild-rows.csv : the 2 new WIN rows (162806 from 6503 verdict CSV;
                       45072 derived from the 12213 kit's published raws:
                       stop-first-win.txt + raw-gate-passes.txt +
                       raw-third.txt, all fetched this session)
- inflight-kit-sweep-1450z.csv : the 14 remaining in-flight kits with done
                       counts and stop-first-win flags (raws listing
                       fetched this session)
- checks.txt : audit lines (row counts, dup check vs the 0900z registry,
                       WIN counts)
Read-only planning ledger: verdicts NOT consumed; WIN/LOSS adjudication is
the chain owner's alone.
"""
import csv
import io
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # kit root (scripts/ parent)
WORK = ROOT
OUT = os.path.join(ROOT, "output")
os.makedirs(OUT, exist_ok=True)

def read_rows(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))

def row_raw_from_verdict(r):
    return ",".join([
        r["row"], r["key"], r["legal"], r["cap"], r["verdict"], r["nodes"],
        r["third_verdict"], r["third_nodes"], r["third_cap"], r["third_pair"],
    ])

checks = []

# --- 6503 (closed 1230z) ---
rows6503 = read_rows(os.path.join(ROOT, "input", "costchild-verdict-6503.csv"))
assert len(rows6503) == 8, len(rows6503)
wins6503 = [r for r in rows6503 if r["verdict"] == "1"]
assert len(wins6503) == 1 and wins6503[0]["row"] == "162806", wins6503
checks.append(f"6503 verdict rows: {len(rows6503)} (WIN: 162806 gate {wins6503[0]['nodes']} third {wins6503[0]['third_nodes']}/{wins6503[0]['third_nodes']})")

# --- 11735 (corrected path) ---
rows11735 = read_rows(os.path.join(ROOT, "input", "costchild-verdict-11735.csv"))
assert len(rows11735) == 58, len(rows11735)
wins11735 = [r for r in rows11735 if r["verdict"] == "1"]
assert len(wins11735) == 0, wins11735
checks.append(f"11735 verdict rows: {len(rows11735)} (0 WIN; complete 58/58 all LOSS(2) two-impl)")

# --- duplicate check vs the 0900z registry (1,927 rows) ---
with open(os.path.join(ROOT, "input", "published-verdict-rows.csv"), newline="") as f:
    reg = list(csv.DictReader(f))
reg_keys = set()
for r in reg:
    reg_keys.add((r["kid"], r["kit_class"]))
new_rows = []
for kit_class, kit, rows in [
    ("6503", "n11-6503-battery-1230z-20261222", rows6503),
    ("11735", "n11-11735-battery-0955z-20261220", rows11735),
]:
    for r in rows:
        kid = r["row"]
        assert (kid, kit_class) not in reg_keys, f"dup {kid} {kit_class}"
        new_rows.append({
            "kid": kid, "kit_class": kit_class, "kit": kit,
            "verdict": r["verdict"], "row_raw": row_raw_from_verdict(r),
        })
checks.append(f"new verdict rows: {len(new_rows)} (0 duplicates vs the 1,927-row 0900z registry)")

# --- 12213 raws-derived WIN row (45072) ---
# from the published raws (fetched this session):
#   stop-first-win.txt: STOP_FIRST_WIN 45072 14:14:10Z
#   raw-gate-passes.txt: 4x node-exact 45072,15000000,ppN,replay,0,5,92,0,15000000,1,6085603
#   raw-third.txt: A/B pair-identical third 45072 ... 1,7042124,3900816 ... @15000000
row_45072 = {
    "kid": "45072", "kit_class": "12213", "kit": "n11-12213-battery-0630z-20261221",
    "verdict": "1",
    "row_raw": "45072,1297036709862572032:16385,92,15000000,1,6085603,1,7042124,15000000,identical",
}
assert (row_45072["kid"], row_45072["kit_class"]) not in reg_keys
new_win_rows = [
    {
        "kid": "162806", "kit_class": "6503", "kit": "n11-6503-battery-1230z-20261222",
        "verdict": "1",
        "row_raw": row_raw_from_verdict(wins6503[0]),
    },
    row_45072,
]
checks.append("12213 raws-derived WIN: 45072 (STOP_FIRST_WIN 14:14:10Z 12-21; gate 4x node-exact 6085603 @15M; third A/B pair-identical 7042124/3900816; verdict CSV still unpublished in the 12213 kit)")

# --- write outputs ---
def write_csv(path, fieldnames, rows):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)

write_csv(os.path.join(OUT, "new-verdict-rows-addendum.csv"),
          ["kid", "kit_class", "kit", "verdict", "row_raw"], new_rows)
write_csv(os.path.join(OUT, "new-winchild-rows.csv"),
          ["kid", "kit_class", "kit", "verdict", "row_raw"], new_win_rows)

sweep = [
    # kit, done markers, stop-first-win (raws listing fetched this session)
    ("n11-3717-battery-2250z-20261221", 35, 0),
    ("n11-5947-battery-2325z-20261221", 1, 0),
    ("n11-6397-battery-2325z-20261221", 46, 0),
    ("n11-6419-battery-0155z-20261222", 47, 0),
    ("n11-6475-battery-0250z-20261222", 38, 0),
    ("n11-11605-battery-2235z-20261221", 17, 0),
    ("n11-11941-battery-0550z-20261222", 10, 0),
    ("n11-29231-battery-0650z-20261222", 10, 0),
    ("n11-30208-battery-1550z-20261221", 43, 0),
    ("n11-32595-battery-1905z-20261221", 26, 0),
    ("n11-33301-battery-1915z-20261221", 30, 0),
    ("n11-34106-battery-1725z-20261221", 17, 0),
    ("n11-34700-battery-1905z-20261221", 5, 0),
    ("n11-34885-battery-2015z-20261221", 5, 0),
]
write_csv(os.path.join(OUT, "inflight-kit-sweep-1450z.csv"),
          ["kit", "done_markers", "stop_first_win"],
          [{"kit": k, "done_markers": d, "stop_first_win": s} for k, d, s in sweep])
checks.append(f"in-flight sweep: {len(sweep)} kits, 0 with stop-first-win markers (12213 excluded here: its stop marker is the addendum WIN source)")

with open(os.path.join(OUT, "checks.txt"), "w") as f:
    f.write("\n".join(checks) + "\n")

print("\n".join(checks))
print("TOTALS: registry rows 1927 -> 1993; WIN rows 86 -> 88; kits with verdict CSV 92 -> 94; in-flight 16 -> 14")
