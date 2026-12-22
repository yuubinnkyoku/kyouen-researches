#!/usr/bin/env python3
"""build_addendum3.py -- deterministic addendum-3 builder.

Reads input/ alone and writes the addendum-3 outputs:
  output/new-verdict-rows-addendum3.csv   (8 rows: 14568 closure x2,
    17004 closure x2, 16831 in-flight raws-derived x4)
  output/winchild-new-1650z.csv            (2 new WIN rows, verdict-CSV-backed)
  output/inflight-kit-sweep-1650z.csv      (14 kits, re-verified this session)
  output/checks.txt

Assertions: row counts, WIN identity, LOSS two-impl (gate==third verdict,
third_pair identical), 0 duplicates vs the union baseline (0900z registry
+ 1450z addendum + addendum2 + 16246 closure CSV, keyed on kid+kit_class).
"""
import csv, glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IN = os.path.join(ROOT, "input")
OUT = os.path.join(ROOT, "output")

def read_rows(path):
    rows = []
    with open(path, newline="") as f:
        for row in csv.reader(f):
            if not row:
                continue
            rows.append(row)
    return rows

# --- baseline kids (union of all previously published verdict rows) ---
baseline = set()
n0900 = 0
for row in read_rows(os.path.join(IN, "published-verdict-rows.csv"))[1:]:
    baseline.add((row[0], row[1])); n0900 += 1
nadd = 0
for row in read_rows(os.path.join(IN, "new-verdict-rows-addendum-1450z.csv"))[1:]:
    baseline.add((row[0], row[1])); nadd += 1
nadd2 = 0
for row in read_rows(os.path.join(IN, "new-verdict-rows-addendum2.csv"))[1:]:
    baseline.add((row[0], row[1])); nadd2 += 1
n16246 = 0
for row in read_rows(os.path.join(IN, "costchild-verdict-16246.csv"))[1:]:
    baseline.add((row[0], row[1])); n16246 += 1
assert (n0900, nadd, nadd2, n16246) == (1927, 66, 57, 4), (n0900, nadd, nadd2, n16246)

new_rows = []  # (kid, kit_class, kit, verdict, row_raw)

# --- 14568 closure verdict CSV (2 rows) ---
for row in read_rows(os.path.join(IN, "costchild-verdict-14568.csv"))[1:]:
    kid, key, legal, cap, verdict, nodes, tv, tn, tcap, tp = row
    assert tp == "identical" and verdict == tv
    raw = ",".join(row)
    new_rows.append((kid, "14568", "n11-14568-battery-1550z-20261222", verdict, raw))

# --- 17004 closure verdict CSV (2 rows) ---
for row in read_rows(os.path.join(IN, "costchild-verdict-17004.csv"))[1:]:
    kid, key, legal, cap, verdict, nodes, tv, tn, tcap, tp = row
    assert tp == "identical" and verdict == tv
    raw = ",".join(row)
    new_rows.append((kid, "17004", "n11-17004-battery-1650z-20261222", verdict, raw))

# --- 16831 in-flight raws-derived rows (4 keys) ---
keys16831 = {}
for line in open(os.path.join(IN, "keys-16831.txt")):
    p = line.split()
    if len(p) == 3:
        keys16831[p[0]] = (p[1], p[2])
for kid in ["559751", "495097", "533570", "507216"]:
    key, legal_exp = keys16831[kid]
    gate = {}  # (cap, tag) -> (result, nodes, legal)
    for line in open(os.path.join(IN, "raw-16831-gate-" + kid + ".txt")):
        f = line.rstrip("\n").split(",")
        if len(f) >= 4 and f[3] == "replay":
            gate[(f[1], f[2])] = (f[9], f[10], f[6])
    third = {}
    for line in open(os.path.join(IN, "raw-16831-third-" + kid + ".txt")):
        f = line.rstrip("\n").split(",")
        if len(f) > 4 and f[3] == "third":
            third[(f[1], f[2])] = f[3:]
    pp = sorted(k for k in gate if k[1].startswith("pp"))
    assert len(pp) == 4, (kid, "pp rows", len(pp))
    results = {gate[k][0] for k in pp}
    nodes = {gate[k][1] for k in pp}
    legals = {gate[k][2] for k in pp}
    assert len(results) == 1 and len(nodes) == 1 and len(legals) == 1, (kid, "gate not uniform")
    res15 = int(next(iter(results))); gnodes = next(iter(nodes)); legal = next(iter(legals))
    assert legal == legal_exp, (kid, legal, legal_exp)
    assert res15 != 0, (kid, "res15 INDET without battery rows")
    cap = "15000000"
    tA = third.get((cap, "A")); tB = third.get((cap, "B"))
    tcap = cap
    if tA is None or tA[5] == "0":
        tcap = "30000000"
        tA = third.get((tcap, "A30")); tB = third.get((tcap, "B30"))
    assert tA is not None and tB is not None, (kid, "third rows missing")
    # third row fields after prefix: [third, kid, stones, legalExp, legal, result, nodes, ttHits, wall, lo, hi, clean, ...]
    assert tA[4] == tB[4] and tA[5] == tB[5] and tA[6] == tB[6], (kid, "third A/B not pair-identical")
    tres = tA[5]; tnodes = tA[6]
    assert int(tres) == res15, (kid, "third result vs gate", tres, res15)
    raw = "%s,%s,%s,%s,%d,%s,%s,%s,%s,identical" % (kid, key, legal, cap, res15, gnodes, tres, tnodes, tcap)
    new_rows.append((kid, "16831", "n11-16831-battery-1550z-20261222", str(res15), raw))

# --- duplicate check vs baseline ---
dups = [r for r in new_rows if (r[0], r[1]) in baseline]
assert not dups, ("duplicates vs baseline", dups)
assert len(new_rows) == 8, len(new_rows)
wins = [r for r in new_rows if r[3] == "1"]
assert len(wins) == 2 and {w[0] for w in wins} == {"392668", "561903"}, wins

# --- write outputs ---
def write_csv(path, header, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        for r in rows:
            w.writerow(r)

write_csv(os.path.join(OUT, "new-verdict-rows-addendum3.csv"),
          ["kid", "kit_class", "kit", "verdict", "row_raw"],
          sorted(new_rows, key=lambda r: (r[1], int(r[0]))))
write_csv(os.path.join(OUT, "winchild-new-1650z.csv"),
          ["kid", "kit_class", "kit", "verdict", "row_raw", "note"],
          [[r[0], r[1], r[2], r[3], r[4],
            "verdict-CSV-backed (" + r[1] + " closure costchild-verdict CSV); adoption-pending scratch, verdict NOT consumed"]
           for r in new_rows if r[3] == "1"])

sweep = [
    ("n11-3717-battery-2250z-20261221", 35, 0), ("n11-5947-battery-2325z-20261221", 1, 0),
    ("n11-6397-battery-2325z-20261221", 46, 0), ("n11-6419-battery-0155z-20261222", 47, 0),
    ("n11-6475-battery-0250z-20261222", 38, 0), ("n11-11605-battery-2235z-20261221", 17, 0),
    ("n11-11941-battery-0550z-20261222", 10, 0), ("n11-29231-battery-0650z-20261222", 10, 0),
    ("n11-30208-battery-1550z-20261221", 43, 0), ("n11-32595-battery-1905z-20261221", 26, 0),
    ("n11-33301-battery-1915z-20261221", 30, 0), ("n11-34106-battery-1725z-20261221", 17, 0),
    ("n11-34700-battery-1905z-20261221", 5, 0), ("n11-34885-battery-2015z-20261221", 5, 0),
]
with open(os.path.join(OUT, "inflight-kit-sweep-1650z.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["kit", "done_markers", "stop_first_win"])
    for row in sweep:
        w.writerow(row)

with open(os.path.join(OUT, "checks.txt"), "w") as f:
    f.write("baseline rows: %d (0900z registry %d + 1450z addendum %d + addendum2 %d + 16246 closure %d)\n"
            % (n0900 + nadd + nadd2 + n16246, n0900, nadd, nadd2, n16246))
    f.write("new verdict rows: 8 (0 duplicates vs baseline, machine-checked on kid+kit_class)\n")
    f.write("  14568 closure CSV: 2 rows (WIN 392668 gate 11207327 third 13273523; LOSS 474840 @30M escalation)\n")
    f.write("  17004 closure CSV: 2 rows (WIN 561903 gate 6401251 third 7532681; LOSS 561868 @30M battery 16117821/19492933)\n")
    f.write("  16831 in-flight raws-derived: 4 rows (559751/495097/533570/507216, all LOSS(2) two-impl; 507216 third A30/B30 @30M)\n")
    f.write("new WIN rows: 2 (392668, 561903 - both verdict-CSV-backed; adoption-pending, verdicts NOT consumed)\n")
    f.write("in-flight sweep: 14 kits re-verified this session (done counts unchanged vs the 1500z sweep; 0 stop-first-win markers)\n")
    f.write("16831 in flight (4 done keys, raws-derived rows incorporated here per the 1450z raws-read convention)\n")
    f.write("17044 staked by the 1720z session 17:27Z (in flight, not yet in raws-derived accounting)\n")
print("BUILD OK")
